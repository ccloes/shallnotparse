#!/usr/bin/env python3
# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""ai-review: have several AI models read a repo for prompt injection, and rank repos.

Usage:  python3 -I ai-review.py /path/to/repo [/path/to/another] [--plan] [--yes]

This SENDS SOURCE CODE to the providers you set up. It shows what would be sent, where
and at what cost, and asks first. --plan stops there and sends nothing.

Exit code: 0 = no flags and everything read, 1 = medium or high finding,
2 = critical finding, 3 = usage or setup error, 4 = no flags, but not everything was read.

This file only starts the program. The code is in aireview/, and the
static scan that it starts from in shallnotparse/. See docs/ai-review.md.
"""
import importlib.util
import os
import sys

# Load the packages from their exact location, so that no file in the current folder or in a
# reviewed repo can be imported by accident.
HOME = os.path.dirname(os.path.realpath(__file__))
PACKAGES = ["shallnotparse", "aireview"]  # the static scan, whose findings the reviewers check, and this tool


def load_package(name):
    folder = os.path.join(HOME, name)
    spec = importlib.util.spec_from_file_location(
        name, os.path.join(folder, "__init__.py"), submodule_search_locations=[folder])
    package = importlib.util.module_from_spec(spec)
    sys.modules[name] = package
    spec.loader.exec_module(package)


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    for package in PACKAGES:
        if not os.path.isfile(os.path.join(HOME, package, "__init__.py")):
            print("error: the %s folder must be next to ai-review.py" % package, file=sys.stderr)
            sys.exit(3)
        load_package(package)
    from aireview.cli import start
    start()
