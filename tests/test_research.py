# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""The research collection is consistent, and research.py catches what must not happen to it."""
import contextlib
import importlib.util
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
FOLDER = REPO / "research"
spec = importlib.util.spec_from_file_location("research_collection", str(FOLDER / "research.py"))
research = importlib.util.module_from_spec(spec)
spec.loader.exec_module(research)

LATER = "2099-01-31"
FIRST = "2026-12-31"


class ThisCollection(unittest.TestCase):
    def test_it_is_consistent_and_its_pages_are_up_to_date(self):
        result = subprocess.run([sys.executable, "-I", str(FOLDER / "research.py"), "check"], capture_output=True, text=True)
        self.assertEqual((result.returncode, result.stderr), (0, ""))

    def test_its_text_holds_no_attack(self):
        """Titles of papers may look like one, but nothing else, and nothing above low."""
        result = subprocess.run([sys.executable, "-I", str(REPO / "shallnotparse.py"), str(FOLDER), "--all", "--json"],
                                capture_output=True, text=True)
        findings = json.loads(result.stdout)["findings"]
        titles = " ".join(research.plain(entry["fields"]["title"]) for entry in research.load_bib(FOLDER / "sources.bib"))
        self.assertEqual([f for f in findings if f["severity"] not in ("low", "info") or f["evidence"] not in titles], [])

    def test_the_pages_show_no_latex(self):
        for name in ("sources.md", "tools.md"):
            self.assertNotRegex((FOLDER / name).read_text(encoding="utf-8"), r"\\[%&_#$]")

    def test_the_checks_it_names_exist(self):
        for entry in research.load_bib(FOLDER / "sources.bib"):
            for name in re.findall(r"\w+\.py\b", research.plain(entry["fields"]["used"])):
                with self.subTest(entry=entry["id"], check=name):
                    self.assertTrue((REPO / "shallnotparse" / "checks" / name).is_file())


class Copy(unittest.TestCase):
    """Each test changes a copy of the collection."""

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name) / "research"
        shutil.copytree(str(FOLDER), str(self.folder), ignore=shutil.ignore_patterns("__pycache__"))
        (self.folder / "chads-ranks.csv").write_text("list,id,rank,note,date\n", encoding="utf-8")
        # New sources may wait for the monthly ranking. Mark them here, so that a test can rank the copy.
        marked = (self.folder / "marks.csv").read_text(encoding="utf-8")
        marks = " ".join("%s=1" % name for name in ("evidence", "method", "independence", "relevance", "reproducibility"))
        for entry in research.load_bib(self.folder / "sources.bib"):
            if "\nsources,%s," % entry["id"] not in marked:
                with open(str(self.folder / "marks.csv"), "a", encoding="utf-8") as handle:
                    handle.write("sources,%s,%s,Only for this test\n" % (entry["id"], marks))
        self.works("build")

    def run_it(self, *arguments):
        """The exit code and what it wrote."""
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            code = research.main(list(arguments), self.folder)
        return code, output.getvalue()

    def fails(self, *arguments, because):
        code, output = self.run_it(*arguments)
        self.assertEqual(code, 1, output)
        self.assertIn(because, output)

    def works(self, *arguments):
        code, output = self.run_it(*arguments)
        self.assertEqual(code, 0, output)

    def edit(self, name, old, new):
        text = (self.folder / name).read_text(encoding="utf-8")
        self.assertIn(old, text)
        (self.folder / name).write_text(text.replace(old, new, 1), encoding="utf-8")

    def add(self, name, text):
        with (self.folder / name).open("a", encoding="utf-8") as handle:
            handle.write(text)

    def set_marks(self, key, marks, reason=None):
        """New marks for a source. The reason stays as it was unless one is given."""
        path = self.folder / "marks.csv"
        text, count = re.subn("^sources,%s,[^,]*,(.*)$" % key, lambda line: "sources,%s,%s,%s" % (key, marks, reason or line[1]),
                              path.read_text(encoding="utf-8"), flags=re.M)
        self.assertEqual(count, 1)
        path.write_text(text, encoding="utf-8")

    def add_example(self):
        """The example entry of the README, so that it stays right."""
        text = (self.folder / "README.md").read_text(encoding="utf-8")
        block = re.search(r"```bibtex\n(.*?)```", text, re.S)[1]
        block = re.sub("^ {3}", "", block, flags=re.M).replace("added = {2027-01-06}", "added = {2099-01-06}")
        self.add("sources.bib", "\n" + block)
        self.add("groups.csv", "Some University,university or research institute\nSome Company,company\n")
        return re.search(r"`(sources,lastname2027word,[^`]+)`", text)[1]


class History(Copy):
    def test_an_old_ranking_is_never_changed(self):
        before = {path.name: path.read_bytes() for path in (self.folder / "history").glob("*.csv")}
        self.works("rank", LATER)
        self.works("check")
        after = {path.name: path.read_bytes() for path in (self.folder / "history").glob("*.csv")}
        self.assertEqual(set(after) - set(before), {LATER + ".csv"})
        self.assertEqual({name: after[name] for name in before}, before)

    def test_a_changed_ranking_is_found(self):
        self.edit("history/%s.csv" % FIRST, ",1,100,", ",2,100,")
        self.fails("check", because="Old rankings are never rewritten")

    def test_a_removed_ranking_is_found(self):
        (self.folder / "history" / (FIRST + ".csv")).unlink()
        self.fails("check", because="must list every ranking once")

    def test_a_ranking_needs_a_later_date(self):
        for date in (FIRST, "2020-01-31", "2099-02-31", "tomorrow"):
            with self.subTest(date=date):
                self.fails("rank", date, because="later than the last ranking")

    def test_a_changed_mark_needs_a_new_reason(self):
        low = "evidence=1 method=0 independence=0 relevance=0 reproducibility=0"
        self.set_marks("greshake2023not", low)
        self.fails("rank", LATER, because="greshake2023not: the marks changed, so say why")
        self.assertFalse((self.folder / "history" / (LATER + ".csv")).exists())
        self.set_marks("greshake2023not", low, "Lower because of a test")
        self.works("rank", LATER)
        rows = research.Collection(self.folder).last()[1]["sources"]
        self.assertRegex(rows["greshake2023not"]["change"], r"^score \d+ to 6, rank \d+ to \d+$")

    def test_a_ranked_entry_stays(self):
        text = (self.folder / "sources.bib").read_text(encoding="utf-8")
        text = re.sub(r"@\w+\{perez2022ignore,\n.*?\n\}\n", "", text, flags=re.S)
        (self.folder / "sources.bib").write_text(text, encoding="utf-8")
        marks = (self.folder / "marks.csv").read_text(encoding="utf-8")
        (self.folder / "marks.csv").write_text(re.sub("sources,perez2022ignore,.*\n", "", marks), encoding="utf-8")
        self.fails("check", because="perez2022ignore was ranked before, so it stays")


class Chad(Copy):
    ROWS = "sources,greshake2023not,1,The one to read first,2027-01-15\npeople,Kai Greshake,2,,2027-01-15\n"

    def test_a_rank_of_chads_wins_and_is_kept(self):
        self.add("chads-ranks.csv", self.ROWS)
        before = (self.folder / "chads-ranks.csv").read_bytes()
        self.works("rank", LATER)
        self.assertEqual((self.folder / "chads-ranks.csv").read_bytes(), before)
        collection = research.Collection(self.folder)
        self.assertEqual(research.ranked(collection, "sources")[0][:2], ("greshake2023not", "**1** (Chad)"))
        self.assertEqual(research.ranked(collection, "people")[1][:2], ("Kai Greshake", "**2** (Chad)"))
        row = collection.last()[1]["sources"]["greshake2023not"]
        self.assertEqual(row["chads_rank"], "1")
        self.assertNotEqual(row["rank"], "1")  # ours is kept beside it
        page = (self.folder / "sources.md").read_text(encoding="utf-8")
        self.assertRegex(page, r"\*\*Rank:\*\* \*\*1, set by Chad\.\*\* Ours: \d+ of \d+ \(score \d+\)\. Chad's note: The one to read first")

    def test_chads_rank_leads_on_every_page(self):
        for name, key, page in (("sources", "greshake2023not", "sources.md"), ("tools", "guarddog", "tools.md"), ("isolation", "gvisor", "isolation.md")):
            with self.subTest(list=name):
                self.add("chads-ranks.csv", "%s,%s,1,,2027-01-15\n" % (name, key))
                self.works("build")
                entry = (self.folder / page).read_text(encoding="utf-8").partition("### %s\n" % key)[2].partition("\n###")[0]
                self.assertRegex(entry, r"Rank:(\*\*)? \*\*1, set by Chad\.\*\*")
                table = (self.folder / "rankings.md").read_text(encoding="utf-8")
                self.assertRegex(table, r"\| \*\*1\*\* \(Chad\) \| \d+ \| \[%s\]" % key)

    def test_chad_can_rank_an_entry_before_we_do(self):
        self.add_example()
        self.add("chads-ranks.csv", "sources,lastname2027word,1,,2099-01-15\n")
        self.works("build")
        self.assertIn("**1, set by Chad.** Ours: not ranked yet", (self.folder / "sources.md").read_text(encoding="utf-8"))
        self.assertRegex((self.folder / "rankings.md").read_text(encoding="utf-8"), r"\| \*\*1\*\* \(Chad\) \|  \| \[lastname2027word\]")

    def test_a_mistake_in_a_rank_is_found(self):
        self.add("chads-ranks.csv", "sources,no-such-source,1,,2027-01-15\nsources,greshake2023not,first,,2027-01-15\n")
        self.fails("check", because="sources no-such-source is not in the collection")
        self.fails("check", because="greshake2023not: rank must be a number")


class Entries(Copy):
    def test_the_example_in_the_readme_works(self):
        marks = self.add_example()
        self.works("build")
        self.assertIn("not ranked yet", (self.folder / "sources.md").read_text(encoding="utf-8"))
        self.assertRegex((self.folder / "rankings.md").read_text(encoding="utf-8"), r"Not ranked yet: [^\n]*\[lastname2027word\]")
        self.fails("rank", LATER, because="no marks in marks.csv yet: lastname2027word")
        self.add("marks.csv", marks + "\n")
        self.works("rank", LATER)
        self.assertEqual(research.Collection(self.folder).last()[1]["sources"]["lastname2027word"]["change"], "new")

    def test_mistakes_are_found(self):
        mistakes = (
            ("urldate = {2027-01-06},", "", "urldate is missing"),
            ("kind = {preprint}", "kind = {paper}", "kind must be one of"),
            ("kind = {preprint}", "kind = {vendor-report}", "say in interest"),
            ("kind = {preprint}", "kind = {peer-reviewed}", "needs booktitle or journal"),
            ("status = {current}", "status = {retracted}", "say in remark what happened"),
            ("version = {v1}", "version = {1}", "give the arXiv version"),
            ("limits = {", "limitations = {", "unknown field limitations"),
            ("limits = {", "limits = {Ask first" + "@" + "example.org. ", "holds an email address"),
            ("limits = {", "limits = {See [@nobody2027]. ", "cites nobody2027"),
            ("limits = {", "limits = {Only 5% of cases. ", "limits: LaTeX can't print % as it stands"),
            ("limits = {", "limits = {In a_file. ", "limits: LaTeX can't print _ as it stands"),
            ("Second Author: ", "Another Author: ", "is not an author"),
            ("Some Company}", "New Company}", "groups.csv: New Company is missing"),
            ("https://arxiv.org/abs/2701.01234", "https://arxiv.org/abs/2302.12173", "url and eprint differ"),
        )
        self.add_example()
        original = (self.folder / "sources.bib").read_text(encoding="utf-8")
        start = original.index("@article{lastname2027word")
        for old, new, fault in mistakes:
            with self.subTest(fault=fault):
                self.assertIn(old, original[start:])
                changed = original[:start] + "\n".join(
                    line for line in original[start:].replace(old, new, 1).split("\n") if line.strip() or not line)
                (self.folder / "sources.bib").write_text(changed, encoding="utf-8")
                self.fails("check", because=fault)

    def test_a_retracted_source_loses_its_evidence_mark(self):
        marks = self.add_example()
        self.add("marks.csv", marks + "\n")
        self.edit("sources.bib", "added = {2099-01-06},\n  status = {current},", "added = {2099-01-06},\n  status = {retracted},\n  remark = {Withdrawn},")
        self.fails("build", because="lastname2027word is retracted, so its evidence mark must be 0")
        self.edit("marks.csv", marks, marks.replace("evidence=3", "evidence=0"))
        self.works("build")
        self.assertIn("> **Status: retracted.** Withdrawn", (self.folder / "sources.md").read_text(encoding="utf-8"))

    def test_a_comment_that_bibtex_would_read_is_found(self):
        self.add("tools.bib", "\n% Uses " + "@" + "software for tools\n")
        self.fails("check", because="a % comment without an at sign")

    def test_an_edited_page_is_found(self):
        self.add("sources.md", "An edit by hand\n")
        self.fails("check", because="sources.md is out of date")

    def test_bad_marks_are_found(self):
        self.set_marks("greshake2023not", "evidence=5 method=0 independence=0 relevance=0 reproducibility=0")
        self.fails("check", because="greshake2023not marks go from 0 to 4")


class Ranks(unittest.TestCase):
    def test_weights_add_up(self):
        for name, criteria in research.CRITERIA.items():
            self.assertEqual(sum(weight for weight, _ in criteria.values()), 100, name)
            self.assertEqual(research.score(name, dict.fromkeys(criteria, 4)), 100)

    def test_equal_scores_share_a_rank(self):
        self.assertEqual(research.places({"a": 90, "b": 80, "c": 90, "d": 70}), {"a": 1, "c": 1, "b": 3, "d": 4})


if __name__ == "__main__":
    unittest.main()
