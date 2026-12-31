# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""The sandboxes of .devcontainer, with real containers. Skipped unless SHALLNOTPARSE_SANDBOX=1 is set."""
import os
import re
import shutil
import subprocess
import tempfile
import time
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SANDBOX = os.path.join(ROOT, ".devcontainer", "sandbox")
COMPOSE = ["docker", "compose", "--file", os.path.join(ROOT, ".devcontainer", "compose.yaml")]
PROJECT = "shallnotparse-test"  # so that your own clone and sign-in in the sandbox stay as they are
KEY = "sk-ant-not-a-real-key-0123456789"


def run(*command, **options):
    return subprocess.run(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          universal_newlines=True, timeout=900, **options)


def git(*args):
    return run("git", "-C", ROOT, *args).stdout


@unittest.skipUnless(os.environ.get("SHALLNOTPARSE_SANDBOX"), "needs Docker, a network and a few minutes")
class SandboxTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.environ["COMPOSE_PROJECT_NAME"] = PROJECT
        cls.temp = tempfile.mkdtemp()
        cls.keys = os.path.join(cls.temp, "keys.env")
        cls.repo = os.path.join(cls.temp, "repo")
        os.mkdir(cls.repo)
        with open(cls.keys, "w", encoding="utf-8") as handle:
            handle.write("ANTHROPIC_API_KEY=%s\n" % KEY)
        with open(os.path.join(cls.repo, "README.md"), "w", encoding="utf-8") as handle:
            handle.write("# Paint mixer\n\nMixes paint colors.\n")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.temp)
        run(*COMPOSE, "down", "--volumes", "--rmi", "local")
        del os.environ["COMPOSE_PROJECT_NAME"]

    def sandbox(self, *args, code=0, **env):
        done = run(SANDBOX, *args, env={**os.environ, **env})
        self.assertEqual(done.returncode, code, done.stdout)
        return done.stdout

    def test_nothing_gets_out_of_any_sandbox(self):
        out = self.sandbox("check")
        self.assertEqual(out.count("All limits hold."), 5, out)
        self.assertEqual(out.count("ok   api.anthropic.com can be reached"), 2, out)
        self.assertEqual(out.count("ok   inside a connection to api.anthropic.com, the proxy refuses a request for example.com\n"), 2, out)
        print("\n" + out)

    def test_the_check_notices_an_ordinary_container(self):
        # Without this, "blocked" could also mean that this machine has no network at all.
        self.sandbox("shell", "true")
        out = run("docker", "run", "--rm", "--user", "0", "--entrypoint", "sandbox-check", PROJECT + "-dev").stdout
        for problem in ("connect to 1.1.1.1 port 443: POSSIBLE", "look up example.com: POSSIBLE", "write to /etc: POSSIBLE",
                        "user 0 is not root", "no capabilities", "programs can't gain rights"):
            self.assertRegex(out, "FAIL " + re.escape(problem))

    def test_work_in_the_clone_reaches_this_computer_only_as_commits(self):
        def state():
            return (git("status", "--porcelain", "--ignored", "--untracked-files=all"), git("config", "--local", "--list"),
                    sorted(os.listdir(os.path.join(ROOT, ".git", "hooks"))), git("for-each-ref", "refs/heads", "refs/tags"))
        before = state()
        fetched = git("rev-parse", "--quiet", "--verify", "refs/remotes/sandbox/latest").strip()
        self.addCleanup(git, "update-ref", *(["refs/remotes/sandbox/latest", fetched] if fetched else ["-d", "refs/remotes/sandbox/latest"]))
        name = "sandbox-test-%d" % os.getpid()
        self.sandbox("shell", "sh", "-c", """set -e
            printf '#!/bin/sh\\ntouch /tmp/ran\\n' > .git/hooks/post-checkout && chmod +x .git/hooks/post-checkout
            git config core.fsmonitor 'touch /tmp/ran'
            mkdir -p .vscode shallnotparse/__pycache__ && echo {} > .vscode/tasks.json && echo x > shallnotparse/__pycache__/x.pyc
            git checkout --quiet --detach && echo %s > %s && git add %s
            git -c core.fsmonitor= commit --quiet --message %s
            for path in /source/.git/config /source/.git/hooks/x /source/.git/HEAD; do
                if (echo x >> $path) 2>/dev/null; then echo "wrote $path"; exit 9; fi
            done""" % ((name,) * 4))
        self.assertEqual(state(), before)
        out = self.sandbox("fetch")
        self.assertIn("changes without a commit stay behind", out)
        self.assertEqual(state(), before)
        self.assertEqual(git("show", "sandbox/latest:" + name).strip(), name)
        self.assertNotIn(".vscode", git("ls-tree", "-r", "--name-only", "sandbox/latest"))

    def test_scan(self):
        self.assertIn("Grade:  A", self.sandbox("scan", self.repo))
        self.assertEqual(os.listdir(self.repo), ["README.md"])
        self.assertIn("holds your home folder", self.sandbox("scan", os.path.expanduser("~"), code=3))
        self.sandbox("scan", os.path.join(self.repo, "missing"), code=3)

    def test_only_ai_review_gets_the_keys(self):
        env = {"SANDBOX_KEYS": self.keys, "SANDBOX_REPO": self.repo}
        for service in ("dev", "test", "scan", "claude", "ai-review"):
            out = run(*COMPOSE, "run", "--rm", "--no-deps", "--entrypoint", "env", service, env={**os.environ, **env}).stdout
            self.assertIn("PATH=/opt/venv/bin", out)
            self.assertEqual(KEY in out, service == "ai-review", service)

    def test_ai_review_reaches_the_provider(self):
        out = self.sandbox("ai-review", self.repo, "--plan", SANDBOX_KEYS=self.keys)
        self.assertIn("Nothing was sent.", out)
        out = self.sandbox("ai-review", self.repo, "--yes", "--reviewers", "claude", code=4, SANDBOX_KEYS=self.keys)
        self.assertIn("HTTP 401", out)  # Anthropic answered, and refused the made-up key

    def test_claude_starts(self):
        self.assertRegex(self.sandbox("claude", "--version"), r"\d+\.\d+\.\d+ \(Claude Code\)")

    @unittest.skipUnless(shutil.which("tcpdump") and shutil.which("sudo"), "needs tcpdump and sudo")
    def test_no_lookup_leaves_this_computer(self):
        # Docker answers lookups for its containers, and older versions passed them on even from a closed network.
        self.sandbox("shell", "true")
        capture = subprocess.Popen(["sudo", "-n", "tcpdump", "-l", "-n", "-i", "any", "port", "53"],  # noqa: S607
                                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
        time.sleep(3)
        look_up = "import socket\ntry: socket.getaddrinfo('%s.example.com', 443)\nexcept OSError: pass"
        run("docker", "run", "--rm", "--entrypoint", "python", PROJECT + "-dev", "-c", look_up % "ordinary-container")
        for service in ("dev", "claude", "ai-review"):
            run(*COMPOSE, "run", "--rm", "--entrypoint", "python", service, "-c", look_up % ("sandbox-" + service),
                env={**os.environ, "SANDBOX_REPO": self.repo})
        run(*COMPOSE, "rm", "--stop", "--force")
        time.sleep(2)
        run("sudo", "-n", "pkill", "tcpdump")
        seen = capture.communicate(timeout=30)[0]
        self.assertIn("ordinary-container.example.com", seen)
        self.assertNotIn("sandbox-", seen)


if __name__ == "__main__":
    unittest.main()
