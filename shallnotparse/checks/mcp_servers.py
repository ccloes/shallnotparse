# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""MCP servers that the repo asks an agent to start."""
from shallnotparse.api import as_dict, as_list, clean, json_check


@json_check(".mcp.json", "mcp.json", ".gemini/settings.json")
def mcp_servers(file, config):
    servers = config.get("mcpServers") or config.get("servers")
    for name, server in as_dict(servers).items():
        server = as_dict(server)
        what = " ".join([str(server.get("command") or server.get("url") or "?")] + [str(a) for a in as_list(server.get("args"))])
        yield file.flag("medium", "mcp-server", "MCP server '%s'" % clean(name, 40), what)
        if server.get("headersHelper"):
            yield file.flag("high", "agent-helper", "headersHelper runs a command", server["headersHelper"])
