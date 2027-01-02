#!/usr/bin/env python3
# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Prepares a release, and refuses a wrong one. docs/releasing.md has the whole process.

python3 -I .github/release.py prepare 0.2.0  turn the unreleased changes into version 0.2.0
python3 -I .github/release.py next           start the next version, with the first change after a release
python3 -I .github/release.py check          do all files name the same version?
python3 -I .github/release.py check v0.2.0   may this tag be released? GitHub asks the same
python3 -I .github/release.py notes          the text of the release page
"""
import datetime
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
REPO = "https://github.com/ccloes/shallnotparse"
CHANGELOG = "CHANGELOG.md"
UNRELEASED = "Unreleased"
VERSION = r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)"
# The first one counts. The others have to agree with it.
PLACES = {
    "shallnotparse/__init__.py": r'(?m)^__version__ = "([^"]*)"$',
    "pyproject.toml": r'(?m)^version = "([^"]*)"$',
    "uv.lock": r'(?m)^name = "shallnotparse"\nversion = "([^"]*)"$',
}


class Refused(Exception):
    """Why this can't be released."""


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8", newline="") as handle:
        return handle.read()


def write(path, text):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def number(version):
    return tuple(int(part) for part in version.split("."))


def git(*args):
    done = subprocess.run(["git", "-C", ROOT, *args], stdin=sys.stdin, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
    if done.returncode:
        raise Refused("git %s: %s" % (args[0], done.stderr.strip() or "no"))
    return done.stdout.strip()


def find_version(path):
    found = re.findall(PLACES[path], read(path))
    if len(found) != 1:
        raise Refused("%s must name the version once" % path)
    return found[0]


def entries():
    """The changelog, newest first: (version, date or None, text)."""
    parts = re.split(r"(?m)^## (.*)\n", read(CHANGELOG))[1:]
    out = []
    for title, text in zip(parts[::2], parts[1::2]):
        match = re.fullmatch(r"(%s) - (\d{4}-\d\d-\d\d)" % VERSION, title)
        if not match and title != UNRELEASED:
            raise Refused('%s: "## %s" should be "## %s" or like "## 1.2.3 - 2027-01-31"' % (CHANGELOG, title, UNRELEASED))
        out.append((match.group(1), match.group(2), text.strip()) if match else (UNRELEASED, None, text.strip()))
    return out


def check():
    """All files agree. Returns the version."""
    version, *others = [find_version(path) for path in PLACES]
    if set(others) - {version}:
        raise Refused("the files name different versions: " + ", ".join("%s in %s" % (find_version(path), path) for path in PLACES))
    if not re.fullmatch(VERSION + r"(\.dev0)?", version):
        raise Refused("%s is not a version like 1.2.3 or 1.2.3.dev0" % version)
    log = entries()
    newest = log[0][0] if log else None
    expected = UNRELEASED if version.endswith(".dev0") else version
    if newest != expected:
        raise Refused("the code is version %s, so %s must start with %s, not %s" % (version, CHANGELOG, expected, newest))
    if not version.endswith(".dev0") and not log[0][2]:
        raise Refused("%s says nothing about %s" % (CHANGELOG, version))
    order = [version.replace(".dev0", "") if name == UNRELEASED else name for name, _, _ in log]
    if UNRELEASED in [name for name, _, _ in log[1:]] or order != sorted(set(order), key=number, reverse=True):
        raise Refused("%s must go from the newest version to the oldest, each once" % CHANGELOG)
    return version


def check_tag(tag):
    """The tag is the owner's, names the version of its own code, and that code was merged."""
    version = check()
    if tag != "v" + version or version.endswith(".dev0"):
        raise Refused("the tag is %s, but the code is version %s" % (tag, version))
    ref = "refs/tags/" + tag
    commit = git("rev-parse", "--verify", ref + "^{commit}")
    if git("rev-parse", "HEAD") != commit:
        raise Refused("%s is not the commit that is checked out here" % tag)
    if commit not in git("rev-list", "--first-parent", "origin/main").split():
        raise Refused("%s is not a commit of main. Merge first, then tag main" % tag)
    git("verify-tag", ref)
    return version


def set_version(version, old_title, new_title):
    for path, pattern in PLACES.items():
        text = read(path)
        start, end = re.search(pattern, text).span(1)
        write(path, text[:start] + version + text[end:])
    write(CHANGELOG, read(CHANGELOG).replace("## %s\n" % old_title, "## %s\n" % new_title, 1))


def prepare(version):
    current = check()
    if not re.fullmatch(VERSION, version):
        raise Refused("name a version like 1.2.3")
    if not current.endswith(".dev0"):
        raise Refused("nothing has changed since %s" % current)
    if number(version) < number(current.replace(".dev0", "")):
        raise Refused("%s is lower than the %s in the code" % (version, current))
    if not entries()[0][2]:
        raise Refused("%s lists no change" % CHANGELOG)
    set_version(version, UNRELEASED, "%s - %s" % (version, datetime.date.today()))
    return "Now version %s. Read what changed in %s, then open a pull request." % (version, CHANGELOG)


def start_next():
    current = check()
    if current.endswith(".dev0"):
        raise Refused("%s is already unreleased code" % current)
    major, minor, patch = number(current)
    version = "%d.%d.%d.dev0" % (major, minor, patch + 1)
    title = "%s - %s" % entries()[0][:2]
    set_version(version, title, "%s\n\n## %s" % (UNRELEASED, title))
    return 'Now version %s. Add your change under "%s" in %s.' % (version, UNRELEASED, CHANGELOG)


def notes():
    """What the release page says: the changelog entry, and how to install these exact files."""
    version, (_, _, text) = check(), entries()[0]
    wheel = "%s/releases/download/v%s/shallnotparse-%s-py3-none-any.whl" % (REPO, version, version)
    # On the release page, a link into the repo needs its full address.
    text = re.sub(r"\]\((?!https?:|#)", "](%s/blob/v%s/" % (REPO, version), text)
    return ("%s\n\n### Install this version\n\n```bash\nuv tool install %s\n```\n\n"
            "[How to check a release](%s/blob/v%s/docs/releasing.md#check-a-release) before you install it.\n" % (text, wheel, REPO, version))


def main(args):
    commands = {("prepare", 1): prepare, ("next", 0): start_next, ("notes", 0): notes,
                ("check", 0): lambda: "Version %s, the same everywhere." % check(),
                ("check", 1): lambda tag: "%s can be released." % ("v" + check_tag(tag))}
    command = commands.get((args[0], len(args) - 1)) if args else None
    if not command:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        print(command(*args[1:]))
    except Refused as err:
        print("Refused: %s" % err, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
