#!/usr/bin/env python3
# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""shallnotparse: static red-flag scan of a repo before opening it with an AI agent.

Usage:  python3 -I shallnotparse.py /path/to/repo [--json] [--all] [--include-deps] [--secrets] [--malware] [--full] [--deps]

Read-only: runs nothing from the repo (not even git), follows no symlinks and
makes no network calls. Only --secrets, --malware, --full and --deps start other programs.
--malware downloads lists of known bad packages, and --deps the source of the dependencies. A high score means "no known red flags found", NOT "safe".

Exit code: 0 = grade A/B, 1 = grade C/D, 2 = grade F, 3 = usage/scan error, or a
chosen tool did not finish.

This file only starts the scanner. The code is in shallnotparse/, one file per group
of checks in shallnotparse/checks/. To add a check, see docs/adding-checks.md.
"""
import importlib.util
import os
import sys

# With -I, Python leaves this folder off the import path. Load the package from its
# exact location instead of adding a folder to the path, so that no other file, here
# or in the repo being scanned, can be imported by accident.
PACKAGE = os.path.join(os.path.dirname(os.path.realpath(__file__)), "shallnotparse")


def load_package():
    spec = importlib.util.spec_from_file_location(
        "shallnotparse", os.path.join(PACKAGE, "__init__.py"), submodule_search_locations=[PACKAGE])
    package = importlib.util.module_from_spec(spec)
    sys.modules["shallnotparse"] = package
    spec.loader.exec_module(package)


if __name__ == "__main__":
    sys.dont_write_bytecode = True  # stay read-only, also when scanning this repo
    if not os.path.isfile(os.path.join(PACKAGE, "__init__.py")):
        print("error: the shallnotparse folder must be next to shallnotparse.py", file=sys.stderr)
        sys.exit(3)
    load_package()
    from shallnotparse.cli import main
    sys.exit(main())
