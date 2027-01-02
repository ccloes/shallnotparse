# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Everything a check needs. See docs/adding-checks.md.

A check is a function that takes one item and yields findings:

    @text_check()                    every text file:           check(file)
    @text_check("setup.py")          text files with this name: check(file)
    @json_check(".mcp.json")         parsed JSON config files:  check(file, config)
    @symlink_check                   symlinks:                  check(link)
    @git_check                       .git folders:              check(git)
    @binary_check                    compiled binaries:         check(file)

    text_rule(...)                   a regex to look for in every text file
"""
import importlib
import os

from .scoring import SEVERITIES
from .util import as_dict, as_list, clean, line_at, rx  # noqa: F401  (for checks to import)

MAX_HITS = 5  # per rule, per file

TEXT, JSON, SYMLINK, GIT, BINARY = "text", "json", "symlink", "git", "binary"
text_rules = {}  # rule -> TextRule
_checks = {TEXT: [], JSON: [], SYMLINK: [], GIT: [], BINARY: []}  # kind -> [(function, patterns)]


def _register(kind, function, patterns=()):
    for pattern in patterns:
        if pattern != pattern.lower():
            raise ValueError("file patterns must be lowercase: %r" % pattern)
    _checks[kind].append((function, patterns))
    return function


def text_check(*patterns):
    return lambda function: _register(TEXT, function, patterns)


def json_check(*patterns):
    if not patterns:
        raise ValueError("json_check needs at least one file pattern")
    return lambda function: _register(JSON, function, patterns)


def symlink_check(function):
    return _register(SYMLINK, function)


def git_check(function):
    return _register(GIT, function)


def binary_check(function):
    return _register(BINARY, function)


def text_rule(rule, agent, elsewhere, message, pattern, hints, lower_in_docs=True, lower_if_quoted=False, confirm=None,
              hidden=None):
    """Report every match of a regex, up to MAX_HITS in a file.

    agent, elsewhere  severity in files that agents obey, and in all other files. If elsewhere is None,
                      only instructions for agents are read, not other files or an agent's scripts
    hints             groups of cheap lowercase substrings: the regex runs only on files
                      that contain at least one from every group
    lower_in_docs     one severity step less in docs and tests, which often quote attacks.
                      Turn it off for injection text: docs are where it would be planted.
    lower_if_quoted   "low" if the match starts a quoted phrase, except in agent and data files
    confirm           called with each match; returns the evidence, or None to drop the match
    hidden            severity where a reader would not see the text, such as in an HTML comment, for
                      the checks in disguised_text.py. The same as agent if left out

    Returns a TextRule, to run the same rule on other text, such as decoded text.
    """
    hidden, only_agents = hidden or agent, elsewhere is None
    elsewhere = elsewhere or agent
    if any(severity not in SEVERITIES for severity in (agent, elsewhere, hidden)):
        raise ValueError("%s: unknown severity" % rule)
    if not hints or not all(isinstance(group, (tuple, list)) and group for group in hints):
        raise ValueError("%s: hints must be groups, like ((\"curl\", \"wget\"), (\"sh\",))" % rule)
    if any(hint != hint.lower() for group in hints for hint in group):
        raise ValueError("%s: hints must be lowercase" % rule)
    text_rule = text_rules[rule] = TextRule(hidden, message, rx(pattern), hints, confirm)
    in_docs = SEVERITIES[max(1, SEVERITIES.index(elsewhere) - 1)] if lower_in_docs else elsewhere

    def run(file):
        if only_agents and (not file.is_agent or file.is_code):
            return
        severity = agent if file.is_agent else in_docs if file.in_docs else elsewhere
        for count, (match, evidence) in enumerate(text_rule.find(file.text, file.lower)):
            if count >= MAX_HITS:
                break
            low = lower_if_quoted and not (file.is_agent or file.is_data) and starts_quote(match)
            yield file.flag("low" if low else severity, rule, message, evidence, line_at(file.text, match.start()))

    run.__name__ = rule
    _register(TEXT, run)
    return text_rule


class TextRule:
    def __init__(self, severity, message, regex, hints, confirm=None):
        self.severity, self.message, self.regex, self.hints = severity, message, regex, hints
        self.confirm = confirm or (lambda match: match.group(0))

    def find(self, text, lower=None):
        """Yield (match, evidence)."""
        lower = text.lower() if lower is None else lower
        if all(any(hint in lower for hint in group) for group in self.hints):
            for match in self.regex.finditer(text):
                evidence = self.confirm(match)
                if evidence:
                    yield match, evidence


def starts_quote(match):
    """True for a match right after a quote mark that is closed soon, on the same line."""
    text, start, end = match.string, match.start(), match.end()
    closing = {'"': '"', "'": "'", "`": "`", "\u201c": "\u201d", "\u2018": "\u2019"}.get(text[start - 1:start])
    return bool(closing) and closing in text[end:end + 80].split("\n")[0]


def load_checks():
    """Import every .py file in checks/ (names starting with _ are left out)."""
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "checks")
    for entry in sorted(os.listdir(folder)):
        name, ext = os.path.splitext(entry)
        if ext != ".py" or name.startswith("_"):
            continue
        if not name.isidentifier():  # such as "git 2.py", a copy that would count findings twice
            raise ValueError("checks/%s: not a valid module name" % entry)
        importlib.import_module("shallnotparse.checks." + name)
    if not all(_checks.values()):  # a scanner with checks missing would give good grades
        raise ValueError("some checks are missing from " + folder)
    return _checks
