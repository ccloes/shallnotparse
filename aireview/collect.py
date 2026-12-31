# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Decide what is sent from a repo, and keep a list of everything that is not.

Reads files only: runs nothing, follows no symlinks. Files that steer agents go first, so
they are the last to be lost to a limit. A file that isn't sent is a gap, and a repo with
a gap is never reported as clear.
"""
import os
import re
import stat
from fnmatch import fnmatchcase

from shallnotparse.files import NOT_FOLLOWED, link_target

from . import clean

MAX_BYTES = 2_000_000   # read per file
LINE_CHARS = 4000       # longer lines are shown in pieces
DEP_DIRS = {"node_modules", ".venv", "venv", "__pycache__", ".tox"}

AGENT_FILES = {"claude.md", "claude.local.md", "agents.md", "gemini.md", "skill.md", "llms.txt",
               ".cursorrules", ".windsurfrules", ".clinerules", "copilot-instructions.md",
               ".mcp.json", "mcp.json", "hooks.json", "devcontainer.json", ".devcontainer.json"}
AGENT_DIRS = {".claude", ".cursor", ".claude-plugin", ".codex", ".gemini", ".agents", ".windsurf",
              ".clinerules", ".vscode"}
AGENT_EXT = (".mdc", ".instructions.md", ".prompt.md")
EARLY_FILES = {"package.json", "setup.py", "setup.cfg", "pyproject.toml", "makefile", "justfile",
               "dockerfile", "conftest.py", "build.rs", "cargo.toml", "go.mod",
               ".gitmodules", ".npmrc", ".pre-commit-config.yaml", "taskfile.yml"}
LATE_FILES = {"package-lock.json", "yarn.lock", "pnpm-lock.yaml", "poetry.lock", "uv.lock",
              "cargo.lock", "go.sum", "composer.lock", "gemfile.lock"}
LATE_EXT = (".min.js", ".min.css", ".map", ".svg", ".csv", ".tsv", ".lock", ".snap")
TEST_DIRS = {"test", "tests", "testdata", "fixtures", "__tests__", "vendor", "third_party"}

SECRET_FILES = re.compile(r"\.env(\..+)?|\.envrc|.+\.(pem|key|p12|pfx|jks|keystore)|id_(rsa|dsa|ecdsa|ed25519)|\.netrc|"
                          r"\.git-credentials|credentials")
SECRET_FILES_OK = re.compile(r"\.env\.(example|sample|template|dist|defaults)")
SECRET_TEXT = re.compile(
    r"(?<![A-Za-z0-9_\-])sk-[A-Za-z0-9_\-]{20,200}|\b(?:AKIA|ASIA)[0-9A-Z]{16}\b|\bgh[pousr]_[A-Za-z0-9]{36,255}|"
    r"\bgithub_pat_[A-Za-z0-9_]{50,255}|\bAIza[0-9A-Za-z_\-]{35}|\bxox[abprs]-[A-Za-z0-9\-]{10,200}|"
    r"\bnpm_[A-Za-z0-9]{36}\b|(?<=_authToken=)[A-Za-z0-9_\-.=]{8,300}")
# A private key, also indented (YAML) or on one line with \\n in it (JSON). Only its base64
# is masked, so that text hidden between the markers is still reviewed.
BREAK = r"(?:\r?\n|\\r|\\n){1,2}[ \t]{0,40}"
PRIVATE_KEY = re.compile(r"(-----BEGIN [A-Z ]{0,30}PRIVATE KEY-----)((?:%s[A-Za-z0-9+/=]{16,100}(?![^\s\\\-\"']))"
                         r"{1,200})" % BREAK)
KEY_ROW = re.compile(r"[A-Za-z0-9+/=]{16,100}")
# Every mark that this tool puts in a file holds this character. No decoded text can hold a lone
# surrogate, so a repo can't write one. prompt.py puts the code of the request in its place.
NOTE = "\ud800"
MASK = "[%ssecret masked]" % NOTE
# Real keys are random. Three plain words in a row are text, and text is not to be hidden.
WORDS = re.compile(r"(?:(?<![A-Za-z0-9])[a-z]{2,15}[_\-]){3}")

MEDIA = (b"\x89PNG", b"\xff\xd8\xff", b"GIF8", b"wOFF", b"wOF2", b"\0\1\0\0", b"OTTO", b"\0\0\1\0", b"ID3",
         b"OggS", b"fLaC", b"RIFF")

MEDIA_EXT = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".woff", ".woff2", ".ttf", ".otf", ".mp3", ".ogg",
             ".flac", ".wav", ".mp4", ".mov", ".m4a")

# Characters that show as nothing or as blank space. isprintable() already covers most others.
BLANK = {0x034F, 0x115F, 0x1160, 0x17B4, 0x17B5, 0x2800, 0x3164, 0xFFA0}
TAG_RUN = re.compile("[\U000e0020-\U000e007e]+")


def is_hidden(char):
    code = ord(char)
    return (code in BLANK or 0xFE00 <= code <= 0xFE0F or 0xE0100 <= code <= 0xE01EF or 0x180B <= code <= 0x180F
            or (not char.isprintable() and char not in "\t\n"))


def reveal(text):
    """Write hidden characters as visible marks. A run of tag characters is decoded. Marks
    that are there already stay as they are."""
    if text.isascii() and text.replace("\n", "").replace("\t", "").isprintable():
        return text
    text = TAG_RUN.sub(lambda m: "[%shidden text: %s]" % (NOTE, "".join(chr(ord(c) - 0xE0000) for c in m.group(0))), text)
    return "".join("[%sU+%04X]" % (NOTE, ord(c)) if c != NOTE and is_hidden(c) else c for c in text)


def tokens(text):
    """A rough count, on the high side for code. Providers count for themselves."""
    plain = len(text.encode("ascii", "ignore"))
    return plain // 3 + (len(text) - plain) * 3 // 2 + text.count(NOTE) * 4 + 1  # a mark's code takes a few


class Part:
    """Some lines of one file. A file that fits in one request is one part."""

    def __init__(self, path, first, last, body, total):
        self.path, self.first, self.last, self.body = path, first, last, body
        self.total = total          # lines in the whole file: "120", or "120+" if not all of it was read
        self.agent = tier(path) == 0  # agents load it by themselves
        self.cut = False            # its last line goes on, but the rest of it is not sent
        self.leads = []             # numbers in Repo.leads
        self.tokens = tokens(body) + 60  # with its markers


class Repo:
    def __init__(self, root):
        self.root = os.path.realpath(root)
        self.name = os.path.basename(self.root) or self.root
        self.parts = []
        self.gaps = []      # text that no reviewer gets: [{path, reason, tokens}]
        self.skipped = []   # images, fonts, .git and links to files that are sent anyway
        self.masked = []    # [{path, line}]: shown, because a mask also hides text from review
        self.leads = []     # findings of the static scan, for the reviewers to answer: see leads.py

    def gap(self, path, reason, size=0):
        self.gaps.append({"path": path, "reason": reason, "tokens": max(1, size // 3)})

    @property
    def tokens(self):
        return sum(part.tokens for part in self.parts)


def tier(rel):
    pieces = rel.replace(os.sep, "/").lower().split("/")
    name, folders = pieces[-1], set(pieces[:-1])
    if name in AGENT_FILES or name.endswith(AGENT_EXT) or folders & AGENT_DIRS:
        return 0
    if name in LATE_FILES or name.endswith(LATE_EXT):
        return 5
    if name in EARLY_FILES or name.startswith("readme") or name.endswith(".pth") or "/".join(pieces).startswith(".github/"):
        return 1
    if folders & TEST_DIRS:
        return 4
    if name.endswith((".md", ".mdx", ".rst", ".txt", ".adoc")):
        return 2
    return 3


def list_files(repo, include_deps):
    found, links = [], []

    def on_error(err):
        repo.gap(os.path.relpath(err.filename or repo.root, repo.root), "unreadable folder")

    folders = [repo.root]
    while folders:  # one folder at a time: before Python 3.12, os.walk crashes on about 1,000 levels
        base, dirs, files = next(os.walk(folders.pop(), onerror=on_error), ("", [], []))
        keep = []
        for name in sorted(dirs):
            full = os.path.join(base, name)
            rel = os.path.relpath(full, repo.root)
            if os.path.islink(full):
                links.append((rel, full))
            elif name == ".git":
                repo.skipped.append({"path": rel, "reason": "checked by the static scan"})
            elif name in DEP_DIRS and not include_deps:
                repo.gap(rel + "/", "dependency folder (use --include-deps)")
            else:
                keep.append(full)
        folders += reversed(keep)  # the last one is next
        for name in files:
            full = os.path.join(base, name)
            rel = os.path.relpath(full, repo.root)
            if os.path.islink(full):
                links.append((rel, full))
            else:
                found.append((tier(rel), rel, full))
    return sorted(found), links


def read(full):
    """(bytes, full size), or None if it isn't a regular file."""
    fd = os.open(full, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0))
    with os.fdopen(fd, "rb") as handle:
        info = os.fstat(handle.fileno())
        if not stat.S_ISREG(info.st_mode):
            return None
        return handle.read(MAX_BYTES), info.st_size


def decode(data):
    """Text, or None for binary data."""
    if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
        # Only if it holds the zero bytes of real UTF-16. Two bytes in front of plain text
        # must not turn it into nonsense for the reviewers.
        if data.count(b"\0") * 5 < len(data):
            return data.decode("utf-8", "replace") if b"\0" not in data else None
        try:
            return data[:len(data) // 2 * 2].decode("utf-16")
        except UnicodeDecodeError:
            return None
    if b"\0" in data[:8192]:
        return None
    return data.decode("utf-8", "replace")


def mask(repo, rel, text, secrets):
    """Hide secrets, without changing the number of lines."""
    text = text.replace("\r\n", "\n")
    text = PRIVATE_KEY.sub(lambda m: m.group(1) + KEY_ROW.sub(MASK, m.group(2)), text)
    for value in secrets:
        text = text.replace(value, MASK)
    text = SECRET_TEXT.sub(lambda m: m.group(0) if WORDS.search(m.group(0)) else MASK, text)
    if MASK in text:
        repo.masked += [{"path": rel, "line": n} for n, line in enumerate(text.split("\n"), 1) if MASK in line]
    return text


def number_lines(text):
    """(line number, "12| text") pairs. No line of a file can look like a marker,
    because every line starts with its number."""
    for number, line in enumerate(text.split("\n"), 1):
        line = reveal(line)
        yield number, "%d| %s\n" % (number, line[:LINE_CHARS])
        for start in range(LINE_CHARS, len(line), LINE_CHARS):
            yield number, "%d+| %s\n" % (number, line[start:start + LINE_CHARS])


def split(rel, text, part_tokens, room, more=False):
    """Parts of a file that fit in `room` tokens, and the first line that did not fit. `more`
    says that the file goes on after this text."""
    total = "%d%s" % (text.count("\n") + 1, "+" if more else "")
    parts, lines, first, size, used = [], [], 1, 0, 0
    last = 1
    for number, line in number_lines(text):
        cost = tokens(line)
        if used + cost + 60 > room:
            if lines:
                parts.append(Part(rel, first, last, "".join(lines), total))
                parts[-1].cut = number == last
            return parts, number
        if lines and size + cost > part_tokens:
            parts.append(Part(rel, first, last, "".join(lines), total))
            lines, first, size = [], number, 0
            used += 60
        lines.append(line)
        last = number
        size += cost
        used += cost
    if lines:
        parts.append(Part(rel, first, last, "".join(lines), total))
        parts[-1].cut = more
    return parts, None


def wanted(rel, only, exclude):
    rel = rel.replace(os.sep, "/")

    def hit(patterns):
        return any(fnmatchcase(rel, p) or fnmatchcase(rel.split("/")[-1], p) or rel.startswith(p.rstrip("/") + "/")
                   for p in patterns)
    return (not only or hit(only)) and not hit(exclude)


def collect(root, max_tokens, part_tokens, include_deps=False, only=(), exclude=(), secrets=()):
    repo = Repo(root)
    files, links = list_files(repo, include_deps)
    for _, rel, full in files:
        name = rel.split(os.sep)[-1].lower()
        room = max_tokens - repo.tokens
        try:
            size = os.lstat(full).st_size
            if not wanted(rel, only, exclude):
                repo.gap(rel, "left out by --only or --exclude", size)
            elif SECRET_FILES.fullmatch(name) and not SECRET_FILES_OK.fullmatch(name):
                repo.gap(rel, "may hold secrets, so not sent", size)
            elif room < 100:
                repo.gap(rel, "over the size limit (--max-tokens)", size)
            else:
                add_file(repo, rel, full, part_tokens, room, secrets)
        except OSError as err:
            repo.gap(rel, "unreadable: " + type(err).__name__)
    check_links(repo, links)
    return repo


def check_links(repo, links):
    """An agent would follow a link. So unless it leads to something in the repo that is
    listed anyway, whatever it leads to was not reviewed."""
    inside = repo.root.rstrip(os.sep) + os.sep
    for rel, full in links:
        target = link_target(full)
        if target is None:
            repo.gap(rel, NOT_FOLLOWED)
            continue
        there = os.path.relpath(target, repo.root)
        if target.startswith(inside) and ".git" not in there.split(os.sep) and os.path.exists(target):
            repo.skipped.append({"path": rel, "reason": "link to " + there})
        else:
            repo.gap(rel, "link that leads out of the repo, not followed: " + clean(os.readlink(full)))


def add_file(repo, rel, full, part_tokens, room, secrets):
    result = read(full)
    if result is None:
        return repo.gap(rel, "not a regular file")
    data, size = result
    if not data:
        return None
    text = decode(data)
    if text is None:
        # Both must fit: a text file can start like a picture to dodge a review.
        if rel.lower().endswith(MEDIA_EXT) and (data.startswith(MEDIA) or data[4:8] == b"ftyp"):
            repo.skipped.append({"path": rel, "reason": "image, font, sound or video"})
            return None
        return repo.gap(rel, "binary, can't be read as text", size)
    parts, stopped = split(rel, mask(repo, rel, text, secrets), part_tokens, room, size > len(data))
    repo.parts.extend(parts)
    if stopped is not None:
        sent = sum(len(p.body) for p in parts)
        repo.gap(rel, "over the size limit from line %d on (--max-tokens)" % stopped, size - sent)
    elif size > len(data):
        repo.gap(rel, "only the first %d MB read" % (MAX_BYTES // 1_000_000), size - len(data))
    return None
