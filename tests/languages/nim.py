# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/nim.py."""
SHOWN = []
WARNS = [
    ("language-handoff", {"config.nims": 'exec "python3 x.py"\n'}),
]
QUIET = [
    {"config.nims": 'switch("d", "release")\n'},
]
HANDS_OFF = [
    ("build_tools", "build", {"a.nimble": 'exec "make lib"\n'}),
]
