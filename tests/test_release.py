# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""The version is the same everywhere, and .github/release.py refuses a wrong release.

The tags here are made in a copy of the repo in a temp folder, with keys made for the test."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(".github", "release.py")
FILES = [TOOL, "shallnotparse/__init__.py", "pyproject.toml", "uv.lock", "CHANGELOG.md"]
CODE = '__version__ = "%s"\n'
PROJECT = '[project]\nname = "shallnotparse"\nversion = "%s"\nrequires-python = ">=3.9"\n'
LOCK = 'version = 1\n\n[[package]]\nname = "ruff"\nversion = "9.9.9"\n\n[[package]]\nname = "shallnotparse"\nversion = "%s"\nsource = { editable = "." }\n'


def read(path, root=ROOT):
    with open(os.path.join(root, path), encoding="utf-8") as handle:
        return handle.read()


def run(*command, **kwargs):
    return subprocess.run(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          universal_newlines=True, timeout=60, **kwargs)


class ThisRepo(unittest.TestCase):
    def test_every_file_names_the_same_version(self):
        done = run(sys.executable, "-I", os.path.join(ROOT, TOOL), "check")
        self.assertEqual(done.returncode, 0, done.stderr)

    def test_both_commands_and_the_report_name_the_version(self):
        version = re.search('^__version__ = "(.*)"$', read("shallnotparse/__init__.py"), re.M).group(1)
        for name in "shallnotparse", "ai-review":
            done = run(sys.executable, "-I", os.path.join(ROOT, name + ".py"), "--version")
            self.assertEqual((done.returncode, done.stdout), (0, "%s %s\n" % (name, version)))
        with tempfile.TemporaryDirectory() as folder:
            with open(os.path.join(folder, "a.py"), "w") as handle:
                handle.write("print(1)\n")
            scan = [sys.executable, "-I", os.path.join(ROOT, "shallnotparse.py"), folder]
            self.assertIn("shallnotparse " + version, run(*scan).stdout)
            self.assertEqual(json.loads(run(*scan, "--json").stdout)["version"], version)

    def test_the_page_on_pypi_has_only_full_addresses(self):
        self.assertEqual(re.findall(r"\]\((?!https://)[^)]*\)|<img", read("docs/pypi.md")), [])


class Copy(unittest.TestCase):
    """A small repo with the same files, as it is before its first release."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.temp = os.path.realpath(temp.name)
        self.root = os.path.join(self.temp, "repo")
        for path in FILES:
            os.makedirs(os.path.join(self.root, os.path.dirname(path)), exist_ok=True)
        shutil.copy(os.path.join(ROOT, TOOL), os.path.join(self.root, TOOL))
        self.version("0.2.0.dev0", "## Unreleased\n\n- New [thing](docs/a.md)\n")

    def write(self, path, text):
        with open(os.path.join(self.root, path), "w", encoding="utf-8") as handle:
            handle.write(text)

    def version(self, version, log):
        for path, text in zip(FILES[1:4], (CODE, PROJECT, LOCK)):
            self.write(path, text % version)
        self.write("CHANGELOG.md", "# Changelog\n\n" + log)

    def tool(self, *args):
        return run(sys.executable, "-I", os.path.join(self.root, TOOL), *args)

    def accepts(self, *args):
        done = self.tool(*args)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout

    def refuses(self, why, *args):
        done = self.tool(*args)
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn(why, done.stderr)


class Versions(Copy):
    def test_from_one_release_to_the_next(self):
        self.accepts("check")
        self.accepts("prepare", "0.2.0")
        self.accepts("check")
        for path, text in zip(FILES[1:4], (CODE, PROJECT, LOCK)):
            self.assertEqual(read(path, self.root), text % "0.2.0")
        self.assertRegex(read("CHANGELOG.md", self.root), r"^# Changelog\n\n## 0\.2\.0 - \d{4}-\d\d-\d\d\n\n- New ")
        self.refuses("nothing has changed since 0.2.0", "prepare", "0.3.0")
        self.accepts("next")
        self.assertEqual(read("pyproject.toml", self.root), PROJECT % "0.2.1.dev0")
        self.assertRegex(read("CHANGELOG.md", self.root), r"^# Changelog\n\n## Unreleased\n\n## 0\.2\.0 - ")
        self.refuses("already unreleased", "next")
        self.refuses("lists no change", "prepare", "0.3.0")
        self.write("CHANGELOG.md", read("CHANGELOG.md", self.root).replace("Unreleased\n", "Unreleased\n\n- Another\n"))
        self.refuses("lower than", "prepare", "0.2.0")
        self.accepts("prepare", "0.10.0")

    def test_refuses_what_does_not_fit_together(self):
        self.refuses("name a version like", "prepare", "0.2")
        self.refuses("name a version like", "prepare", "v0.2.0")
        self.write("pyproject.toml", PROJECT % "0.3.0")
        self.refuses("different versions", "check")
        for version, log, why in [
                ("0.2.0", "## Unreleased\n\n- New\n", "must start with 0.2.0"),
                ("0.2.1.dev0", "## 0.2.0 - 2027-01-02\n\n- New\n", "must start with Unreleased"),
                ("0.2.0", "## 0.2.0 - 2027-01-02\n\n## 0.1.0 - 2027-01-01\n\n- Old\n", "says nothing about 0.2.0"),
                ("0.2.0", "## 0.2.0 - 2027-01-02\n\n- New\n\n## 0.3.0 - 2027-01-01\n\n- Old\n", "newest version to the oldest"),
                ("0.2.0", "## 0.2.0 - 2027-01-02\n\n- New\n\n## 0.2.0 - 2027-01-01\n\n- Old\n", "each once"),
                ("0.2.0.dev0", "## Unreleased\n\n- New\n\n## 0.2.0 - 2027-01-01\n\n- Old\n", "each once"),
                ("0.2.0", "## 0.2.0\n\n- New\n", 'should be "## Unreleased"'),
                ("0.2.0rc1", "## Unreleased\n\n- New\n", "not a version")]:
            with self.subTest(why=why, version=version):
                self.version(version, log)
                self.refuses(why, "check")

    def test_the_release_page(self):
        self.version("0.2.0", "## 0.2.0 - 2027-01-02\n\n- New [thing](docs/a.md), [site](https://example.com)\n\n## 0.1.0 - 2027-01-01\n\n- Old\n")
        page = self.accepts("notes")
        self.assertIn("- New [thing](https://github.com/ccloes/shallnotparse/blob/v0.2.0/docs/a.md), [site](https://example.com)\n", page)
        self.assertIn("uv tool install https://github.com/ccloes/shallnotparse/releases/download/v0.2.0/shallnotparse-0.2.0-py3-none-any.whl\n", page)
        self.assertNotIn("Old", page)


@unittest.skipUnless(shutil.which("git") and shutil.which("ssh-keygen"), "needs git and ssh-keygen")
class Tags(Copy):
    def setUp(self):
        super().setUp()
        self.version("0.2.0", "## 0.2.0 - 2027-01-02\n\n- New\n")
        self.env = dict({k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
                        HOME=self.temp, GIT_CONFIG_NOSYSTEM="1", XDG_CONFIG_HOME=self.temp)
        for name in "owner", "stranger":
            self.command("ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", name, "-f", os.path.join(self.temp, name))
        with open(os.path.join(self.temp, "signers"), "w") as handle:  # as release.yml writes it
            handle.write('owner namespaces="git" ' + read("owner.pub", self.temp))
        self.command("git", "init", "-q", "-b", "main", self.root)
        for name, value in {"user.name": "Test", "user.email": "test@example.invalid", "commit.gpgsign": "false", "gpg.format": "ssh",
                            "user.signingkey": os.path.join(self.temp, "owner"),
                            "gpg.ssh.allowedSignersFile": os.path.join(self.temp, "signers")}.items():
            self.git("config", name, value)
        self.commit()
        self.merged()

    def command(self, *command):
        done = run(*command, cwd=self.temp, env=self.env)
        self.assertEqual(done.returncode, 0, done.stderr)

    def git(self, *args):
        self.command("git", "-C", self.root, *args)

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", "Change")

    def merged(self):
        self.git("update-ref", "refs/remotes/origin/main", "main")

    def tool(self, *args):
        return run(sys.executable, "-I", os.path.join(self.root, TOOL), *args, env=self.env)

    def test_the_owners_tag_on_main(self):
        self.git("tag", "-s", "v0.2.0", "-m", "shallnotparse 0.2.0")
        self.accepts("check", "v0.2.0")
        self.commit()
        self.merged()
        self.refuses("not the commit that is checked out", "check", "v0.2.0")

    def test_a_tag_that_names_another_version(self):
        for tag in "v0.2.1", "0.2.0", "v0.2.0-1", "main":
            self.git("tag", "-s", tag, "-m", "x")
            self.refuses("but the code is version 0.2.0", "check", tag)

    def test_unreleased_code(self):
        self.version("0.2.0.dev0", "## Unreleased\n\n- New\n")
        self.commit()
        self.merged()
        self.git("tag", "-s", "v0.2.0.dev0", "-m", "x")
        self.refuses("but the code is version", "check", "v0.2.0.dev0")

    def test_a_tag_that_the_owner_did_not_sign(self):
        self.refuses("git rev-parse", "check", "v0.2.0")
        for options in ["--no-sign"], ["--no-sign", "-a", "-m", "x"], ["-u", os.path.join(self.temp, "stranger"), "-m", "x"]:
            with self.subTest(options):
                self.git("tag", "-f", *options, "v0.2.0")
                self.refuses("git verify-tag", "check", "v0.2.0")

    def test_code_that_was_not_merged(self):
        self.git("switch", "-q", "-c", "other")
        self.commit()
        self.git("tag", "-s", "v0.2.0", "-m", "x")
        self.refuses("not a commit of main", "check", "v0.2.0")
        self.git("switch", "-q", "main")
        self.git("merge", "-q", "--no-ff", "-m", "Merge", "other")
        self.merged()
        self.git("checkout", "-q", "v0.2.0")
        self.refuses("not a commit of main", "check", "v0.2.0")  # only the merge was ever main


if __name__ == "__main__":
    unittest.main()
