# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Julia packages."""
from shallnotparse.execution import QUOTE, Language

JULIA = Language(__name__, "Julia", code=".jl", tools="julia", calls=r"\brun\(" + QUOTE)

JULIA.program("julia", "install", "deps/build.jl", "Julia runs it when the package is installed")
