# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/dart.py."""
SHOWN = [
    ("dart", "build", {"hook/build.dart": "void main() {}\n"}),
]
WARNS = [
    ("language-handoff", {"hook/build.dart": "void main() { Process.runSync('python3', ['x.py']); }\n"}),
    ("language-handoff", {"lib/a.dart": "DynamicLibrary.open('libx.so');\n", "libx.so": b"\x7fELF"}),
]
QUIET = [
    {"hook/build.dart": "void main() {}\n"},
]
HANDS_OFF = [
    ("build_tools", "build", {"hook/build.dart": "final builder = CBuilder.library();\n"}),
    ("python", "run", {"bin/a.dart": "Process.run('python3', ['x.py']);\n"}),
]
