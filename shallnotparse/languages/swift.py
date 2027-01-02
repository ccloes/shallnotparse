# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Swift, Objective-C and Xcode: Swift packages, project files and CocoaPods."""
from shallnotparse.execution import Language

SWIFT = Language(__name__, "Swift and Xcode", short="Swift", code=".swift .m .mm", tools="swift xcodebuild pod")

SWIFT.program("swift-xcode", "build", "Package.swift", "Swift runs it to learn what the package holds")
SWIFT.setting("swift-xcode", "build", "project.pbxproj", "Xcode runs this script", r"\bshellScript[ \t]{0,5}=[ \t]{0,5}\"([^\n]{1,300})")
SWIFT.program("cocoapods", "install", "Podfile", "CocoaPods runs it")
SWIFT.setting("cocoapods", "install", "*.podspec", "CocoaPods runs this after the download", r"\.prepare_command[ \t]{0,5}=[ \t]{0,5}([^\n]{1,300})")

SWIFT.usually_calls("project.pbxproj", "javascript", "ruby")  # React Native and CocoaPods
