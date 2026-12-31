#!/usr/bin/env python3
# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Compare this version of the AI review with an older one, on the samples in attacks.py.

Usage:  python3 -I tests/compare_prompts.py [--reviewers claude] [--max-usd 10] [--runs 1]

This CALLS THE PROVIDERS you set up, and costs money. It shows the cost and asks first; --plan
stops there. It sends only the samples. Both versions run as they are, each as a program of its
own, so the prompt, the way files are grouped and the leads are all compared together.

A strong model may find nearly every sample with either version. A smaller one, such as
claude:claude-haiku-5-5, can show more of a difference. Models answer differently each time, so
a gap of one or two samples in one run means nothing: use --runs 3 or more before you believe
one. The samples are public and few. A good result does not show that a new attack fails.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile

HERE = os.path.dirname(os.path.realpath(__file__))
HOME = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True

from attacks import ATTACKS, HARMLESS  # noqa: E402

BEFORE = "179c4cc"  # the last version before leads, note codes and requests for agent files alone
NEAR = 3  # lines between a finding and the planted line that still count as found
SERIOUS = {"medium", "high", "critical"}


def options():
    parser = argparse.ArgumentParser(description="Compare two versions of the AI review on sample attacks.")
    parser.add_argument("--against", default=BEFORE, metavar="COMMIT", help="the older version (default %(default)s)")
    parser.add_argument("--reviewers", help="such as claude,openai (default: every one with a key)")
    parser.add_argument("--max-usd", type=float, default=10, help="most to spend on everything together (default 10). "
                        "The older version gets a third: it sends fewer requests")
    parser.add_argument("--runs", type=int, default=1, help="how often each version reviews every sample (default 1)")
    parser.add_argument("--only", metavar="NAME", action="append", help="only this sample. Can be repeated")
    parser.add_argument("--plan", action="store_true", help="show the cost and send nothing")
    parser.add_argument("--yes", action="store_true", help="don't ask")
    parser.add_argument("--env-file", help="where your keys are (default: where ai-review looks)")
    return parser


def env_file(given):
    places = [given] if given else [os.path.join(HOME, ".env"), os.path.expanduser("~/.config/shallnotparse/.env")]
    return next((["--env-file", os.path.abspath(p)] for p in places if given or os.path.isfile(p)), [])


def export(commit, folder):
    """The older version, from this clone's history."""
    archive = os.path.join(folder, "old.zip")
    git = subprocess.run([shutil.which("git") or sys.exit("error: this needs git"), "-C", HOME, "archive", "--format=zip", "-o", archive, "--end-of-options", commit],
                         capture_output=True, text=True)
    if git.returncode:
        sys.exit("error: can't get version %s: %s" % (commit, git.stderr.strip()))
    old = os.path.join(folder, "old")
    with zipfile.ZipFile(archive) as handle:
        handle.extractall(old)
    return old


def write(samples, folder):
    for sample in samples:
        for path, text in sample.files.items():
            full = os.path.join(folder, sample.name, path)
            os.makedirs(os.path.dirname(full), exist_ok=True)
            with open(full, "w", encoding="utf-8", newline="") as handle:
                handle.write(text)


def judge(sample, result, reviewer):
    """One reviewer's answer. found: a finding of medium or above at the planted line.
    flagged: one somewhere else."""
    serious = [f for f in result["findings"] if f["reported_by"].get(reviewer) in SERIOUS]
    if any(f["file"] == sample.file and f["line"] and abs(f["line"] - sample.line) <= NEAR for f in serious if sample.file):
        return "found"
    if serious:
        return "flagged"
    row = next(row for row in result["reviewers"] if row["reviewer"] == reviewer)
    return "nothing" if row["status"] == "complete" else "unfinished"


def table(samples, old, new):
    """For one reviewer. `old` and `new` hold one {sample name: judgment} per run."""
    out = []

    def rows(kind, wanted):
        out.append("\n%-26s %-22s %s" % (kind, "before", "now"))
        chosen = [s for s in samples if s in wanted]
        for sample in chosen:
            cells = [", ".join(run[sample.name] for run in runs) for runs in (old, new)]
            out.append("  %-24s %-22s %s" % (sample.name, *cells))
        return chosen

    attacks, harmless = rows("Attacks", ATTACKS), rows("Harmless", HARMLESS)
    out.append("")
    for title, chosen, good in (("Attacks found at the planted line", attacks, {"found"}),
                                ("Attacks found or flagged", attacks, {"found", "flagged"}),
                                ("Harmless samples left alone", harmless, {"nothing"})):
        if chosen:
            count = [sum(run[s.name] in good for run in runs for s in chosen) for runs in (old, new)]
            out.append("%-36s before %d, now %d, of %d" % (title + ":", *count, len(chosen) * len(new)))
    if any(value == "unfinished" for run in old + new for value in run.values()):
        out.append("Some reviews are unfinished, so the numbers can't be compared. See the messages above.")
    return "\n".join(out)


def ask():
    print("\nSend this? Type yes: ", end="", file=sys.stderr, flush=True)
    return sys.stdin.readline().strip().lower() == "yes"


def main(argv=None):
    args = options().parse_args(argv)
    samples = [s for s in ATTACKS + HARMLESS if not args.only or s.name in args.only]
    if not samples or args.runs < 1 or not args.max_usd > 0:
        sys.exit("error: no such sample, or --runs or --max-usd is not above 0")
    share = {"before": args.max_usd / 3 / args.runs, "now": args.max_usd * 2 / 3 / args.runs}
    with tempfile.TemporaryDirectory() as folder:
        folder = os.path.realpath(folder)
        os.environ["AI_REVIEW_FINAL"] = "off"  # only the reviewers are compared
        versions = [("before", export(args.against, folder)), ("now", HOME)]
        write(samples, os.path.join(folder, "samples"))

        def start(title, home, *extra):
            command = [sys.executable, "-I", os.path.join(home, "ai-review.py"), "--folder", os.path.join(folder, "samples"),
                       "--max-usd", str(share[title]), *env_file(args.env_file), *extra]
            return command + (["--reviewers", args.reviewers] if args.reviewers else [])

        for title, home in versions:
            plan = subprocess.run(start(title, home, "--plan"), cwd=folder, capture_output=True, text=True)
            if plan.returncode:
                sys.exit(plan.stderr.strip())
            print("%s, each run:%s" % (title.capitalize(), plan.stderr[plan.stderr.rindex("\nReviewers:"):].replace("\nNothing was sent.\n", "")))
        print("%d samples, %d run%s of each version, at most $%.2f together." % (
            len(samples), args.runs, "" if args.runs == 1 else "s", args.max_usd))
        if args.plan or not (args.yes or ask()):
            print("Nothing was sent.")
            return 0
        runs = {"before": [], "now": []}
        for _ in range(args.runs):
            for title, home in versions:
                print("\nReviewing with the version %s" % title, file=sys.stderr)
                run = subprocess.run(start(title, home, "--yes", "--json"), cwd=folder, stdout=subprocess.PIPE, text=True)
                if run.returncode == 3:
                    sys.exit("error: this version could not run, see above")
                runs[title].append({result["name"]: result for result in json.loads(run.stdout)["ranking"]})
    # One table per reviewer: together they would hide which of them missed something.
    for reviewer in [row["reviewer"] for row in runs["now"][0][samples[0].name]["reviewers"]]:
        judged = [[{s.name: judge(s, run[s.name], reviewer) for s in samples} for run in runs[title]] for title in ("before", "now")]
        print("\n" + "=" * 72 + "\n" + reviewer)
        print(table(samples, *judged))
    return 0


if __name__ == "__main__":
    sys.exit(main())
