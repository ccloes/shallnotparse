# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Ruby: Bundler, Rake, gems, RuboCop and RSpec."""
from shallnotparse.execution import QUOTE, Language

RUBY = Language(__name__, "Ruby", code=".rb .rake .erb", tools="ruby gem bundle bundler rake irb rails",
                calls=r"(?:\b(?:system|exec|spawn|sh|Open3\.\w{1,20}|IO\.popen)\b" + QUOTE + r"|%x[({\[]|[=(][ \t]{0,3}`)",
                loads=r"\b(?:Fiddle\.dlopen|ffi_lib)\b[^\n]{0,80}?[\"']([^\"'\n]{1,120}\.(?:so|dll|dylib|bundle))[\"']")

RUBY.program("gemfile", "install", "Gemfile gems.rb *.gemspec", "Bundler runs it", "bundle list")
RUBY.program("ruby-extensions", "install", "extconf.rb", "Runs when the gem is installed")
RUBY.program("rubygems-plugin", "any", "rubygems_plugin.rb", "RubyGems runs it with every command, once this gem is installed", "gem list")
RUBY.program("rakefile", "build", "Rakefile *.rake", "Rake runs it", "rake -T")
RUBY.setting("ruby-tools", "test", ".rubocop.yml .rspec", "RuboCop or RSpec runs this Ruby code", r"(<%[^\n]{1,300})", "rubocop --version")
RUBY.setting("ruby-tools", "test", ".rubocop.yml .rspec", "RuboCop or RSpec loads this file",
             r"^(?:require:|--require|[ \t]{0,20}-)[ \t]{0,5}(\.{1,2}/[^\n]{1,300})", "rubocop --version", True)
RUBY.program("ruby-tools", "run", ".irbrc", "IRB runs it when it starts in the folder")

RUBY.hands_off("build_tools", "install", "extconf.rb", r"\bcreate_makefile\b", "Builds its C or C++ part")
RUBY.hands_off("rust", "install", "extconf.rb", r"\bcreate_rust_makefile\b", "Builds its Rust part")
RUBY.usually_calls("*rake*", "javascript")
