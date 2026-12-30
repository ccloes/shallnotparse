# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Things that can't be reviewed as text in this repo."""
from shallnotparse.api import binary_check, symlink_check
from shallnotparse.checks.secrets import SECRET


@symlink_check
def symlink_escape(link):
    if link.leaves_repo:
        yield link.flag("high" if SECRET.search(link.target) else "medium", "symlink-escape",
                        "Symlink points outside the repo", link.raw_target)


@binary_check
def compiled_binary(file):
    yield file.flag("medium", "binary", "Compiled binary that cannot be reviewed as text")
