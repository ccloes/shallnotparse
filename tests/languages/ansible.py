# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/ansible.py."""
SHOWN = []
WARNS = []
QUIET = [
    {"ansible.cfg": "[defaults]\nhost_key_checking = true\ninventory = hosts\n"},
]
HANDS_OFF = []
