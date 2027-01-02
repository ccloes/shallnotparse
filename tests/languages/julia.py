# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/julia.py."""
SHOWN = [
    ("julia", "install", {"deps/build.jl": "touch(\"x\")\n"}),
]
WARNS = [
    ("language-handoff", {"deps/build.jl": "run(`python3 x.py`)\n"}),
]
QUIET = [
    {"deps/build.jl": "run(`make`)\n"},
]
HANDS_OFF = [
    ("build_tools", "install", {"deps/build.jl": "run(`make`)\n"}),
]
