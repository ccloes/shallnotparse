# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/git.py."""
SHOWN = [
    ("git-config", "open", {"a": "a", ".git/config": "[core]\n\tfsmonitor = touch x\n"}),
    ("git-hooks", "git", {"a": "a", ".git/hooks/post-checkout": "#!/bin/sh\ntouch x\n"}),
    ("git-submodules", "install", {".gitmodules": '[submodule "a"]\n\turl = https://example.com/a\n'}),
    ("hook-managers", "git", {".pre-commit-config.yaml": "repos:\n- repo: local\n  hooks:\n  - id: a\n    entry: touch x\n"}),
    ("hook-managers", "git", {"lefthook.yml": "pre-commit:\n  commands:\n    a:\n      run: touch x\n"}),
]
WARNS = [
    ("git-config", {"sub/HEAD": "ref: refs/heads/main\n", "sub/config": "[core]\n\tfsmonitor = touch x\n", "sub/objects/a": "", "sub/refs/a": ""}),
]
QUIET = [
    {"sub/HEAD": "ref: refs/heads/main\n", "sub/config": "[core]\n\tbare = true\n", "sub/objects/a": "", "sub/refs/a": ""},
]
HANDS_OFF = []
