# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""docs/architecture.md names every part that starts a program or reaches the network.

This can't tell whether the page describes them correctly. It only catches a part that it leaves out."""
import glob
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from aireview import providers  # noqa: E402
from shallnotparse import fetch_deps  # noqa: E402


def read(*path):
    with open(os.path.join(ROOT, *path), encoding="utf-8") as handle:
        return handle.read()


class Architecture(unittest.TestCase):
    def test_page_names_every_part(self):
        page = read("docs", "architecture.md").lower()
        tools = [name for file in ("external.py", "dependencies.py")
                 for name in re.findall(r'(?:run_tool|find_program)\("([\w-]+)"', read("shallnotparse", file))]
        services = re.findall(r"^  ([\w-]+):$", read(".devcontainer", "compose.yaml").split("\nservices:\n")[1].split("\nnetworks:\n")[0], re.M)
        allowed = [line.strip("^$").replace("[a-z0-9-]+", "REGION").replace("\\", "")
                   for path in glob.glob(os.path.join(ROOT, ".devcontainer", "allowed-*.txt")) for line in read(path).split()]
        parts = {
            "other tool": [{"clamscan": "ClamAV"}.get(name, name) for name in tools],
            "AI provider": [provider.company for provider in providers.load().values()],
            "sandbox command": ["`%s`" % {"dev": "shell"}.get(name, name) for name in services if not name.endswith("-proxy")],
            "address": [*fetch_deps.HOSTS, *allowed],
        }
        for kind, names in parts.items():
            self.assertTrue(names, kind)
            for name in names:
                with self.subTest(kind, name=name):
                    self.assertTrue(name.lower() in page, "docs/architecture.md leaves out %s. See AGENTS.md" % name)


if __name__ == "__main__":
    unittest.main()
