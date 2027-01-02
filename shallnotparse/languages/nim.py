# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Nim: settings files that are programs."""
from shallnotparse.execution import QUOTE, Language

NIM = Language(__name__, "Nim", code=".nim .nims .nimble", tools="nim nimble", calls=r"\b(?:exec|execCmd|execShellCmd|gorge|gorgeEx|staticExec)\b" + QUOTE)

NIM.program("nim", "build", "config.nims *.nimble", "The compiler or Nimble runs it", "nim dump")
