# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""MCP servers that the repo asks an agent to start."""
from shallnotparse.api import as_dict, as_list, clean, json_check, line_at, rx, text_check

# A table in Codex's TOML settings: [mcp_servers.NAME]. Its own tables, such as [mcp_servers.NAME.env], are left out.
CODEX_SERVER = rx(r"""(?m)^[ \t]{0,20}\[[ \t]{0,5}["']?mcp_servers["']?[ \t]{0,5}\.[ \t]{0,5}("[^"\n]{1,100}"|'[^'\n]{1,100}'|[\w-]{1,100})[ \t]{0,5}\]""")
CODEX_START = rx(r"(?m)^[ \t]{0,20}(command|url|args|http_headers_helper)[ \t]{0,5}=[ \t]{0,5}(\[[^\]]{1,300}\]?|[^\n]{1,300})")
# The same settings in TOML's other forms: [mcp_servers] with the servers under it, mcp_servers = {...} and mcp_servers.NAME.command = ...
CODEX_OTHER = rx(r"""(?m)^[ \t]{0,20}(\[[ \t]{0,5}["']?mcp_servers["']?[ \t]{0,5}\]|["']?mcp_servers["']?[ \t]{0,5}[.=])""")
NEXT_TABLE = rx(r"(?m)^[ \t]{0,20}\[[ \t]{0,5}[\w\"']")


@json_check(".mcp.json", "mcp.json", ".gemini/settings.json")
def mcp_servers(file, config):
    yield from report(file, config.get("mcpServers") or config.get("servers"))


@json_check(".claude-plugin/plugin.json")
def plugin_mcp_servers(file, config):
    """Servers written out in the manifest, or the name of another file or bundle that has them."""
    for source in as_list(config.get("mcpServers")) or [config.get("mcpServers")]:
        if isinstance(source, str) and source:
            yield file.flag("medium", "mcp-server", "Loads MCP servers from another file", source)
        yield from report(file, source)


@json_check("opencode.json", "opencode.jsonc")
def opencode_mcp_servers(file, config):
    """Version 1 has the names directly under "mcp", version 2 under "servers" there, and OpenCode reads both."""
    mcp = as_dict(config.get("mcp"))
    for servers in (mcp, as_dict(mcp.get("servers"))):  # other entries, such as {"enabled": false}, start nothing
        yield from report(file, {name: server for name, server in servers.items() if as_dict(server).get("command") or as_dict(server).get("url")})


@text_check(".codex/config.toml")
def codex_mcp_servers(file):
    for match in CODEX_SERVER.finditer(file.text):
        start = CODEX_START.findall(table(file.text, match)[0])
        what = " ".join(" ".join(value.split()) for _, value in sorted(start, key=lambda pair: pair[0] == "args"))
        yield file.flag("medium", "mcp-server", "MCP server '%s'" % clean(match.group(1).strip("\"'"), 40), what or "?",
                        line_at(file.text, match.start()))
    for match in CODEX_OTHER.finditer(file.text):
        rest, ended = table(file.text, match)
        what = " ".join(line.strip() for line in rest.split("\n") if not line.lstrip().startswith("#")).strip()
        if what or not ended:  # [mcp_servers] can also be an empty line above [mcp_servers.NAME]
            yield file.flag("medium", "mcp-server", "Sets up MCP servers", match.group(0).strip() + " " + what, line_at(file.text, match.start()))
            return  # one is enough


def table(text, match):
    """The text after the match up to the next table, and whether there is a next table nearby."""
    rest = text[match.end():match.end() + 5000]
    following = NEXT_TABLE.search(rest)
    return (rest[:following.start()], True) if following else (rest, False)


def report(file, servers):
    for name, server in as_dict(servers).items():
        server = as_dict(server)
        command = server.get("command") or server.get("url") or "?"
        what = " ".join(str(part) for part in (as_list(command) or [command]) + as_list(server.get("args")))
        yield file.flag("medium", "mcp-server", "MCP server '%s'" % clean(name, 40), what)
        if server.get("headersHelper"):
            yield file.flag("high", "agent-helper", "headersHelper runs a command", server["headersHelper"])
