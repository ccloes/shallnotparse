# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/elixir.py."""
SHOWN = []
WARNS = [
    ("language-handoff", {"mix.exs": 'System.cmd("python3", ["x.py"])\n'}),
]
QUIET = [
    {"mix.exs": "defmodule A do\nend\n"},
]
HANDS_OFF = [
    ("rust", "build", {"mix.exs": 'defp deps, do: [{:rustler, "~> 0.36"}]\n'}),
    ("build_tools", "build", {"mix.exs": "compilers: [:elixir_make]\n"}),
    ("javascript", "build", {"mix.exs": 'System.cmd("npm", ["ci"])\n'}),
]
