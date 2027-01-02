#!/usr/bin/env python3
# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Try the samples in execution/ again: which commands run code from a repo?

    python3 -I research/try_execution.py                    try all of them
    python3 -I research/try_execution.py rust yarn-path     try a language, or one way

Each sample is ours and does one harmless thing: it makes an empty file. Every command gets a fresh copy of it
in a temporary folder, with an empty home folder. The map says whether the file must be there afterwards.

Commands whose tool isn't installed, or is too old, are skipped. Some tools download what they need, such as Maven its plugins.
Needs Bash. This never touches another repo.
"""
import contextlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path

FOLDER = Path(__file__).resolve().parent / "execution"
SECONDS = 200  # for one command
DROP = re.compile(r"GIT_|CI$|npm_|VIRTUAL_ENV$|CLAUDE", re.I)  # settings from outside that would change the answer


def environment(home, shared, extra):
    env = {name: value for name, value in os.environ.items() if not DROP.match(name)}
    real = Path.home()
    env.setdefault("RUSTUP_HOME", str(real / ".rustup"))
    env.setdefault("CARGO_HOME", str(real / ".cargo"))
    env.update(HOME=str(home), GRADLE_USER_HOME=str(shared / "gradle"), NUGET_PACKAGES=str(shared / "nuget"),
               MAVEN_ARGS="-B -ntp -Dmaven.repo.local=%s" % (shared / "maven"), DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_NOLOGO="1")
    return {**env, **extra}


@contextlib.contextmanager
def temporary(prefix):
    """A temporary folder. What a tool still holds open may stay behind."""
    folder = Path(tempfile.mkdtemp(prefix=prefix)).resolve()
    try:
        yield folder
    finally:
        shutil.rmtree(str(folder), ignore_errors=True)


def attempt(sample, command, shared):
    """Run one command in a fresh copy of the sample. Returns (did the code run?, what was printed)."""
    with temporary("try-") as folder:
        repo, home, ran = folder / "repo", folder / "home", folder / "RAN"
        home.mkdir()
        fill = lambda text: text.replace("@RAN@", str(ran)).replace("@REPO@", str(repo))  # noqa: E731
        for name, text in sample["files"].items():
            path = repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(fill(text), encoding="utf-8")
        env = environment(home, shared, {name: fill(value) for name, value in sample.get("env", {}).items()})
        printed = ""
        for step in [*sample.get("setup", []), command]:
            ran.unlink(missing_ok=True)  # the set-up may run the code too
            try:
                result = subprocess.run(["bash", "-c", fill(step)], cwd=repo, env=env, stdin=subprocess.DEVNULL,
                                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=SECONDS)
                printed = result.stdout.decode("utf-8", "replace")
            except subprocess.TimeoutExpired:
                printed = "stopped after %d seconds" % SECONDS
        return ran.exists(), printed


def missing(sample, command):
    """The first thing that the command or the set-up needs and that isn't here, such as "yarn 2": that version or a newer one."""
    words = re.findall(r"[\w./-]+", " ".join([*sample.get("setup", []), command]))
    return next((need for need in sample["needs"] if need.split()[0] in words and not present(*need.split())), None)


@lru_cache(maxsize=None)
def present(tool, least="0"):
    """True if this file exists, or this tool is installed in that major version or a newer one."""
    if tool.startswith("/"):
        return os.path.exists(tool)
    if not shutil.which(tool):
        return False
    if least == "0":
        return True
    with temporary("try-version-") as folder:  # away from any repo, which could answer in the tool's place
        printed = subprocess.run([tool, "--version"], cwd=folder, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout
    version = re.search(rb"\d+", printed)
    return bool(version) and int(version.group()) >= int(least)


def try_way(way, shared):
    """[(command, expected, seen or None if skipped, what was printed or what is missing)]"""
    sample, rows = way["sample"], []
    for expected, commands in ((True, sample["ran"]), (False, sample.get("did_not", []))):
        for command in commands:
            lacking = missing(sample, command)
            rows.append((command, expected, None, lacking) if lacking else (command, expected, *attempt(sample, command, shared)))
    return rows


def main(wanted):
    languages = {path.stem: json.loads(path.read_text(encoding="utf-8"))["ways"] for path in sorted(FOLDER.glob("[!_]*.json"))}
    wanted = [way for name in wanted for way in ([way["id"] for way in languages[name] if way["sample"]] if name in languages else [name])]
    ways = [way for members in languages.values() for way in members if way["sample"]]
    unknown = set(wanted) - {way["id"] for way in ways}
    if unknown:
        print("no sample for: %s" % ", ".join(sorted(unknown)), file=sys.stderr)
        return 2
    different = skipped = count = 0
    with temporary("try-shared-") as shared, ThreadPoolExecutor(4) as pool:
        chosen = [way for way in ways if not wanted or way["id"] in wanted]
        for way, rows in zip(chosen, pool.map(lambda way: try_way(way, shared), chosen)):
            print("\n%s" % way["id"])
            for command, expected, seen, printed in rows:
                count += 1
                skipped += seen is None
                wrong = seen is not None and seen != expected
                different += wrong
                print("  %-12s %s%s" % ("skipped" if seen is None else "ran" if seen else "didn't run", command,
                                       ", because %s isn't installed" % printed if seen is None else ""))
                if wrong:
                    print("  DIFFERENT: the map says that it %s. It printed: %s" % ("runs" if expected else "doesn't run", printed[-400:].strip()))
    print("\n%d commands: %d as the map says, %d different, %d skipped" % (count, count - different - skipped, different, skipped))
    return 1 if different else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
