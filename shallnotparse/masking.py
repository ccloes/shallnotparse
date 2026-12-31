# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Keeps keys and passwords that a repo contains out of the report.

A key is recognized by its form (ghp_...) or its place ("Authorization: Bearer ..."). Placeholders
such as $TOKEN and <token> stay, and so does $(command): a mask must not hide what a command runs.
ai-review masks what it sends by rules of its own.
"""
import re

MASK = "[secret masked]"
MAX_TEXT = 2000  # characters. No report shows as much of one text

# Short minimum lengths: the text may have been cut in the middle of a key. A digit or capital
# must follow, because npm_config_cache and hf_transfer are names.
KNOWN = re.compile(
    r"(?<![A-Za-z0-9])(?:sk-|[sr]k_live_|[sr]k_test_|gh[pousr]_|github_pat_|glpat-|npm_|pypi-|hf_|dckr_pat_|xox[a-z]-|xapp-|AIza"
    r"|lin_api_|shpat_|ATATT|whsec_|AGE-SECRET-KEY-)(?=[a-z_-]{0,40}[0-9A-Z])[A-Za-z0-9_-]{8,1000}"
    r"|\b(?:AKIA|ASIA)[0-9A-Z]{8,16}|\bya29\.[\w-]{8,1000}|\bSG\.[\w-]{8,100}(?:\.[\w-]{0,100})?"
    r"|\beyJ[A-Za-z0-9_-]{8,1000}(?:\.[A-Za-z0-9_-]{0,1000}){0,2}"
    r"|(?<=hooks\.slack\.com/services/)[\w/-]{8,200}|(?<=/api/webhooks/)[\w/-]{8,200}|(?<=api\.telegram\.org/bot)[\w:-]{8,200}")
NAME = (r"(?:token|secrets?|passw(?:or)?d|passwd|pwd|passphrase|credentials?|(?:api|access|secret|private|auth|account|encryption|signing)[_-]?key"
        r"|client[_-]?secret|authorization|cookie|signature|(?<![A-Za-z])sig)")
# Not $NAME, ${NAME}, $(command), <name> or {name}. A quoted value may hold spaces.
VALUE = (r"(?:\"(?![$<{\[])(?:[^\"\n`$\\]|\\.|\$(?![({])){1,1000}\"|'(?![$<{\[])[^'\n]{1,1000}'"
         r"|(?![$<{\[\"'])(?:[^\s\"'`;|&<>()$\\]|\$(?![({])){1,1000})")
PLACES = [re.compile(before + VALUE, re.I) for before in (
    r"(\b(?:proxy-)?authorization[\"']?\s{0,3}[:=]\s{0,3}[\"']?(?:(?:bearer|basic|token|digest|apikey)\s{1,3})?)(?!(?:bearer|basic|token|digest|apikey)\s)",
    r"(\bbearer\s{1,3})(?!(?:tokens?|auth\w{0,20})\b)",
    r"(" + NAME + r"[\"']?\s{0,3}(?:=|:(?=[\s\"']))\s{0,3})(?!(?:bearer|basic|token|digest|apikey)\s)",
    r"([\"'][\w-]{0,60}" + NAME + r":)(?=\S)",  # a header; not a script such as dev:token:web, or ${TOKEN:-none}
    r"(\bset\s{1,3}[^\s=]{0,200}" + NAME + r"\s{1,3})",
    r"(\bcurl\s[^\n]{0,500}?(?<=\s)(?:-b|--cookie)[\s=]{0,3}(?=[^\s=]{1,100}=))",
    r"(\s--?[\w-]{0,40}" + NAME + r"\s{1,3})(?!-)",
    r"(\bcurl\s(?:[^\n]{0,500}?\s)?(?:-u|--user|--proxy-user)[\s=]{0,3}[\"']?[^\s:\"'$]{0,100}:)",
    r"(\bsshpass\s{1,3}-p\s{0,3}|\b(?:mysql|mysqldump|mysqladmin|mariadb)\s(?:[^|;\n]{0,200}\s)?-p)",
)]
LOGIN = re.compile(r"(://[^\s/:@\"'`$<{]{0,200}:)(?![$<{])[^\s/@\"'`]{1,500}(?=@)|(://)[^\s/:@\"'`$<{]{16,500}(?=@)")
# For commands: a long run of random letters and digits, in a form that nothing above knows.
RANDOM = re.compile(r"(?<![\w/.-])(?=[A-Z0-9]{0,40}[a-z])(?=[a-z0-9]{0,40}[A-Z])(?=(?:[A-Za-z]{0,30}\d){3})[A-Za-z0-9]{20,1000}(?![\w/.-])")


def mask_secrets(text, random=False):
    """The start of the text, with what looks like a key or password replaced."""
    text = KNOWN.sub(MASK, str(text)[:MAX_TEXT])
    text = LOGIN.sub(lambda m: (m.group(1) or m.group(2)) + MASK, text)
    for place in PLACES:
        text = place.sub(lambda m: m.group(0) if MASK in m.group(0)[len(m.group(1)):] else m.group(1) + MASK, text)
    return RANDOM.sub(MASK, text) if random else text
