# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""The report as text for people or JSON for programs."""
import json

from .scoring import SEVERITIES, grade_for, score_findings
from .util import clean


def worst_first(findings):
    return sorted(findings, key=lambda f: (-SEVERITIES.index(f["severity"]), f["rule"], f["file"]))


def build_report(scanner, statuses=(), leaks=()):
    score = score_findings(scanner.findings)
    grade, advice = grade_for(score)
    return {"repo": scanner.root, "score": score, "grade": grade, "advice": advice,
            "files_scanned": scanner.scanned, "findings": worst_first(scanner.findings),
            "unscanned": scanner.unscanned, "scanners": list(statuses), "secrets": worst_first(leaks)}


def print_json(report):
    print(json.dumps(report, indent=2))


def print_findings(findings, name_tool):
    for f in findings:
        where = f["file"] + (":%d" % f["line"] if f["line"] else "")
        source = f["rule"] + (", found by " + f["tool"] if name_tool else "")
        print("[%-8s] %s\n           %s (%s)" % (f["severity"].upper(), where, f["message"], source))
        if f["evidence"]:
            print("           > %s" % f["evidence"])


def print_text(report, show_all=False):
    findings, unscanned = report["findings"], report["unscanned"]
    print("\nRepo:   %s" % clean(report["repo"], 300))
    print("Grade:  %s  (%d/100)" % (report["grade"], report["score"]))
    print("Advice: %s" % report["advice"])
    counts = ["%d %s" % (sum(f["severity"] == s for f in findings), s) for s in reversed(SEVERITIES)]
    print("Found:  %s in %d files\n" % (", ".join(counts), report["files_scanned"]))
    shown = findings if show_all else [f for f in findings if f["severity"] != "info"][:40]
    name_tool = bool(report["scanners"])  # without other tools, all findings are our own
    print_findings(shown, name_tool)
    if len(shown) < len(findings):
        print("\n%d more finding(s) not shown; use --all." % (len(findings) - len(shown)))
    leaks = report["secrets"]
    if leaks:
        print("\nSecrets, not part of the grade (%d):\n" % len(leaks))
        print_findings(leaks if show_all else leaks[:40], name_tool)
        if len(leaks) > 40 and not show_all:
            print("\n%d more secret(s) not shown; use --all." % (len(leaks) - 40))
    if report["scanners"]:
        print("\nOther tools:")
        for tool in report["scanners"]:
            print("  %s (%s): %s%s" % (tool["name"], tool["looks_for"], tool["status"].upper(), tool["detail"] and ", " + tool["detail"]))
    if unscanned:
        print("\nNot fully scanned (%d):" % len(unscanned))
        for item in unscanned if show_all else unscanned[:10]:
            print("  %s: %s" % (item["path"], item["reason"]))
    print("\nThis finds known patterns only. A good grade is not proof that a repo is safe.\n")
