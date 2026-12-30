# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""HTTPS POST with JSON, using only the standard library.

No redirects: a redirect could carry a key to another server.
"""
import json
import math
import re
import socket
import urllib.error
import urllib.request

MAX_REPLY = 20_000_000
RETRY = {408, 409, 425, 429, 500, 502, 503, 504, 529}
MAX_WAIT = 90  # seconds; a provider that asks for more is not worth waiting for
# Limits that a retry can't get past: no credit, a spending cap, a daily quota, or a limit of
# 0 (a model that the plan doesn't include). An ordinary rate limit has none of these.
LASTING = re.compile(r"insufficient_quota|credit[_ ]balance|(spend|usage)_limit_(exceeded|reached)|"
                     r"\blimit:? 0\b(?!\.\d)|per[ _]?day", re.I)
SCHEME = "https://"  # the tests use a local http server


class CallError(Exception):
    """A request failed. `retry` says if trying again can help, `fatal` that every other
    request will fail too (a wrong key), `billed` that it may still cost money, and `lasting`
    that it is a limit that trying again soon won't get past."""

    def __init__(self, message, retry=False, fatal=False, billed=False, wait=0, status=0, lasting=False):
        super().__init__(message)
        self.lasting = lasting
        self.retry, self.fatal, self.billed, self.wait, self.status = retry, fatal, billed, wait, status


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def _describe(body):
    """The provider's own error text, wherever it puts it."""
    try:
        value = json.loads(body)
    except (ValueError, RecursionError):
        return ""
    for _ in range(3):
        if isinstance(value, list) and value:
            value = value[0]
        elif isinstance(value, dict):
            value = value.get("error") or value.get("message") or value.get("Message") or ""
    return value if isinstance(value, str) else ""


def error_for(status, detail="", wait=0, body=""):
    message = "HTTP %d%s" % (status, ": " + detail if detail else "")
    lasting = status == 402 or status in (400, 403, 429) and bool(LASTING.search(body or detail))
    if wait > MAX_WAIT:
        message += " (the provider asks to wait %d minutes)" % math.ceil(wait / 60)
    stop = lasting or wait > MAX_WAIT
    # A server that gave up waiting (408, 504) may have done the work.
    return CallError(message, retry=status in RETRY and not stop, fatal=stop or status in (401, 402, 403, 404),
                     billed=status in (408, 504), wait=wait, status=status, lasting=lasting)


def post(url, headers, body, timeout):
    if not url.startswith(SCHEME):
        raise CallError("not an https address", fatal=True)
    request = urllib.request.Request(
        url, json.dumps(body).encode(), {"Content-Type": "application/json", "User-Agent": "ai-review", **headers})
    try:
        with urllib.request.build_opener(_NoRedirect).open(request, timeout=timeout) as response:
            data = response.read(MAX_REPLY + 1)
    except urllib.error.HTTPError as err:
        try:
            text = err.read(100_000).decode("utf-8", "replace")
        except OSError:
            text = ""
        wait = err.headers.get("retry-after", "") if err.headers else ""
        raise error_for(err.code, _describe(text), int(wait) if re.fullmatch(r"[0-9]{1,8}", wait) else 0, text)
    except (socket.timeout, TimeoutError):
        raise CallError("no answer within %d seconds" % timeout, billed=True)
    except urllib.error.URLError as err:
        if isinstance(err.reason, (socket.timeout, TimeoutError)):
            raise CallError("no answer within %d seconds" % timeout, billed=True)
        raise CallError("could not connect: %s" % type(err.reason).__name__, retry=True)
    except (OSError, ValueError) as err:
        raise CallError("connection lost: %s" % type(err).__name__, billed=True)
    if len(data) > MAX_REPLY:
        raise CallError("the reply is too long", billed=True)
    try:
        value = json.loads(data)
    except (ValueError, RecursionError):
        raise CallError("the server did not send JSON", billed=True)
    if not isinstance(value, dict):
        raise CallError("the server sent an unexpected reply", billed=True)
    return value
