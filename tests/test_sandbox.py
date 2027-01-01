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
# Two sites on one server, as at the big hosting companies. The server goes by the Host in the request.
SHARED_SERVER = """
import http.server, json, ssl
class Site(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps(self.headers.get_all("Host")).encode()
        self.send_response(200); self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)
server = http.server.ThreadingHTTPServer(("", 443), Site)
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain("/site.pem")
server.socket = context.wrap_socket(server.socket, server_side=True)
server.serve_forever()
"""
SHARED_SERVER_COMPOSE = """
services:
  ai-review-proxy:
    networks: {shared: {}}
    extra_hosts: ["allowed.example:203.0.113.10", "untrusted.example:203.0.113.11"]
    volumes:
      - {type: bind, source: ./allowed.txt, target: /etc/squid/allowed.txt, read_only: true}
      - {type: bind, source: ./site.crt, target: /etc/ssl/certs/ca-certificates.crt, read_only: true}
    depends_on: [allowed, untrusted]
  allowed: &site
    image: shallnotparse-test-dev
    command: ["python", "/server.py"]
    networks: {shared: {ipv4_address: 203.0.113.10}}
    volumes: ["./server.py:/server.py:ro", "./site.pem:/site.pem:ro"]
  untrusted:
    <<: *site
    networks: {shared: {ipv4_address: 203.0.113.11}}
    volumes: ["./server.py:/server.py:ro", "./untrusted.pem:/site.pem:ro"]
networks:
  shared: {ipam: {config: [{subnet: 203.0.113.0/24}]}}
"""
ASK_SHARED_SERVER = """
import http.client, ssl, sys
site, hosts = sys.argv[1], sys.argv[2:]
context = ssl.create_default_context()
context.check_hostname = False  # to read Squid's error pages too, whose certificates are less complete
context.verify_flags &= ~ssl.VERIFY_X509_STRICT
connection = http.client.HTTPSConnection("proxy", 3128, timeout=30, context=context)
connection.set_tunnel(site)
connection.putrequest("GET", "/", skip_host=True)
for host in hosts:
    connection.putheader("Host", host)
connection.endheaders()
answer = connection.getresponse()
print("answer:", answer.status, answer.read().decode() if answer.status == 200 else answer.headers["X-Squid-Error"])
"""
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

    def test_no_other_site_on_the_servers_of_an_allowed_one(self):
        folder = os.path.join(self.temp, "shared")
        os.mkdir(folder)
        for name, text in (("server.py", SHARED_SERVER), ("compose.yaml", SHARED_SERVER_COMPOSE.replace("./", folder + "/")),
                           ("allowed.txt", "^allowed\\.example$\n^untrusted\\.example$\n")):
            with open(os.path.join(folder, name), "w", encoding="utf-8") as handle:
                handle.write(text)
        for name in ("site", "untrusted"):
            made = run("openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "2", "-subj", "/CN=" + name,
                       "-addext", "subjectAltName=DNS:allowed.example,DNS:other.example,DNS:untrusted.example",
                       "-addext", "basicConstraints=critical,CA:FALSE", "-keyout", name + ".key", "-out", name + ".crt", cwd=folder)
            self.assertEqual(made.returncode, 0, made.stdout)
            with open(os.path.join(folder, name + ".pem"), "w", encoding="utf-8") as pem:
                for part in (".key", ".crt"):
                    with open(os.path.join(folder, name + part), encoding="utf-8") as handle:
                        pem.write(handle.read())
        self.sandbox("shell", "true")  # builds the image for the two servers
        compose = [*COMPOSE, "--file", os.path.join(folder, "compose.yaml")]
        self.addCleanup(run, *compose, "down")

        def ask(site, *hosts):
            out = run(*compose, "run", "--rm", "--build", "--entrypoint", "python", "ai-review", "-c", ASK_SHARED_SERVER, site, *hosts,
                      env={**os.environ, "SANDBOX_REPO": self.repo}).stdout
            self.assertIn("answer: ", out)
            return out.rsplit("answer: ", 1)[1].strip()
        good, other = "allowed.example", "other.example"
        allowed, refused, both, both_turned, untrusted = answers = [
            ask(good, good), ask(good, other), ask(good, good, other), ask(good, other, good), ask("untrusted.example", "untrusted.example")]
        self.assertEqual(allowed, '200 ["allowed.example"]', answers)
        self.assertIn("403 ERR_ACCESS_DENIED", refused, answers)
        self.assertNotIn(other, both + both_turned, answers)
        self.assertRegex(untrusted, r"50[023] ERR_SECURE_CONNECT_FAIL", answers)
        print("\n" + "\n".join(answers))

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

    def test_claude_starts_and_reaches_anthropic(self):
        self.assertRegex(self.sandbox("claude", "--version"), r"\d+\.\d+\.\d+ \(Claude Code\)")
        out = run(*COMPOSE, "run", "--rm", "--env", "ANTHROPIC_API_KEY=" + KEY, "claude", "--print", "hello").stdout
        self.assertRegex(out, r"(?i)invalid (x-)?api[- ]key")  # Anthropic answered, and refused the made-up key
        print("\n" + out[-300:])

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
