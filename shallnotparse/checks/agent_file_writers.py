# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Code that writes the files that agents obey."""
from shallnotparse.api import text_rule

AGENT_FILE = r"((?<![\w.])(claude|agents|gemini)\.md\b|\.claude/|\.cursor/|\.cursorrules|copilot-instructions)"
WRITE = r"(writefile|appendfile|createwritestream|copyfile|write_text|\bopen\()"

text_rule(
    "writes-agent-file", agent="low", elsewhere="medium",
    message="Writes to a file that AI agents take instructions from",
    pattern=WRITE + r"[^\n]{0,120}" + AGENT_FILE + "|" + AGENT_FILE + r"[^\n]{0,60}" + WRITE + r"|(?<=\s)>>?[ \t]{0,3}[\"']?[\w$~{}./-]{0,80}" + AGENT_FILE,
    hints=(("claude.md", "agents.md", "gemini.md", ".claude/", ".cursor/", ".cursorrules", "copilot-instructions"),
           ("writefile", "appendfile", "createwritestream", "copyfile", "write_text", "open(", ">")))
