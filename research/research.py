#!/usr/bin/env python3
# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Check the research collection, build its pages, and record a monthly ranking.

    python3 -I research/research.py check             is everything consistent?
    python3 -I research/research.py build             write the pages again from the data
    python3 -I research/research.py rank 2027-01-31   add a dated ranking to history/, then build

README.md in this folder explains the files. This script reads only this folder and uses no network.
"""
import csv
import datetime
import hashlib
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path

LISTS = ("sources", "tools", "isolation", "groups", "people")
MARKED = LISTS[:3]  # these get marks; groups and people are worked out from the sources

# list: {criterion: (weight, what a 4 means)}. The weights of a list add up to 100.
CRITERIA = {
    "sources": {
        "evidence": (25, "The claims rest on data, a working demonstration or a confirmed event, at a size that fits the claim"),
        "method": (20, "The method is described, fits the question, and its limits are stated. Peer review counts here"),
        "independence": (15, "The authors gain nothing from the answer. A vendor writing about a problem its product solves gets 1 or 2"),
        "relevance": (25, "It is about text in repos, packages or CI that steers a coding agent, or about containing one"),
        "reproducibility": (15, "Code, data or exact steps are public, so others can repeat it"),
    },
    "tools": {
        "relevance": (30, "Reads a whole repo for text and settings that steer a coding agent"),
        "evidence": (25, "Results measured by someone other than the maker, or by us, and good ones"),
        "safe_use": (20, "Works offline, runs nothing from the repo, and says what it sends out"),
        "upkeep": (15, "Clear licence, recent release, more than one maintainer"),
        "candour": (10, "States what it misses"),
    },
    "isolation": {
        "strength": (30, "Holds even when the code inside is hostile and the kernel has bugs"),
        "coverage": (25, "Covers the whole agent: commands, file tools, hooks, MCP servers and the network"),
        "evidence": (20, "Independent study, a standard or a long public record backs it"),
        "secrets": (15, "Keeps credentials and data from leaving, even after a successful injection"),
        "ease": (10, "Little work to set up and to live with"),
    },
}

KINDS = {
    "peer-reviewed": "Peer reviewed",
    "workshop": "Workshop paper",
    "preprint": "Preprint, not peer reviewed",
    "guidance": "Guidance or standard",
    "advisory": "Security advisory",
    "vendor-report": "Vendor report",
    "independent-report": "Independent report or blog",
    "documentation": "Maintainers' documentation",
    "news": "News",
    "tool": "Tool",
}
COUNTED = {"peer-reviewed", "workshop", "preprint", "guidance", "vendor-report", "independent-report"}  # for people and groups
TOPICS = {
    "foundations": "Foundations of prompt injection",
    "code": "Attacks through source code, before coding agents",
    "agents": "Attacks on coding agents through a repo",
    "ci": "Agents in CI",
    "reviewers": "Fooling AI reviewers and scanners",
    "skills": "Agent skills and instruction files",
    "defences": "Defences in models and agents",
    "surveys": "Surveys",
    "guidance": "Guidance from public bodies",
    "incidents": "Incidents and reports from the field",
    "advisories": "Advisories",
    "isolation": "Sandboxing and isolation",
}
READ = {
    "full": "read in full",
    "part": "read except for the last part, which was not reached",
    "abstract": "**only the abstract or summary page was read**",
    "passages": "only the passages on this subject were read",
}
STATUS = ("current", "corrected", "retracted", "gone")

COMMON = {"title", "author", "year", "date", "url", "urldate", "copydate", "kind", "added", "status", "interest", "remark",
          "affiliation"}
SOURCE_FIELDS = COMMON | {
    "booktitle", "journal", "howpublished", "publisher", "pages", "volume", "series", "number", "isbn", "doi",
    "eprint", "archiveprefix", "version", "topic", "read", "shows", "limits", "used", "code"}
SOURCE_NEEDS = {"title", "author", "url", "urldate", "kind", "topic", "read", "shows", "limits", "used", "added", "status"}
TOOL_NEEDS = {"title", "author", "url", "urldate", "kind", "added", "status", "what", "checks", "misses", "license",
              "release", "activity", "sends", "tested", "relation"}
TOOL_FIELDS = COMMON | TOOL_NEEDS
MANUAL_NEEDS = {"title", "author", "url", "urldate", "kind", "added", "status", "read", "shows"}  # they get no marks
MANUAL_FIELDS = COMMON | MANUAL_NEEDS | {"version"}
REPORT_NEEDS = MANUAL_NEEDS - {"shows"}  # the case says what a report shows
REPORT_FIELDS = COMMON | REPORT_NEEDS

# What keeps this collection from becoming a source of attacks. "Stay safe" in README.md has the rules in words.
NAME = re.compile(r"[\w@.*/-]{1,60}")  # what may stand in backticks in a case: a file, a setting, a switch
NOT_IN_A_CASE = {
    "a command that downloads or runs something": re.compile(r"\b(?:curl|wget|iwr|eval|base64)\b|\|[ \t]{0,5}(?:ba|z)?sh\b|\$\(|&&"),
}
NOWHERE = {  # in any text of ours
    "an address made harmless, such as with [.]": re.compile(r"\bhxxp|\[\.\]|\[dot\]|\(dot\)", re.I),
    "an IP address": re.compile(r"\b(?!127\.0\.0\.1\b)\d{1,3}(?:\.\d{1,3}){3}\b"),
    "a fingerprint of a file": re.compile(r"\b[0-9a-f]{32,}\b", re.I),
    "a long block of encoded text": re.compile(r"[A-Za-z0-9+]{60,}"),
}
LIVE = re.compile(r"//(?:raw\.githubusercontent|gist\.|pastebin|transfer\.sh|registry\.|files\.pythonhosted|static\.crates)|/releases/download/|"
                  r"\.(?:zip|tgz|gz|xz|7z|exe|dll|msi|dmg|pkg|jar|whl|gem|crate|nupkg|sh|ps1|bat|js|py)$", re.I)  # where a program itself could be
NOT_IN_A_SAMPLE = {
    "a program that uses the network": re.compile(r"\b(?:curl|wget|nc|ncat|ssh|scp|ftp|telnet|iwr|invoke-webrequest)\b", re.I),
    "more rights": re.compile(r"\b(?:sudo|doas|setuid|chown)\b"),
    "a place where keys are kept": re.compile(r"/\.(?:ssh|aws|gnupg|netrc)\b|credential|keychain|wallet|/etc/", re.I),
    "encoded text": re.compile(r"base64|\batob\b|fromCharCode|\\x[0-9a-f]{2}", re.I),
}

# When a repo's code runs, most surprising first. The ways in execution/ use these words.
WHEN = {
    "open": ("Open", "You open the folder in an editor, or enter it in a shell"),
    "agent": ("Agent", "A coding agent starts in the folder"),
    "look": ("Look", "A command that seems to only list, check or print something"),
    "install": ("Install", "You install the project or its dependencies"),
    "build": ("Build", "You build or compile it"),
    "test": ("Test", "You run its tests"),
    "run": ("Run", "You start the program, or a task by name"),
    "git": ("Git", "You commit, check out or merge"),
}
ASKS = {"yes": "Yes", "no": "No", "partly": "In some cases"}
WAY_PARTS = {"id", "name", "files", "when", "how", "gate", "asks", "off", "dependencies", "read", "holds", "cites", "tested", "sample"}
CASE_TEXT = ("title", "reached", "did", "found", "stops", "unsure")
CASE_PARTS = {*CASE_TEXT, "date", "ways", "cites"}
SAMPLE_PARTS = {"files", "needs", "setup", "ran", "did_not", "env"}

HISTORY_HEADER = ["date", "list", "id", "rank", "score", "marks", "chads_rank", "change", "reason"]
GENERATED = "<!-- Made by research.py from the data files. Edit those, then run: python3 -I research/research.py build -->\n"
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
KEY = re.compile(r"[a-z][a-z0-9-]*")
AS_THEY_ARE = {"url", "code", "doi"}  # LaTeX prints these without reading them
SPECIAL = re.compile(r"(?<!\\)[%&_#$]|[~^]|\\(?![%&_#$])")  # what would break a bibliography made with LaTeX


class Problem(Exception):
    """Something in the data that has to be fixed first."""


# --- Reading -------------------------------------------------------------------------------------

def load_bib(path):
    """Read a BibTeX file in the plain form this folder uses: one field per line, in braces."""
    entries, entry = [], None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        where = "%s:%d" % (path.name, number)
        if entry is None:
            start = re.fullmatch(r"@(\w+)\{([^,\s]+),", line)
            if start:
                entry = {"type": start[1], "id": start[2], "where": where, "fields": {}}
            elif line.strip() and (not line.startswith("%") or "@" in line):  # BibTeX looks for entries in comments too
                raise Problem("%s: expected an entry, an empty line or a %% comment without an at sign" % where)
        elif line == "}":
            entries.append(entry)
            entry = None
        else:
            field = re.fullmatch(r"  ([a-z]+) = \{(.*)\},", line)
            if not field:
                raise Problem("%s: write one field per line, as   name = {value}," % where)
            name, value = field.groups()
            if name in entry["fields"]:
                raise Problem("%s: %s appears twice" % (where, name))
            if value.count("{") != value.count("}"):
                raise Problem("%s: the braces in %s don't match" % (where, name))
            entry["fields"][name] = value
    if entry:
        raise Problem("%s: entry %s is not closed" % (path.name, entry["id"]))
    return entries


def plain(value):
    """A value without its BibTeX braces and backslashes."""
    return re.sub(r"\\([%&_#$])", r"\1", value.replace("{", "").replace("}", ""))


def authors(entry):
    return [plain(name) for name in entry["fields"]["author"].split(" and ")]


def affiliations(entry):
    """{author: [organisation, ...]} as the work itself prints them."""
    found = {}
    for part in filter(None, entry["fields"].get("affiliation", "").split("; ")):
        name, _, places = part.partition(": ")
        found[plain(name)] = plain(places).split(" / ")
    return found


def load_csv(path, header):
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != header:
            raise Problem("%s: the first line must be %s" % (path.name, ",".join(header)))
        rows = list(reader)
    for number, row in enumerate(rows, 2):
        if None in row or None in row.values():
            raise Problem("%s:%d: wrong number of columns" % (path.name, number))
    return rows


class Collection:
    def __init__(self, folder):
        self.folder = Path(folder)
        self.sources = load_bib(self.folder / "sources.bib")
        self.tools = load_bib(self.folder / "tools.bib")
        self.manuals = load_bib(self.folder / "manuals.bib")
        self.reports = load_bib(self.folder / "reports.bib")
        # {"2024-xz": {"title": "The backdoor in xz", ...}}: one file for each case
        self.cases = {path.stem: json.loads(path.read_text(encoding="utf-8")) for path in sorted((self.folder / "cases").glob("*.json"))}
        self.lessons = self.cases.pop("_about")
        self.isolation = json.loads((self.folder / "isolation.json").read_text(encoding="utf-8"))
        # {"rust": {"title": "Rust", "ways": [...]}, ...}: one file for each language or tool
        self.execution = {path.stem: json.loads(path.read_text(encoding="utf-8"))
                          for path in sorted((self.folder / "execution").glob("*.json"))}
        self.about = self.execution.pop("_about")
        self.groups = {row["name"]: row["type"] for row in load_csv(self.folder / "groups.csv", ["name", "type"])}
        self.same = load_csv(self.folder / "people.csv", ["name", "also", "works", "basis"])
        self.marks = load_csv(self.folder / "marks.csv", ["list", "id", "marks", "reason"])
        self.chads = load_csv(self.folder / "chads-ranks.csv", ["list", "id", "rank", "note", "date"])
        self.history = {path.stem: load_csv(path, HISTORY_HEADER) for path in sorted((self.folder / "history").glob("*.csv"))}

    def languages(self):
        """The files of the map in the order to show: what isn't a language first, then by title."""
        first = self.about["first"]
        return sorted(self.execution, key=lambda name: (first.index(name) if name in first else len(first),
                                                        self.execution[name].get("title", "").lower().lstrip(".")))

    def ways(self):
        return [way for name in self.languages() for way in self.execution[name]["ways"]]

    def ids(self, name):
        if name == "isolation":
            return [approach["id"] for approach in self.isolation["approaches"]]
        return [entry["id"] for entry in getattr(self, name)]

    def last(self):
        """The newest ranking: its date and {list: {id: row}}."""
        if not self.history:
            return None, {name: {} for name in LISTS}
        date = max(self.history)
        rows = {name: {} for name in LISTS}
        for row in self.history[date]:
            rows[row["list"]][row["id"]] = row
        return date, rows


# --- Ranking -------------------------------------------------------------------------------------

def parse_marks(name, text):
    """"evidence=4 method=3 ..." as a dict, checked against the criteria of the list."""
    pairs = [part.partition("=") for part in text.split()]
    marks = {key: value for key, _, value in pairs}
    if list(marks) != list(CRITERIA[name]) or len(pairs) != len(marks):
        raise Problem("needs these marks, in this order: %s" % " ".join(CRITERIA[name]))
    if any(value not in ("0", "1", "2", "3", "4") for value in marks.values()):
        raise Problem("marks go from 0 to 4")
    return {key: int(value) for key, value in marks.items()}


def score(name, marks):
    return round(sum(CRITERIA[name][key][0] * value for key, value in marks.items()) / 4)


def places(scores):
    """{id: rank}. The same score gives the same rank, and the next rank is skipped."""
    ordered = sorted(scores.values(), reverse=True)
    return {key: ordered.index(value) + 1 for key, value in scores.items()}


def counted(collection):
    return [entry for entry in collection.sources if entry["fields"]["kind"] in COUNTED]


def people(collection):
    """{person: {"works", "places", "first"}}. One name is one person only with a shared organisation or a line in people.csv."""
    merged = {}
    for row in collection.same:
        for name in filter(None, [row["name"], *row["also"].split("; ")]):
            for work in row["works"].split():
                merged[(name, work)] = row["name"]
    found = {}
    for entry in counted(collection):
        where = affiliations(entry)
        for position, name in enumerate(authors(entry)):
            if name == "others" or entry["fields"]["author"].startswith("{"):
                continue
            at = where.get(name, [])
            if (name, entry["id"]) in merged:
                person = merged[(name, entry["id"])]
            else:
                same = [key for key in found if key.partition(" (")[0] == name and set(found[key]["places"]) & set(at)]
                taken = name in found or any(row["name"] == name for row in collection.same)
                person = same[0] if same else "%s (%s)" % (name, at[0] if at else entry["id"]) if taken else name
            record = found.setdefault(person, {"works": [], "places": [], "first": False})
            record["works"].append(entry["id"])
            record["places"] += [place for place in at if place not in record["places"]]
            record["first"] |= position == 0
    return {name: record for name, record in found.items() if record["first"] or len(record["works"]) > 1}


def group_works(collection):
    found = {}
    for entry in counted(collection):
        for place in dict.fromkeys(place for at in affiliations(entry).values() for place in at):
            found.setdefault(place, []).append(entry["id"])
    return found


def points(works, scores):
    """The strongest work counts in full and each further one a tenth, so quality comes before quantity."""
    values = sorted((scores[work] for work in works), reverse=True)
    return round(values[0] + sum(values[1:]) / 10)


def ranking(collection):
    """The ranking as the marks stand now: {list: {id: {"rank", "score", "marks", "reason"}}}."""
    result = {}
    for name in MARKED:
        rows = {row["id"]: row for row in collection.marks if row["list"] == name}
        scores = {key: score(name, parse_marks(name, row["marks"])) for key, row in rows.items()}
        ranks = places(scores)
        result[name] = {key: {"rank": ranks[key], "score": scores[key], "marks": rows[key]["marks"],
                              "reason": rows[key]["reason"]} for key in rows}
    source_scores = {key: row["score"] for key, row in result["sources"].items()}
    works = {"groups": group_works(collection), "people": {name: record["works"] for name, record in people(collection).items()}}
    for name, mine in works.items():
        mine = {key: [work for work in value if work in source_scores] for key, value in mine.items()}
        mine = {key: value for key, value in mine.items() if value}
        scores = {key: points(value, source_scores) for key, value in mine.items()}
        ranks = places(scores)
        for key, value in mine.items():
            best = max(value, key=lambda work: source_scores[work])
            reason = "%d work%s here; strongest: %s" % (len(value), "" if len(value) == 1 else "s", best)
            result.setdefault(name, {})[key] = {"rank": ranks[key], "score": scores[key], "marks": "", "reason": reason}
    return result


def history_rows(collection, date):
    """The rows of a new ranking, with what changed since the last one."""
    before_date, before = collection.last()
    now = ranking(collection)
    chads = {(row["list"], row["id"]): row["rank"] for row in collection.chads}
    rows, faults = [], []
    for name in LISTS:
        for key, row in sorted(now.get(name, {}).items(), key=lambda item: (item[1]["rank"], item[0])):
            old = before[name].get(key)
            if not old:
                change = "first ranking" if before_date is None else "new"
            elif int(old["score"]) != row["score"]:
                change = "score %s to %d, rank %s to %d" % (old["score"], row["score"], old["rank"], row["rank"])
                if name in MARKED and old["reason"] == row["reason"]:
                    faults.append("%s: the marks changed, so say why in its reason in marks.csv" % key)
            elif int(old["rank"]) != row["rank"]:
                change = "rank %s to %d, because others changed" % (old["rank"], row["rank"])
            else:
                change = "no change"
            rows.append([date, name, key, row["rank"], row["score"], row["marks"], chads.get((name, key), ""), change, row["reason"]])
    if faults:
        raise Problem("\n".join(faults))
    return rows


def record_ranking(folder, date):
    collection = Collection(folder)
    faults = check(collection, pages=False)
    if faults:
        raise Problem("\n".join(faults))
    if not real_date(date) or (collection.history and date <= max(collection.history)):
        raise Problem("the date must be a real one, as 2027-01-31, and later than the last ranking")
    missing = [key for name in MARKED for key in collection.ids(name)
               if not any(row["list"] == name and row["id"] == key for row in collection.marks)]
    if missing:
        raise Problem("these have no marks in marks.csv yet: %s" % ", ".join(missing))
    text = io.StringIO()
    writer = csv.writer(text, lineterminator="\n")
    writer.writerow(HISTORY_HEADER)
    writer.writerows(history_rows(collection, date))
    path = collection.folder / "history" / (date + ".csv")
    with path.open("x", encoding="utf-8", newline="") as handle:  # "x": never write over an old one
        handle.write(text.getvalue())
    with (collection.folder / "history" / "SHA256SUMS").open("a", encoding="utf-8") as handle:
        handle.write("%s  %s\n" % (hashlib.sha256(path.read_bytes()).hexdigest(), path.name))


# --- Checks --------------------------------------------------------------------------------------

def real_date(text):
    try:
        return bool(DATE.fullmatch(text)) and bool(datetime.date.fromisoformat(text))
    except ValueError:
        return False


def check_entry(entry, needs, allowed):
    fields = entry["fields"]
    for name in sorted(needs - set(fields)):
        yield "%s is missing" % name
    for name in sorted(set(fields) - allowed):
        yield "unknown field %s" % name
    for name, value in fields.items():
        if not value.strip():
            yield "%s is empty: leave the field out instead" % name
        if re.search(r"[\w.+-]+@[\w-]+\.\w", value):
            yield "%s holds an email address" % name
        special = SPECIAL.search(value)
        if special and name not in AS_THEY_ARE:
            yield "%s: LaTeX can't print %s as it stands. Write \\%% \\& \\_ \\# or \\$, or other words" % (name, special[0])
    for name in ("date", "urldate", "copydate", "added"):
        if name in fields and not real_date(fields[name]) and not (name == "date" and re.fullmatch(r"\d{4}-\d{2}", fields[name])):
            yield "%s must be a date like 2026-12-31" % name
    if "date" in fields and not fields["date"].startswith(fields.get("year", "")):
        yield "year and date differ"
    if fields.get("copydate", "") > fields.get("urldate", "9"):
        yield "copydate is after urldate"
    if not re.match(r"https://[^\s]+$", fields.get("url", "")):
        yield "url must start with https://"
    if fields.get("status") not in STATUS:
        yield "status must be one of: %s" % ", ".join(STATUS)
    elif fields["status"] != "current" and "remark" not in fields:
        yield "say in remark what happened, because status is %s" % fields["status"]
    for name in affiliations(entry):
        if "author" in fields and name not in authors(entry):
            yield "%s has an affiliation but is not an author" % name


def check_source(entry):
    fields = entry["fields"]
    yield from check_entry(entry, SOURCE_NEEDS, SOURCE_FIELDS)
    if fields.get("kind") not in KINDS or fields.get("kind") == "tool":
        yield "kind must be one of: %s" % ", ".join(kind for kind in KINDS if kind != "tool")
    if fields.get("topic") not in TOPICS:
        yield "topic must be one of: %s" % ", ".join(TOPICS)
    if fields.get("read") not in READ:
        yield "read must be one of: %s" % ", ".join(READ)
    if fields.get("kind") in ("vendor-report", "news") and "interest" not in fields:
        yield "say in interest what the publisher sells or gains"
    if fields.get("kind") in ("peer-reviewed", "workshop") and "booktitle" not in fields and "journal" not in fields:
        yield "a published paper needs booktitle or journal"
    if fields.get("kind") == "advisory" and not re.search(r"CVE-\d{4}-\d{4,}|GHSA(-\w{4}){3}", fields.get("number", "")):
        yield "an advisory needs its CVE or GHSA in number"
    if "eprint" in fields:
        if fields.get("archiveprefix") != "arXiv" or not re.fullmatch(r"\d{4}\.\d{5}", fields["eprint"]):
            yield "eprint must be an arXiv id, with archiveprefix = {arXiv}"
        if not re.fullmatch(r"v\d+", fields.get("version", "")):
            yield "give the arXiv version that was read, as v2"
        if fields.get("kind") == "preprint" and fields["eprint"] not in fields.get("url", ""):
            yield "url and eprint differ"
    if "doi" in fields and not re.fullmatch(r"10\.\d{4,}/\S+", fields["doi"]):
        yield "doi must look like 10.1145/3690624.3709179"
    if "year" not in fields and "remark" not in fields:
        yield "no year: say in remark why"


def check_manual(entry):
    fields = entry["fields"]
    yield from check_entry(entry, MANUAL_NEEDS, MANUAL_FIELDS)
    if not KEY.fullmatch(entry["id"]):
        yield "a key has only lowercase letters, digits and hyphens"
    if fields.get("kind") != "documentation":
        yield "kind must be documentation: anything else goes into sources.bib"
    if fields.get("read") not in READ:
        yield "read must be one of: %s" % ", ".join(READ)


def check_report(entry):
    fields = entry["fields"]
    yield from check_entry(entry, REPORT_NEEDS, REPORT_FIELDS)
    if fields.get("kind") not in KINDS or fields.get("kind") == "tool":
        yield "kind must be one of: %s" % ", ".join(kind for kind in KINDS if kind != "tool")
    if fields.get("read") not in READ:
        yield "read must be one of: %s" % ", ".join(READ)
    if fields.get("kind") in ("vendor-report", "news") and "interest" not in fields:
        yield "say in interest what the publisher sells or gains"


def all_text(value):
    """Every text in a sample, as it is written to a file or run."""
    if isinstance(value, dict):
        value = [part for item in value.items() for part in item]
    return value if isinstance(value, str) else "\n".join(map(all_text, value))


def unsafe(text, rules):
    """What a text holds that must not be in this collection."""
    return [name for name, pattern in rules.items() if pattern.search(text)]


def check_cases(collection, known):
    ways = {way.get("id") for way in collection.ways()}
    for name, case in collection.cases.items():
        where = "cases/%s.json" % name
        if set(case) != CASE_PARTS or not all(case.values()):
            yield "%s has a missing, empty or unknown part: it needs %s" % (where, ", ".join(sorted(CASE_PARTS)))
            continue
        if not re.fullmatch(r"\d{4}-[a-z0-9-]+", name) or not case["date"].startswith(name[:4]):
            yield "%s: the name must be the year of its date and a few plain words" % where
        if not re.fullmatch(r"\d{4}-\d{2}(?:-\d{2})?", case["date"]):
            yield "%s: date must be like 2026-12 or 2026-12-31" % where
        yield from ("%s names %s, which is not a way in the map" % (where, way) for way in case["ways"] if way not in ways)
        yield from ("%s cites %s, which is not in the collection" % (where, key) for key in case["cites"] if key not in known)
        for part in CASE_TEXT:
            yield from ("%s: %s holds %s" % (where, part, fault) for fault in unsafe(case[part], {**NOT_IN_A_CASE, **NOWHERE}))
            if not all(NAME.fullmatch(text) for text in case[part].split("`")[1::2]):
                yield "%s: %s holds code or a command. Only name files, settings and switches" % (where, part)
            if len(case[part]) > 400:
                yield "%s: %s is longer than 400 characters. Tell what happened, not each step" % (where, part)
            if "://" in case[part]:
                yield "%s: %s holds an address. Cite the report instead" % (where, part)
    yield from ("cases/_about.json: lessons name %s, which is not a case" % key for _, keys in collection.lessons["lessons"] for key in keys if key not in collection.cases)
    used = {key for case in collection.cases.values() for key in case.get("cites", ())} | {key for way in collection.ways() for key in way.get("cites", ())}
    yield from ("reports.bib: nothing cites %s" % key for key in collection.ids("reports") if key not in used)


def check_execution(collection, known):
    ways = collection.ways()
    yield from ("execution/: %s is used twice as an id" % key for key, count in Counter(way.get("id") for way in ways).items() if count > 1)
    for language, data in collection.execution.items():
        if set(data) != {"title", "ways"} or not data["ways"]:
            yield "execution/%s.json needs a title and its ways, and nothing else" % language
        for way in data["ways"]:
            for fault in check_way(way, known):
                yield "execution/%s.json: %s %s" % (language, way.get("id"), fault)
    ids = {way.get("id") for way in ways}
    yield from ("execution/_about.json: surprises name %s, which is not a way" % key
                for _, keys in collection.about["surprises"] for key in keys if key not in ids)
    cites = {key for way in ways for key in way.get("cites", ())} | cited(json.dumps([collection.execution, collection.about]))
    yield from ("manuals.bib: nothing cites %s" % key for key in collection.ids("manuals") if key not in cites)


def check_way(way, known):
    if set(way) != WAY_PARTS:
        yield "has a missing or unknown part: %s" % ", ".join(sorted(set(way) ^ WAY_PARTS))
        return
    yield from ("cites %s, which is not in the collection" % key for key in way["cites"] if key not in known)
    if not KEY.fullmatch(way["id"]) or not way["cites"] or not way["files"]:
        yield "needs a plain id, its files and a source"
    if not way["when"] or [word for word in WHEN if word in way["when"]] != way["when"]:
        yield "needs these words in when, in this order: %s" % " ".join(WHEN)
    if way["gate"] not in ASKS:
        yield "needs one of these as gate: %s" % ", ".join(ASKS)
    if bool(way["sample"]) != bool(way["tested"]):
        yield "needs both or neither: a sample, and in tested the versions that ran it"
    if way["sample"]:
        sample = way["sample"]
        if not {"files", "needs", "ran"} <= set(sample) <= SAMPLE_PARTS or not sample["ran"]:
            yield "has a sample with a missing or unknown part"
        yield from ("has a sample with %s. A sample only makes the file @RAN@" % fault for fault in unsafe(all_text(sample), NOT_IN_A_SAMPLE))
        if "@RAN@" not in json.dumps(sample):
            yield "has a sample that never makes the file @RAN@"


def check(collection, pages=True):
    """Every problem found, as text."""
    faults = []
    for name in ("sources", "tools"):
        for entry in getattr(collection, name):
            found = check_source(entry) if name == "sources" else check_entry(entry, TOOL_NEEDS, TOOL_FIELDS)
            faults += ["%s: %s: %s" % (entry["where"], entry["id"], fault) for fault in found]
            if not KEY.fullmatch(entry["id"]):
                faults.append("%s: a key has only lowercase letters, digits and hyphens" % entry["where"])
    for entry in collection.manuals:
        faults += ["%s: %s: %s" % (entry["where"], entry["id"], fault) for fault in check_manual(entry)]
    for entry in collection.reports:
        faults += ["%s: %s: %s" % (entry["where"], entry["id"], fault) for fault in check_report(entry)]
    written = collection.sources + collection.tools + collection.manuals + collection.reports
    for entry in written:
        text = " ".join(value for name, value in entry["fields"].items() if name not in {*AS_THEY_ARE, "title", "version"})
        faults += ["%s: %s holds %s" % (entry["where"], entry["id"], fault) for fault in unsafe(text, NOWHERE)]
        if entry in collection.reports and LIVE.search(entry["fields"].get("url", "")):
            faults.append("%s: %s links to a file or a place for files. Link the report about it" % (entry["where"], entry["id"]))
    everything = [key for name in (*MARKED, "manuals", "reports") for key in collection.ids(name)]
    faults += ["%s is used twice as a key" % key for key, count in Counter(everything).items() if count > 1]
    links = Counter(entry["fields"].get("url") for entry in written)
    faults += ["%s is listed twice" % link for link, count in links.items() if count > 1]
    if faults:
        return faults

    known = set(collection.ids("sources")) | set(collection.ids("tools")) | set(collection.ids("manuals")) | set(collection.ids("reports"))
    for approach in collection.isolation["approaches"]:
        faults += ["isolation.json: %s cites %s, which is not in sources.bib or tools.bib" % (approach["id"], key)
                   for key in cited(json.dumps(approach)) | set(approach["cites"]) if key not in known]
        if set(approach) != {"id", "name", "isolates", "leaves", "bypasses", "cost", "pick", "cites"}:
            faults.append("isolation.json: %s has a missing or unknown part" % approach["id"])
    faults += ["isolation.json cites %s, which is not in sources.bib or tools.bib" % key
               for key in cited(json.dumps(collection.isolation)) if key not in known]
    faults += ["%s: %s cites %s, which is not in the collection" % (entry["where"], entry["id"], key)
               for entry in written for key in sorted(cited(" ".join(entry["fields"].values()))) if key not in known]
    faults += check_execution(collection, known)
    faults += check_cases(collection, known)
    named = set(group_works(collection))
    faults += ["groups.csv: %s is missing" % name for name in sorted(named - set(collection.groups))]
    faults += ["groups.csv: no source names %s" % name for name in sorted(set(collection.groups) - named)]
    writers = {(name, entry["id"]) for entry in collection.sources for name in authors(entry)}
    for row in collection.same:
        names = [row["name"], *filter(None, row["also"].split("; "))]
        faults += ["people.csv: %s did not write %s" % (row["name"], work) for work in row["works"].split()
                   if not any((name, work) in writers for name in names)]
        if not row["basis"]:
            faults.append("people.csv: say in basis why %s is one person" % row["name"])

    last = collection.last()[0]
    seen = set()
    for row in collection.marks:
        key = (row["list"], row["id"])
        if row["list"] not in MARKED or row["id"] not in collection.ids(row["list"]):
            faults.append("marks.csv: %s %s is not in the collection" % key)
            continue
        if key in seen:
            faults.append("marks.csv: %s has two lines" % row["id"])
        seen.add(key)
        try:
            marks = parse_marks(row["list"], row["marks"])
        except Problem as problem:
            faults.append("marks.csv: %s %s" % (row["id"], problem))
            continue
        if not row["reason"]:
            faults.append("marks.csv: %s needs a reason" % row["id"])
        entry = next((entry for entry in collection.sources if entry["id"] == row["id"]), None)
        if entry and entry["fields"]["read"] == "abstract" and max(marks["evidence"], marks["method"]) > 3:
            faults.append("marks.csv: only the abstract of %s was read, so evidence and method can be 3 at most" % row["id"])
        if entry and entry["fields"]["status"] == "retracted" and marks["evidence"]:
            faults.append("marks.csv: %s is retracted, so its evidence mark must be 0" % row["id"])
    for name in ("sources", "tools"):
        faults += ["marks.csv: %s was here before the last ranking but has no marks" % entry["id"]
                   for entry in getattr(collection, name) if last and entry["fields"]["added"] < last and (name, entry["id"]) not in seen]
    for row in collection.chads:
        if row["list"] not in LISTS or (row["id"] not in collection.ids(row["list"]) if row["list"] in MARKED
                                        else row["id"] not in ranking(collection).get(row["list"], {})):
            faults.append("chads-ranks.csv: %s %s is not in the collection" % (row["list"], row["id"]))
        if row["rank"] and not re.fullmatch(r"[1-9]\d*", row["rank"]):
            faults.append("chads-ranks.csv: %s: rank must be a number, or empty for a note only" % row["id"])
    if faults:
        return faults

    faults += check_history(collection)
    if pages:
        for name, text in build(collection).items():
            path = collection.folder / name
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                faults.append("%s is out of date: run  python3 -I research/research.py build" % name)
    return faults


def check_history(collection):
    faults = []
    folder = collection.folder / "history"
    sums = folder / "SHA256SUMS"
    lines = [line.split("  ") for line in sums.read_text(encoding="utf-8").splitlines()] if sums.is_file() else []
    if [name for _, name in lines] != [date + ".csv" for date in sorted(collection.history)]:
        faults.append("history/SHA256SUMS must list every ranking once, oldest first")
    for digest, name in lines:
        if (folder / name).is_file() and hashlib.sha256((folder / name).read_bytes()).hexdigest() != digest:
            faults.append("history/%s was changed. Old rankings are never rewritten: restore it from Git" % name)
    for date, rows in collection.history.items():
        if not real_date(date) or any(row["date"] != date for row in rows):
            faults.append("history/%s.csv: its name and its dates differ" % date)
    for name in MARKED:
        gone = {row["id"] for rows in collection.history.values() for row in rows if row["list"] == name} - set(collection.ids(name))
        faults += ["%s was ranked before, so it stays in the collection. Set its status instead" % key for key in sorted(gone)]
    return faults


# --- Pages ---------------------------------------------------------------------------------------

def cited(text):
    return set(re.findall(r"\[@([a-z0-9-]+)\]", text))


def cell(text):
    return plain(str(text)).replace("|", "\\|")


def table(header, rows):
    lines = ["| %s |" % " | ".join(header), "|%s" % ("---|" * len(header))]
    return "\n".join(lines + ["| %s |" % " | ".join(cell(value) for value in row) for row in rows]) + "\n"


def link(collection, key):
    page = next((name + ".md" for name in ("tools", "isolation", "manuals", "reports") if key in collection.ids(name)), "sources.md")
    return "[%s](%s#%s)" % (key, page, key)


def with_links(collection, text):
    """[@key] in a text becomes a link to that entry."""
    return re.sub(r"\[@([a-z0-9-]+)\]", lambda match: link(collection, match[1]), text)


def prose(collection, value):
    """A text field of a .bib file, for a page."""
    return with_links(collection, plain(value))


def reference(entry):
    """The full reference, much as a bibliography prints it."""
    fields = {name: plain(value) for name, value in entry["fields"].items()}
    names = authors(entry)
    who = names[0] if len(names) == 1 else "%s and %s" % (", ".join(names[:-1]), names[-1])
    parts = [fields.get("booktitle") or fields.get("journal") or fields.get("howpublished")]
    parts += [fields.get("series") and "%s %s" % (fields["series"], fields.get("volume", "")), fields.get("number"),
              fields.get("pages") and "pp. " + fields["pages"].replace("--", "–"), fields.get("publisher"),
              fields.get("eprint") and "arXiv:%s%s" % (fields["eprint"], fields["version"]),
              fields.get("doi") and "doi:" + fields["doi"], fields.get("date") or fields.get("year") or "no date"]
    return '%s. ["%s"](%s). %s.' % (who, fields["title"], fields["url"], ", ".join(part.strip() for part in parts if part))


def ranked(collection, name):
    """The list in the order to show: [id, shown rank, our row or None]. Chad's rank wins over ours."""
    rows = collection.last()[1][name]
    chads = {row["id"]: int(row["rank"]) for row in collection.chads if row["list"] == name and row["rank"]}
    order = sorted((key for key in rows if key not in chads), key=lambda key: (int(rows[key]["rank"]), key.lower()))
    for key, place in sorted(chads.items(), key=lambda item: (item[1], item[0])):
        order.insert(place - 1, key)
    return [(key, "**%d** (Chad)" % chads[key] if key in chads else rows[key]["rank"], rows.get(key)) for key in order]


def standing(collection, name, key):
    """An entry's rank in a line. Chad's stands first, and ours after it."""
    rows = collection.last()[1][name]
    ours = "%s of %d (score %s)" % (rows[key]["rank"], len(rows), rows[key]["score"]) if key in rows else (
        "not ranked yet: it joins at the next monthly ranking")
    chads = next((row for row in collection.chads if (row["list"], row["id"]) == (name, key)), None)
    if not chads:
        return ours
    first = "**%s, set by Chad.** Ours: %s" % (chads["rank"], ours) if chads["rank"] else ours
    return first + (". Chad's note: " + chads["note"] if chads["note"] else "")


def opened(fields):
    copy = ", from a copy saved on %s" % fields["copydate"] if fields.get("copydate", fields["urldate"]) != fields["urldate"] else ""
    return "%s%s" % (fields["urldate"], copy)


def sources_page(collection):
    kinds = Counter(entry["fields"]["kind"] for entry in collection.sources)
    out = [GENERATED, "# Sources cited\n",
           "%d sources, checked at their own pages. The data is in [sources.bib](sources.bib), which citation tools read. "
           "[README.md](README.md) says how to cite and add one, and [rankings.md](rankings.md) how they are ranked.\n" % len(collection.sources),
           table(["Kind", "Sources"], [(KINDS[kind], kinds[kind]) for kind in KINDS if kinds[kind]])]
    for topic, title in TOPICS.items():
        entries = [entry for entry in collection.sources if entry["fields"]["topic"] == topic]
        if not entries:
            continue
        out.append("## %s\n" % title)
        for entry in entries:
            fields = entry["fields"]
            lines = ["### %s\n" % entry["id"], reference(entry) + "\n"]
            if fields["status"] != "current":
                lines.append("> **Status: %s.** %s\n" % (fields["status"], prose(collection, fields["remark"])))
            lines += ["- **Kind:** %s" % KINDS[fields["kind"]], "- **Rank:** %s" % standing(collection, "sources", entry["id"]),
                      "- **Shows:** %s" % prose(collection, fields["shows"]), "- **Limits:** %s" % prose(collection, fields["limits"])]
            if "interest" in fields:
                lines.append("- **Interest:** %s" % prose(collection, fields["interest"]))
            lines.append("- **Used here:** %s" % prose(collection, fields["used"]))
            if "code" in fields:
                lines.append("- **Code or data:** <%s>" % fields["code"])
            lines.append("- **Checked:** opened %s, %s" % (opened(fields), READ[fields["read"]]))
            if "remark" in fields and fields["status"] == "current":
                lines.append("- **Remark:** %s" % prose(collection, fields["remark"]))
            out.append("\n".join(lines) + "\n")
    return "\n".join(out)


def tools_page(collection):
    rows = []
    entries = {entry["id"]: entry for entry in collection.tools}
    order = ranked(collection, "tools")
    order += [(key, "new", None) for key in entries if key not in {row[0] for row in order}]
    for key, rank, _ in order:
        fields = entries[key]["fields"]
        rows.append([rank, "[%s](#%s)" % (plain(fields["title"]), key), " and ".join(authors(entries[key])), fields["license"],
                     fields["release"], prose(collection, fields["sends"]).split(". ")[0].rstrip("."), prose(collection, fields["tested"]).split(". ")[0].rstrip(".")])
    out = [GENERATED, "# Tools and open source projects\n",
           "%d tools that look for prompt injection in source code, or close to it. The data is in [tools.bib](tools.bib). "
           "What a tool checks and misses comes from its own page unless it says that we tested it, and a maker's accuracy figures are reported as the maker's. "
           "**shallnotparse is ours, so read its rank with that in mind.**\n" % len(entries),
           table(["Rank", "Tool", "Maker", "Licence", "Latest release", "Sends code out?", "How we checked it"], rows)]
    for key, _, _ in order:
        fields = entries[key]["fields"]
        lines = ["### %s\n" % key, "[%s](%s), by %s.\n" % (plain(fields["title"]), fields["url"], " and ".join(authors(entries[key]))),
                 "- **What it is:** %s" % prose(collection, fields["what"]), "- **Rank:** %s" % standing(collection, "tools", key),
                 "- **Checks:** %s" % prose(collection, fields["checks"]), "- **Doesn't check:** %s" % prose(collection, fields["misses"]),
                 "- **Licence:** %s" % fields["license"], "- **Latest release:** %s" % fields["release"],
                 "- **Last activity:** %s" % fields["activity"], "- **Sends code out:** %s" % prose(collection, fields["sends"]),
                 "- **How we checked it:** %s" % prose(collection, fields["tested"]), "- **Next to shallnotparse:** %s" % prose(collection, fields["relation"])]
        if "interest" in fields:
            lines.append("- **Interest:** %s" % prose(collection, fields["interest"]))
        lines.append("- **Checked:** opened %s" % opened(fields))
        if "remark" in fields:
            lines.append("- **Remark:** %s" % prose(collection, fields["remark"]))
        out.append("\n".join(lines) + "\n")
    return "\n".join(out)


def isolation_page(collection):
    data = collection.isolation
    text = lambda value: with_links(collection, value)  # noqa: E731
    approaches = {approach["id"]: approach for approach in data["approaches"]}
    order = [(key, rank) for key, rank, _ in ranked(collection, "isolation")]
    order += [(key, "new") for key in approaches if key not in dict(order)]
    out = [GENERATED, "# Sandboxing and isolation\n", "\n\n".join(text(part) for part in data["summary"]) + "\n",
           "## What to use for what\n", table(["To run", "Use", "Why"], [[text(value) for value in row] for row in data["recipes"]]),
           "## The approaches side by side\n",
           table(["Rank", "Approach", "Isolates", "Pick it when"],
                 [[rank, "[%s](#%s)" % (approaches[key]["name"], key), text(approaches[key]["isolates"]), text(approaches[key]["pick"])]
                  for key, rank in order])]
    for key, _ in order:
        approach = approaches[key]
        out.append("### %s\n\n**%s.** Rank: %s.\n\n%s\n" % (key, approach["name"], standing(collection, "isolation", key), "\n".join([
            "- **Isolates:** %s" % text(approach["isolates"]), "- **Leaves open:** %s" % text(approach["leaves"]),
            "- **Known ways out:** %s" % text(approach["bypasses"]), "- **Cost of use:** %s" % text(approach["cost"]),
            "- **Pick it when:** %s" % text(approach["pick"]),
            "- **Sources:** %s" % ", ".join(link(collection, cite) for cite in approach["cites"])])))
    return "\n".join(out)


def anchor(title):
    """The address that GitHub gives a heading."""
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def execution_page(collection):
    data, ways = collection.about, collection.ways()
    text = lambda value: with_links(collection, value)  # noqa: E731
    jump = lambda way: "[%s](#%s)" % (way["name"], way["id"])  # noqa: E731
    code = lambda values: ", ".join("`%s`" % value for value in values)  # noqa: E731
    tested = [way for way in ways if way["sample"]]
    out = [GENERATED, "# How a repo runs code on your machine\n", "\n\n".join(text(part) for part in data["summary"]) + "\n",
           "The map has %d ways in. We tried %d with harmless samples of our own, and only read about the other %d. "
           "The manuals are in [manuals.md](manuals.md).\n" % (len(ways), len(tested), len(ways) - len(tested)),
           "## What may surprise you\n", "\n".join("- %s (%s)" % (text(claim), ", ".join("[%s](#%s)" % (key, key) for key in keys))
                                                       for claim, keys in data["surprises"]) + "\n",
           "## Look without setting it off\n", "\n".join("%d. %s" % (n, text(step)) for n, step in enumerate(data["look"], 1)) + "\n",
           "## When it runs\n", "From the least expected moment to the most. A way in can count in several rows.\n",
           table(["When", "What you do", "Ways in"], [("**%s**" % title, meaning, sum(word in way["when"] for way in ways))
                                                      for word, (title, meaning) in WHEN.items()])]
    for word in ("open", "agent", "look"):
        out.append("**%s:** %s\n" % (WHEN[word][0], ", ".join("[%s](#%s)" % (way["id"], way["id"]) for way in ways if word in way["when"])))
    out.append("## By language and tool\n")
    out.append(", ".join("[%s](#%s)" % (collection.execution[name]["title"], anchor(collection.execution[name]["title"]))
                         for name in collection.languages()) + "\n")
    for name in collection.languages():
        members = collection.execution[name]["ways"]
        out += ["## %s\n" % collection.execution[name]["title"], table(["Way in", "Files", "When", "Asks first?", "Tried"], [
            (jump(way), code(way["files"]), ", ".join(WHEN[word][0] for word in way["when"]), ASKS[way["gate"]], "Yes" if way["sample"] else "Only read")
            for way in members])]
        for way in members:
            lines = ["### %s\n" % way["id"], "**%s.** %s\n" % (way["name"], text(way["how"])),
                     "- **Files:** %s" % code(way["files"]), "- **Asks first?** %s" % text(way["asks"]),
                     "- **Switch it off:** %s" % text(way["off"]), "- **From a dependency?** %s" % text(way["dependencies"]),
                     "- **Look safely:** %s" % text(way["read"])]
            if way["sample"]:
                lines.append("- **Our sample ran with:** %s" % code(way["sample"]["ran"]))
                if way["sample"].get("did_not"):
                    lines.append("- **It didn't run with:** %s" % code(way["sample"]["did_not"]))
                lines.append("- **Tried with:** %s, on %s" % (way["tested"], data["tried"]))
            else:
                lines.append("- **Not tried,** only read about")
            happened = [name for name, case in collection.cases.items() if way["id"] in case["ways"]]
            if happened:
                lines.append("- **Used in real attacks:** %s" % ", ".join("[%s](cases.md#%s)" % (collection.cases[name]["title"], name) for name in reversed(happened)))
            lines += ["- **Holds for:** %s" % text(way["holds"]), "- **Sources:** %s" % ", ".join(link(collection, key) for key in way["cites"])]
            out.append("\n".join(lines) + "\n")
    out += ["## Left out\n", "\n".join("- %s" % text(part) for part in data["left_out"]) + "\n"]
    return "\n".join(out)


def cases_page(collection):
    """The attacks that really happened, newest first, each linked to its ways in."""
    title = {way["id"]: collection.execution[name]["title"] for name in collection.languages() for way in collection.execution[name]["ways"]}
    cases = sorted(collection.cases.items(), key=lambda item: item[1]["date"], reverse=True)
    jump = lambda keys: ", ".join("[%s](execution.md#%s)" % (key, key) for key in keys)  # noqa: E731
    used, ways = {way for case in collection.cases.values() for way in case["ways"]}, collection.ways()
    out = [GENERATED, "# Real attacks\n", "\n\n".join(with_links(collection, part) for part in collection.lessons["summary"]) + "\n",
           "## What they have in common\n", "\n".join("- %s (%s)" % (with_links(collection, text), ", ".join("[%s](#%s)" % (key, key) for key in keys))
                                                      for text, keys in collection.lessons["lessons"]) + "\n",
           "## All of them\n", table(["Date", "Case", "Language or tool", "Way in"], [
               (case["date"], "[%s](#%s)" % (case["title"], name), ", ".join(dict.fromkeys(title[way] for way in case["ways"])), jump(case["ways"])) for name, case in cases])]
    for name, case in cases:
        out.append("\n".join([
            "### %s\n" % name, "**%s** (%s)\n" % (case["title"], case["date"]), "- **Way in:** %s" % jump(case["ways"]), "- **How it reached people:** %s" % case["reached"],
            "- **What it did:** %s" % case["did"], "- **How it was found:** %s" % case["found"], "- **What stops it:** %s" % case["stops"],
            "- **Not known:** %s" % case["unsure"], "- **Reports:** %s" % ", ".join(link(collection, key) for key in case["cites"])]) + "\n")
    out += ["## Ways in without a case\n", "%d of the %d ways in the map have a case here. For the others we haven't found a first-hand report yet, and that doesn't mean that there was no attack.\n" % (
        len(used), len(ways))]
    return "\n".join(out)


def reports_page(collection):
    used = {}
    for name, case in collection.cases.items():
        for key in case["cites"]:
            used.setdefault(key, []).append("[%s](cases.md#%s)" % (name, name))
    for way in collection.ways():
        for key in way["cites"]:
            used.setdefault(key, []).append("[%s](execution.md#%s)" % (way["id"], way["id"]))
    out = [GENERATED, "# Reports\n", "%d first-hand reports behind [the real attacks](cases.md), by those who found or stopped them. Others are in [sources.md](sources.md), because "
           "they also bear on AI agents. The data is in [reports.bib](reports.bib). They are not ranked.\n\n"
           "**These pages describe attacks in more detail than we do.** Read them, and run nothing that they show.\n" % len(collection.reports)]
    for entry in collection.reports:
        fields = entry["fields"]
        lines = ["### %s\n" % entry["id"], '%s. ["%s"](%s).\n' % (" and ".join(authors(entry)), plain(fields["title"]), fields["url"]),
                 "- **Kind:** %s%s" % (KINDS[fields["kind"]], ". " + prose(collection, fields["interest"]) if "interest" in fields else ""),
                 "- **Used for:** %s" % ", ".join(used[entry["id"]])]
        if "date" in fields:
            lines.append("- **Date on the page:** %s" % fields["date"])
        lines.append("- **Checked:** opened %s, %s" % (opened(fields), READ[fields["read"]]))
        if "remark" in fields:
            lines.append("- **Remark:** %s" % prose(collection, fields["remark"]))
        out.append("\n".join(lines) + "\n")
    return "\n".join(out)


def manuals_page(collection):
    used = {}
    for way in collection.ways():
        for key in way["cites"]:
            used.setdefault(key, []).append("[%s](execution.md#%s)" % (way["id"], way["id"]))
    out = [GENERATED, "# Manuals\n",
           "%d pages from the makers of the tools, which [the map of how a repo runs code](execution.md) rests on. The data is in [manuals.bib](manuals.bib). "
           "They are not ranked: a tool's own manual is the first place to ask what the tool does.\n" % len(collection.manuals)]
    for entry in collection.manuals:
        fields = entry["fields"]
        lines = ["### %s\n" % entry["id"], '%s. ["%s"](%s).\n' % (" and ".join(authors(entry)), plain(fields["title"]), fields["url"]),
                 "- **What it covers:** %s" % prose(collection, fields["shows"]), "- **Used for:** %s" % ", ".join(used.get(entry["id"], ["the summary"]))]
        if "version" in fields:
            lines.append("- **Version:** %s" % plain(fields["version"]))
        if "date" in fields:
            lines.append("- **Date on the page:** %s" % fields["date"])
        lines.append("- **Checked:** opened %s, %s" % (opened(fields), READ[fields["read"]]))
        if "remark" in fields:
            lines.append("- **Remark:** %s" % prose(collection, fields["remark"]))
        out.append("\n".join(lines) + "\n")
    return "\n".join(out)


def people_page(collection):
    records = people(collection)
    works = group_works(collection)
    basis = {row["name"]: row["basis"] for row in collection.same}
    show = lambda keys: ", ".join(link(collection, key) for key in keys)  # noqa: E731
    group_rows = [[rank, row["score"] if row else "", key, collection.groups.get(key, ""), show(works.get(key, []))]
                  for key, rank, row in ranked(collection, "groups")]
    people_rows = [[rank, row["score"] if row else "", key, ", ".join(records[key]["places"]) or "not stated", show(records[key]["works"])]
                   for key, rank, row in ranked(collection, "people") if key in records]
    return "\n".join([
        GENERATED, "# People and groups\n",
        "**These tables rank published work on this subject, not people or institutions.** A place here says how relevant and how strong the works "
        "in [sources.md](sources.md) are, by our marks. It says nothing about anyone's other work, and a missing name only means that this collection "
        "doesn't have their work yet. Studies, reports and guidance count. Manuals, advisories and news don't.\n",
        "The points are the score of the strongest work, plus a tenth of the score of each further one. Affiliations are those that the works print, "
        "at the time of each work. People may have moved since. Nothing else about anyone is kept here.\n",
        "## Groups\n", table(["Rank", "Points", "Group", "Type", "Works here"], group_rows),
        "## People\n",
        "First authors, and everyone with two or more works here. All other authors are in sources.md. Two works count as one person's when the name and an "
        "affiliation match. Where they don't, the reason is in the list below the table.\n",
        table(["Rank", "Points", "Name", "Affiliation in the works", "Works here"], people_rows),
        "Taken to be one person, for the reason given:\n",
        "\n".join("- **%s:** %s" % (name, reason) for name, reason in sorted(basis.items())) + "\n"])


def rankings_page(collection):
    date, _ = collection.last()
    out = [GENERATED, "# Rankings\n",
           "Ranking of **%s**. The marks are the project's own judgement, given by an AI assistant (Claude, made by Anthropic) from what each entry says about itself "
           "and from our tests. They are not a measurement, and several sources and tools here are Anthropic's or about its products. "
           "**Where Chad has set a rank, it stands in place of ours.**\n" % date,
           "Each criterion gets 0 to 4. The score is the weighted sum, from 0 to 100. The same score gives the same rank. "
           "A source of which only the abstract was read gets 3 at most for evidence and method, and a retracted one gets 0 for evidence.\n"]
    titles = {"sources": "Sources", "tools": "Tools", "isolation": "Isolation approaches"}
    for name, title in titles.items():
        out += ["## %s\n" % title,
                table(["Criterion", "Weight", "What a 4 means"], [(key, "%d%%" % weight, text) for key, (weight, text) in CRITERIA[name].items()]),
                table(["Rank", "Score", "Entry", *CRITERIA[name], "Why"],
                      [[rank, row["score"], link(collection, key), *parse_marks(name, row["marks"]).values(), row["reason"]] if row else
                       [rank, "", link(collection, key), *[""] * len(CRITERIA[name]), "No marks from us yet"]
                       for key, rank, row in ranked(collection, name)])]
        waiting = [key for key in collection.ids(name) if key not in collection.last()[1][name]]
        if waiting:
            out.append("Not ranked yet: %s.\n" % ", ".join(link(collection, key) for key in waiting))
    out += ["## People and groups\n", "Their tables are in [people-and-groups.md](people-and-groups.md).\n", "## History\n",
            "Every ranking is a file in [history](history) that is never changed afterwards. Together they are one long table for charts: "
            "date, list, id, rank, score, marks, Chad's rank, change, reason.\n"]
    rows = []
    for day in sorted(collection.history, reverse=True):
        changes = Counter(row["change"].partition(" ")[0] for row in collection.history[day])
        counts = Counter(row["list"] for row in collection.history[day])
        note = "First ranking" if changes["first"] else "%d new, %d with a new score, %d moved because others changed" % (
            changes["new"], changes["score"], changes["rank"])
        rows.append(["[%s](history/%s.csv)" % (day, day), note, ", ".join("%d %s" % (counts[name], name) for name in LISTS)])
    out.append(table(["Date", "Change", "Ranked"], rows))
    return "\n".join(out)


def build(collection):
    return {"sources.md": sources_page(collection), "tools.md": tools_page(collection), "isolation.md": isolation_page(collection),
            "people-and-groups.md": people_page(collection), "rankings.md": rankings_page(collection),
            "execution.md": execution_page(collection), "manuals.md": manuals_page(collection),
            "cases.md": cases_page(collection), "reports.md": reports_page(collection)}


def main(arguments, folder=None):
    folder = Path(folder or Path(__file__).resolve().parent)
    if not (arguments in (["check"], ["build"]) or (len(arguments) == 2 and arguments[0] == "rank")):
        print(__doc__, file=sys.stderr)
        return 2
    try:
        if arguments[0] == "rank":
            record_ranking(folder, arguments[1])
        collection = Collection(folder)
        faults = check(collection, pages=arguments[0] == "check")
        if not faults and arguments[0] != "check":
            for name, text in build(collection).items():
                (folder / name).write_text(text, encoding="utf-8")
    except Problem as problem:
        faults = [str(problem)]
    if faults:
        print("\n".join(faults), file=sys.stderr)
        return 1
    print("OK: %d sources, %d tools, %d isolation approaches, %d ways to run code, last ranking %s" % (
        len(collection.sources), len(collection.tools), len(collection.isolation["approaches"]), len(collection.ways()), collection.last()[0]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
