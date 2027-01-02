# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Haskell: Cabal, Stack and GHCi."""
from shallnotparse.execution import QUOTE, Language

HASKELL = Language(__name__, "Haskell", code=".hs .lhs", tools="cabal stack ghc runghc runhaskell", calls=r"\b(?:callProcess|readProcess|callCommand|system|proc)\b" + QUOTE)

HASKELL.program("haskell", "build", "Setup.hs Setup.lhs", "Cabal runs it")
HASKELL.program("haskell", "run", ".ghci", "GHCi runs it when it starts in the folder")
HASKELL.setting("haskell", "build", "*.hs", "Runs inside the compiler", r"(\b(?:runIO|unsafeRunIO)\b)", "ghc -fno-code A.hs", True)

HASKELL.hands_off("build_tools", "build", "*.cabal", r"^[ \t]{0,20}(?:c|cxx)-sources:", "Builds its C or C++ part")
