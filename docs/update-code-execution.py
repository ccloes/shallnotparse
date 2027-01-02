#!/usr/bin/env python3
# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Write the part of docs/code-execution.md that comes from shallnotparse/languages/: python3 -I docs/update-code-execution.py"""
import sys
from pathlib import Path

HOME = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HOME))

from shallnotparse.execution import WHEN, load_languages  # noqa: E402

PAGE = HOME / "docs" / "code-execution.md"
START, END = "<!-- Made by update-code-execution.py from here on -->\n", "<!-- to here -->\n"


def cell(text):
    return text.replace("|", "\\|")


def spelled(files):
    names = ["`%s`" % file.lstrip("/") + (" at the top of the repo" if file.startswith("/") else "") for file in files]
    return ", ".join(names if len(names) <= 12 else names[:2] + ["and %d more names of Python's own modules" % (len(names) - 2)])


def table(language):
    rows = []
    for wanted, way, when, what, _, quiet, _, warn, _ in language.ways:
        notes = (["`%s` is enough" % quiet] if quiet else []) + (["A `repo-program` finding (%s) if it %s" % (warn[0], warn[2])] if warn else [])
        rows.append((when, way, wanted, what + "".join(". " + note for note in notes)))
    rows += [(when, way, "rule:" + rule, what or "What the check says") for rule, (way, when, what) in language.rules.items()]
    merged = {}
    for when, way, files, what in rows:
        merged.setdefault((when, way, what), []).append(files)
    for (when, way, what), files in sorted(merged.items(), key=lambda item: list(WHEN).index(item[0][0])):
        rules = [file[5:] for file in files if file.startswith("rule:")]
        where = "found as " + " or ".join("`%s`" % rule for rule in rules) if rules else spelled(files)
        yield "| %s | %s | %s | [%s](../research/execution.md#%s) |" % (when, cell(where), cell(what), way, way)


def part(language):
    """What the scan knows about one language."""
    yield "### %s\n" % language.title
    yield "| When | Files | What runs | In the map |\n|---|---|---|---|"
    yield from table(language)
    yield ""
    if language.code and not language.calls_all:
        languages = load_languages()
        normal = ["%s (%s)" % (languages[to].short, ", ".join("`%s`" % file for file, name, *_ in language.normal if name == to))
                  for to in dict.fromkeys(to for _, to, *_ in language.normal)]
        normal += ["any program of %s started in `%s`" % (languages[name].short, file) for file, names in language.usual for name in names]
        if normal:
            yield "Normal handoffs: %s.\n" % ", ".join(normal)
    for way, why in language.not_listed.items():
        yield "No line for [%s](../research/execution.md#%s): %s.\n" % (way, way, why)


def generated():
    lines = []
    for language in sorted(load_languages().values(), key=lambda language: language.title.lower()):
        lines += part(language)
    return "\n".join(lines).rstrip("\n") + "\n"


def updated(page):
    before, rest = page.split(START)
    return before + START + "\n" + generated() + "\n" + END + rest.split(END)[1]


if __name__ == "__main__":
    PAGE.write_text(updated(PAGE.read_text(encoding="utf-8")), encoding="utf-8")
