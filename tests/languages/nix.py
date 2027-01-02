# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/nix.py."""
SHOWN = [
    ("nix", "run", {"shell.nix": "mkShell { shellHook = ''\n  touch x\n''; }\n"}),
]
WARNS = []
QUIET = [
    {"flake.nix": "{ outputs = _: { }; }\n"},
]
HANDS_OFF = []
