# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Git settings, hooks and submodules that can run commands."""
import re

from shallnotparse.api import git_check, line_at, text_check

RUNS_COMMAND = re.compile(r"^\s*(fsmonitor|sshCommand|hooksPath|pager|editor|askPass|helper|textconv|clean|smudge|process)\s*=\s*([^\n]+)", re.I | re.M)


@git_check
def git_hooks(git):
    for name in git.names("hooks"):
        if not name.endswith(".sample"):
            yield git.flag("medium", "git-hook", "Active git hook (a fresh clone normally has none)",
                           path=git.path + "/hooks/" + name)


@git_check
def git_config(git):
    text = git.read("config")
    for match in RUNS_COMMAND.finditer(text):
        value = match.group(2).strip()
        if value.lower() in ("true", "false") or value.startswith("git-lfs "):
            continue
        yield git.flag("high", "git-config", "Git setting that can run a command",
                       match.group(0).strip(), line_at(text, match.start(1)), path=git.path + "/config")


@text_check(".gitmodules")
def submodules(file):
    bad = re.search(r"url\s*=\s*(ext::|-)[^\n]*", file.text)
    if bad:
        yield file.flag("critical", "submodules", "Submodule URL can run commands", bad.group(0))
    else:
        yield file.flag("low", "submodules", "Submodules pull in other repos: scan those too")
