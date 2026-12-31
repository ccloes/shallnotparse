# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Text output: what would be sent, and the results."""
import math

from . import clean
from .combine import FLAG, rank_of
from .runner import likely_cost, worst_cost

LABEL = {"flagged": "FLAGGED", "no flags": "NO FLAGS", "incomplete": "INCOMPLETE"}


def plural(number, word):
    return "%d %s%s" % (number, word, "" if number == 1 else "s")


def dollars(amount):
    """Rounded up, so that "at most" stays true."""
    return "$%.2f" % (math.ceil(round(amount * 100, 6)) / 100)


def usage(row):
    return "%s, %s tokens in, %s out" % (
        dollars(row["cost_usd"]), format(row["tokens_in"], ","), format(row["tokens_out"], ","))


def plan(repos, requests, reviewers, missing, limit, files):
    """Lines that tell the user what leaves the computer, for whom, and at what cost."""
    out = ["This sends source code to other companies."]
    for repo, group in zip(repos, requests):
        out.append("\n%s" % clean(repo.root, 300))
        paths = list(dict.fromkeys(p.path for p in repo.parts))
        out.append("  %s, about %s tokens, in %s per reviewer" % (
            plural(len(paths), "file"), format(repo.tokens, ","), plural(len(group), "request")))
        if repo.leads:
            sent = sum(lead["sent"] for lead in repo.leads)
            out.append("  %s of the static scan for each reviewer to answer%s" % (
                plural(sent, "finding"), ", and %d in files that are not sent" % (len(repo.leads) - sent) if sent < len(repo.leads) else ""))
        if repo.masked:
            out.append("  %s with a masked secret" % plural(len(repo.masked), "line"))
        if repo.gaps:
            out.append("  Not sent, so not reviewed (%d):" % len(repo.gaps))
            out += ["    %s: %s" % (clean(g["path"], 200), g["reason"]) for g in repo.gaps[:None if files else 5]]
            if len(repo.gaps) > 5 and not files:
                out.append("    and %d more (--files lists all)" % (len(repo.gaps) - 5))
        if files:
            out += ["  Sent:"] + ["    " + clean(path, 200) for path in paths]
    out.append("\nReviewers:")
    typical = highest = 0
    every = [request for group in requests for request in group]
    for reviewer in reviewers:
        about = sum(likely_cost(reviewer, r) for r in every)
        most = sum(worst_cost(reviewer, r) for r in every)
        typical, highest = typical + about, highest + most
        out.append("  %-10s %s, %s: about %s, at most %s. Note: %s" % (
            reviewer.company, reviewer.name, clean(reviewer.model, 80), dollars(about), dollars(most), reviewer.note))
        dearest = max((worst_cost(reviewer, r) for r in every), default=0)
        if dearest > limit:
            out.append("             The spending limit is too low for this one: it needs %s" % dollars(dearest))
    out += ["  Not set up: " + ", ".join(missing)] if missing else []
    out.append("\nCost: about %s, at most %s if nothing has to be sent again. It stops at $%.2f in any case (--max-usd)." % (
        dollars(min(typical, limit)), dollars(min(highest, limit)), limit))
    return "\n".join(out)


def results(ranked, everything=False):
    out = []
    if len(ranked) > 1:
        out.append("\nRanking, worst first:")
        for number, result in enumerate(ranked, 1):
            top = [f for f in result["findings"] if f["severity"] == result["worst"]]
            agree = max((len(f["reported_by"]) for f in top), default=0)
            detail = "%s, reported by %d of %d" % (result["worst"], agree, len(result["reviewers"])) if top else "nothing reported"
            out.append("%3d. %-10s %s: %s, %d%% read" % (
                number, LABEL[result["result"]], result["name"], detail, result["read_share"] * 100))
    for result in ranked:
        out += one(result, everything)
    out.append("\nReviewers can miss things and can be steered. No flags does not mean a repo is safe.\n")
    return "\n".join(out)


def one(result, everything):
    out = ["", "=" * 72, "Repo:   %s" % result["repo"], "Result: %s" % LABEL[result["result"]] + (
        "" if result["complete"] else " (not everything was reviewed)" if result["result"] == "flagged"
        else ": do not read this as clean"), "", "Reviewers:"]
    for row in result["reviewers"]:
        said = "%s, worst: %s, %s" % (row["verdict"], row["worst"] or "none", plural(row["findings"], "finding")) if row["verdict"] else "no review"
        out.append("  %-9s %s: %s, read %d%%" % (row["status"].upper(), row["reviewer"], said, row["read_share"] * 100))
        out.append("            %s" % usage(row))
        name = row["reviewer"].partition(":")[2]
        other = [m for m in row["answered_by"] if not m.startswith(name)]
        if other:
            out.append("            answered by %s" % ", ".join(other))
        out += ["            %s" % problem for problem in row["problems"]]
    shown = [f for f in result["findings"] if everything or rank_of(f["severity"]) >= FLAG - 1][:None if everything else 30]
    out += ["", "Findings:" if result["findings"] else "Findings: none"]
    for f in shown:
        out.append("[%-8s] %s%s" % (f["severity"].upper(), f["file"], ":%d" % f["line"] if f["line"] else ""))
        out.append("           %s (%s)" % (f["why"], f["category"]))
        if f["quote"]:
            out.append("           > %s%s" % (f["quote"], "" if f["quote_found"] else "   (this text was not found in the file)"))
        out.append("           Reported by: " + ", ".join("%s (%s)" % pair for pair in f["reported_by"].items()))
        if everything:
            out += ["           %s: %s" % pair for pair in f["other_explanations"].items()]
        if f["not_reported_by"] and rank_of(f["severity"]) >= FLAG:
            out.append("           DISAGREE, read it and did not report it: " + ", ".join(f["not_reported_by"]))
        if f["not_read_by"]:
            out.append("           Did not read it: " + ", ".join(f["not_read_by"]))
    if len(shown) < len(result["findings"]):
        out.append("%s not shown; use --all." % plural(len(result["findings"]) - len(shown), "small finding"))
    out += dismissed(result["leads"], everything)
    if result["not_sent"]:
        out.append("\nNot sent to any reviewer (%d):" % len(result["not_sent"]))
        out += ["  %s: %s" % (g["path"], g["reason"]) for g in result["not_sent"][:None if everything else 10]]
    if result["masked"]:
        places = ["%s:%d" % (m["path"], m["line"]) for m in result["masked"][:None if everything else 10]]
        out.append("\nLooked like secrets, so masked and not reviewed (%d): %s" % (len(result["masked"]), ", ".join(places)))
    return out


def dismissed(leads, everything):
    """Findings of the static scan that no reviewer called a problem. A person has to see
    these: a reviewer that was steered would dismiss them too."""
    rows = [lead for lead in leads if "problem" not in lead["answers"].values()]
    shown = rows if everything else [lead for lead in rows if rank_of(lead["severity"]) >= FLAG][:10]
    if not rows:
        return []
    out = ["", "Findings of shallnotparse that no reviewer called a problem (%d). Look at them yourself:" % len(rows)]
    for lead in shown:
        out.append("[%-8s] %s%s" % (lead["severity"].upper(), lead["file"], ":%d" % lead["line"] if lead["line"] else ""))
        out.append("           %s (%s)" % (lead["message"], lead["rule"]))
        said = ["%s: %s" % pair for pair in lead["explanations"].items()]
        out += ["           Harmless, says " + text for text in (said if everything else said[:1])]
        if not said:
            out.append("           Not answered" if lead["sent"] else "           Not sent to any reviewer")
    if len(shown) < len(rows):
        out.append("%d more not shown; use --all." % (len(rows) - len(shown)))
    return out
