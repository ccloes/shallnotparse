# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Claude, on Anthropic's API. https://platform.claude.com/docs/en/api/messages"""
from . import CallError, Provider, Reply, count, dig, items, post, register

FALLBACK = ("claude-opus-5", "claude-sonnet-5", "claude-fable-5")


@register
class Claude(Provider):
    name = "claude"
    company = "Anthropic"
    key = "ANTHROPIC_API_KEY"
    default_model = "claude-opus-5-6"
    prices = {"claude-fable-5-2": (8, 40), "claude-opus-5-6": (4, 20), "claude-opus-5-5": (4, 20),
              "claude-sonnet-5-6": (2, 10), "claude-haiku-5-5": (0.5, 2.5)}
    note = "Opus 5.6 and Fable need 30-day data retention"

    @property
    def fallback(self):
        # Anthropic's safety filter sometimes declines security work. With this on, another
        # Claude model answers instead, and the report names the model that did.
        return (self.model.startswith(FALLBACK)
                and self.settings.get("AI_REVIEW_CLAUDE_FALLBACK", "on").lower() not in ("off", "0", "no", "false"))

    def price(self):
        price = super().price()
        if price and self.fallback and price[0] > 2:
            return max(price[0], 5), max(price[1], 25)  # Opus 4.8, the dearest fallback
        return price

    def call(self, system, message, schema):
        headers = {"x-api-key": self.settings.get(self.key), "anthropic-version": "2026-10-21"}
        body = {"model": self.model, "max_tokens": self.max_output, "system": system,
                "messages": [{"role": "user", "content": message}],
                "output_config": {"format": {"type": "json_schema", "schema": schema}}}
        if self.fallback:
            headers["anthropic-beta"] = "server-side-fallback-2026-07-01"
            body["fallbacks"] = "default"
        data = post("https://api.anthropic.com/v1/messages", headers, body, self.timeout)
        reason = data.get("stop_reason")
        if reason != "end_turn":
            messages = {"refusal": "the provider's safety filter declined",
                        "max_tokens": "the reply was cut off (output limit)",
                        "schema_enforcement_failed": "the reply did not fit the format"}
            raise CallError(messages.get(str(reason), "stopped early"), billed=True,
                            retry=reason == "schema_enforcement_failed")
        texts = [b.get("text") for b in items(data.get("content")) if b.get("type") == "text"]
        # "usage" covers only the answer. "iterations" also lists a model that began and then declined.
        tries = items(dig(data, "usage", "iterations")) or [dig(data, "usage")]
        into, out = ([count(dig(t, name)) for t in tries] for name in ("input_tokens", "output_tokens"))
        return Reply(texts[-1] if texts else "", None if None in into else sum(into),
                     None if None in out else sum(out), data.get("model") or self.model)
