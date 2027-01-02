# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Go: the exception. Building a Go program runs nothing from the repo."""
from shallnotparse.execution import QUOTE, Language

GO = Language(__name__, "Go", code=".go", tools="go gofmt", calls=r"\bexec\.Command(?:Context)?\((?:[\w.()]{1,40},[ \t]{0,3})?" + QUOTE,
              loads=r"\bplugin\.Open\([^\n]{0,80}?\"([^\"\n]{1,120}\.so)\"")

GO.setting("go-generate", "run", "*.go", "`go generate` runs this", r"^//go:generate[ \t]{1,5}([^\n]{1,300})")
GO.leave_out("go-build", "building runs nothing from the repo")
GO.leave_out("go-test", "tests run the code that they test, in every language")
GO.leave_out("go-toolchain", "the program comes from Go's own servers")

GO.hands_off("build_tools", "build", "*.go", r"^import[ \t]{1,5}\"C\"", "Builds its C part with cgo")
