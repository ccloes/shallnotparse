# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""The map of how a repo runs code: its checks catch mistakes, and its samples can be tried again."""
import contextlib
import importlib.util
import io
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

FOLDER = Path(__file__).resolve().parent.parent / "research"


def load(name):
    spec = importlib.util.spec_from_file_location("map_" + name, str(FOLDER / (name + ".py")))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


research, trying = load("research"), load("try_execution")


class Mistakes(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name) / "research"
        shutil.copytree(str(FOLDER), str(self.folder), ignore=shutil.ignore_patterns("__pycache__"))

    def faults(self, change):
        """What the check says after a change to the map."""
        path = self.folder / "execution" / "build_tools.json"
        original = path.read_text(encoding="utf-8")
        data = json.loads(original)
        change(data, next(way for way in data["ways"] if way["id"] == "make"))
        path.write_text(json.dumps(data), encoding="utf-8")
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            code = research.main(["build"], self.folder)
        path.write_text(original, encoding="utf-8")
        return output.getvalue() if code else ""

    def test_mistakes_are_found(self):
        for fault, change in (
            ("build_tools.json: make has a missing or unknown part: off", lambda data, way: way.pop("off")),
            ("make needs these words in when", lambda data, way: way.update(when=["build", "open"])),
            ("make needs these words in when", lambda data, way: way.update(when=["sometimes"])),
            ("make needs one of these as gate", lambda data, way: way.update(gate="maybe")),
            ("make cites nobody2027", lambda data, way: way.update(cites=["nobody2027"])),
            ("make needs both or neither", lambda data, way: way.update(tested="")),
            ("make has a sample that never makes the file", lambda data, way: way["sample"].update(files={"Makefile": "all:\n"}, ran=["make"])),
            ("make is used twice as an id", lambda data, way: data["ways"].append(way)),
            ("build_tools.json needs a title", lambda data, way: data.pop("title")),
            ("surprises name make, which is not a way", lambda data, way: way.update(id="gmake")),
            ("manuals.bib: nothing cites gnu2027execution", lambda data, way: way.update(cites=["gnu2027makefiles", "bashcompletion2027make"])),
        ):
            with self.subTest(fault=fault):
                self.assertIn(fault, self.faults(change))

    def test_a_new_language_is_one_new_file(self):
        way = json.loads((self.folder / "execution" / "zig.json").read_text(encoding="utf-8"))["ways"][0]
        text = json.dumps({"title": "A new language", "ways": [{**way, "id": "new-language"}]})
        (self.folder / "execution" / "new.json").write_text(text, encoding="utf-8")
        self.assertEqual(self.faults(lambda data, way: None), "")
        page = (self.folder / "execution.md").read_text(encoding="utf-8")
        self.assertIn("[A new language](#a-new-language)", page)
        self.assertIn("### new-language\n", page)

    def test_no_change_is_no_fault(self):
        self.assertEqual(self.faults(lambda data, way: None), "")


class Safety(unittest.TestCase):
    """The rules under "Stay safe" in research/README.md, as far as a program can check them."""
    def setUp(self):
        Mistakes.setUp(self)

    def faults(self, name, change):
        path = self.folder / name
        original = path.read_text(encoding="utf-8")
        changed = change(original if path.suffix == ".bib" else json.loads(original))
        path.write_text(changed if path.suffix == ".bib" else json.dumps(changed), encoding="utf-8")
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            code = research.main(["build"], self.folder)
        path.write_text(original, encoding="utf-8")
        return output.getvalue() if code else ""

    def test_a_case_holds_nothing_to_attack_with(self):
        # Each of these is made up. None is from a real attack.
        for fault, text in (
            ("holds code or a command", "It ran `npm run x -- y`."),
            ("holds a command that downloads", "It used wget for the next step."),
            ("holds a command that downloads", "It sent the page | sh."),
            ("holds an address made harmless", "It asked example[.]invalid for more."),
            ("holds an address made harmless", "It asked hxxps, then a name."),
            ("holds an IP address", "It asked 192.0.2.7 for more."),
            ("holds a fingerprint", "The file was %s." % ("0a" * 32)),
            ("holds a long block of encoded text", "It held %s." % ("QUJD" * 20)),
            ("holds an address. Cite", "It is at https://example.invalid/x."),
            ("is longer than 400", "It did this. " * 40),
        ):
            for part in ("did", "stops"):
                with self.subTest(fault=fault, part=part):
                    self.assertIn("2024-xz.json: %s %s" % (part, fault), self.faults("cases/2024-xz.json", lambda case, part=part, text=text: {**case, part: text}))

    def test_a_case_is_complete(self):
        for fault, change in (
            ("missing, empty or unknown part", lambda case: {**case, "unsure": ""}),
            ("missing, empty or unknown part", lambda case: {**case, "payload": "x"}),
            ("names nothing, which is not a way in the map", lambda case: {**case, "ways": ["nothing"]}),
            ("cites nobody2024", lambda case: {**case, "cites": ["nobody2024"]}),
            ("nothing cites freund2024backdoor", lambda case: {**case, "cites": ["greshake2023not"]}),
            ("the name must be the year", lambda case: {**case, "date": "2023-01-01"}),
        ):
            with self.subTest(fault=fault):
                self.assertIn(fault, self.faults("cases/2024-xz.json", change))

    def test_a_report_is_linked_and_not_a_program(self):
        good = "https://openwall.com/lists/oss-security/2024/03/29/4"
        for url in ("https://raw.githubusercontent.com/x/y/main/z", "https://github.com/x/y/releases/download/1/z", "https://example.invalid/x.tgz", "https://gist.github.com/x/y"):
            with self.subTest(url=url):
                self.assertIn("links to a file or a place for files", self.faults("reports.bib", lambda text, url=url: text.replace(good, url)))
        self.assertIn("holds an IP address", self.faults("reports.bib", lambda text: text.replace("remark = {The first report,", "remark = {192.0.2.7 was asked. The first report,")))

    def test_a_sample_only_makes_its_file(self):
        for fault, line in (("uses the network", "curl example.invalid"), ("more rights", "sudo true"), ("keys are kept", "cat ~/.ssh/config"), ("encoded text", "base64 -d x")):
            def change(data, line=line):
                next(way for way in data["ways"] if way["id"] == "make")["sample"]["files"]["Makefile"] += "x:\n\t%s\n" % line
                return data
            with self.subTest(fault=fault):
                self.assertIn("make has a sample with", self.faults("execution/build_tools.json", change))
                self.assertIn(fault, self.faults("execution/build_tools.json", change))

    def test_the_map_links_to_its_cases(self):
        self.assertEqual(self.faults("cases/2024-xz.json", lambda case: case), "")
        page = (self.folder / "execution.md").read_text(encoding="utf-8")
        self.assertIn("- **Used in real attacks:** [The backdoor in xz](cases.md#2024-xz)", page)


class Samples(unittest.TestCase):
    def test_a_sample_runs_as_the_map_says(self):
        """This one needs only Python and Bash, so it runs everywhere."""
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = trying.main(["python-path"])
        self.assertEqual(code, 0, output.getvalue())
        self.assertRegex(output.getvalue(), r"5 commands: 5 as the map says, 0 different, 0 skipped")

    def test_a_difference_is_reported(self):
        way = {"id": "x", "sample": {"files": {"a": ""}, "needs": ["bash"], "ran": ["true"], "did_not": ["echo > @RAN@"]}}
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual([(row[1], row[2]) for row in trying.try_way(way, Path(folder))], [(True, False), (False, True)])

    def test_a_missing_tool_is_skipped(self):
        sample = {"files": {}, "needs": ["no-such-tool"], "ran": [], "setup": []}
        self.assertEqual(trying.missing(sample, "cd x; no-such-tool --version"), "no-such-tool")
        self.assertIsNone(trying.missing(sample, "true"))
        for need, command, lacking in (("python3 3", "python3 x.py", False), ("python3 99", "python3 x.py", True), ("python3 99", "true", False),
                                       ("/no/such/file", ". /no/such/file", True), (sys.executable, ". " + sys.executable, False)):
            with self.subTest(need, command=command):
                self.assertEqual(trying.missing({**sample, "needs": [need]}, command), need if lacking else None)

    def test_samples_stay_harmless(self):
        """None names another site, downloads by itself or asks for more rights. A package manager may still fetch a package."""
        for way in research.Collection(FOLDER).ways():
            text = json.dumps(way["sample"] or "")
            with self.subTest(way=way["id"]):
                self.assertNotRegex(text, r"\b(curl|wget|nc|ssh|sudo)\b")
                self.assertEqual(set(re.findall(r"https?://([^/\"'\\:]+)", text)) - {"127.0.0.1", "example.invalid"}, set())


if __name__ == "__main__":
    unittest.main()
