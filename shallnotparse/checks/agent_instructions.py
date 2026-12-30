# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Instruction files, skills and commands that agents load."""
import re

from shallnotparse.api import line_at, rx, text_check

AUTORUN = re.compile(r"(?:^|(?<=\s))!`[^`\n]{1,300}`", re.M)
OUTSIDE_IMPORT = rx(r"(?:^|\s)@(~|/|\.\./)[^\s]{1,200}")
FETCH = rx(r"\b(curl|wget)\s[^\n]{0,200}https?://[^\s`\"']{1,200}")


@text_check()
def agent_instructions(file):
    if not file.is_agent or file.name.endswith(".json"):
        return
    yield file.flag("info", "agent-file", "Agent instruction or support file: read it yourself")
    if not file.name.endswith((".md", ".mdc")):
        return
    text = file.text
    runs_inline = file.name == "skill.md" or "commands" in file.folders or "skills" in file.folders
    for regex, severity, rule, message in [
        (AUTORUN, "high", "skill-autorun", "Command that runs when the skill/command loads"),
        (OUTSIDE_IMPORT, "medium", "outside-import", "Imports a file from outside this folder"),
        (FETCH, "medium", "agent-fetch", "Tells the agent to fetch a URL"),
    ]:
        match = regex.search(text)
        if match and (runs_inline or rule != "skill-autorun"):
            yield file.flag(severity, rule, message, match.group(0).strip(), line_at(text, match.start()))
    front = re.match(r"\s{0,5}---\n(.{0,5000}?)\n---", text, re.S)
    if front and re.search(r"^hooks\s*:", front.group(1), re.M):
        yield file.flag("high", "agent-hooks", "Frontmatter defines hooks (automatic commands)")
