# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""How a repo can run code on your machine: the part that all languages share. Each has a file in languages/.

docs/code-execution.md explains what this does, and docs/adding-a-language.md how to add a language.

Having a build file changes no grade, because nearly every repo has one. What it does can. Nothing from the repo is run
and no build tool is started. What a check in checks/ has found already is taken from its finding.
"""
import importlib
import json
import os
import posixpath
import re
from fnmatch import fnmatchcase
from itertools import islice

from . import api
from .files import RepoFile
from .masking import mask_secrets
from .scoring import SEVERITIES
from .util import clean, line_at, rx

# When code runs, riskiest first.
WHEN = {
    "open": "When you open the folder",
    "agent": "When a coding agent starts",
    "any": "On any command of that tool, even one that only looks",
    "install": "On install",
    "build": "On build",
    "test": "On test",
    "git": "On a Git action, such as a commit",
    "run": "When you run a task or start the program",
}
ORDER = list(WHEN)
MAX_TEXT = 1_000_000  # a build file is shorter, and a regex over more would only slow the scan down
MAX_SIZE = 100_000  # of one file, as it counts for the main language: generated files are long
MAX_COMMAND = 2_000  # characters of a command in a JSON file
MAX_MATCHES = 500  # of one setting in a file
QUOTE = r"[ \t\n\[({&.]{0,20}[fru]?[\"'`]"  # the brackets, if any, and the quote before the name of a program
KEY = r"(?:^|[{,])[ \t]{0,20}[\"']?"  # where the name of a setting starts, also in `"name" = 1` and `a = { name = 1 }`
READY_MADE = "a compiled program"

# A file that runs by itself probably runs what it downloads if it has a download and one of these:
# a file made executable and programs started, a download inside eval, or a shell, interpreter or eval that gets a file.
DOWNLOADS = rx(r"\b(?:curl|wget)(?:[\"', \t]{1,6}|[\"')]{1,3}\.args?\([\[&]{0,2}[\"']?)(?:-|https?:|\$)|"
               r"\b(?:invoke-webrequest|iwr|downloadfile|downloadstring|file_get_contents\([\"']https?:|urlretrieve|urlopen|requests\.get|httpx\.get|uri\.open|net::http|reqwest|ureq|"
               r"https?\.get|downloads\.download|download\.file|fetch\(|new url\()")
SWITCHES_ON = rx(r"\bchmod(?:sync)?\b[^\n]{0,80}?(?:\+x|0?o?[0-7]{0,1}7[0-7]{2}\b|s_ix)|\bset_mode\(0o7|\bsetexecutable\(|mode:[ \t]{0,5}[\"']?0?o?7[0-7]{2}\b")
STARTS = re.compile(r"\b(?:subprocess|os\.system|popen|exec\w{0,12}|spawn\w{0,8}|system2?|command::new|process\.(?:start|run)|processbuilder|commandline)\b|"
            r"^[ \t]{1,20}@?-?\./[\w./-]{1,100}|(?:&&|;)[ \t]{0,5}\./[\w./-]{1,100}", re.I | re.M)
RUNS_DOWNLOAD = rx(r"(?<![\w.])(?:eval|exec|iex|invoke-expression|new function)\b[ \t(]{1,5}[^\n]{0,80}?"
                   r"(?:urlopen|requests\.get|httpx\.get|uri\.open|net::http|file_get_contents\([\"']https?:|fetch\(|invoke-webrequest|\biwr\b|downloadstring)")
HANDS_ON = re.compile(r"\b(?:(?:ba|da|z)?sh|python3?|node|perl|ruby)\b[\"', \t\[\]().]{1,8}(?:arg\([\"'])?(?:/(?:var/)?tmp/|\$\{?\w{0,20}te?mp|%temp%)|"
              r"^[ \t]{0,40}(?:eval|exec)\([ \t]{0,3}(?![\"'`)]|open\(|compile\(|fh?\.read)", re.I | re.M)
RAISED = "pipe-to-shell", "decode-and-run"  # rules in checks/ that weigh more in what runs by itself

LANGUAGES = {}  # name of the file in languages/ -> Language


class Language:
    """One language or tool: where its code runs by itself, and how it calls other languages.

    module   __name__ of the file in languages/. The map has a file of the same name, research/execution/NAME.json
    title    the same as in the map
    short    a shorter name for the report
    code     endings of its source files, such as ".py .pyi". Leave it out for a tool
    tools    programs that run its code, such as "python3 pip". A file of another language that starts one hands off to it
    calls    regex of how its code starts a program, up to the name of that. End it with QUOTE
    loads    regex of how its code loads a compiled library. The first group is the name of the file
    calls_all  True for build tools that serve every language. That they start one, or one starts them, is normal
    """

    def __init__(self, module, title, short=None, code="", tools="", calls=None, loads=None, calls_all=False):
        self.name, self.title, self.short = module.rsplit(".", 1)[-1], title, short or title
        self.code, self.tools, self.calls_all = code.split(), tools.split(), calls_all
        self.calls, self.loads = calls and rx(calls), loads and rx(loads)
        self.ways, self.commands, self.normal, self.usual, self.rules, self.not_listed = [], [], [], [], {}, {}
        LANGUAGES[self.name] = self

    # ---- where its code runs by itself ---------------------------------
    def program(self, way, when, files, what, quiet=None):
        """Files that are programs. The scan can't judge what they do, and the report says so.

        way      id in the map
        when     a key of WHEN
        files    names, with the folder if that matters, such as "gradlew project/*.sbt". "/x" is only the one at the top of the repo
        what     one short sentence for the report
        quiet    a command that looks harmless but runs this, such as "make -n"
        """
        self._add(way, when, files, what, None, quiet, True, None)

    def setting(self, way, when, files, what, pattern, quiet=None, program=False, warn=None, boxed=False):
        """Files that run something if this regex matches. Its first group is what they run.

        program  True if that is a file in the repo, which the scan can't judge
        warn     (severity, regex, text): a finding, which lowers the grade, if the regex matches what they run. The text
                 goes on from "This setting", such as "starts a program from the repo in place of a tool"
        boxed    True if it runs in a container, where it can't do as much harm
        """
        self._add(way, when, files, what, re.compile(pattern, re.I | re.M), quiet, program, warn, boxed)

    def json_setting(self, way, when, files, what, quiet=None, program=False, warn=None, boxed=False):
        """The same for JSON files. Put it on a function that takes the parsed file and returns a list of what it runs."""
        return lambda function: self._add(way, when, files, what, function, quiet, program, warn, boxed) or function

    def from_check(self, way, when, rule, what=None):
        """A check in checks/ finds it, under this rule. Without `what`, the report shows the check's own message."""
        self.rules[rule] = (way, when, what)

    def leave_out(self, way, why):
        """A way in the map that gets no line in the report."""
        self.not_listed[way] = why

    def _add(self, way, when, files, what, find, quiet, program, warn, boxed=False):
        if when not in WHEN:
            raise ValueError("%s: `when` must be one of: %s" % (way, " ".join(WHEN)))
        if warn and warn[0] not in SEVERITIES:
            raise ValueError("%s: unknown severity: %r" % (way, warn[0]))
        for pattern in files.split():
            self.ways.append((pattern, way, when, what, find, quiet, program, warn and (warn[0], rx(warn[1]), warn[2]), boxed))

    # ---- how it calls other languages ----------------------------------
    def hands_off(self, to, when, files, pattern, what):
        """A normal way to use another language, such as Rust through maturin: a note, without a warning.

        to       name of the other language's file in languages/
        """
        for name in files.split():
            self.normal.append((name, to, when, re.compile(pattern, re.I | re.M), what))

    def usually_calls(self, files, *names):
        """These files often start programs of these languages, so that gets a note and not a warning."""
        self.usual += [(name, names) for name in files.split()]

    def json_commands(self, when, files):
        """Commands in JSON files that run by themselves and may start another language. On a function, as above."""
        return lambda function: self.commands.extend((name, when, function) for name in files.split()) or function


def load_languages():
    """Import every .py file in languages/ (names starting with _ are left out)."""
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "languages")
    for entry in sorted(os.listdir(folder)):
        name, ext = os.path.splitext(entry)
        if ext != ".py" or name.startswith("_"):
            continue
        if not name.isidentifier():
            raise ValueError("languages/%s: not a valid module name" % entry)
        importlib.import_module("shallnotparse.languages." + name)
        if name not in LANGUAGES:
            raise ValueError("languages/%s defines no Language" % entry)
    if not LANGUAGES:
        raise ValueError("the languages are missing from " + folder)
    return LANGUAGES


class Execution:
    """Looks at each file while the scanner walks the repo, and collects what the section shows."""

    def __init__(self):
        self.languages = load_languages()
        self.by_name, self.by_pattern = {}, []  # what to look for in which file
        for language in self.languages.values():
            for kind in ("ways", "commands", "normal"):
                for pattern, *entry in getattr(language, kind):
                    wanted = pattern.lower().split("/")
                    if "*" in wanted[-1]:
                        self.by_pattern.append((wanted, kind, language, entry))
                    else:
                        self.by_name.setdefault(wanted[-1], []).append((wanted, kind, language, entry))
        self.endings = {ending: language for language in self.languages.values() for ending in language.code}
        self.tools = {tool: language for language in self.languages.values() for tool in language.tools}
        names = "|".join(re.escape(tool) for tool in sorted(self.tools, key=len, reverse=True))
        # The name of a program where a command starts or in quotes, such as node, "/usr/bin/python3.11" or `&& cargo`
        self.program = re.compile(r"(?:^|[\"'`(]|[;&|][ \t]{0,5}|\b(?:exec|env|call)[ \t]{1,5})(?:/?(?:[\w.-]{1,40}/){1,6})?(%s)[\d.]{0,5}"
                                  r"(?:\.exe|\.cmd|\.bat)?(?=[\"'`\s;),]|$)" % names)
        self.ways, self.handoffs, self.sizes = [], [], {}
        self.runs = {}  # path of a file that runs by itself -> (when, the Language that runs it, severity of what it must not do)
        self.named = []  # (file, command, line, when, Language): commands that run by themselves, and may name a file of the repo
        self.started = set()
        self.starts, self.loads, self.downloads, self.binaries = [], [], [], set()  # judged at the end, when self.runs is known

    # ---- while the scanner walks ---------------------------------------
    def look(self, file):
        """Take in a text file. Yields findings for what lowers the grade."""
        text = file.text[:MAX_TEXT].replace("\r\n", "\n").lstrip("\ufeff")
        light = RepoFile(file.path)  # to keep without the text
        language = by_ending = self.endings.get(os.path.splitext(file.name)[1])
        parts = ["", *file.parts]  # so that "/tasks.py" matches only at the top of the repo
        for wanted, kind, owner, entry in self.by_name.get(file.name, []) + self.by_pattern:
            if not matches(parts, wanted):
                continue
            if kind == "ways":
                language = language or (owner if entry[3] is None and owner.code else None)  # such as a Gemfile, which has no ending
                yield from self.way(file, text, owner, *entry)
            elif kind == "commands":
                when, function = entry
                for command in listed(file, function):
                    self.command(light, owner, when, command, None)
            else:
                to, when, pattern, what = entry
                match = pattern.search(text)
                if match:
                    self.hand_off(file, owner, self.languages[to].short, when, what, match.group(0), line_at(text, match.start()), True)
        if by_ending and not file.in_docs:
            self.sizes[by_ending.name] = self.sizes.get(by_ending.name, 0) + min(len(file.text), MAX_SIZE)
        if language:
            self.calls(light, text, language)
        if file.is_code or "/".join(file.parts) in self.runs:
            match = DOWNLOADS.search(text)
            if match and (RUNS_DOWNLOAD.search(text) or HANDS_ON.search(text) or SWITCHES_ON.search(text) and STARTS.search(text)):
                self.downloads.append((light, match.group(0), line_at(text, match.start())))

    def way(self, file, text, owner, way, when, what, find, quiet, program, warn, boxed):
        if find is None:
            self.runs_at("/".join(file.parts), when, owner, file)
            found = [("", None)]
        elif callable(find):
            commands = listed(file, find)
            found = [("; ".join(commands), None)] if commands else []
        else:
            found = [(match.group(1), line_at(text, match.start(1))) for match in islice(find.finditer(text), MAX_MATCHES)]
        for number, (command, line) in enumerate(found):
            bad = warn and warn[1].search(command)
            if bad or not number:  # not every line, so that one long file doesn't bury the others
                self.ways.append({"when": when, "way": way, "language": owner.title, "file": clean(file.path, 300), "line": line, "what": what,
                                  "command": show(command), "quiet": quiet, "program": program})
            if bad:
                yield file.flag(warn[0], "repo-program", "This setting " + warn[2], command, line)
            if find is not None and not boxed:
                self.command(RepoFile(file.path), owner, when, command, line)

    def runs_at(self, path, when, owner, named_in):
        """Note that this file runs by itself, because of its name or because this file names it. The riskiest counts.

        What downloads and runs something there is high, or medium with Make and such, where people start each task by its
        name. In tests, docs and examples it is one step less, unless it runs on test or a file elsewhere names it."""
        if when != "run":
            severity = SEVERITIES[SEVERITIES.index("medium" if owner.calls_all else "high") - (named_in.in_docs and when != "test")]
            new, old = [(-SEVERITIES.index(run[2]), ORDER.index(run[0])) if run else (9, 9) for run in ((when, owner, severity), self.runs.get(path))]
            if new < old:
                self.runs[path] = when, owner, severity

    def command(self, file, owner, when, command, line):
        """A command that runs by itself."""
        self.named.append((file, command, line, when, owner))
        for match in self.program.finditer(command):
            self.start(file, owner, match.group(1), when, command, line)

    def start(self, file, owner, tool, when, command, line):
        """A file starts this program. Each language counts once in a file, at the first place."""
        what = file.path, when, self.tools[tool].name
        if what not in self.started:
            self.started.add(what)
            self.starts.append((file, owner, tool, when, command, line))

    def calls(self, file, text, language):
        """Programs and compiled libraries that a source file starts or loads."""
        for match in language.calls.finditer(text) if language.calls else ():
            rest = text[match.end():match.end() + 200].split("\n")[0]
            program = self.program.match(rest)
            if program:
                self.start(file, language, program.group(1), None, match.group(0) + rest, line_at(text, match.start()))
        for match in language.loads.finditer(text) if language.loads else ():
            self.loads.append((file, language, match.group(1), match.group(0), line_at(text, match.start())))

    def hand_off(self, file, owner, to, when, what, command, line, normal):
        self.handoffs.append({"when": when, "from": owner.short, "to": to, "file": clean(file.path, 300), "line": line, "what": what,
                              "command": show(command), "normal": normal})

    # ---- when all files are known --------------------------------------
    def finish(self, findings):
        """Findings that depend on whether a file runs by itself. They replace a vaguer one about the same thing."""
        new = list({(f["file"], f["rule"], f["line"], plain(f["evidence"])): f for f in self.judge(findings)}.values())
        exact = {(f["file"], f["rule"], plain(f["evidence"])) for f in new}
        commands = {}  # file -> what the new findings quote from it
        for f in new + [f for f in findings if f["rule"] in RAISED]:
            commands.setdefault(f["file"], []).append(plain(f["evidence"]))

        def vague(f):
            return f["file"] in commands and (f["rule"] == "setup-py" or f["rule"] == "install-script" and any(
                command in plain(f["evidence"]) for command in commands[f["file"]]))

        return [f for f in findings if (f["file"], f["rule"], plain(f["evidence"])) not in exact and not vague(f)] + new

    def judge(self, findings):
        rules = {rule: (language, *way) for language in self.languages.values() for rule, way in language.rules.items()}
        for finding in findings:
            if finding["rule"] in rules:
                language, way, when, what = rules[finding["rule"]]
                self.ways.append({"when": when, "way": way, "language": language.title, "file": finding["file"], "line": finding["line"],
                                  "what": what or finding["message"], "command": finding["evidence"], "quiet": None, "program": False})
                self.named.append((RepoFile(finding["file"]), finding["evidence"], finding["line"], when, language))
        for file, command, line, when, owner in self.named:  # one step only: what those files start in turn is not followed
            for path in paths_in(file.folders, command):
                self.runs_at(path, when, owner, file)
            if when != "run":
                yield from self.raised(file, command, line, when, owner)
        for finding in findings:
            when, _, severity = self.runs.get("/".join(RepoFile(finding["file"]).parts), (None, None, "info"))
            if finding["rule"] in RAISED and when and SEVERITIES.index(severity) > SEVERITIES.index(finding["severity"]):
                yield {**finding, "severity": severity, "message": "%s, %s" % (finding["message"], lower_first(WHEN[when]))}
        for file, command, line in self.downloads:
            if "/".join(file.parts) in self.runs:
                when, _, severity = self.runs["/".join(file.parts)]
                yield file.flag(severity, "build-download", "Downloads code or a program and runs it, %s" % lower_first(WHEN[when]), command, line)
        for file, owner, tool, when, command, line in self.starts:
            to, when = self.tools[tool], when or self.runs.get("/".join(file.parts), (None,))[0]
            if to is owner or not owner.code or owner.calls_all or (file.in_docs and not when):
                continue
            normal = when in (None, "run") or to.calls_all or any(to.name in names and fnmatchcase(file.name, name.lower()) for name, names in owner.usual)
            self.hand_off(file, owner, to.short, when or "run", "Starts " + tool, command, line, normal)
            if not normal:
                yield file.flag("low" if file.in_docs else "medium", "language-handoff",
                                "%s starts %s by itself, which is unusual in this file" % (owner.short, tool), command, line)
        for file, owner, name, command, line in self.loads:
            if re.split(r"[\\/]", name.lower())[-1] in self.binaries:
                self.hand_off(file, owner, READY_MADE, self.runs.get("/".join(file.parts), ("run",))[0], "Loads a compiled file from the repo", command, line, False)
                yield file.flag("low" if file.in_docs else "medium", "language-handoff",
                                "%s loads a compiled file from the repo, which can't be reviewed as text" % owner.short, command, line)

    def raised(self, file, command, line, when, owner):
        """A command in a settings file that downloads or decodes code and runs it."""
        severity = SEVERITIES[SEVERITIES.index("medium" if owner.calls_all else "high") - file.in_docs]
        for name in RAISED:
            rule = api.text_rules[name]
            for _, evidence in islice(rule.find(command), 1):
                yield file.flag(severity, name, "%s, %s" % (rule.message, lower_first(WHEN[when])), evidence, line)

    def report(self):
        """The value of `runs_code` in the report. Riskiest first."""
        total = sum(self.sizes.values())
        share = [(self.languages[name].short, round(100 * size / total)) for name, size in sorted(self.sizes.items(), key=lambda item: -item[1]) if size]
        return {"languages": {name: percent for name, percent in share if percent}, "ways": in_order(self.ways), "handoffs": in_order(self.handoffs)}


def paths_in(folders, command):
    """Files that a command may name, seen from its own folder and from the top of the repo."""
    for word in re.findall(r"[\w@.][\w@./\\-]{0,200}", command.lower()):
        for start in ("/".join(folders), ""):
            path = posixpath.normpath(posixpath.join(start, word.replace("\\", "/")))
            yield path
            yield path + ".js"  # as in `node install`


def plain(evidence):
    """To compare a command with the same one in JSON, where quotes have a backslash and lines are joined."""
    return " ".join(evidence.replace("\\", "").split())


def matches(parts, wanted):
    return len(wanted) <= len(parts) and all(fnmatchcase(part, want) for part, want in zip(parts[-len(wanted):], wanted))


def listed(file, function):
    """What a function finds in a JSON file, as text."""
    try:
        found = function(file.config)
    except (ValueError, RecursionError):  # not JSON. The scanner reports that where it matters
        return []
    return [" ".join((item if isinstance(item, str) else json.dumps(item)).split())[:MAX_COMMAND] for item in found]


def lower_first(text):
    return text[0].lower() + text[1:]


def show(command):
    return clean(mask_secrets(" ".join(command.split())))


def in_order(lines):
    """Riskiest first, and within that the files nearest to the top of the repo."""
    return sorted(lines, key=lambda line: (ORDER.index(line["when"]), line["file"].count("/"), line["file"], line["line"] or 0))
