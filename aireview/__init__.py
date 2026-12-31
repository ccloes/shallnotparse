# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""AI reviews of a repo by several providers, combined into one ranking.

cli.py        options, the "send this?" question, exit codes
config.py     settings and keys, from the environment and .env
collect.py    picks files, masks secrets, makes hidden characters visible
leads.py      findings of the static scan, for every reviewer to answer
prompt.py     the one prompt and reply format that every reviewer gets
transport.py  HTTPS requests
runner.py     runs the reviewers, keeps to the spending limit
combine.py    merges the reviews of a repo and ranks repos
final.py      one more AI that judges the reviews and gives a grade
report.py     text output
providers/    one small adapter per provider; every .py file in there is loaded
"""

SEVERITIES = ["info", "low", "medium", "high", "critical"]


class SetupError(Exception):
    """The run can't start. The message is safe to print."""


def clean(value, limit=200):
    """Make text from a repo, a model or a server safe to print."""
    out = "".join(c if c.isprintable() else "\\u{%x}" % ord(c) for c in str(value)[:limit * 2])
    return out[:limit] + ("..." if len(out) > limit else "")
