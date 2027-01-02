# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""The scanner behind shallnotparse.py.

cli.py      options and exit codes
scanner.py  walks the repo, reads files safely, hands them to the checks
files.py    what a check is given: a file, a symlink or a .git folder
api.py      what a check imports: the decorators and small helpers
scoring.py  severities, costs, grades
external.py optional scans by other tools
dependencies.py  the optional scan of dependencies
fetch_deps.py    downloads their source, without running any of it
agent_files.py  the commands and addresses in agent instructions
masking.py  keeps keys and passwords out of the report
output.py   text and JSON reports
checks/     the checks; every .py file in there is loaded

From other Python code: shallnotparse.scan("/path/to/repo") returns the --json report as a dict.
"""

# The version of both commands. .github/release.py copies it to the other files that need it.
# One that ends in .dev0 is unreleased code.
__version__ = "0.2.0.dev0"


class ScanError(Exception):
    """No grade can be given. The message is safe to print."""


def scan(root, include_deps=False, secrets=False, malware=False, deps=False, progress=None):
    """Scan a folder and return the report. Raises ScanError if it can't be graded.

    secrets and malware start other programs. deps does too, and downloads the source of the dependencies.
    Check their status in report["scanners"].
    """
    from .external import run_tools
    from .output import build_report
    from .scanner import Scanner

    scanner = Scanner(root, include_deps)
    scanner.run()
    statuses, leaks = run_tools(scanner, secrets, malware)
    dependencies = []
    if deps:
        from .dependencies import run_dependencies
        more, dependencies = run_dependencies(scanner, *([progress] if progress else []))
        statuses += more
    return build_report(scanner, statuses, leaks, dependencies)
