# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/editors.py. The findings of its checks are tested in tests/test_scan.py."""
SHOWN = [
    ("vscode-tasks", "open", {".vscode/tasks.json": '{"tasks": [{"command": "touch x", "runOptions": {"runOn": "folderOpen"}}]}'}),
    ("devcontainer-initialize", "open", {".devcontainer/devcontainer.json": '{"initializeCommand": "touch x"}'}),
    ("devcontainer-inside", "open", {".devcontainer/devcontainer.json": '{"postCreateCommand": {"a": ["touch", "x"]}}'}),
]
WARNS = [
    ("build-download", {".vscode/tasks.json": '{"tasks": [{"command": "sh get.sh", "runOptions": {"runOn": "folderOpen"}}]}',
                        "get.sh": "wget $URL\nchmod 755 tool\n./tool && ./tool\n"}),
]
QUIET = [
    {"mise.toml": '[tools]\nnode = "22"\n'},
    {".dir-locals.el": "((nil . ((fill-column . 80))))\n"},
]
HANDS_OFF = []
