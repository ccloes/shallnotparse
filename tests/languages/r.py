# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/r.py."""
SHOWN = [
    ("r-install", "install", {"src/install.libs.R": "file.create('x')\n"}),
]
WARNS = [
    ("language-handoff", {".Rprofile": "system2('python3', 'x.py')\n"}),
    ("language-handoff", {"R/a.R": "dyn.load('src/x.so')\n", "src/x.so": b"\x7fELF"}),
]
QUIET = [
    {"DESCRIPTION": "Package: a\nVersion: 1.0\n"},
]
HANDS_OFF = [
    ("rust", "install", {"src/Makevars": "all:\n\tcargo build --release\n"}),
    ("python", "run", {"a.R": "system('python3 x.py')\n"}),
]
