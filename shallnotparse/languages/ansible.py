# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Ansible."""
from shallnotparse.execution import Language

ANSIBLE = Language(__name__, "Ansible")

ANSIBLE.setting("ansible", "any", "ansible.cfg", "Ansible loads programs from here. An inventory can be one too",
                r"^[ \t]{0,20}((?:inventory|library|\w{1,30}_plugins)[ \t]{0,5}=[^\n]{1,300})", "ansible-playbook --syntax-check p.yml")
