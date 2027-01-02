# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Nix: shells and flakes."""
from shallnotparse.execution import Language

NIX = Language(__name__, "Nix")

NIX.setting("nix", "run", "flake.nix shell.nix default.nix", "Nix runs this in your shell", r"\bshellHook[ \t]{0,5}=[ \t]{0,5}([^\n]{1,300}(?:\n[^\n]{1,200})?)")
