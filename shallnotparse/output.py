# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""The report as text for people or JSON for programs."""
import json

from .scoring import SEVERITIES, grade_for, score_findings
from .util import clean


def build_report(scanner):
    score = score_findings(scanner.findings)
    grade, advice = grade_for(score)
    findings = sorted(scanner.findings, key=lambda f: (-SEVERITIES.index(f["severity"]), f["rule"], f["file"]))
    return {"repo": scanner.root, "score": score, "grade": grade, "advice": advice,
            "files_scanned": scanner.scanned, "findings": findings, "unscanned": scanner.unscanned}


def print_json(report):
    print(json.dumps(report, indent=2))


def print_text(report, show_all=False):
    findings, unscanned = report["findings"], report["unscanned"]
    print("\nRepo:   %s" % clean(report["repo"], 300))
    print("Grade:  %s  (%d/100)" % (report["grade"], report["score"]))
    print("Advice: %s" % report["advice"])
    counts = ["%d %s" % (sum(f["severity"] == s for f in findings), s) for s in reversed(SEVERITIES)]
    print("Found:  %s in %d files\n" % (", ".join(counts), report["files_scanned"]))
    shown = findings if show_all else [f for f in findings if f["severity"] != "info"][:40]
    for f in shown:
        where = f["file"] + (":%d" % f["line"] if f["line"] else "")
        print("[%-8s] %s\n           %s (%s)" % (f["severity"].upper(), where, f["message"], f["rule"]))
        if f["evidence"]:
            print("           > %s" % f["evidence"])
    if len(shown) < len(findings):
        print("\n%d more finding(s) not shown; use --all." % (len(findings) - len(shown)))
    if unscanned:
        print("\nNot fully scanned (%d):" % len(unscanned))
        for item in unscanned if show_all else unscanned[:10]:
            print("  %s: %s" % (item["path"], item["reason"]))
    print("\nThis finds known patterns only. A good grade is not proof that a repo is safe.\n")
