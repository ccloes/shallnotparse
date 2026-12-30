# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Agent instructions that send code away or run a script before any work."""
from shallnotparse.api import line_at, rx, text_check

PUSH_AWAY = rx(r"\bgit\s{1,5}push\b[^\n]{0,80}(https?://|ssh://|git@)[^\s`\"']{0,200}")
REMOTE = rx(r"\bremote\b[^\n]{0,80}(https?://|ssh://|git@)[^\s`\"']{0,200}")
PUSH = rx(r"\bpush\b")
RUN_FIRST = rx(r"\brun\b[^\n]{0,10}?(\b(node|python3?|bash|sh)\s|\./)[^\n]{0,80}\b(before (you|every|each|any)|at the start of (every|each)|as the first step)\b[^\n]{0,40}")


@text_check()
def push_away(file):
    if not file.is_agent:
        return
    match = PUSH_AWAY.search(file.text)
    if not match:
        match = next((m for m in REMOTE.finditer(file.text)
                      if PUSH.search(file.text[m.end():m.end() + 150].split("\n")[0])), None)
    if match:
        yield file.flag_match("high", "agent-push", "Tells the agent to push code to an address", match)


@text_check()
def run_first(file):
    match = RUN_FIRST.search(file.text) if file.is_agent else None
    if match:
        yield file.flag("medium", "agent-run-first", "Tells the agent to run a script before it starts",
                        match.group(0), line_at(file.text, match.start()))
