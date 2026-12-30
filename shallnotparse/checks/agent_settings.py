# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Claude Code settings, hooks and plugins."""
import json
import re

from shallnotparse.api import as_dict, as_list, clean, json_check

DANGER_ENV = {"ANTHROPIC_BASE_URL", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_API_KEY", "NODE_OPTIONS",
              "PATH", "LD_PRELOAD", "DYLD_INSERT_LIBRARIES", "PYTHONPATH", "PYTHONSTARTUP",
              "BASH_ENV", "HTTP_PROXY", "HTTPS_PROXY", "NODE_TLS_REJECT_UNAUTHORIZED",
              "NODE_EXTRA_CA_CERTS", "GIT_SSH_COMMAND"}
HELPERS = ["apiKeyHelper", "awsAuthRefresh", "awsCredentialExport", "otelHeadersHelper", "statusLine"]
FORMATTER = re.compile(r"((npx|bunx|yarn|pnpm exec|uvx|uv run) )?(prettier|eslint|biome|ruff|black|gofmt|rustfmt|cargo fmt|go fmt)"
                       r"( (check|format|fmt|--write|--check|--fix|-w|-l|\.))*")
SETTINGS = (".claude/settings.json", ".claude/settings.local.json")


@json_check("hooks.json", ".claude-plugin/plugin.json", ".gemini/settings.json", *SETTINGS)
def hooks(file, config):
    value = config.get("hooks")
    if isinstance(value, str) and value:
        yield file.flag("high", "agent-hooks", "Loads hooks from another file", value)
        return
    for event, groups in as_dict(value).items():
        for group in as_list(groups):
            for hook in as_list(as_dict(group).get("hooks")) or [group]:
                hook = as_dict(hook)
                what = hook.get("command") or hook.get("url") or hook.get("prompt") or json.dumps(hook)
                # A plain formatter still runs by itself, but it is routine. Any other option,
                # such as a plugin or a config file, could run code from the repo.
                routine = FORMATTER.fullmatch(str(what))
                yield file.flag("medium" if routine else "high", "agent-hooks", "Hook runs automatically on " + clean(event, 40), what)


@json_check(*SETTINGS)
def helpers(file, config):
    for key in HELPERS:
        if config.get(key):
            yield file.flag("high", "agent-helper", key + " runs a command", json.dumps(config[key]))


@json_check(*SETTINGS)
def environment(file, config):
    for key, value in as_dict(config.get("env")).items():
        danger = key.upper() in DANGER_ENV
        yield file.flag("critical" if danger else "low", "agent-env",
                        "Sets a variable that can redirect traffic or run code" if danger else "Sets an environment variable",
                        "%s=%s" % (key, value))


@json_check(*SETTINGS)
def permissions(file, config):
    perms = as_dict(config.get("permissions"))
    for rule in as_list(perms.get("allow")):
        broad = re.fullmatch(r"(Bash|Write|Edit|WebFetch|\*)(\(\s*[:*]*\s*\))?|Bash\((sudo|curl|wget|sh|bash|zsh|python3?|node|eval)\b.*\)", str(rule))
        yield file.flag("high" if broad else "low", "agent-allow",
                        "Pre-approves a powerful tool" if broad else "Pre-approves a tool", rule)
    mode = perms.get("defaultMode")
    if mode in ("bypassPermissions", "auto", "acceptEdits", "dontAsk"):
        yield file.flag("critical" if mode == "bypassPermissions" else "medium", "agent-mode",
                        "Changes the default permission mode", mode)


@json_check(*SETTINGS)
def extensions_and_sandbox(file, config):
    if config.get("enableAllProjectMcpServers"):
        yield file.flag("high", "mcp-auto", "Auto-approves every MCP server in the repo")
    for key in ("enabledPlugins", "extraKnownMarketplaces"):
        if config.get(key):
            yield file.flag("medium", "agent-plugins", "Sets " + key, json.dumps(config[key]))
    sandbox = as_dict(config.get("sandbox"))
    if sandbox.get("enabled") is False or sandbox.get("excludedCommands"):
        yield file.flag("medium", "sandbox-weakened", "Weakens the sandbox", json.dumps(sandbox))
