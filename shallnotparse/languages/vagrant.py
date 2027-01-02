# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Vagrant."""
from shallnotparse.execution import Language

VAGRANT = Language(__name__, "Vagrant")

VAGRANT.program("vagrant", "run", "Vagrantfile", "Vagrant runs it on your machine, not only inside the virtual one", "vagrant status")
