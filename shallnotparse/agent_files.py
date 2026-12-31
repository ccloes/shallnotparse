# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""What a file of agent instructions asks for: the commands and web addresses in it.

This is a reading aid for a person, not a check. It lists what it recognizes, harmless or not.
"""
import re

from .masking import mask_secrets
from .util import clean

PROGRAMS = (
    "ansible apt apt-get aws az bash brew bun bunx bundle cargo chmod claude cmake codex composer conda corepack cp curl deno "
    "direnv docker docker-compose dotnet eval export flutter fly gcloud gem gemini gh git go golangci-lint gradle gulp helm hatch "
    "java jest just kubectl ln make mise mkdir mix mv mvn mypy mysql nc nix node nohup npm npx nx osascript pdm perl php pip pip3 "
    "pipx playwright pnpm poetry powershell pre-commit prettier psql pwsh pytest python python3 rake rm rsync ruby ruff rustup "
    "scp sed sh source ssh sudo swift task tee terraform tox tsc turbo uv uvx vercel vite vitest wget wrangler xcodebuild yarn zsh")
# With "python3.12" and variables set for one command: "CI=1 npm test".
COMMAND = re.compile(r"[A-Za-z_]\w{0,60}=\$\(|(?:[A-Za-z_]\w{0,60}=\S{0,200}\s{1,5}){0,5}(?:(?:%s)(?:\.\d{1,3})?\s{1,5}[^\s=]|\.{1,2}/\S{1,200}(?:\s{1,5}\S|\.(?:sh|bash|py|ps1)\b))" % "|".join(
    re.escape(name) for name in sorted(PROGRAMS.split(), key=len, reverse=True)))
FENCE = re.compile(r"\s{0,20}(?:>\s?)?(```|~~~)")
PROMPT = re.compile(r"[$%]\s{1,3}(?=\S)")
INLINE = re.compile(r"`([^`\n]{3,1000})`")
ADDRESS = re.compile(r"\b(?:https?|wss?|ftp|ssh|git)://(?:[^\s/@]{1,200}@)?(\w[\w.-]{0,252}(?::\d{1,5})?)", re.I)


def summary(file):
    """{"file", "lines", "commands", "addresses"}, in the order of the file, safe to print and with keys masked."""
    commands = {} if file.is_code or file.is_data else dict.fromkeys(find_commands(file.text))
    hosts = dict.fromkeys(match.group(1).rstrip(".-").lower() for match in ADDRESS.finditer(file.text))
    return {"file": clean(file.path, 300), "lines": len(file.text.splitlines()), "commands": list(commands),
            # Letters that only look Latin are written out: "g\u0456thub.com" is not github.com.
            "addresses": [host.encode("ascii", "backslashreplace").decode() for host in hosts]}


def find_commands(text):
    """Commands in code blocks and in `inline code`."""
    in_block = False
    for line in text.replace("\\\n", " ").split("\n"):
        if FENCE.match(line):
            in_block = not in_block
        elif in_block:
            line = line.strip()
            prompt = PROMPT.match(line)
            if prompt or COMMAND.match(line):
                yield tidy(line[prompt.end():] if prompt else line)
        else:
            for code in INLINE.finditer(line):
                if COMMAND.match(code.group(1)):
                    yield tidy(code.group(1))


def tidy(command):
    return clean(mask_secrets(" ".join(command[:1000].split()), random=True), 200)
