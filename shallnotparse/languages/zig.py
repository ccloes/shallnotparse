# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Zig: its build file is a program."""
from shallnotparse.execution import QUOTE, Language

ZIG = Language(__name__, "Zig", code=".zig", tools="zig", calls=r"\baddSystemCommand\(" + QUOTE)

ZIG.program("zig", "build", "build.zig", "Zig compiles and runs it", "zig build --help")

ZIG.hands_off("build_tools", "build", "build.zig", r"\baddCSourceFiles?\b", "Builds its C or C++ part")
