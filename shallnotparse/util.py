# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Small helpers for text and JSON that the scanned repo controls."""
import json
import re


def rx(pattern):
    """Compile a case-insensitive regex. Bound every quantifier: see docs/adding-checks.md."""
    return re.compile(pattern, re.I)


def clean(value, limit=140):
    """Make repo-controlled text safe to print: no escapes or invisible characters."""
    out = "".join(c if c.isprintable() else "\\u{%x}" % ord(c) for c in str(value)[:limit * 2])
    return out[:limit] + ("..." if len(out) > limit else "")


def line_at(text, offset):
    return text.count("\n", 0, offset) + 1


def load_jsonc(text):
    """Parse JSON, tolerating comments and trailing commas."""
    text = text.lstrip("\ufeff")
    try:
        return json.loads(text)
    except ValueError:
        pass
    token = re.compile(r'"(?:\\.|[^"\\])*"|//[^\n]*|/\*.*?\*/', re.S)
    text = token.sub(lambda m: m.group(0) if m.group(0)[0] == '"' else " ", text)
    comma = re.compile(r'"(?:\\.|[^"\\])*"|,(?=\s*[}\]])', re.S)
    text = comma.sub(lambda m: m.group(0) if m.group(0)[0] == '"' else "", text)
    return json.loads(text)


def as_dict(value):
    return value if isinstance(value, dict) else {}


def as_list(value):
    return value if isinstance(value, list) else []
