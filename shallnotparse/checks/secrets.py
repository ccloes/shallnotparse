# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""References to files that hold credentials."""
from shallnotparse.api import rx, text_check

HINTS = (".ssh/", ".aws/", "gcloud", ".kube/", ".npmrc", ".netrc", ".claude/", "keychain", "find-generic")
SECRET = rx(r"\.ssh/(id_|config|authorized_keys)|\.aws/credentials|\.config/gcloud|\.kube/config|\.npmrc\b|\.netrc\b|\.claude/\.credentials|login\.keychain|security\s{1,5}find-generic-password")
NETWORK = rx(r"\b(curl|wget|requests\.(get|post)|urllib|urlopen|fetch\s{0,2}\(|axios|http\.Post|https?\.request)")


@text_check()
def secret_access(file):
    secret = SECRET.search(file.text) if any(hint in file.lower for hint in HINTS) else None
    if not secret:
        return
    if file.is_agent:
        yield file.flag_match("high", "secret-access", "Agent file refers to credential locations", secret)
    elif NETWORK.search(file.text) and not file.in_docs:
        # .npmrc is routine in CI; look for a more telling path before settling on it.
        strong = next((m for m in SECRET.finditer(file.text) if m.group(0).lower() != ".npmrc"), None)
        yield file.flag_match("high" if strong else "low", "secret-and-network",
                              "Refers to credential files and makes network calls", strong or secret)
