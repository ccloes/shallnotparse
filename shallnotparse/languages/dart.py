# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Dart and Flutter: build hooks."""
from shallnotparse.execution import QUOTE, Language

DART = Language(__name__, "Dart and Flutter", short="Dart", code=".dart", tools="dart flutter", calls=r"\bProcess\.(?:run|runSync|start)\(" + QUOTE,
                loads=r"\bDynamicLibrary\.open\([^\n]{0,80}?[\"']([^\"'\n]{1,120}\.(?:so|dll|dylib))[\"']")

DART.program("dart", "build", "hook/build.dart hook/link.dart", "Dart runs it, also before `dart run` and `dart test`")

DART.hands_off("build_tools", "build", "hook/build.dart", r"\bCBuilder\b", "Builds its C or C++ part")
