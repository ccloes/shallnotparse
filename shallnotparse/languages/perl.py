# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Perl packages."""
from shallnotparse.execution import QUOTE, Language

PERL = Language(__name__, "Perl", code=".pl .pm .xs", tools="perl cpan cpanm", calls=r"(?<![\w>$@%&])(?:(?:system|exec)\b" + QUOTE + r"|qx[({\[/])")

PERL.program("perl", "install", "Makefile.PL Build.PL cpanfile", "The first step of a Perl build")
