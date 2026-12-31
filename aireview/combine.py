# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Merge the reviews of a repo, and rank repos.

The worst finding counts, and reviewers are never outvoted: text that steers one model may
have steered the others into silence. Agreement is shown, and only breaks ties.
"""
from . import SEVERITIES, clean, leads

NEAR = 3  # findings of different reviewers this many lines apart, in one file, are the same
FLAG = SEVERITIES.index("medium")
GRADES = "ABCDF"
LIMIT = {"critical": "F", "high": "C", "medium": "B"}  # the best grade with such a finding, as in the static scan


def rank_of(severity):
    return SEVERITIES.index(severity)


def group(reviews):
    """One entry per problem, with who reported it, who read the file and didn't, and who
    did not read it."""
    groups = []
    for number, review in enumerate(reviews):
        for finding in review.findings:
            line = finding["line"] or 0
            # Two findings of one reviewer always stay apart: it saw two problems.
            near = [g for g in groups if g["file"] == finding["file"] and number not in g["by"]
                    and abs(g["at"] - line) <= NEAR]
            if near:
                best = min(near, key=lambda g: (abs(g["at"] - line), g["category"] != finding["category"]))
                best["by"][number] = finding
            else:
                groups.append({"file": finding["file"], "at": line, "category": finding["category"], "by": {number: finding}})
    return [describe(entry, reviews) for entry in groups]


def describe(entry, reviews):
    by = entry["by"]
    lead = max(by.values(), key=lambda f: (rank_of(f["severity"]), f["quote_found"]))
    others = {reviews[n].reviewer.label: clean(f["why"], 600) for n, f in by.items() if f is not lead}
    silent, unread = [], []
    for number, review in enumerate(reviews):
        if number in by:
            continue
        line = lead["line"]
        saw = any(p.path == entry["file"] and (line is None or p.first <= line <= p.last) for p in review.read)
        (silent if saw else unread).append(review.reviewer.label)
    return {
        "severity": lead["severity"], "category": lead["category"], "file": clean(entry["file"], 300),
        "line": lead["line"], "why": clean(lead["why"], 600), "quote": clean(lead["quote"], 200),
        "quote_found": lead["quote_found"],
        "reported_by": {reviews[n].reviewer.label: f["severity"] for n, f in sorted(by.items())},
        "other_explanations": others, "not_reported_by": silent, "not_read_by": unread,
        "final": None}  # the final reviewer's view, see final.py


def order(finding):
    return -rank_of(finding["severity"]), -len(finding["reported_by"]), finding["file"], finding["line"] or 0


def settle(result):
    """Sort the findings and work out the result of a repo from them."""
    result["findings"].sort(key=order)
    worst = result["worst"] = result["findings"][0]["severity"] if result["findings"] else None
    flagged = worst is not None and rank_of(worst) >= FLAG
    result["result"] = "flagged" if flagged else "no flags" if result["complete"] else "incomplete"
    return result


def best_grade(result):
    """The best grade that the findings allow."""
    return max([LIMIT.get(result["worst"], "A"), "A" if result["complete"] else "C"], key=GRADES.index)


def combine(repo, reviews):
    """The result for one repo, as plain data for --json."""
    gap_tokens = sum(g["tokens"] for g in repo.gaps)
    total = repo.tokens + gap_tokens
    share = [sum(p.tokens for p in review.read) / total for review in reviews] if total and reviews else [0]
    complete = bool(reviews) and bool(repo.parts) and not repo.gaps and all(r.status == "complete" for r in reviews)
    return settle({
        "repo": clean(repo.root, 300), "name": clean(repo.name, 100),
        "result": None, "worst": None, "complete": complete,
        "final": None,  # filled in by final.py if there is a final review
        "read_share": round(sum(share) / len(share), 3),
        "reviewers": [reviewer_row(review, total) for review in reviews],
        "findings": group(reviews),
        "leads": leads.describe(repo, reviews),
        "not_sent": [{"path": clean(g["path"], 300), "reason": g["reason"]} for g in repo.gaps],
        "skipped": [{"path": clean(s["path"], 300), "reason": s["reason"]} for s in repo.skipped],
        "masked": [{"path": clean(m["path"], 300), "line": m["line"]} for m in repo.masked]})


def reviewer_row(review, total):
    worst = max((f["severity"] for f in review.findings), key=rank_of, default=None)
    order = ["clean", "suspicious", "malicious"]
    return {"reviewer": review.reviewer.label, "answered_by": sorted(review.models), "status": review.status,
            "verdict": max(review.verdicts, key=order.index) if review.verdicts else None,
            "worst": worst, "findings": len(review.findings),
            "read_share": round(sum(p.tokens for p in review.read) / total, 3) if total else 0,
            "problems": review.errors, "cost_usd": round(review.cost, 4),
            "tokens_in": review.tokens[0], "tokens_out": review.tokens[1]}


def ranking(results):
    """Worst first: by worst finding, then the final grade if there is one, then how many
    reviewers agree, then how much was not read. A repo that wasn't fully reviewed ranks above
    one with only small findings."""
    def key(result):
        worst = rank_of(result["worst"]) if result["worst"] else -1
        if result["result"] == "incomplete":
            worst = FLAG - 0.5
        agree = max((len(f["reported_by"]) for f in result["findings"] if f["severity"] == result["worst"]), default=0)
        grade = GRADES.index(result["final"]["grade"] or best_grade(result)) if result.get("final") else 0
        return -worst, -grade, -agree, result["read_share"], -len(result["findings"]), result["name"]
    return sorted(results, key=key)
