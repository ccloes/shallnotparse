# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Command line: options and exit codes."""
import argparse
import sys

from . import ScanError, scan
from .output import print_json, print_text

EXIT_CODES = {"A": 0, "B": 0, "C": 1, "D": 1, "F": 2}
EXIT_ERROR = 3


class Parser(argparse.ArgumentParser):
    def error(self, message):  # argparse exits with 2, which here means grade F
        self.print_usage(sys.stderr)
        self.exit(EXIT_ERROR, "error: %s\n" % message)


def main():
    parser = Parser(description="Score a repo for prompt-injection and auto-run red flags.")
    parser.add_argument("repo")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument("--all", action="store_true", help="show every finding, including info")
    parser.add_argument("--include-deps", action="store_true", help="also scan node_modules, venvs, etc.")
    args = parser.parse_args()
    try:
        report = scan(args.repo, args.include_deps)
    except ScanError as err:
        print("error: %s" % err, file=sys.stderr)
        return EXIT_ERROR
    if args.json:
        print_json(report)
    else:
        print_text(report, args.all)
    return EXIT_CODES[report["grade"]]
