# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Leads: what the static scan found, for every reviewer to answer.

A reviewer that has to say what a line is can't pass over it in silence. It gets the file,
the line and the name of the rule. Not the scan's message, which can hold words from the repo.
"""
import shallnotparse

from . import clean


def find(repo, include_deps=False):
    """Scan the repo and hand each finding above info to the part that holds its line."""
    if not repo.parts:
        return
    try:
        findings = shallnotparse.scan(repo.root, include_deps)["findings"]
    except shallnotparse.ScanError as err:  # its message is safe to print
        repo.gap(".", "no static scan, so no findings for the reviewers to check: %s" % err)
        return
    places = {}
    for part in repo.parts:
        places.setdefault(clean(part.path, 300), []).append(part)  # the scan names files like this
    for finding in findings:
        if finding["severity"] == "info":
            continue
        line = finding["line"]
        part = next((p for p in places.get(finding["file"], ()) if line is None or p.first <= line <= p.last), None)
        if part:
            part.leads.append(len(repo.leads))
        repo.leads.append({key: finding[key] for key in ("severity", "rule", "file", "line", "message")})
        repo.leads[-1]["sent"] = part is not None


def describe(repo, reviews):
    """Each lead with the reviewers' answers, as plain data for --json."""
    rows = []
    for number, lead in enumerate(repo.leads):
        given = {review.reviewer.label: review.answers[number] for review in reviews if number in review.answers}
        rows.append(dict(lead, answers={label: answer for label, (answer, _) in given.items()},
                         explanations={label: clean(why, 600) for label, (_, why) in given.items()}))
    return rows
