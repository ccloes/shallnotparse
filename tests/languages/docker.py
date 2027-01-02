# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/docker.py."""
SHOWN = [
    ("docker-build", "build", {"Dockerfile": "FROM alpine\nRUN touch x\n"}),
    ("docker-compose", "run", {"compose.yaml": "services:\n  a:\n    privileged: true\n"}),
]
WARNS = []
QUIET = [
    {"Dockerfile": "FROM alpine\nRUN pip install x && npm ci\n"},
]
HANDS_OFF = []
