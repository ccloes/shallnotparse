# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Severities, what each one costs, and how costs become a score and a grade."""
from collections import defaultdict

SEVERITIES = ["info", "low", "medium", "high", "critical"]
COST = {"info": 0, "low": 1, "medium": 5, "high": 15, "critical": 40}
GRADES = [
    (90, "A", "Few or no red flags. Normal care: keep permission prompts on."),
    (70, "B", "Minor concerns. Review the findings; use the sandbox and manual approvals."),
    (50, "C", "Review every HIGH finding before opening this with an agent."),
    (30, "D", "Risky. Use only in a VM/container with no credentials."),
    (0, "F", "Do not open with an agent or build it until the findings are explained."),
]


def score_findings(findings):
    """Repeats of a rule cost less: full, then half each, capped at 2x."""
    by_rule = defaultdict(list)
    for finding in findings:
        by_rule[finding["rule"]].append(COST[finding["severity"]])
    serious = minor = 0
    for costs in by_rule.values():
        costs.sort(reverse=True)
        cost = min(costs[0] + sum(costs[1:]) / 2, costs[0] * 2)
        if costs[0] >= COST["high"]:
            serious += cost
        else:
            minor += cost
    # Big repos collect minor hits just by being big, so cap their total.
    score = max(0, round(100 - serious - min(minor, 25)))
    present = {f["severity"] for f in findings}
    if "critical" in present:
        score = min(score, 29)
    elif "high" in present:
        score = max(30, min(score, 69))  # F is reserved for critical findings
    return score


def grade_for(score):
    """Return (grade, advice)."""
    return next((grade, advice) for floor, grade, advice in GRADES if score >= floor)
