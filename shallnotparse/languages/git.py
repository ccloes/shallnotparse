# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Git: hooks, settings, submodules, and tools that install hooks."""
from shallnotparse.execution import Language

GIT = Language(__name__, "Git")

GIT.from_check("git-config", "open", "git-config", "`git status` runs it, and many shell prompts call that")
GIT.from_check("git-hooks", "git", "git-hook", "Git runs this hook")
GIT.from_check("git-submodules", "install", "submodules", "Brings in other repos, each with ways of its own")
GIT.program("hook-managers", "git", ".husky/*", "A Git hook, once `npm install` has set Husky up")
GIT.setting("hook-managers", "git", ".pre-commit-config.yaml", "pre-commit runs this, once you install its hooks", r"^[ \t]{0,20}(?:- )?entry:[ \t]{0,5}([^\n]{1,300})")
GIT.setting("hook-managers", "git", "lefthook.yml .lefthook.yml", "Lefthook runs this, once its hooks are installed", r"^[ \t]{0,40}run:[ \t]{0,5}([^\n]{1,300})")
GIT.leave_out("git-bare-inside", "the scan looks into such folders too, so its settings show up as Git settings")
GIT.leave_out("git-attributes", "it runs only what your own Git settings name")
GIT.leave_out("github-actions", "it runs on GitHub's machines. The check in ci_agents.py reads the workflows")
