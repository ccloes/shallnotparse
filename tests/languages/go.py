# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/go.py."""
SHOWN = []
WARNS = [
    ("language-handoff", {"a.go": 'p, err := plugin.Open("x.so")\n', "x.so": b"\x7fELF"}),
]
QUIET = [
    {"a.go": "//go:generate python3 x.py\npackage a\n"},  # it runs only when you ask for it
]
HANDS_OFF = [
    ("build_tools", "build", {"a.go": 'package a\n\n// int x;\nimport "C"\n'}),
    ("python", "run", {"a.go": "//go:generate python3 x.py\npackage a\n"}),
    ("javascript", "run", {"a.go": 'exec.CommandContext(ctx, "node", "x.js")\n'}),
]
