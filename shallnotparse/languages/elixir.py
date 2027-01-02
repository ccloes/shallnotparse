# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Elixir: Mix and IEx."""
from shallnotparse.execution import QUOTE, Language

ELIXIR = Language(__name__, "Elixir", code=".ex .exs", tools="mix elixir iex", calls=r"\bSystem\.(?:cmd|shell)\(" + QUOTE)

ELIXIR.program("elixir", "build", "mix.exs", "Mix runs it", "mix help")
ELIXIR.program("elixir", "build", ".formatter.exs", "Mix runs it, and so can your editor", "mix format --check-formatted")
ELIXIR.program("elixir", "run", ".iex.exs", "IEx runs it when it starts in the folder")

ELIXIR.hands_off("rust", "build", "mix.exs", r":rustler\b", "Builds its Rust part")
ELIXIR.hands_off("build_tools", "build", "mix.exs", r":elixir_make\b", "Builds its C or C++ part")
ELIXIR.usually_calls("mix.exs", "javascript")
