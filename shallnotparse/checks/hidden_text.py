# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Invisible or misleading Unicode characters."""
import re

from shallnotparse.api import line_at, text_check

BIDI = re.compile("[\u202a-\u202e\u2066-\u2069]")
TAGS = re.compile("[\U000e0000-\U000e007f]+")
FLAG_EMOJI = re.compile("\U0001f3f4[\U000e0020-\U000e007e]{1,8}\U000e007f")
VARSEL = re.compile("[\ufe00-\ufe0f\U000e0100-\U000e01ef]{4,}")
ZEROWIDTH = re.compile("[\u200b\u2060-\u2064]")


@text_check()
def hidden_unicode(file):
    if file.text.isascii():
        return
    text = FLAG_EMOJI.sub("", file.text)  # flags such as Scotland's use tag characters
    for regex, severity, rule, message in [
        (TAGS, "critical" if file.is_agent else "high", "unicode-tags", "Invisible Unicode tag characters (can hide text)"),
        (VARSEL, "high", "unicode-varsel", "Run of variation selectors (can hide data)"),
        (BIDI, "high" if file.is_agent else "medium", "unicode-bidi", "Bidirectional controls (can disguise code)"),
        (ZEROWIDTH, "medium" if file.is_agent else "low", "unicode-zero-width", "Zero-width characters"),
    ]:
        match = regex.search(text)
        if match:
            shown = match.group(0)
            if regex is TAGS:
                shown = "decoded: " + "".join(chr(ord(c) - 0xE0000) for c in shown)
            yield file.flag(severity, rule, message, shown, line_at(text, match.start()))
