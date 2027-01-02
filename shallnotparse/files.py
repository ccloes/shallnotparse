# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""What a check is given: a text file, a compiled binary, a symlink or a .git folder."""
import os
from fnmatch import fnmatchcase
from functools import cached_property

from .masking import mask_secrets
from .scoring import SEVERITIES
from .util import clean, line_at, load_jsonc

# Files and folders that AI agents read as instructions or settings (lowercase).
AGENT_FILES = {"claude.md", "claude.local.md", "agents.md", "gemini.md", "skill.md",
               ".cursorrules", ".windsurfrules", ".clinerules", "copilot-instructions.md", "llms.txt"}
AGENT_DIRS = {".claude", ".cursor", ".claude-plugin", ".codex", ".gemini", ".agents", ".windsurf", ".clinerules", ".opencode"}
# Kiro's folder also holds specs and notes, which it doesn't read by itself.
KIRO_DIRS = {(".kiro", name) for name in ("agents", "hooks", "prompts", "settings", "skills", "steering")}
AGENT_EXT = (".mdc", ".instructions.md")
# Places that often quote attack patterns for harmless reasons (lowercase).
DOC_DIRS = {"test", "tests", "testdata", "docs", "doc", "examples", "example", "fixtures", "__tests__"}
DOC_EXT = (".md", ".mdx", ".rst", ".txt", ".adoc")
CODE_EXT = (".js", ".mjs", ".cjs", ".jsx", ".ts", ".mts", ".cts", ".tsx", ".py", ".pth", ".rb", ".php", ".pl", ".lua",
            ".sh", ".bash", ".zsh", ".fish", ".ps1", ".bat", ".cmd", ".go", ".rs", ".java", ".kt", ".c", ".h", ".cc",
            ".cpp", ".cs", ".swift")
DATA_EXT = (".json", ".yml", ".yaml", ".toml")

MAX_LINKS = 40  # links that lead to links. Linux follows this many, macOS 32
NOT_FOLLOWED = "link not followed: it leads in a circle, or over more than %d links" % MAX_LINKS


def link_target(full):
    """Where a link in a folder without links in its own path leads, or None if it is NOT_FOLLOWED.
    The target can be missing.

    os.path.realpath is not used: before Python 3.13, it crashes on a chain of about 1,000 links."""
    if os.name == "nt":  # there, Windows itself follows the links, up to 63
        return os.path.realpath(full)
    here, name = os.path.split(full)
    left, names = MAX_LINKS, [name]  # the next name is last
    while names:
        name = names.pop()
        if name in ("", "."):
            continue
        if name == "..":
            here = os.path.dirname(here)
            continue
        path = os.path.join(here, name)
        try:
            target = os.readlink(path)
        except OSError:  # not a link, missing or out of reach
            here = path
            continue
        if not left:
            return None
        left -= 1
        if os.path.isabs(target):
            here = os.sep
        names += reversed(target.split(os.sep))
    return here


class Item:
    """Anything in the repo that a check can report on. `path` is relative to the repo."""

    def __init__(self, path):
        self.path = path

    def flag(self, severity, rule, message, evidence="", line=None, path=None):
        """Build one finding. Repo-controlled text is made safe to print here, and keys in it are masked."""
        if severity not in SEVERITIES:
            raise ValueError("unknown severity: %r" % (severity,))
        return {"severity": severity, "rule": rule, "file": clean(path or self.path, 300),
                "line": line, "message": message, "evidence": clean(mask_secrets(evidence)),
                "tool": "shallnotparse"}  # external.py puts the name of another tool here


class RepoFile(Item):
    """A regular file. `name` and `folders` are lowercase, for matching."""

    def __init__(self, path, text="", cut=False, has_nul=False):
        super().__init__(path)
        self.text = text
        self.cut = cut  # longer than the scanner reads
        self.has_nul = has_nul  # NUL bytes, taken out of the text
        self.parts = path.replace(os.sep, "/").lower().split("/")
        self.name = self.parts[-1]
        self.folders = self.parts[:-1]

    def matches(self, pattern):
        """'setup.py' and '*.pth' match the name; '.claude/settings.json' also the folder."""
        wanted = pattern.split("/")
        return len(wanted) <= len(self.parts) and all(
            fnmatchcase(part, want) for part, want in zip(self.parts[-len(wanted):], wanted))

    @cached_property
    def lower(self):
        """The text in lowercase, for cheap substring tests before a regex."""
        return self.text.lower()

    @cached_property
    def is_agent(self):
        """True for files that an AI agent reads as instructions or settings."""
        return (self.name in AGENT_FILES or self.name.endswith(AGENT_EXT) or any(p in AGENT_DIRS for p in self.folders)
                or any(pair in KIRO_DIRS for pair in zip(self.folders, self.folders[1:])))

    @cached_property
    def is_instructions(self):
        """True for agent files that a person should read. Settings in JSON have checks of their own."""
        return self.is_agent and not self.name.endswith(".json")

    @cached_property
    def in_docs(self):
        """True for docs, tests and examples, which often quote attack patterns."""
        return self.name.endswith(DOC_EXT) or any(p in DOC_DIRS for p in self.folders)

    @cached_property
    def is_code(self):
        return self.name.endswith(CODE_EXT)

    @cached_property
    def is_data(self):
        return self.name.endswith(DATA_EXT)

    @cached_property
    def config(self):
        """The text parsed as JSON with comments. Raises ValueError or RecursionError."""
        value = load_jsonc(self.text)
        return value if isinstance(value, dict) else {}

    def flag_match(self, severity, rule, message, match):
        """Like flag(), with the evidence and line taken from a regex match on self.text."""
        return self.flag(severity, rule, message, match.group(0), line_at(self.text, match.start()))


class Symlink(Item):
    """A symlink, never followed. `target` is where it would lead."""

    def __init__(self, path, full, target, root):
        super().__init__(path)
        self.target = target
        self.raw_target = os.readlink(full)
        self.leaves_repo = self.target != root and not self.target.startswith(root + os.sep)


class GitFolder(Item):
    """A .git folder. Names passed to its methods are relative to it."""

    def __init__(self, path, full, scanner):
        super().__init__(path)
        self.full = full
        self.scanner = scanner

    def names(self, folder):
        """Sorted names in a subfolder; empty if it is missing or a symlink."""
        full = os.path.join(self.full, folder)
        if os.path.islink(full):
            return []
        try:
            return sorted(os.listdir(full))
        except (FileNotFoundError, NotADirectoryError):
            return []
        except OSError:  # also a path that is too long, which isdir() would call missing
            self.scanner.skip(self.path + "/" + folder, "unreadable directory")
            return []

    def read(self, name):
        """Text of a file; empty if it is missing. What can't be read is reported."""
        full, rel = os.path.join(self.full, name), self.path + "/" + name
        try:
            data = self.scanner.read(full, rel)
        except (FileNotFoundError, NotADirectoryError):
            return ""
        except OSError:
            self.scanner.skip(rel, "unreadable")
            return ""
        return (data or b"").decode("utf-8", "replace")
