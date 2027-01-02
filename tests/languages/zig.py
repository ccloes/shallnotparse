# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/zig.py."""
SHOWN = []
WARNS = [
    ("language-handoff", {"build.zig": 'const run = b.addSystemCommand(&.{ "python3", "x.py" });\n'}),
]
QUIET = [
    {"build.zig": "pub fn build() void {}\n"},
]
HANDS_OFF = [
    ("build_tools", "build", {"build.zig": 'lib.addCSourceFile(.{ .file = b.path("a.c") });\n'}),
]
