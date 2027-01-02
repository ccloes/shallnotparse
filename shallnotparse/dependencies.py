# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""--deps: scans the source of every locked dependency with this scanner's checks and with GuardDog.

Each package gets its own grade. The repo's grade only changes if one of them has a critical finding.
"""
import os
import shutil
import tempfile
from concurrent.futures import ThreadPoolExecutor

from . import ScanError
from .external import COMPLETE, INCOMPLETE, NOT_RUN, ToolError, find_program, guarddog, list_files
from .fetch_deps import FetchError, collect, fetch
from .files import RepoFile
from .scanner import Scanner
from .scoring import SEVERITIES, grade_for, score_findings
from .util import clean

WORKERS = min(8, (os.cpu_count() or 1) + 2)
BATCH = 24  # packages on disk at the same time
# A plain install can fail on Python 3.14 and newer, where pygit2, one of its parts, has to be built. The README has the same command.
INSTALL_GUARDDOG = "uv tool install --python 3.13 guarddog"


def run_dependencies(scanner, progress=lambda done, total: None):
    """Returns (status of the download and of GuardDog, one result per package)."""
    packages, notes = collect(scanner.root, list_files(scanner.root)[0])
    program = find_program("guarddog", scanner.root)
    results, unfetched, partly, unchecked = [], 0, 0, []
    for lockfile, note in notes:
        scanner.skip(lockfile, note)
    with tempfile.TemporaryDirectory() as temp, ThreadPoolExecutor(WORKERS) as pool:
        for start in range(0, len(packages), BATCH):
            batch = packages[start:start + BATCH]
            folders = [os.path.join(temp, str(start + n)) for n in range(len(batch))]
            for package, folder, (unpacked, gaps, findings, problem) in zip(batch, folders, pool.map(
                    lambda job: fetch_and_guard(program, *job), list(zip(batch, folders)))):
                label = "%s %s (%s)" % (package.name, package.version, package.ecosystem)
                if unpacked is None:
                    unfetched += 1
                    scanner.skip(package.lockfile, "%s was not checked: %s" % (label, problem))
                else:
                    if problem:
                        unchecked.append("%s: %s" % (label, problem))
                    result = grade_package(package, unpacked, gaps, findings)
                    if gaps:
                        partly += 1
                        scanner.skip(package.lockfile, "%s was not fully scanned, %d gap(s), such as %s" % (
                            label, len(gaps), clean("%s: %s" % gaps[0], 300)))
                    results.append(result)
                shutil.rmtree(folder, ignore_errors=True)
            progress(min(start + BATCH, len(packages)), len(packages))
    for result in results:
        worst = result["findings"][0] if result["findings"] else None
        if worst and worst["severity"] == "critical":
            scanner.findings.append(RepoFile(result["lockfile"]).flag(
                "critical", "bad-dependency", "A dependency has a critical finding",
                "%s %s (%s): %s" % (result["name"], result["version"], result["ecosystem"], worst["message"])))
    left_out = unfetched + len(notes) + partly
    download = {"name": "registries", "looks_for": "source of %d of %d locked dependencies" % (len(results), len(packages)),
                "status": INCOMPLETE if left_out else COMPLETE,
                "detail": "%d left out or not fully scanned, see the list of what was not scanned" % left_out if left_out else ""}
    status, detail = COMPLETE, ""
    if not program:
        status, detail = NOT_RUN, "not installed. Install it with: " + INSTALL_GUARDDOG
    elif unchecked:
        status, detail = INCOMPLETE, "%d package(s) not checked, such as %s" % (len(unchecked), clean(unchecked[0], 300))
    guard = {"name": "guarddog", "looks_for": "dependencies that act like malware", "status": status, "detail": detail}
    results.sort(key=lambda r: (r["score"], r["ecosystem"], r["name"], r["version"]))
    return [download, guard], results


def fetch_and_guard(program, package, folder):
    """Returns (folders or None, what was left out of them, GuardDog's findings, problem)."""
    findings, problem = [], ""
    try:
        unpacked, gaps = fetch(package, folder)
    except FetchError as err:
        return None, [], [], clean(err, 200)
    if program:
        for path in unpacked:
            try:
                findings += guarddog(program, package.ecosystem, path)
            except ToolError as err:
                problem = str(err)
    return unpacked, gaps, findings, problem


def grade_package(package, unpacked, gaps, findings):
    """Adds to gaps, a list of (path, reason), what this scan could not read."""
    findings = list(findings)
    for path in unpacked:
        inner = Scanner(path, include_deps=True)
        try:
            inner.run()
        except ScanError as err:
            gaps.append((os.path.basename(path), str(err)))
        findings += inner.findings
        gaps += [(item["path"], item["reason"]) for item in inner.unscanned]
    score = score_findings(findings)
    worth_showing = [f for f in findings if f["severity"] not in ("info", "low")]
    worth_showing.sort(key=lambda f: (-SEVERITIES.index(f["severity"]), f["rule"], f["file"]))
    return {"ecosystem": package.ecosystem, "name": clean(package.name, 200), "version": clean(package.version, 100),
            "lockfile": clean(package.lockfile, 300), "hash_checked": bool(package.hashes), "score": score,
            "grade": grade_for(score)[0], "not_fully_scanned": len(gaps), "findings": worth_showing}
