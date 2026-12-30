# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""OpenAI, on the Responses API. https://developers.openai.com/api/docs/guides/structured-outputs"""
from . import CallError, Provider, Reply, count, dig, items, post, register


@register
class OpenAI(Provider):
    name = "openai"
    company = "OpenAI"
    key = "OPENAI_API_KEY"
    default_model = "gpt-6.2-sol"
    prices = {"gpt-6.3-astra": (8, 40), "gpt-6.2-sol": (2, 10), "gpt-6.1-terra": (1, 5), "gpt-6-luna": (0.1, 0.5)}
    max_output = 32_000  # OpenAI advises leaving 25,000 for reasoning
    note = "abuse logs kept up to 30 days"

    def call(self, system, message, schema):
        body = {"model": self.model, "instructions": system, "input": message, "store": False,
                "max_output_tokens": self.max_output,
                "text": {"format": {"type": "json_schema", "name": "review", "schema": schema, "strict": True}}}
        data = post("https://api.openai.com/v1/responses",
                    {"Authorization": "Bearer " + self.settings.get(self.key)}, body, self.timeout)
        if data.get("status") != "completed":
            cut = dig(data, "incomplete_details", "reason") == "max_output_tokens"
            raise CallError("the reply was cut off (output limit)" if cut else "the provider did not finish the review",
                            billed=True)
        content = [c for m in items(data.get("output")) if m.get("type") == "message" for c in items(m.get("content"))]
        if any(c.get("type") == "refusal" for c in content):
            raise CallError("the model declined", billed=True)
        text = "".join(c["text"] for c in content if c.get("type") == "output_text" and isinstance(c.get("text"), str))
        into = count(dig(data, "usage", "input_tokens"))
        # Tokens stored for reuse are billed at 1.25 times the input price.
        stored = count(dig(data, "usage", "input_tokens_details", "cache_write_tokens")) or 0
        return Reply(text, None if into is None else into + (stored + 3) // 4, count(dig(data, "usage", "output_tokens")),
                     data.get("model") or self.model)
