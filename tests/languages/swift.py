# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/swift.py."""
SHOWN = [
    ("swift-xcode", "build", {"Package.swift": "import PackageDescription\n"}),
    ("swift-xcode", "build", {"a.xcodeproj/project.pbxproj": '\t\tshellScript = "touch x\\n";\n'}),
    ("cocoapods", "install", {"Podfile": "pod 'A'\n"}),
    ("cocoapods", "install", {"A.podspec": "s.prepare_command = 'touch x'\n"}),
]
WARNS = [
    ("language-handoff", {"A.podspec": "s.prepare_command = 'python3 x.py'\n"}),
]
QUIET = [
    {"Podfile": "pod 'A'\n"},
]
HANDS_OFF = [
    ("javascript", "build", {"a.xcodeproj/project.pbxproj": '\t\tshellScript = "node x.js\\n";\n'}),
]
