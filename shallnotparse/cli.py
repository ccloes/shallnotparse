# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Command line: options and exit codes."""
import argparse
import sys

from . import ScanError, __version__, scan
from .output import print_json, print_text

EXIT_CODES = {"A": 0, "B": 0, "C": 1, "D": 1, "F": 2}
EXIT_ERROR = 3


class Parser(argparse.ArgumentParser):
    def error(self, message):  # argparse exits with 2, which here means grade F
        self.print_usage(sys.stderr)
        self.exit(EXIT_ERROR, "error: %s\n" % message)


def show_progress(done, total):
    print("%d of %d dependencies scanned" % (done, total), file=sys.stderr)


def main():
    parser = Parser(description="Score a repo for prompt-injection and auto-run red flags.")
    parser.add_argument("--version", action="version", version="shallnotparse " + __version__)
    parser.add_argument("repo")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument("--all", action="store_true", help="show every finding, including info")
    parser.add_argument("--include-deps", action="store_true", help="also scan node_modules, venvs, etc.")
    parser.add_argument("--secrets", action="store_true", help="also look for leaked secrets, with Betterleaks")
    parser.add_argument("--malware", action="store_true",
                        help="also look for malware, with ClamAV and OSV-Scanner (downloads lists of bad packages)")
    parser.add_argument("--full", action="store_true", help="the same as --secrets --malware")
    parser.add_argument("--deps", action="store_true",
                        help="also scan the source of every locked dependency, with GuardDog too (downloads it, and runs none of it)")
    args = parser.parse_args()
    try:
        report = scan(args.repo, args.include_deps, args.secrets or args.full, args.malware or args.full, args.deps,
                      show_progress if args.deps and sys.stderr.isatty() else None)
    except ScanError as err:
        print("error: %s" % err, file=sys.stderr)
        return EXIT_ERROR
    if args.json:
        print_json(report)
    else:
        print_text(report, args.all)
    code = EXIT_CODES[report["grade"]]
    if code != EXIT_CODES["F"] and any(tool["status"] != "complete" for tool in report["scanners"]):
        return EXIT_ERROR  # a script must not take a missing scan for a good one
    return code
