# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/ruby.py."""
SHOWN = [
    ("rubygems-plugin", "any", {"lib/rubygems_plugin.rb": "Gem.post_install { |x| puts x }\n"}),
    ("ruby-tools", "test", {".rspec": "--require ./spec/x\n"}),
]
WARNS = [
    ("build-download", {"ext/extconf.rb": "URI.open(URL)\nFile.chmod(0755, 'x')\nsystem('./x')\n"}),
    ("language-handoff", {"extconf.rb": "system('python3', 'x.py')\n"}),
    ("language-handoff", {"Gemfile": "gem 'x'\n", "a.rb": "Fiddle.dlopen('ext/libx.so')\n", "ext/libx.so": b"\x7fELF"}),
]
QUIET = [
    {"Gemfile": "gem 'rake'\n"},
    {"a.rb": "# `node` is a Node\n"},
]
HANDS_OFF = [
    ("build_tools", "install", {"extconf.rb": "require 'mkmf'\ncreate_makefile('x')\n"}),
    ("rust", "install", {"extconf.rb": "require 'rb_sys/mkmf'\ncreate_rust_makefile('x')\n"}),
    ("javascript", "build", {"Rakefile": "task(:js) { sh 'npm ci' }\n"}),
    ("python", "run", {"a.rb": "x = `python3 x.py`\n"}),
]
