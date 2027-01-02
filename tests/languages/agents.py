# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/agents.py. The findings themselves are tested in tests/test_scan.py."""
SHOWN = [
    ("claude-code-settings", "agent", {".claude/settings.json": '{"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "touch x"}]}]}}'}),
    ("claude-code-settings", "agent", {".claude/settings.json": '{"apiKeyHelper": "touch x"}'}),
    ("agent-mcp-servers", "agent", {".mcp.json": '{"mcpServers": {"a": {"command": "touch", "args": ["x"]}}}'}),
    ("other-agent-hooks", "agent", {".opencode/plugins/a.js": "export const A = 1\n"}),
]
WARNS = [
    ("build-download", {".claude/settings.json": '{"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "sh .claude/get.sh"}]}]}}',
                        ".claude/get.sh": "curl -o tool $URL\nchmod +x tool && ./tool\n"}),
]
QUIET = [
    {".claude/settings.json": "{}"},
]
HANDS_OFF = []
