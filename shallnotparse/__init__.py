# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""The scanner behind shallnotparse.py.

cli.py      options and exit codes
scanner.py  walks the repo, reads files safely, hands them to the checks
files.py    what a check is given: a file, a symlink or a .git folder
api.py      what a check imports: the decorators and small helpers
scoring.py  severities, costs, grades
output.py   text and JSON reports
checks/     the checks; every .py file in there is loaded

From other Python code: shallnotparse.scan("/path/to/repo") returns the --json report as a dict.
"""


class ScanError(Exception):
    """No grade can be given. The message is safe to print."""


def scan(root, include_deps=False):
    """Scan a folder and return the report. Raises ScanError if it can't be graded."""
    from .output import build_report
    from .scanner import Scanner

    scanner = Scanner(root, include_deps)
    scanner.run()
    return build_report(scanner)
