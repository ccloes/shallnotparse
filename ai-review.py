#!/usr/bin/env python3
# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""ai-review: have several AI models read a repo for prompt injection, and rank repos.

Usage:  python3 -I ai-review.py /path/to/repo [/path/to/another] [--plan] [--yes]

This SENDS SOURCE CODE to the providers you set up. It shows what would be sent, where
and at what cost, and asks first. --plan stops there and sends nothing.

Exit code: 0 = no flags and everything read, 1 = medium or high finding,
2 = critical finding, 3 = usage or setup error, 4 = no flags, but not everything was read.

This file only starts the program. The code is in aireview/. See docs/ai-review.md.
"""
import importlib.util
import os
import sys

# Load the package from its exact location, so that no file in the current folder or in a
# reviewed repo can be imported by accident.
PACKAGE = os.path.join(os.path.dirname(os.path.realpath(__file__)), "aireview")


def load_package():
    spec = importlib.util.spec_from_file_location(
        "aireview", os.path.join(PACKAGE, "__init__.py"), submodule_search_locations=[PACKAGE])
    package = importlib.util.module_from_spec(spec)
    sys.modules["aireview"] = package
    spec.loader.exec_module(package)


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    if not os.path.isfile(os.path.join(PACKAGE, "__init__.py")):
        print("error: the aireview folder must be next to ai-review.py", file=sys.stderr)
        sys.exit(3)
    load_package()
    from aireview.cli import main
    sys.exit(main())
