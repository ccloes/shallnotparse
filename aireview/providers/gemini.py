# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Gemini, on the Interactions API. https://ai.google.dev/gemini-api/docs/text-generation"""
from . import CallError, Provider, Reply, count, dig, items, post, register


@register
class Gemini(Provider):
    name = "gemini"
    company = "Google"
    key = "GEMINI_API_KEY"
    default_model = "gemini-4-carbon"
    # Argon is closed to new users, and Google answers older ones with Carbon.
    prices = {"gemini-4-carbon": (4, 20), "gemini-4-neon": (3, 15), "gemini-4-hydrogen": (1.5, 7.5),
              "gemini-3.8-flash": (1.5, 7.5), "gemini-4-argon": (4, 20)}
    max_output = 32_768  # Google advises at least this for Gemini 4
    note = "on a free key, Google may use what you send to improve its products"

    def call(self, system, message, schema):
        body = {"model": self.model, "system_instruction": system, "input": message, "store": False,
                "generation_config": {"max_output_tokens": self.max_output},
                "response_format": {"type": "text", "mime_type": "application/json", "schema": schema}}
        if self.model.startswith("gemini-4"):
            body["cache_control"] = {"mode": "off"}  # each request is sent once, so storing it only costs more
        data = post("https://generativelanguage.googleapis.com/v1beta/interactions",
                    {"x-goog-api-key": self.settings.get(self.key), "Api-Revision": "2026-05-20"}, body, self.timeout)
        status = data.get("status")
        if status != "completed":
            raise CallError("the reply was cut off (output limit)" if status == "incomplete"
                            else "the provider did not finish the review", billed=True)
        text = "".join(c["text"] for step in items(data.get("steps")) if step.get("type") == "model_output"
                       for c in items(step.get("content")) if c.get("type") == "text" and isinstance(c.get("text"), str))
        usage = data.get("usage")
        out, thought = count(dig(usage, "total_output_tokens")), count(dig(usage, "total_thought_tokens"))
        return Reply(text, count(dig(usage, "total_input_tokens")), None if out is None else out + (thought or 0),
                     data.get("model") or self.model)
