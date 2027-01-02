# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/ocaml.py."""
SHOWN = [
    ("ocaml", "build", {"dune": "(rule (action (run touch x)))\n"}),
    ("ocaml", "install", {"a.opam": 'build: [\n  ["touch" "x"]\n]\n'}),
]
WARNS = [
    ("language-handoff", {"dune": "(rule (action (system \"python3 x.py\")))\n"}),
]
QUIET = [
    {"dune": "(library (name a))\n"},
]
HANDS_OFF = [
    ("build_tools", "build", {"dune": "(library (name a) (foreign_stubs (language c) (names a)))\n"}),
]
