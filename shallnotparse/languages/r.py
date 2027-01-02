# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""R packages and the files that R reads when it starts."""
from shallnotparse.execution import QUOTE, Language

R = Language(__name__, "R", code=".r .rmd", tools="Rscript", calls=r"(?<![\w.])system2?\(" + QUOTE,
             loads=r"\bdyn\.load\([^\n]{0,80}?[\"']([^\"'\n]{1,120}\.(?:so|dll|dylib))[\"']")

R.program("r-profile", "open", ".Rprofile", "R runs it when it starts in the folder, and so does RStudio", "Rscript -e 0")
R.setting("r-install", "install", "DESCRIPTION", "R runs the code of this package when it is installed", r"^(Package:[^\n]{1,100})", program=True)
R.program("r-install", "install", "src/install.libs.R configure.win", "R runs it when the package is installed")

R.hands_off("rust", "install", "src/Makevars src/Makevars.in src/Makevars.win", r"\bcargo\b", "Builds its Rust part")
