# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Code that runs when a package is installed or Python starts."""
import re

from shallnotparse.api import as_dict, json_check, text_check


@json_check("package.json")
def npm_scripts(file, config):
    scripts = as_dict(config.get("scripts"))
    for key in ("preinstall", "install", "postinstall", "prepare"):
        if scripts.get(key):
            yield file.flag("low" if key == "prepare" else "medium", "install-script",
                            "npm %s script runs at install" % key, scripts[key])


@text_check("setup.py")
def setup_py(file):
    match = re.search(r"\b(subprocess|os\.system|urlopen|requests\.\w|exec\(|eval\()", file.text)
    if match:
        yield file.flag_match("medium", "setup-py", "setup.py runs commands or uses the network at install", match)


@text_check("*.pth")
def python_pth(file):
    if re.search(r"^import\s", file.text, re.M):
        yield file.flag("high", "python-pth", "Python .pth file that runs code at startup")
