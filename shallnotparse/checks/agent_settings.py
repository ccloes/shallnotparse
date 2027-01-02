# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Settings, hooks and plugins of Claude Code and other agents."""
import json
import re

from shallnotparse.api import as_dict, as_list, clean, json_check, text_check

DANGER_ENV = {"ANTHROPIC_BASE_URL", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_API_KEY", "NODE_OPTIONS",
              "PATH", "LD_PRELOAD", "DYLD_INSERT_LIBRARIES", "PYTHONPATH", "PYTHONSTARTUP",
              "BASH_ENV", "HTTP_PROXY", "HTTPS_PROXY", "NODE_TLS_REJECT_UNAUTHORIZED",
              "NODE_EXTRA_CA_CERTS", "GIT_SSH_COMMAND"}
HELPERS = ["apiKeyHelper", "awsAuthRefresh", "awsCredentialExport", "otelHeadersHelper", "statusLine"]
FORMATTER = re.compile(r"((npx|bunx|yarn|pnpm exec|uvx|uv run) )?(prettier|eslint|biome|ruff|black|gofmt|rustfmt|cargo fmt|go fmt)"
                       r"( (check|format|fmt|--write|--check|--fix|-w|-l|\.))*")
SETTINGS = (".claude/settings.json", ".claude/settings.local.json")
COPILOT = (".github/hooks/*.json", ".github/copilot/settings.json", ".github/copilot/settings.local.json")
# What a hook can run, and what changes that, also for one system only.
ACTIONS = ("command", "args", "env", "bash", "powershell", "exec", "url", "windows", "linux", "osx", "commandWindows", "command_windows")


@json_check("hooks.json", ".claude-plugin/plugin.json", ".gemini/settings.json", *COPILOT, *SETTINGS)
def hooks(file, config):
    value = config.get("hooks")
    for source in as_list(value) or [value]:  # a plugin can list several files and settings
        if isinstance(source, str) and source:
            yield file.flag("high", "agent-hooks", "Loads hooks from another file", source)
        for event, groups in as_dict(source).items():
            for group in as_list(groups):
                for hook in as_list(as_dict(group).get("hooks")) or [group]:
                    yield automatic(file, event, as_dict(hook))


@json_check(".kiro/hooks/*.json")
def kiro_hooks(file, config):
    for hook in map(as_dict, as_list(config.get("hooks"))):
        if hook.get("enabled") is not False:
            yield kiro_hook(file, hook.get("trigger") or "?", as_dict(hook.get("action")) or hook)


@json_check("*.kiro.hook")
def old_kiro_hook(file, config):
    event, action = as_dict(config.get("when")).get("type") or "?", as_dict(config.get("then")) or config
    if event in ("userTriggered", "manual"):
        yield file.flag("low", "agent-hooks", "Hook that runs when the user starts it", json.dumps(action))
    else:
        yield kiro_hook(file, event, action)


def kiro_hook(file, event, action):
    if action.get("prompt") and not any(action.get(key) for key in ACTIONS):  # common in Kiro, and it runs no code itself
        return file.flag("medium", "agent-hooks", "Hook sends the agent a prompt on " + clean(event, 40), action["prompt"])
    return automatic(file, event, action)


def automatic(file, event, hook):
    what = hook.get("command") or hook.get("url") or hook.get("prompt")
    if not what or sum(bool(hook.get(key)) for key in ACTIONS) > 1:  # show them all, or a harmless one hides another
        what = json.dumps(hook)
    # A plain formatter still runs by itself, but it is routine. Any other option,
    # such as a plugin or a config file, could run code from the repo.
    routine = FORMATTER.fullmatch(str(what))
    return file.flag("medium" if routine else "high", "agent-hooks", "Hook runs automatically on " + clean(event, 40), what)


# A plugin is one file, or a folder with a package.json or with files of these names.
@text_check(*(".opencode/%s/%s" % (folder, name) for folder in ("plugin", "plugins")
              for name in ("*.js", "*.ts", "*/package.json", "*/server.*", "*/index.*", "*/tui.*", "*/rpc.*")))
def opencode_plugin(file):
    if file.is_code or file.name == "package.json":
        yield file.flag("high", "agent-plugin-code", "OpenCode runs this plugin when it starts")


@json_check("opencode.json", "opencode.jsonc")
def opencode_plugins(file, config):
    for entry in as_list(config.get("plugin")) + as_list(config.get("plugins")):
        entry = (as_list(entry) or [entry])[0]  # version 1 has [name, options], version 2 {"package": name}
        name = str(as_dict(entry).get("package") or entry)
        if name.startswith(("-", "*")):  # turns plugins off, or the user's own back on
            continue
        if name.startswith((".", "/", "~", "file:")):
            yield file.flag("high", "agent-plugin-code", "OpenCode runs this local plugin when it starts", name)
        else:
            yield file.flag("medium", "agent-plugins", "OpenCode installs and runs this plugin when it starts", name)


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
