# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""AI agents in GitHub workflows that act on text from outsiders."""
import re

from shallnotparse.api import rx, text_check

AI_ACTION = rx(r"uses:\s{0,5}[\"']?(anthropics/claude-code|openai/codex-action|google-github-actions/run-gemini-cli|google-gemini/gemini-cli-action)")
AI_COMMAND = rx(r"(?<![\w./-])(claude|codex|gemini|cursor-agent|copilot|opencode)\s([^\n]{0,100}\s)?(-p|--print|--prompt|exec|run|--yolo|--dangerously[\w-]{1,40})(\s|$)")
OUTSIDER = r"(issues|issue_comment|pull_request_target|pull_request_review|pull_request_review_comment|discussion|discussion_comment)"
TRIGGER = re.compile(r"^\s{1,8}(-\s{1,3})?%s\s{0,3}(:|$)|^[\"']?on[\"']?\s{0,3}:[^\n]{0,200}\b%s\b" % (OUTSIDER, OUTSIDER), re.M)
OPEN_TO_ALL = rx(r"allowed_non_write_users:\s{0,5}[\"']?\*|allow-users:\s{0,5}[\"']?\*")
POWERS = rx(r"allowed-?_?tools[^\n]{0,200}\bBash\b(?!\()|contents:\s{0,5}write|permissions:\s{0,5}write-all|--yolo|--dangerously")


@text_check(".github/workflows/*.yml", ".github/workflows/*.yaml")
def ai_on_outside_text(file):
    text = re.sub(r"^[ \t]{0,200}#[^\n]*", "", file.text, flags=re.M)
    action = AI_ACTION.search(text)
    agent = action or AI_COMMAND.search(text)
    if not agent or not TRIGGER.search(text):
        return
    # The Claude action ignores people without write access, unless told otherwise.
    exposed = OPEN_TO_ALL.search(text) or not action
    powers = POWERS.search(text)
    yield file.flag("high" if exposed and powers else "medium", "ci-agent",
                    "Workflow runs an AI agent on text that outsiders can write" + (", with wide permissions" if powers else ""),
                    agent.group(0).strip())
