# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/php.py."""
SHOWN = []
WARNS = [
    ("language-handoff", {"composer.json": '{"scripts": {"post-install-cmd": "python3 x.py"}}'}),
    ("language-handoff", {"a.php": "<?php FFI::cdef('int x();', 'libx.so');\n", "libx.so": b"\x7fELF"}),
]
QUIET = [
    {"composer.json": '{"scripts": {"test": "python3 x.py", "post-install-cmd": "@php artisan x"}}'},
    {"a.php": "<?php $pdo->exec('node');\n"},
]
HANDS_OFF = [
    ("javascript", "run", {"a.php": "<?php exec('node x.js');\n"}),
]
