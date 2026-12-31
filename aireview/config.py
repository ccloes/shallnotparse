# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Settings and keys. The environment wins over the .env file.

The .env file is read from this tool's own folder or from --env-file, never from a repo
under review: a hostile repo could ship one to swap your keys or models.
"""
import os
import re
import stat

from . import SetupError, clean

# Only these names are read from .env. There is no setting for a server address on
# purpose: keys only ever go to the addresses written in providers/.
KEYS = {"ANTHROPIC_API_KEY", "OPENAI_API_KEY", "GEMINI_API_KEY", "AWS_BEARER_TOKEN_BEDROCK"}
NAMES = KEYS | {
    "CLAUDE_MODEL", "OPENAI_MODEL", "GEMINI_MODEL", "BEDROCK_MODEL", "AWS_PROFILE", "AWS_REGION",
    "AI_REVIEW_REVIEWERS", "AI_REVIEW_FINAL", "AI_REVIEW_MAX_USD", "AI_REVIEW_MAX_TOKENS", "AI_REVIEW_PRICES",
    "AI_REVIEW_TIMEOUT", "AI_REVIEW_CLAUDE_FALLBACK"}
LINE = re.compile(r"(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)")


def inside(path, root):
    return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


def parse_env(text):
    """Plain NAME=value lines. Nothing is expanded or run."""
    values, ignored = {}, []
    for number, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        match = LINE.fullmatch(line)
        if not match:
            raise SetupError("line %d of the .env file is not NAME=value" % number)
        name, value = match.groups()
        if value[:1] in "\"'" and value[:1]:
            end = value.find(value[0], 1)
            if end < 0:
                raise SetupError("line %d of the .env file has an open quote" % number)
            value = value[1:end]
        else:
            value = re.split(r"(?:^|\s)#", value, maxsplit=1)[0].strip()
        if name in NAMES:
            values[name] = value
        else:
            ignored.append(name)
    return values, ignored


class Settings:
    def __init__(self, values=None, environ=None):
        self.values = values or {}
        self.environ = os.environ if environ is None else environ
        self.notes = []

    def get(self, name, default=""):
        return (self.environ.get(name) or self.values.get(name) or default).strip()

    def number(self, name, default):
        raw = self.get(name)
        try:
            value = float(raw) if raw else default
        except ValueError:
            value = -1
        if not 0 < value < 1e9:
            raise SetupError("%s must be a number above 0" % name)
        return value

    def secrets(self):
        """Key values, so they can be removed from anything sent or printed."""
        found = {source.get(name, "").strip() for name in KEYS for source in (self.environ, self.values)}
        return sorted((v for v in found if len(v) >= 8), key=len, reverse=True)

    def scrub(self, text):
        for value in self.secrets():
            text = text.replace(value, "[key removed]")
        return text


def load(env_file, tool_folder, roots, environ=None):
    path = os.path.realpath(env_file or os.path.join(tool_folder, ".env"))
    settings = Settings(environ=environ)
    if not os.path.lexists(path):
        if env_file:
            raise SetupError("no such file: " + clean(env_file))
        return settings
    if any(inside(path, root) for root in roots):
        message = "the .env file is inside a repo under review, so it was not read"
        if env_file:
            raise SetupError(message)
        settings.notes.append(message + ". Move it and pass --env-file.")
        return settings
    try:
        with open(path, encoding="utf-8") as handle:
            info = os.fstat(handle.fileno())
            settings.values, ignored = parse_env(handle.read(100_000))
    except (OSError, UnicodeDecodeError) as err:
        raise SetupError("could not read the .env file: " + type(err).__name__)
    if os.name == "posix" and stat.S_IMODE(info.st_mode) & 0o077:
        settings.notes.append("other users on this computer can read your .env file. Run: chmod 600 .env")
    if ignored:
        settings.notes.append("ignored in .env: " + ", ".join(clean(n, 40) for n in ignored[:10]))
    return settings
