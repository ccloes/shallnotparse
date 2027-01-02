# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/haskell.py."""
SHOWN = [
    ("haskell", "build", {"Setup.hs": "main = defaultMain\n"}),
]
WARNS = [
    ("language-handoff", {"Setup.hs": 'main = callProcess "python3" ["x.py"]\n'}),
]
QUIET = [
    {"Setup.hs": "main = defaultMain\n"},
]
HANDS_OFF = [
    ("build_tools", "build", {"a.cabal": "library\n  c-sources: a.c\n"}),
    ("javascript", "run", {"a.hs": 'main = callProcess "node" ["x.js"]\n'}),
]
