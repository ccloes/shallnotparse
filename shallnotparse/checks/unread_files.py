# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Files that are built so that a scanner does not read them in full."""
from shallnotparse.api import text_check


@text_check()
def cut_file(file):
    if file.cut:  # malware loaders are padded with megabytes of text to get past scanners
        yield file.flag("high" if file.is_code or file.is_agent else "medium", "too-big",
                        "Too big to scan in full: the rest was not checked")


@text_check()
def nul_bytes(file):
    if file.has_nul:
        yield file.flag("high" if file.is_agent else "low", "nul-bytes",
                        "Text file with NUL bytes, which make many tools skip it as binary")
