# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Walks a repo, reads files safely and hands them to the checks. Knows no rules itself."""
import os
import stat

from . import ScanError, api
from .agent_files import summary
from .execution import Execution
from .files import DOC_EXT, NOT_FOLLOWED, GitFolder, RepoFile, Symlink, link_target
from .util import clean

MAX_BYTES = 20_000_000
DEP_DIRS = {"node_modules", ".venv", "venv", "__pycache__", ".tox"}


class Scanner:
    def __init__(self, root, include_deps=False):
        if not os.path.isdir(root):
            raise ScanError("not a directory: " + clean(root, 300))
        self.root = os.path.realpath(root)
        self.include_deps = include_deps
        try:
            self.checks = api.load_checks()
            self.execution = Execution()
        except Exception as err:  # a grade without the broken check would be too good
            raise ScanError("could not load the checks: %s: %s" % (type(err).__name__, clean(err, 300))) from err
        self.findings = []
        self.agent_files = []
        self.unscanned = []
        self.scanned = 0

    def skip(self, rel, reason):
        self.unscanned.append({"path": clean(rel, 300), "reason": reason})

    # ---- walking -------------------------------------------------------
    def run(self):
        def on_error(err):
            self.skip(os.path.relpath(err.filename or self.root, self.root), "unreadable directory")

        folders = [self.root]
        while folders:  # one folder at a time: before Python 3.12, os.walk crashes on about 1,000 levels
            base, dirs, files = next(os.walk(folders.pop(), onerror=on_error), ("", [], []))
            if {"objects", "refs"} <= set(dirs) and "HEAD" in files:  # a Git repo without the name .git, which Git uses all the same
                self.apply(api.GIT, GitFolder(os.path.relpath(base, self.root), base, self))
            keep = []
            for name in sorted(dirs):
                full = os.path.join(base, name)
                rel = os.path.relpath(full, self.root)
                if os.path.islink(full):
                    self.scan_symlink(full, rel)
                elif name == ".git":
                    self.apply(api.GIT, GitFolder(rel, full, self))
                elif name in DEP_DIRS and not self.include_deps:
                    self.skip(rel + "/", "dependency directory (use --include-deps)")
                else:
                    keep.append(full)
            folders += reversed(keep)  # the last one is next
            for name in sorted(files):
                full = os.path.join(base, name)
                rel = os.path.relpath(full, self.root)
                try:
                    self.scan_file(full, rel)
                except OSError as err:
                    self.skip(rel, type(err).__name__)
        self.findings = self.execution.finish(self.findings)
        if not self.scanned:
            raise ScanError("no readable files found, so no grade given")

    def scan_symlink(self, full, rel):
        target = link_target(full)
        if target is None:
            self.skip(rel, NOT_FOLLOWED)
        else:
            self.apply(api.SYMLINK, Symlink(rel, full, target, self.root))

    def scan_file(self, full, rel):
        if os.path.islink(full):
            return self.scan_symlink(full, rel)
        data = self.read(full, rel)
        if data is None:
            return
        self.scanned += 1
        file = RepoFile(rel)
        # A few odd bytes must not hide a file that an agent or an interpreter would still read.
        by_name = file.is_agent or file.is_code or file.is_data or file.name.endswith(DOC_EXT)
        if is_executable(data):
            self.apply(api.BINARY, file)
            self.execution.binaries.add(file.name)
            if not by_name:
                return
        text, has_nul = decode(data[:MAX_BYTES])
        if has_nul and not by_name:
            return
        file = RepoFile(rel, text, cut=len(data) > MAX_BYTES, has_nul=has_nul)
        self.apply(api.TEXT, file)
        self.call(self.execution.look, file)
        if file.is_instructions:
            self.agent_files.append(summary(file))
        if self.wanted(api.JSON, file):
            try:
                config = file.config
            except (ValueError, RecursionError):
                self.findings.append(file.flag("high" if file.is_agent else "medium", "bad-config", "Config could not be parsed: inspect by hand"))
            else:
                self.apply(api.JSON, file, config)

    # ---- reading -------------------------------------------------------
    def read(self, full, rel):
        fd = os.open(full, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0))
        with os.fdopen(fd, "rb") as handle:
            if not stat.S_ISREG(os.fstat(handle.fileno()).st_mode):
                self.skip(rel, "not a regular file")
                return None
            data = handle.read(MAX_BYTES + 1)  # one more, to know if there is more
        if len(data) > MAX_BYTES:
            self.skip(rel, "only first %d MB scanned" % (MAX_BYTES // 1_000_000))
        return data

    # ---- running checks ------------------------------------------------
    def wanted(self, kind, item):
        return [function for function, patterns in self.checks[kind]
                if not patterns or any(item.matches(pattern) for pattern in patterns)]

    def apply(self, kind, item, *extra):
        for function in self.wanted(kind, item):
            self.call(function, item, *extra)

    def call(self, function, item, *extra):
        try:
            for finding in function(item, *extra) or ():
                self.findings.append(finding)
        except (OSError, RecursionError) as err:  # hostile input, such as very deep JSON
            self.skip(item.path, type(err).__name__)
        except Exception as err:  # a bug in the check: again, no grade
            raise ScanError("check %s failed on %s: %s: %s" % (
                function.__name__, clean(item.path, 300), type(err).__name__, clean(err))) from err


def is_executable(data):
    return data[:4] in (b"\x7fELF", b"\xcf\xfa\xed\xfe", b"\xce\xfa\xed\xfe", b"\xca\xfe\xba\xbe") or (
        data[:2] == b"MZ" and b"PE\0\0" in data[:4096])


def decode(data):
    """Return (text without NUL bytes, True if there were any near the start)."""
    if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return data.decode("utf-16", "replace"), False
    has_nul = b"\0" in data[:8192]
    return (data.replace(b"\0", b"") if has_nul else data).decode("utf-8", "replace"), has_nul
