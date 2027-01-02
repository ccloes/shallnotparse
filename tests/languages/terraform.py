# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/terraform.py."""
SHOWN = [
    ("terraform", "run", {"main.tf": 'data "external" "a" {\n  program = ["touch", "x"]\n}\n'}),
]
WARNS = []
QUIET = [
    {"main.tf": 'resource "null_resource" "a" {}\n'},
]
HANDS_OFF = []
