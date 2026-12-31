# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Leads: what the static scan found, for every reviewer to answer.

A reviewer that has to say what a line is can't pass over it in silence. It gets the file,
the line and the name of the rule. Not the scan's message, which can hold words from the repo.
"""
import shallnotparse

from . import clean
from .collect import Part
from .prompt import MAX_LEADS, questions


def find(repo, include_deps=False):
    """Scan the repo and hand each finding above info to the part that holds it."""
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
        parts = holders(places.get(finding["file"], []), finding["line"], finding["evidence"])
        for part in parts:
            part.leads.append(len(repo.leads))
        repo.leads.append({key: finding[key] for key in ("severity", "rule", "file", "line", "message")})
        repo.leads[-1]["sent"] = bool(parts)
    repo.parts = [piece for part in repo.parts for piece in spread(part, repo.leads)]


def rows_of(part):
    """(line number, row) pairs."""
    for row in part.body.splitlines(True):
        yield int(row.split("|", 1)[0].rstrip("+")), row


def holders(parts, line, evidence):
    """The parts of a file to ask about a finding. Usually one. A very long line can run over
    several, and then it is the one with the evidence, or all of them if that can't be told."""
    if line is None:
        return parts[:1]
    parts = [part for part in parts if part.first <= line <= part.last]
    if len(parts) < 2 and not any(part.cut and part.last == line for part in parts):
        return parts
    text, ends = "", []
    for part in parts:
        text += "".join(row.split("| ", 1)[1].rstrip("\n") for number, row in rows_of(part) if number == line)
        ends.append(len(text))
    # The scan shortens long evidence and writes odd characters in its own way.
    wanted = evidence[:-3] if evidence.endswith("...") else evidence
    wanted = wanted.split("\\u{")[0].strip()
    found, at = set(), text.find(wanted) if len(wanted) > 2 else -1
    while at >= 0:
        first = next(n for n, end in enumerate(ends) if at < end)
        last = next(n for n, end in enumerate(ends) if at + len(wanted) <= end)
        found.update(range(first, last + 1))
        at = text.find(wanted, ends[last] - len(wanted) + 1 if last == first else at + 1)
    if found:
        return [parts[n] for n in sorted(found)]
    return [] if parts[-1].cut and parts[-1].last == line else parts


def spread(part, leads):
    """Cut a part with too many leads into pieces with MAX_LEADS each, at the lines of the
    leads. If one line has more, it is in two pieces."""
    asked = sorted(questions(part, leads).items(), key=lambda item: item[0][0] or part.first)
    if len(asked) <= MAX_LEADS:
        return [part]
    groups = [asked[n:n + MAX_LEADS] for n in range(0, len(asked), MAX_LEADS)]
    firsts = [part.first] + [group[0][0][0] or part.first for group in groups[1:]]
    pieces = []
    for number, group in enumerate(groups):
        first, last = firsts[number], part.last
        if number + 1 < len(groups):
            last = max(firsts[number + 1] - 1, group[-1][0][0] or part.first)
        body = "".join(row for at, row in rows_of(part) if first <= at <= last)
        pieces.append(Part(part.path, first, last, body, part.total))
        pieces[-1].leads = [n for _, numbers in group for n in numbers]
    pieces[-1].cut = part.cut
    return pieces


def describe(repo, reviews):
    """Each lead with the reviewers' answers, as plain data for --json."""
    rows = []
    for number, lead in enumerate(repo.leads):
        given = {review.reviewer.label: review.answers[number] for review in reviews if number in review.answers}
        rows.append(dict(lead, answers={label: answer for label, (answer, _) in given.items()},
                         explanations={label: clean(why, 600) for label, (_, why) in given.items()}))
    return rows
