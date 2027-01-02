# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Coding agents. The checks agent_settings.py and mcp_servers.py find these, so this only says where they belong."""
from shallnotparse.execution import Language

AGENTS = Language(__name__, "Coding agents")

AGENTS.from_check("claude-code-settings", "agent", "agent-hooks")  # the hooks of every agent
AGENTS.from_check("claude-code-settings", "agent", "agent-helper")
AGENTS.from_check("other-agent-hooks", "agent", "agent-plugin-code")
AGENTS.from_check("agent-mcp-servers", "agent", "mcp-server")
AGENTS.leave_out("codex-hooks", "shown with the hooks of Claude Code, because one check finds the hooks of every agent")
AGENTS.leave_out("gemini-settings", "shown with the hooks of Claude Code, because one check finds the hooks of every agent")
