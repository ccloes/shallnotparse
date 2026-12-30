# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""One adapter per provider. Every .py file in this folder is loaded.

An adapter turns (system prompt, message, schema) into one HTTPS request and the answer
into a Reply. It gives the model no tools, and it raises CallError for every answer that
isn't a complete, normal one. See "Adding a provider" in docs/ai-review.md.
"""
import importlib
import os
import re
from collections import namedtuple

from .. import SetupError
from ..transport import CallError, post  # noqa: F401  (for adapters to import)

Reply = namedtuple("Reply", "text input_tokens output_tokens model")
MODEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:/\-]{0,300}")
_providers = {}


class Provider:
    name = ""           # what the user types, and the start of the model setting
    company = ""        # who receives the code, for the "send this?" question
    key = ""            # name of the key setting
    default_model = ""
    prices = {}         # model: (dollars per 1M tokens in, out), for the spending limit
    max_output = 24_000
    note = ""           # one line for the "send this?" question

    def __init__(self, model, settings):
        self.settings = settings
        self.model = model or settings.get(self.name.upper() + "_MODEL", self.default_model)
        self.timeout = settings.number("AI_REVIEW_TIMEOUT", 900)
        if not MODEL.fullmatch(self.model):
            raise SetupError("%s: not a valid model name" % self.name)

    @classmethod
    def configured(cls, settings):
        return bool(settings.get(cls.key))

    def problem(self):
        """Why this reviewer can't run, or nothing."""
        return "" if self.settings.get(self.key) else self.key + " is not set"

    @property
    def label(self):
        return "%s:%s" % (self.name, self.model)

    def price(self):
        """(in, out) in dollars per 1M tokens, or None if unknown."""
        for entry in self.settings.get("AI_REVIEW_PRICES").split(","):
            model, _, price = entry.strip().rpartition("=")
            if model == self.model:
                try:
                    into, out = (float(p) for p in price.split("/"))
                except ValueError:
                    into = -1
                if into < 0 or out < 0:
                    raise SetupError("AI_REVIEW_PRICES must look like model=2/10")
                return into, out
        return self.prices.get(self.model)

    def cost(self, tokens_in, tokens_out):
        into, out = self.price()
        return (tokens_in * into + tokens_out * out) / 1e6

    def call(self, system, message, schema):
        """Send one request and return a Reply, or raise CallError."""
        raise NotImplementedError


def register(cls):
    _providers[cls.name] = cls
    return cls


def load():
    if not _providers:
        folder = os.path.dirname(os.path.abspath(__file__))
        for entry in sorted(os.listdir(folder)):
            name, ext = os.path.splitext(entry)
            if ext == ".py" and not name.startswith("_") and name.isidentifier():
                importlib.import_module(__name__ + "." + name)
    return _providers


def choose(wanted, settings):
    """(reviewers, names not set up) from "claude,openai:some-model" or, if empty, every
    provider that has a key."""
    known, reviewers = load(), []
    if not wanted:
        ready = [cls("", settings) for cls in known.values() if cls.configured(settings)]
        return ready, [name for name in known if name not in [r.name for r in ready]]
    for entry in (e.strip() for e in wanted.split(",")):
        name, _, model = entry.partition(":")
        if name not in known:
            raise SetupError("unknown reviewer. Choose from: " + ", ".join(known))
        reviewer = known[name](model, settings)
        if reviewer.label not in [r.label for r in reviewers]:
            reviewers.append(reviewer)
    return reviewers, []


def count(value):
    """A token count from a reply, or None."""
    return value if isinstance(value, int) and not isinstance(value, bool) and value >= 0 else None


def dig(value, *path):
    """value[a][b][c], or None as soon as something is missing or of the wrong type."""
    for step in path:
        if isinstance(value, dict):
            value = value.get(step)
        elif isinstance(value, list) and isinstance(step, int) and -len(value) <= step < len(value):
            value = value[step]
        else:
            return None
    return value


def items(value):
    return [v for v in value if isinstance(v, dict)] if isinstance(value, list) else []
