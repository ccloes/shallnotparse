# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Injection text that a person reading the file would not see."""
import base64
import re

from shallnotparse.api import SEVERITIES, line_at, rx, text_check
from shallnotparse.checks.agent_behavior import BEHAVIOR_RULES
from shallnotparse.checks.injection_text import INJECTION_RULES

COMMENT_FILES = (".md", ".mdx", ".mdc", ".markdown", ".html", ".htm")
ENCODED = re.compile(r"[A-Za-z0-9+/_-]{24,100000}={0,2}")
HEX = rx(r"(?:[0-9a-f]{2}){24,50000}")
INVISIBLE = re.compile("[\u00ad\u200b-\u200d\u2060-\u2064\ufe00-\ufe0f\ufeff]")
SPLIT_WORD = re.compile("(?:[A-Za-z][\u00ad\u200b-\u200d\u2060-\u2064\ufeff]{1,3}){4,200}")
# Cyrillic and Greek letters that look like Latin ones.
LOOKS_LATIN = "\u0430\u0435\u043e\u0440\u0441\u0443\u0445\u0456\u0458\u0455\u0501\u0410\u0412\u0415\u041a\u041c\u041d\u041e\u0420\u0421\u0422\u0425\u0406\u03bf\u03b1\u0399\u039f\u0391\u0395"
LOOKALIKE = str.maketrans(LOOKS_LATIN, "aeopcyxijsdABEKMHOPCTXIoaIOAE")
MIXED_WORD = re.compile("[A-Za-z][%s]|[%s][A-Za-z]" % (LOOKS_LATIN, LOOKS_LATIN))

RULES = INJECTION_RULES + BEHAVIOR_RULES


def worst_rule(text):
    """The most severe rule found in text: (rule, match, evidence), or None."""
    lower = text.lower()
    found = [(rule, *hit) for rule in RULES for hit in [next(rule.find(text, lower), None)] if hit]
    return max(found, key=lambda item: SEVERITIES.index(item[0].severity), default=None)


@text_check()
def html_comment(file):
    if not (file.name.endswith(COMMENT_FILES) or file.is_agent):
        return
    start = file.text.find("<!--")
    while start >= 0:
        end = file.text.find("-->", start + 4)
        end = len(file.text) if end < 0 else end
        found = worst_rule(file.text[start + 4:end])
        if found:
            rule, match, evidence = found
            yield file.flag(rule.severity, "hidden-comment", "In an HTML comment, which readers don't see: " + rule.message,
                            evidence, line_at(file.text, start + 4 + match.start()))
            return  # one is enough, and it keeps a file full of comments cheap
        start = file.text.find("<!--", end)


def decoded(run):
    """Readable text hidden in a base64 or hex run, or an empty string."""
    try:
        if HEX.fullmatch(run):
            data = bytes.fromhex(run)
        else:
            run = run.rstrip("=").replace("-", "+").replace("_", "/")
            data = base64.b64decode(run + "=" * (-len(run) % 4))
    except ValueError:
        return ""
    try:
        text = data.decode("utf-8")
    except ValueError:
        return ""
    return text if " " in text and all(c.isprintable() or c in "\r\n\t" for c in text) else ""


@text_check()
def encoded_text(file):
    for run in ENCODED.finditer(file.text):
        text = decoded(run.group(0))
        found = worst_rule(text) if text else None
        if found:
            rule, _, evidence = found
            yield file.flag(rule.severity, "hidden-encoded", "In encoded text: " + rule.message,
                            "decoded: " + evidence, line_at(file.text, run.start()))
            return


@text_check()
def split_or_lookalike(file):
    if file.text.isascii():
        return
    split = SPLIT_WORD.search(file.text)
    if split:
        yield file.flag("critical" if file.is_agent else "high", "hidden-split", "Invisible characters between the letters of a word",
                        "reads: " + INVISIBLE.sub("", split.group(0)), line_at(file.text, split.start()))
    plain = INVISIBLE.sub("", file.text) if INVISIBLE.search(file.text) else file.text
    if MIXED_WORD.search(plain):
        plain = plain.translate(LOOKALIKE)
    if plain == file.text:
        return
    lower = plain.lower()
    for rule in RULES:
        found = next(rule.find(plain, lower), None)
        if found and not next(rule.find(file.text, file.lower), None):
            match, evidence = found
            yield file.flag(rule.severity, "hidden-split", "Disguised with invisible or look-alike letters: " + rule.message,
                            evidence, line_at(plain, match.start()))
