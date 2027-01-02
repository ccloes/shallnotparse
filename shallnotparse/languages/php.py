# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""PHP: Composer and PHPUnit."""
from shallnotparse.execution import QUOTE, Language
from shallnotparse.util import as_dict

PHP = Language(__name__, "PHP", code=".php", tools="php composer phpunit", calls=r"(?<![\w>:])(?:exec|shell_exec|system|passthru|proc_open|popen)\(" + QUOTE,
               loads=r"\bFFI::cdef\([^\n]{0,200}?[\"']([^\"'\n]{1,120}\.(?:so|dll|dylib))[\"']")


@PHP.json_setting("composer-scripts", "install", "composer.json", "Composer runs these scripts", "composer dump-autoload")
def composer_scripts(config):
    scripts = as_dict(config.get("scripts"))
    return [scripts[key] for key in scripts if key.startswith(("pre-", "post-")) and scripts[key]]


@PHP.json_setting("composer-plugins", "install", "composer.json", "The repo allows these Composer plugins", "composer show")
def composer_plugins(config):
    allowed = as_dict(config.get("config")).get("allow-plugins")
    return ["all"] if allowed is True else [name for name, on in as_dict(allowed).items() if on is True]


PHP.setting("phpunit", "test", "phpunit.xml phpunit.xml.dist phpunit.dist.xml", "PHPUnit runs this file first",
            r"\bbootstrap[ \t]{0,5}=[ \t]{0,5}\"([^\"]{1,300})", "phpunit --list-tests", True)
