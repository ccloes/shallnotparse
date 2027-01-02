# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/perl.py."""
SHOWN = []
WARNS = [
    ("language-handoff", {"Makefile.PL": "system('python3', 'x.py');\n"}),
    ("language-handoff", {"Makefile.PL": "my $x = qx{python3 x.py};\n"}),
]
QUIET = [
    {"Makefile.PL": "WriteMakefile(NAME => 'A');\n"},
]
HANDS_OFF = [
    ("build_tools", "install", {"Makefile.PL": "system('make');\n"}),
]
