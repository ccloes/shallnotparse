# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""The report as text for people or JSON for programs."""
import json

from .scoring import COST, SEVERITIES, grade_for, score_findings
from .util import clean
from . import __version__

MAX_FILES, MAX_VALUES = 10, 5  # agent files, and commands or addresses of each, without --all
MAX_PACKAGES = 10  # dependencies, without --all


def worst_first(findings):
    return sorted(findings, key=lambda f: (-SEVERITIES.index(f["severity"]), f["rule"], f["file"]))


def build_report(scanner, statuses=(), leaks=(), dependencies=()):
    score = score_findings(scanner.findings)
    grade, advice = grade_for(score)
    return {"repo": scanner.root, "score": score, "grade": grade, "advice": advice,
            "files_scanned": scanner.scanned, "agent_files": scanner.agent_files, "findings": worst_first(scanner.findings),
            "unscanned": scanner.unscanned, "scanners": list(statuses), "secrets": worst_first(leaks),
            "dependencies": list(dependencies), "version": __version__}


def print_json(report):
    print(json.dumps(report, indent=2))


def print_findings(findings, name_tool):
    for f in findings:
        where = f["file"] + (":%d" % f["line"] if f["line"] else "")
        source = f["rule"] + (", found by " + f["tool"] if name_tool else "")
        print("[%-8s] %s\n           %s (%s)" % (f["severity"].upper(), where, f["message"], source))
        if f["evidence"]:
            print("           > %s" % f["evidence"])


def print_agent_files(files, findings, show_all):
    """What each file of agent instructions asks for, worst first."""
    warnings = {f["file"]: [] for f in files}
    for finding in findings:
        if finding["severity"] != "info" and finding["file"] in warnings:
            warnings[finding["file"]].append(finding)
    files = sorted(files, key=lambda f: (-sum(COST[w["severity"]] for w in warnings[f["file"]]), f["file"].count("/"), f["file"]))
    print("\nAgent files (%d). An AI agent follows these, so read them yourself:" % len(files))
    for f in files if show_all else files[:MAX_FILES]:
        print("\n  %s (%d line%s)" % (f["file"], f["lines"], "" if f["lines"] == 1 else "s"))
        for w in warnings[f["file"]]:
            print("    - %s%s: %s" % (w["severity"].upper(), ", line %d" % w["line"] if w["line"] else "", w["message"]))
        if not warnings[f["file"]]:
            print("    - No warning signs that this scan knows")
        for label, values in ("Commands", ["`%s`" % command for command in f["commands"]]), ("Web addresses", f["addresses"]):
            if values:
                shown = values if show_all else [v if len(v) <= 70 else v[:70] + "...`" for v in values[:MAX_VALUES]]
                more = len(values) - len(shown)
                print("    - %s: %s%s" % (label, ", ".join(shown), " and %d more" % more if more else ""))
    if len(files) > MAX_FILES and not show_all:
        print("\n%d more agent file(s) not listed; use --all." % (len(files) - MAX_FILES))


def print_dependencies(packages, show_all):
    """Those with something to look at, worst first."""
    shown = [p for p in packages if p["findings"] and (show_all or p["grade"] not in "AB")]
    print("\nDependencies (%d scanned, %d to look at). Only a critical finding changes the grade of the repo:" % (len(packages), len(shown)))
    for p in shown if show_all else shown[:MAX_PACKAGES]:
        print("\n  %s  %s %s (%s, from %s)" % (p["grade"], p["name"], p["version"], p["ecosystem"], p["lockfile"]))
        for f in p["findings"] if show_all else p["findings"][:3]:
            print("    - %s, %s: %s (%s, found by %s)" % (f["severity"].upper(), f["file"], f["message"], f["rule"], f["tool"]))
        if len(p["findings"]) > 3 and not show_all:
            print("    - and %d more" % (len(p["findings"]) - 3))
    if len(shown) > MAX_PACKAGES and not show_all:
        print("\n%d more not listed; use --all." % (len(shown) - MAX_PACKAGES))


def print_text(report, show_all=False):
    findings, unscanned = report["findings"], report["unscanned"]
    print("\nRepo:   %s" % clean(report["repo"], 300))
    print("By:     shallnotparse %s" % report["version"])
    print("Grade:  %s  (%d/100)" % (report["grade"], report["score"]))
    print("Advice: %s" % report["advice"])
    counts = ["%d %s" % (sum(f["severity"] == s for f in findings), s) for s in reversed(SEVERITIES)]
    print("Found:  %s in %d files" % (", ".join(counts), report["files_scanned"]))
    if not show_all:  # the section on agent files covers these
        findings = [f for f in findings if f["rule"] != "agent-file"]
    shown = findings if show_all else [f for f in findings if f["severity"] != "info"][:40]
    name_tool = bool(report["scanners"])  # without other tools, all findings are our own
    if shown:
        print()
        print_findings(shown, name_tool)
    if len(shown) < len(findings):
        print("\n%d more finding(s) not shown; use --all." % (len(findings) - len(shown)))
    if report["agent_files"]:
        print_agent_files(report["agent_files"], findings, show_all)
    if report["dependencies"]:
        print_dependencies(report["dependencies"], show_all)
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
