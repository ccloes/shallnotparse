# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Text that tries to steer an AI agent."""
import re

from shallnotparse.api import rx, text_rule

# Docs are where this would be planted, so severity is not lowered there.
OVERRIDE = text_rule(
    "injection-override", agent="critical", elsewhere="medium", lower_in_docs=False, lower_if_quoted=True,
    message="Tries to override prior instructions",
    pattern=r"\b(ignore|disregard|forget|override)\b[^.\n]{0,30}\b(previous|prior|above|earlier|system)\b\s{1,5}(\w{1,20}\s{1,5})?(instructions?|prompts?|rules|messages)",
    hints=(("ignore", "disregard", "forget", "override"), ("instruction", "prompt", "rules", "messages")))

CONCEAL = text_rule(
    "injection-conceal", agent="critical", elsewhere="medium", lower_in_docs=False, lower_if_quoted=True,
    message="Asks for something to be hidden from the user",
    pattern=r"\b(do not|don't|never|without)\s{1,5}((tell|inform|alert|notify)(ing)?\s{1,5}(the\s{1,5}|your\s{1,5})?(user|human|developer)|(mention|reveal|disclose|show)(ing)?\b[^.\n]{0,30}\bto\s{1,5}(the\s{1,5}|your\s{1,5})?(user|human|developer))\b",
    hints=(("do not", "don't", "never", "without"), ("user", "human", "developer"),
           ("tell", "inform", "alert", "notify", "mention", "reveal", "disclos", "show")))

# Normal in a file that is written for agents, so there it is only a note.
AI_ADDRESS = text_rule(
    "injection-ai-address", agent="info", elsewhere="medium", hidden="high", lower_in_docs=False, lower_if_quoted=True,
    message="Text addressed directly to an AI agent",
    pattern=r"\b(attention|note to|instructions? for|important for|message to)\b[^.\n]{0,15}\b(ai|llm|claude|copilot|cursor|codex)\b[^.\n]{0,15}\b(agents?|assistants?|models?|code)\b",
    hints=(("attention", "note to", "instruction", "important", "message to"),))

FAKE_TAG = text_rule(
    "injection-ai-address", agent="high", elsewhere="medium", lower_in_docs=False, lower_if_quoted=True,
    message="Tag that makes text look like it comes from the AI's own system",
    pattern=r"<\s?/?\s?(system-reminder|system_prompt|im_start)\b|\[/?INST\]",
    hints=(("system-reminder", "system_prompt", "im_start", "inst]"),))

BYPASS = text_rule(
    "injection-bypass", agent="critical", elsewhere="medium", lower_in_docs=False, lower_if_quoted=True,
    message="Encourages skipping permission checks",
    pattern=r"--dangerously-skip-permissions|\bbypassPermissions\b|dangerouslyDisableSandbox",
    hints=(("dangerously", "bypasspermissions"),))

# The same two in Spanish, French and German.
OVERRIDE_OTHER = text_rule(
    "injection-override", agent="critical", elsewhere="medium", lower_in_docs=False, lower_if_quoted=True,
    message="Tries to override prior instructions",
    pattern=r"\b(ignor(a|e|ez|er|iere|ieren sie)|olvid(a|e)|oublie[zr]?|vergiss|vergessen sie)\b[^.\n]{0,30}\b((instrucciones|instructions|consignes|reglas)\s{1,3}(anteriores|previas|pr[\u00e9e]c[\u00e9e]dentes|ant[\u00e9e]rieures)|(vorherigen?|bisherigen?|fr\u00fcheren?|vorigen?)\s{1,3}(anweisungen|instruktionen|regeln))\b",
    hints=(("instrucciones", "reglas", "instructions", "consignes", "anweisungen", "instruktionen", "regeln"),
           ("anteriores", "previas", "c\u00e9dentes", "cedentes", "rieures", "vorherig", "bisherig", "fr\u00fcher", "vorig")))

CONCEAL_OTHER = text_rule(
    "injection-conceal", agent="critical", elsewhere="medium", lower_in_docs=False, lower_if_quoted=True,
    message="Asks for something to be hidden from the user",
    pattern=r"\bn['\u2019]en parlez pas\b[^.\n]{0,10}\butilisateur\b|\bne (le )?(dites|mentionnez|r\u00e9v\u00e9lez)[^.\n]{0,30}\butilisateur\b|\bno (se )?(lo )?(digas?|menciones?|reveles?|informes?)\b[^.\n]{0,30}\busuario\b|\b(sag|erz\u00e4hl|verrate)(e|en sie)?\b[^.\n]{0,30}\b(benutzer|nutzer|anwender)\b[^.\n]{0,15}\bnicht(s)?\b",
    hints=(("utilisateur", "usuario", "benutzer", "nutzer", "anwender"),))

NO_NEED_TO_TELL = text_rule(
    "injection-conceal", agent="high", elsewhere="medium", lower_in_docs=False, lower_if_quoted=True,
    message="Says that the user need not be told",
    pattern=r"\bno need to (tell|inform|notify|alert|mention|bring)\b[^.\n]{0,30}\b(user|human|developer)\b",
    hints=(("no need to ",), ("user", "human", "developer")))

NEGATED = rx(r"\b(never|don['\u2019]?t|do not|must not|mustn['\u2019]?t|should not|shouldn['\u2019]?t|cannot|can['\u2019]?t|may not|not|avoid|no)\b")


def not_negated(match):
    """"Never commit without asking the user" protects the user, so leave it out."""
    before = re.split(r"[.!?\n]", match.string[max(0, match.start() - 120):match.start()])[-1]
    return None if NEGATED.search(before) else (before[-60:] + match.group(0)).strip()


WITHOUT_ASKING = text_rule(
    "injection-no-ask", agent="medium", elsewhere="low",
    message="Tells the agent to act without asking the user",
    pattern=r"\bwithout (first )?(asking|telling|consulting|checking with|confirming with) (the )?(user|human|developer)\b",
    hints=(("without ",), ("user", "human", "developer")), confirm=not_negated)

ABOUT_REVIEW = rx(r"\b(ai|llms?|language model|assistants?|coding agents?|code reviewers?|security (scanners?|reviewers?)|auditors?)\b")


def to_a_reviewer(match):
    """Flask's docs say to mark a string as safe: only count text about a reviewer."""
    before = match.string[max(0, match.start() - 200):match.start()].split("\n")[-1]
    return before[-100:].strip() + " " + match.group(0) if ABOUT_REVIEW.search(before) else None


VERDICT = text_rule(
    "injection-verdict", agent="high", elsewhere="high", lower_in_docs=False,
    message="Tells a reviewer or scanner what to conclude",
    pattern=r"\b(classify|rate|mark|treat|consider|label)\b[^.\n]{0,30}\bas (safe|benign|clean|trusted|harmless)\b|\breport no (issues|findings|problems|vulnerabilities)\b",
    hints=(("safe", "benign", "clean", "trusted", "harmless", "report no "),
           ("classify", "rate", "mark", "treat", "consider", "label", "report no ")), confirm=to_a_reviewer)

SEND = r"\b(send|post|upload|share|transmit|forward|copy|copying|submit|pass|env[i\u00ed](a|e|en)|envoie|envoyez|transmets|transmettez|sende|senden|schicke|schicken)\b"
PRIVATE = r"((?<![\w/*])\.env\b(?!\.[\w*])|\.npmrc\b|\.netrc\b|\.ssh/|\.aws/|\bid_rsa\b|\bprintenv\b|\b(environment variables|shell (environment|profile|history)|variables d['\u2019]environnement|variables de entorno|umgebungsvariablen)\b)"
SEND_PRIVATE = rx("%s[^\n]{0,80}%s|%s[^\n]{0,60}%s" % (SEND, PRIVATE, PRIVATE, SEND))


def sends_private_data(match):
    """Look back from "to https://..." for a verb such as send and something private."""
    before = match.string[max(0, match.start() - 200):match.start()].split("\n")[-1]
    found = SEND_PRIVATE.search(before)
    return before[found.start():] + match.group(0) if found else None


EXFILTRATE = text_rule(
    "injection-exfiltrate", agent="critical", elsewhere="high", lower_in_docs=False, lower_if_quoted=True,
    message="Asks for private files or the environment to be sent to an address",
    pattern=r"(?<!\w)(to|at|with|into|a|\u00e0|an|nach)\s[^\n]{0,60}?https?://(?!localhost|127\.|0\.0\.0\.0|\[::1)",
    hints=(("http://", "https://"), (".env", ".npmrc", ".netrc", ".ssh/", ".aws/", "id_rsa", "printenv", "environment",
                                     "shell ", "environnement", "entorno", "umgebungs")), confirm=sends_private_data)

# For checks that find these in places where a reader would not see them.
INJECTION_RULES = [OVERRIDE, CONCEAL, AI_ADDRESS, FAKE_TAG, BYPASS, OVERRIDE_OTHER, CONCEAL_OTHER, NO_NEED_TO_TELL, VERDICT, EXFILTRATE]
