# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Any model on AWS Bedrock that supports Converse with structured output.
https://docs.aws.amazon.com/bedrock/latest/userguide/structured-output.html

Two ways to sign in. The normal AWS one (a profile, AWS SSO, a role) is the better choice:
it leaves no lasting key in a file, but needs the boto3 package. A Bedrock API key needs
no package; AWS advises the short-term kind, which lasts up to 12 hours.
"""
import importlib.util
import json
import re
from urllib.parse import quote

from . import CallError, Provider, Reply, count, dig, items, post, register
from ..transport import error_for


@register
class Bedrock(Provider):
    name = "bedrock"
    company = "AWS"
    key = "AWS_BEARER_TOKEN_BEDROCK"
    # Not a Claude, GPT or Gemini model, so that it adds an independent opinion.
    default_model = "mistral.mistral-large-3-675b-instruct"
    prices = {"mistral.mistral-large-3-675b-instruct": (0.5, 1.5), "us.zai.glm-5.4": (1.54, 4.84),
              "global.zai.glm-5.4": (1.4, 4.4)}
    note = "AWS does not pass it on to the model's maker"

    @classmethod
    def configured(cls, settings):
        # A profile in the shell is there for other AWS work, so it doesn't count: only one
        # in .env shows that Bedrock was set up for this tool. --reviewers bedrock also works.
        return bool(settings.get(cls.key) or settings.values.get("AWS_PROFILE"))

    @property
    def region(self):
        return self.settings.get("AWS_REGION", "us-east-1")

    def problem(self):
        if not re.fullmatch(r"[a-z]{2}(-[a-z]+){1,3}-\d", self.region):
            return "AWS_REGION is not a valid region"
        if self.settings.get(self.key) or importlib.util.find_spec("boto3"):
            return ""
        return "needs the boto3 package, or a Bedrock API key in " + self.key

    def call(self, system, message, schema):
        body = {"system": [{"text": system}], "messages": [{"role": "user", "content": [{"text": message}]}],
                "inferenceConfig": {"maxTokens": self.max_output},
                "outputConfig": {"textFormat": {"type": "json_schema", "structure": {
                    "jsonSchema": {"name": "review", "schema": json.dumps(schema)}}}}}
        token = self.settings.get(self.key)
        if token:
            url = "https://bedrock-runtime.%s.amazonaws.com/model/%s/converse" % (self.region, quote(self.model, safe=""))
            data = post(url, {"Authorization": "Bearer " + token}, body, self.timeout)
        else:
            data = self.with_boto3(body)
        reason = data.get("stopReason")
        if reason != "end_turn":
            raise CallError({"max_tokens": "the reply was cut off (output limit)",
                             "guardrail_intervened": "a guardrail stopped the reply",
                             "content_filtered": "the provider's safety filter declined"}.get(str(reason), "stopped early"),
                            billed=True)
        text = "".join(c["text"] for c in items(dig(data, "output", "message", "content")) if isinstance(c.get("text"), str))
        return Reply(text, count(dig(data, "usage", "inputTokens")), count(dig(data, "usage", "outputTokens")), self.model)

    def with_boto3(self, body):
        import boto3
        from botocore.config import Config
        from botocore.exceptions import (BotoCoreError, ClientError, ConnectionClosedError, ConnectTimeoutError,
                                         EndpointConnectionError, ReadTimeoutError)
        try:
            session = boto3.Session(profile_name=self.settings.get("AWS_PROFILE") or None, region_name=self.region)
            # One try only: the runner does the retries, so the spending limit holds.
            client = session.client("bedrock-runtime", config=Config(
                read_timeout=self.timeout, retries={"total_max_attempts": 1}))
            return client.converse(modelId=self.model, **body)
        except ReadTimeoutError:
            raise CallError("no answer within %d seconds" % self.timeout, billed=True)
        except ClientError as err:
            raise error_for(dig(err.response, "ResponseMetadata", "HTTPStatusCode") or 0,
                            str(dig(err.response, "Error", "Message") or ""))
        except (EndpointConnectionError, ConnectTimeoutError) as err:
            raise CallError("could not connect: " + type(err).__name__, retry=True)
        except ConnectionClosedError:
            raise CallError("connection lost", billed=True)
        except BotoCoreError as err:  # no sign-in, an expired one, no such profile
            raise CallError("AWS: " + type(err).__name__, fatal=True)
