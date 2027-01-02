# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""OCaml: Dune and opam."""
from shallnotparse.execution import Language

OCAML = Language(__name__, "OCaml", code=".ml .mli", tools="ocaml dune opam ocamlfind")

OCAML.setting("ocaml", "build", "dune", "Dune runs this command", r"(\((?:run|system|bash)[ \t\n]{1,10}[^\n]{1,300})")
OCAML.setting("ocaml", "install", "*.opam", "opam runs these commands", r"^(?:build|install):[ \t]{0,5}\[[ \t\n]{0,10}([^\n]{1,300})")

OCAML.hands_off("build_tools", "build", "dune", r"\(foreign_stubs\b|\(c_names\b", "Builds its C or C++ part")
