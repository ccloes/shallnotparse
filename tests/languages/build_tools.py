# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/build_tools.py."""
SHOWN = [
    ("cmake", "build", {"cmake/x.cmake": "execute_process(COMMAND touch x)\n"}),
    ("bazel", "any", {"tools/bazel": "#!/bin/sh\n"}),
    ("bazel", "any", {".bazelrc": "build --workspace_status_command=tools/status.sh\n"}),
    ("bazel", "build", {"x.bzl": 'def _impl(ctx):\n    ctx.execute(["touch", "x"])\n'}),
]
WARNS = [
    ("build-download", {"Makefile": "all:\n\tcurl -o tool $(URL)\n\tchmod +x tool\n\t./tool\n"}),
]
QUIET = [
    {"Makefile": "all:\n\tpython3 x.py && node y.js && cargo build\n"},  # starting other languages is what Make is for
    {"Makefile": "all:\n\tcurl -o data.csv $(URL)\n\t./tool\n"},
    {"configure.ac": "AC_INIT([curl], [1.0])\nexec 5>&1\nchmod +x curl-config\n"},
]
HANDS_OFF = []
