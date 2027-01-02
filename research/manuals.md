<!-- Made by research.py from the data files. Edit those, then run: python3 -I research/research.py build -->

# Manuals

200 pages from the makers of the tools, which [the map of how a repo runs code](execution.md) rests on. The data is in [manuals.bib](manuals.bib). They are not ranked: a tool's own manual is the first place to ask what the tool does.

### ansible2026inventory

Ansible project. ["Working with dynamic inventory - Ansible Community Documentation"](https://docs.ansible.com/projects/ansible/latest/inventory_guide/intro_dynamic_inventory.html).

- **What it covers:** In an inventory folder, executable files count as dynamic sources and most others as static text.
- **Used for:** [ansible](execution.md#ansible)
- **Version:** latest
- **Date on the page:** 2026-12-21
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### ansible2026playbook

Ansible project. ["ansible-playbook - Ansible Community Documentation"](https://docs.ansible.com/ansible/latest/cli/ansible-playbook.html).

- **What it covers:** Describes --list-hosts as listing and executing nothing else, and --syntax-check as checking without executing the playbook.
- **Used for:** [ansible](execution.md#ansible)
- **Version:** latest
- **Date on the page:** 2026-12-21
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### ansible2027config

Ansible project. ["Ansible Configuration Settings - Ansible Community Documentation"](https://docs.ansible.com/projects/ansible/latest/reference_appendices/config.html).

- **What it covers:** Gives the search order (variable, current folder, home, /etc), that only the first match is used, that a world-writable current folder is skipped, and the settings that hold plugin and module paths.
- **Used for:** [ansible](execution.md#ansible)
- **Version:** latest
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### ant2027buildfile

Apache Ant. ["Writing a Simple Buildfile"](https://ant.apache.org/manual/using.html).

- **What it covers:** Top-level tasks form an implicit target that always runs as the project is initialized, even with -projecthelp; since 1.6 any task may be top-level.
- **Used for:** [sbt-ant](execution.md#sbt-ant)
- **Version:** current (unversioned)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### anthropic2027headless

Anthropic. ["Run Claude Code programmatically"](https://code.claude.com/docs/en/headless).

- **What it covers:** Warns that -p without --bare runs project hooks and connects project MCP servers with no dialog, and explains bare mode.
- **Used for:** [claude-code-settings](execution.md#claude-code-settings)
- **Checked:** opened 2027-01-02, read in full

### anthropic2027mcp

Anthropic. ["Connect Claude Code to tools via MCP"](https://code.claude.com/docs/en/mcp).

- **What it covers:** Describes the approval, how to reset it, the kinds of session that skip it, and that committed approvals don't count in an untrusted folder.
- **Used for:** [agent-mcp-servers](execution.md#agent-mcp-servers)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### anthropic2027permissions

Anthropic. ["Configure permissions, section What runs before you trust a folder"](https://code.claude.com/docs/en/permissions#what-runs-before-you-trust-a-folder).

- **What it covers:** A table of what a repo can supply and whether it is used when only a parent was trusted, or under -p in a folder never trusted, with ways to limit it. Shows that under -p the project's servers connect whether approved or not, while a headersHelper stays off.
- **Used for:** [claude-code-settings](execution.md#claude-code-settings)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### apple2027build

Apple. ["Running custom scripts during a build"](https://developer.apple.com/documentation/xcode/running-custom-scripts-during-a-build.md).

- **What it covers:** Explains when script phases run and with what environment.
- **Used for:** [swift-xcode](execution.md#swift-xcode)
- **Checked:** opened 2027-01-02, read in full

### bashcompletion2027make

bash-completion project. ["completions/make"](https://github.com/scop/bash-completion).

- **What it covers:** Read from the installed package (/usr/share/bash-completion/completions/make, lines 155-158), not from this page: the completion function runs make with -npq on the current makefile and filters its output for target names.
- **Used for:** [make](execution.md#make)
- **Version:** 2.11
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached
- **Remark:** Read in the file that Ubuntu 24.04 installs, version 2.11, and tried. The address is the project's page.

### bazel2027bazelisk

Bazel. ["GitHub - bazelbuild/bazelisk: A user-friendly launcher for Bazel."](https://github.com/bazelbuild/bazelisk).

- **What it covers:** Bazelisk tries to run a wrapper from the tools folder and has a variable to turn that off; it reads the version, optionally with a fork's name, and its settings, including the download base address, from files in the folder tree.
- **Used for:** [bazel](execution.md#bazel)
- **Version:** main branch
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### bazel2027bazelrc

Bazel. ["Write bazelrc configuration files - Bazel Documentation"](https://bazel.build/run/bazelrc).

- **What it covers:** The workspace's .bazelrc is read unless switched off; it can hold startup and per-command options and import other files.
- **Used for:** [bazel](execution.md#bazel)
- **Version:** current (unversioned)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### bazel2027repo

Bazel. ["Repository Rules - Bazel Documentation"](https://bazel.build/external/repo).

- **What it covers:** A repo rule's function runs in the loading phase when a target in that repo is needed, and may do non-hermetic things such as running programs.
- **Used for:** [bazel](execution.md#bazel)
- **Version:** current (unversioned)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### bun2027bunfig

Bun. ["bunfig.toml"](https://bun.com/docs/runtime/bunfig).

- **What it covers:** Defines preload as scripts that run before a file or script, the test form, env, the scanner setting and where the file is read.
- **Used for:** [bun-preload](execution.md#bun-preload)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### bun2027install

Bun. ["bun install"](https://bun.com/docs/pm/cli/install).

- **What it covers:** The project's own install and prepare scripts run, and that --dry-run and --ignore-scripts skip them.
- **Used for:** [npm-dependency-scripts](execution.md#npm-dependency-scripts)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### bun2027lifecycle

Bun. ["Lifecycle scripts"](https://bun.com/docs/pm/lifecycle).

- **What it covers:** Explains the default block, the built-in list, trustedDependencies and the ways to switch scripts off.
- **Used for:** [npm-root-scripts](execution.md#npm-root-scripts)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### cabal2027description

Cabal. ["1. Package Description - <package>.cabal File - Cabal 3.18.1.0 User's Guide"](https://cabal.readthedocs.io/en/stable/cabal-package-description-file.html).

- **What it covers:** Defines the build types, their defaults and the tools run as code generators.
- **Used for:** [haskell](execution.md#haskell)
- **Version:** 3.18.1.0
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### cmake2027fetchcontent

Kitware. ["FetchContent - CMake 4.5.2 Documentation"](https://cmake.org/cmake/help/latest/module/FetchContent.html).

- **What it covers:** Content is fetched at configure time and its top CMakeLists.txt is added with add_subdirectory if present; recommends a commit hash over a branch or tag.
- **Used for:** [cmake](execution.md#cmake)
- **Version:** 4.5.2
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### cmake2027presets

Kitware. ["cmake-presets(7) - CMake 4.5.2 Documentation"](https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html).

- **What it covers:** Presets can set environment, cache variables, generator and toolchain file; the user file shouldn't be checked in but is read if it is there, and it may include files from anywhere.
- **Used for:** [cmake](execution.md#cmake)
- **Version:** 4.5.2
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### cmake2027process

Kitware. ["execute_process - CMake 4.5.2 Documentation"](https://cmake.org/cmake/help/latest/command/execute_process.html).

- **What it covers:** Commands run while the project is being configured, before any build files exist; build-time commands use other functions.
- **Used for:** [cmake](execution.md#cmake)
- **Version:** 4.5.2
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### cocoapods2027podfile

CocoaPods. ["CocoaPods Guides - Podfile Syntax Reference v1.16.1"](https://guides.cocoapods.org/syntax/podfile.html).

- **What it covers:** Describes the hooks and when each is called.
- **Used for:** [cocoapods](execution.md#cocoapods)
- **Version:** 1.16.1
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### cocoapods2027podspec

CocoaPods. ["CocoaPods Guides - Podspec Syntax Reference v1.16.1"](https://guides.cocoapods.org/syntax/podspec.html).

- **What it covers:** When prepare_command and script phases run, the exception for local pods and the warning.
- **Used for:** [cocoapods](execution.md#cocoapods)
- **Version:** 1.16.1
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### composer2027cli

Composer. ["Command-line interface / Commands - Composer"](https://getcomposer.org/doc/03-cli.md).

- **What it covers:** Describes --no-scripts, --no-plugins, COMPOSER_SKIP_SCRIPTS, --dry-run and --download-only.
- **Used for:** [composer-scripts](execution.md#composer-scripts)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### composer2027config

Composer. ["Config - Composer"](https://getcomposer.org/doc/06-config.md).

- **What it covers:** Gives the empty default of allow-plugins and the version that brought it in.
- **Used for:** [composer-plugins](execution.md#composer-plugins)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### composer2027plugins

Composer. ["Setting up and using plugins - Composer"](https://getcomposer.org/doc/articles/plugins.md).

- **What it covers:** When plugins are loaded, from the project and globally, and how --no-plugins and the allow list work.
- **Used for:** [composer-plugins](execution.md#composer-plugins)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### composer2027safely

Composer. ["How do I install untrusted packages safely? Is it safe to run Composer as superuser or root? - Composer"](https://getcomposer.org/doc/faqs/how-to-install-untrusted-packages-safely.md).

- **What it covers:** Warns that install, update and exec give third-party code full access to the account, recommends both switches and a container, and explains the rule for root.
- **Used for:** [composer-plugins](execution.md#composer-plugins)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### composer2027schema

Composer. ["The composer.json schema - Composer"](https://getcomposer.org/doc/04-schema.md).

- **What it covers:** Only the root package's config counts. Listed files are included whenever the autoload file is included, and in which order.
- **Used for:** [phpunit](execution.md#phpunit)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### composer2027scripts

Composer. ["Scripts - Composer"](https://getcomposer.org/doc/articles/scripts.md).

- **What it covers:** Only the root package's scripts run, and lists the events with the commands that raise them.
- **Used for:** [composer-scripts](execution.md#composer-scripts)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### conan2027inspect

Conan (JFrog). ["conan inspect - conan 2.36.0 documentation"](https://docs.conan.io/2/reference/commands/inspect.html).

- **What it covers:** The command shows a recipe's public attributes and evaluates naming and version methods of the recipe on the way.
- **Used for:** [scons-conan](execution.md#scons-conan)
- **Version:** 2.36.0
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### dart2027hooks

Dart. ["Hooks"](https://dart.dev/tools/hooks).

- **What it covers:** Which commands run hooks, from which version, and how the environment is limited.
- **Used for:** [dart-ocaml](execution.md#dart-ocaml)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### deno2027tutorial

Deno. ["Run npm lifecycle scripts"](https://docs.deno.com/examples/npm_lifecycle_scripts_tutorial/).

- **What it covers:** Shows the allowScripts field in deno.json and that a plain install then runs the listed packages' scripts.
- **Used for:** [npm-dependency-scripts](execution.md#npm-dependency-scripts)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### direnv2027cmd

direnv. ["internal/cmd/rc.go (source)"](https://raw.githubusercontent.com/direnv/direnv/master/internal/cmd/rc.go).

- **What it covers:** The allow record's name is a hash over the absolute path and the file's bytes, while the deny record hashes the path only.
- **Used for:** [direnv](execution.md#direnv)
- **Version:** master
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### direnv2027man

direnv. ["DIRENV 1 "2019" direnv "User Manuals""](https://direnv.net/man/direnv.1.html).

- **What it covers:** Describes the check before each prompt, execution in a bash sub-shell, allow, deny and edit, and why new files are blocked.
- **Used for:** [direnv](execution.md#direnv)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### docker2024frontend

Docker. ["Custom Dockerfile syntax"](https://docs.docker.com/build/buildkit/frontend/).

- **What it covers:** The first line can choose an external front end, shipped as an image and run in a container sandbox; a build argument overrides it.
- **Used for:** [docker-build](execution.md#docker-build)
- **Version:** current
- **Date on the page:** 2024-09-02
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### docker2026dockerfile

Docker. ["Dockerfile reference"](https://docs.docker.com/reference/dockerfile/).

- **What it covers:** RUN executes commands to make a new layer; insecure mode and host network need entitlements on both daemon and request.
- **Used for:** [docker-build](execution.md#docker-build)
- **Version:** current
- **Date on the page:** 2026-11-19
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### docker2026model

Docker. ["Trust model for Compose files"](https://docs.docker.com/compose/trust-model/).

- **What it covers:** Compose treats every file as trusted: requested privileges are applied as written, providers run programs on the host, file reads aren't limited to the project. Advises checking the output of config first.
- **Used for:** [docker-compose](execution.md#docker-compose)
- **Version:** current
- **Date on the page:** 2026-12-04
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### docker2026services

Docker. ["Use provider services"](https://docs.docker.com/compose/how-tos/provider-services/).

- **What it covers:** The provider type may name a Docker CLI plugin, a program on the PATH, or a path to a program or script.
- **Used for:** [docker-compose](execution.md#docker-compose)
- **Version:** current
- **Date on the page:** 2026-12-04
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### dotnet2027builds

.NET project system (Microsoft). ["Design-time builds"](https://raw.githubusercontent.com/dotnet/project-system/main/docs/design-time-builds.md).

- **What it covers:** Explains that these builds are started by the IDE on project load and change, run out of sight, call extra MSBuild targets, and can be extended by packages.
- **Used for:** [visual-studio-open](execution.md#visual-studio-open)
- **Version:** main
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### dune2027syntax

Dune. ["OCaml Syntax - Dune documentation"](https://dune.readthedocs.io/en/stable/advanced/ocaml-syntax.html).

- **What it covers:** A dune file with that first line is taken as an OCaml script.
- **Used for:** [dart-ocaml](execution.md#dart-ocaml)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### elixir2027format

Elixir. ["mix format - Mix v1.20.5"](https://mix.hexdocs.pm/Mix.Tasks.Format.html).

- **What it covers:** The file is evaluated to get its options, and that plugins lead to a compile first.
- **Used for:** [elixir](execution.md#elixir)
- **Version:** 1.20.5
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### elixir2027iex

Elixir. ["IEx - IEx v1.20.5"](https://iex.hexdocs.pm/IEx.html).

- **What it covers:** Gives the search order and says the file is evaluated as if typed in the shell.
- **Used for:** [elixir](execution.md#elixir)
- **Version:** 1.20.5
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### elixir2027mix

Elixir. ["Mix - Mix v1.20.5"](https://mix.hexdocs.pm/Mix.html).

- **What it covers:** Describes the project module in mix.exs, aliases that override tasks, and MIX_EXS.
- **Used for:** [elixir](execution.md#elixir)
- **Version:** 1.20.5
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### eslint2027configuration

ESLint. ["Configuration Files - ESLint - Pluggable JavaScript Linter"](https://eslint.org/docs/latest/use/configure/configuration-files).

- **What it covers:** Lists the file names and explains the search from the linted file's folder upward.
- **Used for:** [js-config](execution.md#js-config)
- **Version:** 10.17.0
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### flake82027configuration

PyCQA. ["Configuring Flake8 - flake8 7.5.0 documentation"](https://flake8.pycqa.org/en/latest/user/configuration.html).

- **What it covers:** Names the three config files and explains the section for plugins in the repo and its paths option.
- **Used for:** [python-linters](execution.md#python-linters)
- **Version:** 7.5.0
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### ghc2027ghci

GHC. ["3. Using GHCi - Glasgow Haskell Compiler 9.14.2 User's Guide"](https://downloads.haskell.org/ghc/latest/docs/users_guide/ghci.html).

- **What it covers:** Documents the local-config setting, its default and the reason for it.
- **Used for:** [haskell](execution.md#haskell)
- **Version:** 9.14.2
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### ghc2027haskell

GHC. ["6.13. Template Haskell - Glasgow Haskell Compiler 9.14.1 User's Guide"](https://downloads.haskell.org/ghc/latest/docs/users_guide/exts/template_haskell.html).

- **What it covers:** Code in top-level splices runs at compile time.
- **Used for:** [haskell](execution.md#haskell)
- **Version:** 9.14.1
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### ghc2027safe

GHC. ["6.18. Safe Haskell - Glasgow Haskell Compiler 9.15.20260306 User's Guide"](https://ghc.gitlab.haskell.org/ghc/doc/users_guide/exts/safe_haskell.html).

- **What it covers:** Template Haskell can run any code while compiling, that flags can start other programs, and that compiling untrusted code needs precautions.
- **Used for:** [haskell](execution.md#haskell)
- **Version:** 9.15.20260306
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### git2026githooks

Git. ["githooks Documentation"](https://git-scm.com/docs/githooks).

- **What it covers:** Lists the hooks and their triggers, the default folder, the need for the executable bit, and that post-checkout also follows a clone.
- **Used for:** [git-hooks](execution.md#git-hooks)
- **Version:** 2.98.0
- **Date on the page:** 2026-12-21
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### git2026gitsecurityboundary

Git. ["gitsecurityboundary Documentation"](https://git-scm.com/docs/gitsecurityboundary).

- **What it covers:** Separates safe use of a cloned repo from unsafe use of a copied or unpacked one, gives the cleaning command, and says that enabling a repo's own hook, filter or helper means trusting it.
- **Used for:** [git-config](execution.md#git-config)
- **Version:** 2.98.0
- **Date on the page:** 2026-12-21
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### git2027breakingchanges

Git. ["BreakingChanges Documentation"](https://git-scm.com/docs/BreakingChanges).

- **What it covers:** Sets out the attack, including the shell prompt case, as the reason for changing the default in Git 3.0.
- **Used for:** [git-bare-inside](execution.md#git-bare-inside)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### git2027core

Git. ["Documentation/config/core.adoc (git-config source)"](https://raw.githubusercontent.com/git/git/master/Documentation/config/core.adoc).

- **What it covers:** Defines core.fsmonitor as either the built-in daemon or the path of a hook command used by commands that refresh the index, and core.hooksPath as the place hooks are looked up.
- **Used for:** [git-config](execution.md#git-config)
- **Version:** 2.98 (master)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### git2027gitattributes

Git. ["gitattributes Documentation"](https://git-scm.com/docs/gitattributes).

- **What it covers:** Describes each driver, its trigger and that a missing definition makes the filter a pass-through.
- **Used for:** [git-attributes](execution.md#git-attributes)
- **Version:** 2.56.0
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### git2027gitmodules

Git. ["Documentation/gitmodules.adoc (gitmodules(5) source)"](https://raw.githubusercontent.com/git/git/master/Documentation/gitmodules.adoc).

- **What it covers:** Lists the update values a repo may set and excludes commands for security.
- **Used for:** [git-submodules](execution.md#git-submodules)
- **Version:** 2.98 (master)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### git2027manual

Git. ["Documentation/git.adoc, section SECURITY (git(1) source)"](https://raw.githubusercontent.com/git/git/master/Documentation/git.adoc).

- **What it covers:** Clone doesn't copy config and hooks, so cloning and reading the log is generally safe, while running git in a .git folder from someone else is not, and recommends a clean clone first.
- **Used for:** [git-hooks](execution.md#git-hooks)
- **Version:** 2.98 (master)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### git2027safe

Git. ["Documentation/config/safe.adoc (git-config source)"](https://raw.githubusercontent.com/git/git/master/Documentation/config/safe.adoc).

- **What it covers:** Explains the ownership check, and that the safe.* settings count only from system, global or command line, not from the repo. Gives both values, the present default and the planned one.
- **Used for:** [git-bare-inside](execution.md#git-bare-inside)
- **Version:** 2.98 (master)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### git2027submodule

Git. ["git-submodule Documentation"](https://git-scm.com/docs/git-submodule).

- **What it covers:** A custom update command is supported only through git config, not .gitmodules, and that init never copies one from the repo.
- **Used for:** [git-submodules](execution.md#git-submodules)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### github2026scripts

GitHub. ["npm bulk trusted publishing config and script security now generally available - GitHub Changelog"](https://github.blog/changelog/2026-02-18-npm-bulk-trusted-publishing-config-and-script-security-now-generally-available/).

- **What it covers:** Explains that a git dependency's .npmrc can change the git program and so run code with --ignore-scripts on, and introduces --allow-git.
- **Used for:** [npmrc](execution.md#npmrc)
- **Version:** npm 11.10.0
- **Date on the page:** 2026-02-18
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### github2027forks

GitHub. ["Approving workflow runs from forks"](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/approve-runs-from-forks).

- **What it covers:** Describes the approval steps and the 30-day limit.
- **Used for:** [github-actions](execution.md#github-actions)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### github2027hooks

GitHub. ["GitHub Copilot hooks reference"](https://docs.github.com/en/copilot/reference/hooks-reference).

- **What it covers:** Lists the files read in a repo, Claude Code's included, and the admission needed for them.
- **Used for:** [other-agent-hooks](execution.md#other-agent-hooks)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### github2027workflows

GitHub. ["Events that trigger workflows"](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows).

- **What it covers:** Workflows are off in forks at first, that fork pull requests get a read-only token and no secrets, and warns about running untrusted code under pull_request_target.
- **Used for:** [github-actions](execution.md#github-actions)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### gnu2027auto

GDB (sourceware.org). ["Auto-loading"](https://sourceware.org/gdb/current/onlinedocs/gdb.html/Auto_002dloading.html).

- **What it covers:** Lists the kinds of file loaded, how to switch each off, and the safe path condition.
- **Used for:** [gdb-init](execution.md#gdb-init)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### gnu2027emacs

Free Software Foundation. ["GNU Emacs Manual (emacs.info in the package emacs-common-non-dfsg 1:29.2+1-1), nodes Safe File Variables and Directory Variables"](https://archive.ubuntu.com/ubuntu/pool/multiverse/e/emacs-non-dfsg/emacs-common-non-dfsg_29.2%2b1-1_all.deb).

- **What it covers:** Sets out which values need a yes, the possible answers, the variables that change the behaviour, and that unsafe directory variables get the same treatment as unsafe file variables.
- **Used for:** [emacs-dir-locals](execution.md#emacs-dir-locals)
- **Version:** 29.2
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached
- **Remark:** Read in the manual that Ubuntu 24.04 packages, because the site could not be opened.

### gnu2027execution

GNU Project / FSF. ["Instead of Execution (GNU make)"](https://www.gnu.org/software/make/manual/html_node/Instead-of-Execution.html).

- **What it covers:** -n, -t and -q leave out recipes except lines that start with + or contain $(MAKE) or $(MAKE); recipes that update included makefiles run as well.
- **Used for:** [make](execution.md#make)
- **Version:** current manual (page prints no version)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### gnu2027invocation

GNU Project / FSF. ["autoreconf Invocation - Autoconf"](https://www.gnu.org/software/autoconf/manual/autoconf-2.68/html_node/autoreconf-Invocation.html).

- **What it covers:** Autoreconf calls the family of generator tools in the given folders and their subfolders.
- **Used for:** [autotools-meson-ninja](execution.md#autotools-meson-ninja)
- **Version:** 2.68
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### gnu2027makefiles

GNU Project / FSF. ["Reading Makefiles (GNU make)"](https://www.gnu.org/software/make/manual/html_node/Reading-Makefiles.html).

- **What it covers:** Make reads everything first and runs recipes second; immediate parts are expanded in the first phase, and the right side of != goes to the shell right away.
- **Used for:** [make](execution.md#make)
- **Version:** current manual (page prints no version)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### go2022chain

The Go Authors. ["How Go Mitigates Supply Chain Attacks - The Go Programming Language"](https://go.dev/blog/supply-chain).

- **What it covers:** States as a design goal that neither fetching nor building lets the code run, while noting that running it later still does. Notes that any package in a build can define an init function, with no boundary between packages.
- **Used for:** [go-build](execution.md#go-build)
- **Date on the page:** 2022-03-31
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### go2026cgo

The Go Authors. ["cgo command - cmd/cgo - Go Packages"](https://pkg.go.dev/cmd/cgo).

- **What it covers:** Only some flags are allowed from source for security reasons, and how to allow more or turn cgo off.
- **Used for:** [go-build](execution.md#go-build)
- **Version:** go1.27.5
- **Date on the page:** 2026-12-08
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### go2026cmd

The Go Authors. ["go command - cmd/go - Go Packages"](https://pkg.go.dev/cmd/go).

- **What it covers:** Generate is never run automatically by build or test, and that -n only prints. A separate test binary is executed for each package, and that vet runs as part of go test. -vettool selects another analysis program.
- **Used for:** [go-generate](execution.md#go-generate), [go-test](execution.md#go-test)
- **Version:** go1.27.5
- **Date on the page:** 2026-12-08
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### go2027release

The Go Authors. ["Go 1.28 Release Notes - The Go Programming Language"](https://go.dev/doc/go1.28).

- **What it covers:** Adds an opt-in mode to lower the risk of code execution while building or inspecting untrusted modules, and lists what it does not cover. Restricted mode forces cgo off and refuses C-dependent options. Counts go run, go test without -c, go generate and go tool as commands that run code on purpose.
- **Used for:** [go-build](execution.md#go-build)
- **Version:** Go 1.28 draft, release expected February 2027
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### go2027toolchain

The Go Authors. ["Go Toolchains - The Go Programming Language"](https://go.dev/doc/toolchain).

- **What it covers:** Explains when Go runs another toolchain, the PATH search before any download, the default, and the checksum check.
- **Used for:** [go-toolchain](execution.md#go-toolchain)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### google2027configuration

Google. ["Gemini CLI configuration"](https://geminicli.com/docs/reference/configuration/).

- **What it covers:** Describes the discovery and call commands, server commands and hooks, and gives folder trust as on by default.
- **Used for:** [agent-mcp-servers](execution.md#agent-mcp-servers), [gemini-settings](execution.md#gemini-settings)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### google2027folders

Google. ["Trusted Folders"](https://geminicli.com/docs/cli/trusted-folders/).

- **What it covers:** Describes the dialog, what an untrusted folder loses, the error in headless runs and the ways to skip; states that the feature is off by default.
- **Used for:** [gemini-settings](execution.md#gemini-settings)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### gradle2027environment

Gradle. ["Build Environment Configuration"](https://docs.gradle.org/current/userguide/build_environment.html).

- **What it covers:** The file may sit in the project root; it can choose the daemon's JVM arguments and Java home. User-level values override project-level ones, and systemProp lines count only in the root project.
- **Used for:** [gradle-properties](execution.md#gradle-properties)
- **Version:** 9.9.4
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### gradle2027lifecycle

Gradle. ["Build Lifecycle"](https://docs.gradle.org/current/userguide/build_lifecycle.html).

- **What it covers:** Describes the three phases: init scripts and settings first, then the build file of each project taking part, then the selected tasks.
- **Used for:** [gradle-scripts](execution.md#gradle-scripts)
- **Version:** 9.9.4
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### gradle2027subprojects

Gradle. ["Sharing Build Logic using buildSrc"](https://docs.gradle.org/current/userguide/sharing_build_logic_between_subprojects.html).

- **What it covers:** BuildSrc is compiled ahead of every other build script and its output is put on their classpath.
- **Used for:** [gradle-scripts](execution.md#gradle-scripts)
- **Version:** 9.9.4
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### gradle2027tool

Gradle. ["Securing the Build Tool"](https://docs.gradle.org/current/userguide/securing_build_tool.html).

- **What it covers:** States that build, settings and init scripts and buildSrc code are not sandboxed and run with the user's permissions, and that IDE sync on opening a project executes build logic. The wrapper jar runs before any protection of the build and doesn't verify itself, that the checksum is off by default, and gives the checks to make before the first run in someone else's repo.
- **Used for:** [gradle-scripts](execution.md#gradle-scripts)
- **Version:** 9.9.4
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### gradle2027wrapper

Gradle. ["Gradle Wrapper"](https://docs.gradle.org/current/userguide/gradle_wrapper.html).

- **What it covers:** Lists the wrapper files, the download on first use, and the opt-in checksum, which is checked only when the distribution has not been downloaded yet. Advises verifying the jar before executing it.
- **Used for:** [build-wrappers](execution.md#build-wrappers)
- **Version:** 9.9.4
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### gyp2027inputformatreference

GYP project. ["GYP - Input Format Reference"](https://gyp.gsrc.io/docs/InputFormatReference.md).

- **What it covers:** The text inside a command expansion goes to the system shell, may hold nested variables, and a failing command is an error.
- **Used for:** [binding-gyp](execution.md#binding-gyp)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### hashicorp2027config

HashiCorp. ["Create a Terraform CLI configuration file"](https://developer.hashicorp.com/terraform/cli/config/config-file).

- **What it covers:** With no installation settings of your own, a terraform.d/plugins folder in the current folder is used as a local source of providers, and providers found in such local sources are not fetched from their registry.
- **Used for:** [terraform](execution.md#terraform)
- **Version:** 1.17.x
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### hashicorp2027exec

HashiCorp. ["Perform post-apply operations using provisioners"](https://developer.hashicorp.com/terraform/language/resources/provisioners/local-exec).

- **What it covers:** Local-exec starts a program on the machine where Terraform is installed once the resource exists, or before it is destroyed.
- **Used for:** [terraform](execution.md#terraform)
- **Version:** 1.17.x
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### hashicorp2027sources

HashiCorp. ["Query infrastructure data"](https://developer.hashicorp.com/terraform/language/data-sources).

- **What it covers:** Terraform tries to read data sources in the planning phase and puts it off to apply only if inputs aren't known.
- **Used for:** [terraform](execution.md#terraform)
- **Version:** 1.17.x
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### hashicorp2027vagrantfile

HashiCorp. ["Vagrantfile"](https://developer.hashicorp.com/vagrant/docs/vagrantfile).

- **What it covers:** Written in Ruby, found by walking up the folders, and merged from several files starting with the one in the box.
- **Used for:** [vagrant-nix](execution.md#vagrant-nix)
- **Version:** 2.4.9
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### hatch2027custom

Python Packaging Authority. ["Custom build hook - Hatch"](https://hatch.pypa.io/latest/plugins/build-hook/custom/).

- **What it covers:** Gives the default file, the tables that switch it on and the class it must hold.
- **Used for:** [uv-project](execution.md#uv-project)
- **Version:** 1.18
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### husky2027howto

Husky (typicode). ["How To"](https://typicode.github.io/husky/how-to.html).

- **What it covers:** Recommends calling husky from the prepare script so that it runs after each install, and explains HUSKY=0.
- **Used for:** [hook-managers](execution.md#hook-managers)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### irb2027configurations

IRB. ["Configurations - IRB Documentation"](https://ruby.github.io/irb/Configurations_md.html).

- **What it covers:** Lists the search order, ending with files in the current folder, and the option that skips them all.
- **Used for:** [ruby-tools](execution.md#ruby-tools)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### jest2027configuration

Jest. ["Configuring Jest · Jest"](https://jestjs.io/docs/configuration).

- **What it covers:** Lists the config names found automatically, the function form, and when each setup module runs.
- **Used for:** [js-config](execution.md#js-config)
- **Version:** 30.5
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### jetbrains2026security

JetBrains. ["Project security"](https://www.jetbrains.com/help/idea/project-security.html).

- **What it covers:** Describes the dialog, the limits of Safe Mode, trusted locations and the headless default.
- **Used for:** [jetbrains-open](execution.md#jetbrains-open)
- **Version:** 2026.3
- **Date on the page:** 2026-11-25
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### jetbrains2027projects

JetBrains. ["Trusted Project"](https://plugins.jetbrains.com/docs/intellij/trusted-projects.html).

- **What it covers:** Gives the platform releases that support trust and says the question comes on first open; plugins must check the trust state themselves.
- **Used for:** [jetbrains-open](execution.md#jetbrains-open)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### julia2027api

Julia. ["13. API Reference · Pkg.jl"](https://pkgdocs.julialang.org/v1/api/).

- **What it covers:** Instantiate precompiles the project after installing, and describes build output logging.
- **Used for:** [julia](execution.md#julia)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### julia2027packages

Julia. ["5. Creating Packages · Pkg.jl"](https://pkgdocs.julialang.org/v1/creating-packages/).

- **What it covers:** When build.jl and the test file are run.
- **Used for:** [julia](execution.md#julia)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### jupyter2027security

Project Jupyter. ["Security in the Jupyter Server - Jupyter Server documentation"](https://jupyter-server.readthedocs.io/en/latest/operators/security.html).

- **What it covers:** Sets out the rule that opening someone else's notebook runs nothing, and how signatures decide on saved output.
- **Used for:** [jupyter](execution.md#jupyter)
- **Version:** 2.22
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### just2027lazy

just. ["Lazy (Just Programmer's Manual; printed title not captured)"](https://just.systems/man/en/lazy.html).

- **What it covers:** The setting makes just skip variables that aren't used; exported and eager ones are always evaluated.
- **Used for:** [task-runners](execution.md#task-runners)
- **Version:** current
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### kiro2027headless

Kiro (AWS). ["Headless mode"](https://kiro.dev/docs/cli/headless/).

- **What it covers:** From which version headless runs load workspace hooks.
- **Used for:** [other-agent-hooks](execution.md#other-agent-hooks)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### lefthook2027install

Lefthook. ["lefthook install"](https://lefthook.dev/usage/commands/install/).

- **What it covers:** The npm package installs hooks in its postinstall script, that later config edits need no reinstall, and when it stops.
- **Used for:** [hook-managers](execution.md#hook-managers)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### llvm2027lldb

LLDB (LLVM). ["lldb"](https://lldb.llvm.org/man/lldb.html).

- **What it covers:** Describes the order of init files, the refusal to load the one in the current folder by default, and the options.
- **Used for:** [gdb-init](execution.md#gdb-init)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### maven2026configure

Apache Maven Project. ["Configuring Apache Maven"](https://maven.apache.org/configure.html).

- **What it covers:** Shows the file and says listed extensions and their transitive dependencies are downloaded automatically; adds the user and installation level files of 3.10.0. Describes both files, their versions, the format changes, and who wins between MAVEN_OPTS and jvm.config in Maven 3 and 4.
- **Used for:** [maven-folder](execution.md#maven-folder)
- **Version:** 3.x and 4
- **Date on the page:** 2026-12-27
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### maven2026wrapper

Apache Maven Project. ["Maven Wrapper"](https://maven.apache.org/tools/wrapper/).

- **What it covers:** Explains the download on first use, the kinds of address allowed, the optional checksums for distribution and wrapper jar, and the distribution types with only-script as default, which carries the program as source and compiles it on first run.
- **Used for:** [build-wrappers](execution.md#build-wrappers)
- **Version:** 3.4.0
- **Date on the page:** 2026-12-21
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### maven2027lifecycle

Apache Maven Project. ["Introduction to the Build Lifecycle"](https://maven.apache.org/guides/introduction/introduction-to-the-lifecycle.html).

- **What it covers:** Explains how goals attach to phases through executions, that POM goals are added to the packaging's own, and that phases run in sequence up to the one named.
- **Used for:** [maven-plugins](execution.md#maven-plugins)
- **Version:** unversioned
- **Date on the page:** 2027-01-01
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### maven2027model

Apache Maven Project. ["THREAT_MODEL.md"](https://github.com/apache/maven/blob/master/THREAT_MODEL.md).

- **What it covers:** Draft, not ratified: treats the project's .mvn folder as trusted input that loads extensions as code, and says that building a third-party project makes its files trusted input. Draft: says mvnw runs whatever distributionUrl names and that pinning a checksum is optional.
- **Used for:** [maven-folder](execution.md#maven-folder)
- **Version:** v0 draft
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### maven2027security

Apache Maven Project. ["Security Reports"](https://maven.apache.org/security.html).

- **What it covers:** Explains that Maven's purpose is to carry out what the POM defines, that the POM and its repositories are trusted, that isolating untrusted code is the user's job, and that a dependency's POM must not be able to cause code to run.
- **Used for:** [maven-plugins](execution.md#maven-plugins)
- **Version:** unversioned
- **Date on the page:** 2027-01-01
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### meson2027run

Meson. ["run_command()"](https://mesonbuild.com/Reference-manual_functions_run_command.html).

- **What it covers:** The command runs during setup, from an unspecified folder, with variables that point to the source and build folders.
- **Used for:** [autotools-meson-ninja](execution.md#autotools-meson-ninja)
- **Version:** unversioned
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### microsoft2023targets

Microsoft Learn. ["MSBuild props and targets in a package"](https://learn.microsoft.com/en-us/nuget/concepts/msbuild-props-and-targets).

- **What it covers:** Lists the package folders whose props and targets are imported automatically, how restore generates the importing files, and what is excluded from restore.
- **Used for:** [msbuild](execution.md#msbuild)
- **Version:** NuGet 5.0 and later
- **Date on the page:** 2023-02-02
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### microsoft2025settings

Microsoft Learn. ["Configure trust settings for files and folders - Visual Studio (Windows)"](https://learn.microsoft.com/en-us/visualstudio/ide/trust-settings?view=visualstudio).

- **What it covers:** Describes the default Mark of the Web warning and the optional trust decision before any content is opened. Gives the Mark of the Web default and the optional setting that asks for everything untrusted.
- **Used for:** [visual-studio-open](execution.md#visual-studio-open)
- **Version:** Visual Studio 2022 and later
- **Date on the page:** 2025-11-17
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### microsoft2026directory

Microsoft Learn. ["Customize the build by folder - MSBuild"](https://learn.microsoft.com/en-us/visualstudio/msbuild/customize-by-directory?view=visualstudio).

- **What it covers:** Explains the search up the folder tree, that it stops at the first match, when each file is imported, and the properties that turn the import off.
- **Used for:** [msbuild-folder](execution.md#msbuild-folder)
- **Version:** Visual Studio 2022 and later
- **Date on the page:** 2026-02-27
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### microsoft2026format

Microsoft Learn. ["dotnet format command - .NET CLI"](https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-format).

- **What it covers:** Warns that the tool may restore, compile and run analyzers, so it is for trusted code only; restore is implicit unless --no-restore is given; --folder skips the project.
- **Used for:** [msbuild](execution.md#msbuild)
- **Version:** .NET 6 SDK and later
- **Date on the page:** 2026-09-18
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### microsoft2026json

Microsoft Learn. ["global.json overview - .NET CLI"](https://learn.microsoft.com/en-us/dotnet/core/tools/global-json).

- **What it covers:** Describes paths (absolute or relative to the file, $host$ for the running dotnet), search order, the upward search, and that only SDK commands are affected. errorMessage lets the file show its own text when no SDK matches.
- **Used for:** [dotnet-sdk-path](execution.md#dotnet-sdk-path)
- **Version:** .NET Core 3.1 SDK and later; paths from .NET 10
- **Date on the page:** 2026-03-09
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### microsoft2026line

Microsoft Learn. ["MSBuild Command-Line Reference - MSBuild"](https://learn.microsoft.com/en-us/visualstudio/msbuild/msbuild-command-line-reference?view=visualstudio).

- **What it covers:** -getProperty and -getItem print evaluated values without a build, unless targets are asked for too; -preprocess and -targets don't build; -noAutoResponse ignores the automatic response files.
- **Used for:** [msbuild](execution.md#msbuild)
- **Version:** Visual Studio 2022 and later
- **Date on the page:** 2026-05-12
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### microsoft2026order

Microsoft Learn. ["Set the run order for MSBuild targets - MSBuild"](https://learn.microsoft.com/en-us/visualstudio/msbuild/target-build-order?view=vs-2022).

- **What it covers:** InitialTargets come first even if another target is named on the command line, and those of imported files are added; BeforeTargets and AfterTargets attach a target to another one.
- **Used for:** [msbuild](execution.md#msbuild)
- **Version:** vs-2022
- **Date on the page:** 2026-11-10
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### microsoft2026practices

Microsoft. ["Secure MSBuild usage best practices"](https://learn.microsoft.com/en-us/visualstudio/msbuild/msbuild-security-best-practices?view=visualstudio).

- **What it covers:** Warns that unknown build logic can execute anything, and that this includes opening a project in Visual Studio.
- **Used for:** [visual-studio-open](execution.md#visual-studio-open)
- **Date on the page:** 2026-08-12
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### microsoft2026response

Microsoft Learn. ["MSBuild Response Files - MSBuild"](https://learn.microsoft.com/en-us/visualstudio/msbuild/msbuild-response-files?view=visualstudio).

- **What it covers:** Directory.Build.rsp is searched in the project's parent folders since 15.6, used by msbuild and dotnet build but not the IDE, and skipped with -noAutoResponse; MSBuild.rsp must sit beside the MSBuild program.
- **Used for:** [msbuild-folder](execution.md#msbuild-folder)
- **Version:** Visual Studio 2022 and later
- **Date on the page:** 2026-12-04
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### microsoft2027plugins

Microsoft. ["TypeScript: TSConfig Option: plugins"](https://www.typescriptlang.org/tsconfig/plugins.html).

- **What it covers:** Describes plugins as running inside the editor, and says that TypeScript 7.0 does not load them.
- **Used for:** [js-config](execution.md#js-config)
- **Version:** covers 6.0 and 7.0
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### microsoft2027readme

Microsoft. ["vscode-eslint README"](https://raw.githubusercontent.com/microsoft/vscode-eslint/main/README.md).

- **What it covers:** Release notes tell how the separate library approval was replaced by VS Code's trust, and that linting happens on typing by default.
- **Used for:** [vscode-extensions](execution.md#vscode-extensions)
- **Version:** main
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### microsoft2027settings

Microsoft. ["vscode-cmake-tools/docs/cmake-settings.md"](https://github.com/microsoft/vscode-cmake-tools/blob/main/docs/cmake-settings.md).

- **What it covers:** Gives configure on open, on edit and on kit change, all on by default.
- **Used for:** [vscode-extensions](execution.md#vscode-extensions)
- **Version:** main
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### mise2027hooks

mise (jdx). ["Hooks"](https://mise.jdx.dev/hooks.html).

- **What it covers:** Lists each hook, its trigger, and which of them need an activated shell; task hooks also depend on trust.
- **Used for:** [mise](execution.md#mise)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### mise2027paranoid

mise (jdx). ["Paranoid mode"](https://mise.jdx.dev/paranoid.html).

- **What it covers:** Describes the stricter mode: approval of every project config bound to content, no automatic trust in CI, and a setting that a project can't change.
- **Used for:** [mise](execution.md#mise)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### mise2027security

mise (jdx). ["Security overview"](https://mise.jdx.dev/security.html).

- **What it covers:** Which keys need trust, that activation and completion never prompt, that CI is trusted automatically, and that default trust follows the path and not the content.
- **Used for:** [mise](execution.md#mise)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### mypy2027extending

mypy. ["Extending and integrating mypy - mypy 2.5.0 documentation"](https://mypy.readthedocs.io/en/stable/extending_mypy.html).

- **What it covers:** The setting takes a path to a Python file or a module, which mypy imports.
- **Used for:** [python-linters](execution.md#python-linters)
- **Version:** 2.5.0
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### neovim2027options

Neovim. ["options.txt (help source)"](https://raw.githubusercontent.com/neovim/neovim/master/runtime/doc/options.txt).

- **What it covers:** Entry for exrc: default off, file names, parent search and the trust condition.
- **Used for:** [vim-exrc](execution.md#vim-exrc)
- **Version:** master
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### nim2026nims

Nim. ["NimScript"](https://nim-lang.org/docs/nims.html).

- **What it covers:** Lists the config files and folders, with the options that skip them.
- **Used for:** [zig-nim](execution.md#zig-nim)
- **Date on the page:** 2026-12-14
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### nix2027flake

NixOS / Nix project. ["nix flake - Nix 2.36.1 Reference Manual"](https://nix.dev/manual/nix/2.36/command-ref/new-cli/nix3-flake).

- **What it covers:** Only a few harmless settings from nixConfig apply without confirmation; describes the upward search and the lock file.
- **Used for:** [vagrant-nix](execution.md#vagrant-nix)
- **Version:** 2.36.1
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### nix2027shell

NixOS / Nix project. ["nix-shell - Nix 2.36.1 Reference Manual"](https://nix.dev/manual/nix/2.36/command-ref/nix-shell.html).

- **What it covers:** ShellHook runs once the environment is set up, only for the shell and not in normal builds; gives the order shell.nix, default.nix.
- **Used for:** [vagrant-nix](execution.md#vagrant-nix)
- **Version:** 2.36.1
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### nodejs2027readme

Node.js project. ["corepack/README.md at main · nodejs/corepack · GitHub"](https://github.com/nodejs/corepack/blob/main/README.md).

- **What it covers:** Describes the field, hashes, URL form, the switch for custom URLs, .corepack.env and the download prompt with its two defaults.
- **Used for:** [corepack](execution.md#corepack)
- **Version:** main
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### nox2027usage

Nox. ["Command-line usage - Nox 2026.10.20 documentation"](https://nox.thea.codes/en/stable/usage.html).

- **What it covers:** Describes the listing options and -f.
- **Used for:** [python-runners](execution.md#python-runners)
- **Version:** 2026.12.24
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### npm2026bug

npm/cli issue tracker. ["[BUG] npm pack/publish --ignore-scripts runs .npm-extension, and so does installing a git dependency · Issue #10304 · npm/cli · GitHub"](https://github.com/npm/cli/issues/10304).

- **What it covers:** User report, labelled as a bug by the team, that the disabling flags do not reach pack, publish and git dependency clones. No maintainer comment or merged fix seen.
- **Used for:** [npm-extension](execution.md#npm-extension)
- **Version:** npm 12.2.2
- **Date on the page:** 2026-11-15
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### npm2027config

npm, Inc. (GitHub). ["Config"](https://docs.npmjs.com/cli/v12/using-npm/config/).

- **What it covers:** Defines ignore-scripts, its default, and the exception for commands that name a script. Gives the defaults of allow-scripts (empty), strict-allow-scripts (false) and dangerously-allow-all-scripts (false), and their order of precedence. Describes each setting, its default and the commands it applies to, and the none default of allow-git since npm 12.
- **Used for:** [npmrc](execution.md#npmrc)
- **Version:** npm CLI 12.2.3
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### npm2027exec

npm, Inc. (GitHub). ["npm-exec"](https://docs.npmjs.com/cli/v12/commands/npm-exec/).

- **What it covers:** Describes the preference for the version in the local project, the install prompt, when yes is assumed, and that local programs are on the PATH.
- **Used for:** [npx-local](execution.md#npx-local)
- **Version:** npm CLI 12.2.3
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### npm2027extension

npm, Inc. (GitHub). [".npm-extension"](https://docs.npmjs.com/cli/v12/configuring-npm/npm-extension/).

- **What it covers:** Describes a root-owned JavaScript file that npm imports before resolution in order to change dependency manifests, which commands skip it, and the two settings that disable it.
- **Used for:** [npm-extension](execution.md#npm-extension)
- **Version:** npm CLI 12.2.3
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### npm2027install

npm, Inc. (GitHub). ["npm-install-scripts"](https://docs.npmjs.com/cli/v12/commands/npm-install-scripts/).

- **What it covers:** Dependency install scripts are blocked by default and skipped unless allowScripts has an entry; ls only lists, approve writes version-pinned entries to package.json.
- **Used for:** [npm-dependency-scripts](execution.md#npm-dependency-scripts)
- **Version:** npm CLI 12.2.3
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### npm2027scripts

npm, Inc. (GitHub). ["Scripts"](https://docs.npmjs.com/cli/v12/using-npm/scripts/).

- **What it covers:** Gives the ordered list of scripts for each command, and says that the install list belongs to a bare install in a local project. States the default: a root binding.gyp without own install or preinstall script makes npm compile through node-gyp. Programs of dependencies in node_modules/.bin are on the PATH of scripts.
- **Used for:** [npm-root-scripts](execution.md#npm-root-scripts), [binding-gyp](execution.md#binding-gyp)
- **Version:** npm CLI 12.2.3
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### opam2027faq

opam. ["opam - FAQ"](https://opam.ocaml.org/doc/FAQ.html).

- **What it covers:** Explains the sandbox, its limits and the flag that turns it off.
- **Used for:** [dart-ocaml](execution.md#dart-ocaml)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### openai2027advanced

OpenAI. ["Advanced Configuration"](https://learn.chatgpt.com/docs/config-file/config-advanced.md).

- **What it covers:** Project config loads only when trusted, and that keys such as notify, model_provider and otel are ignored in it with a warning.
- **Used for:** [agent-mcp-servers](execution.md#agent-mcp-servers)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### openai2027hooks

OpenAI. ["Hooks"](https://learn.chatgpt.com/docs/hooks.md).

- **What it covers:** Gives the hook locations, the review by hash, the default and the bypass flag.
- **Used for:** [codex-hooks](execution.md#codex-hooks)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### openai2027mode

OpenAI. ["Non-interactive mode"](https://learn.chatgpt.com/docs/non-interactive-mode).

- **What it covers:** Exec loads project config and MCP servers only for trusted projects, that --trust persists, and that project MCP servers can run outside the sandbox.
- **Used for:** [codex-hooks](execution.md#codex-hooks)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### opencode2027plugins

OpenCode. ["Plugins"](https://opencode.ai/docs/plugins/).

- **What it covers:** Describes the folder that is searched, loading at server start, background installs, approval for GUI plugins only, and how to disable one.
- **Used for:** [other-agent-hooks](execution.md#other-agent-hooks)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### oracle2027javac

Oracle. ["The javac Command"](https://docs.oracle.com/en/java/javase/25/docs/specs/man/javac.html).

- **What it covers:** Processing happens only when an option asks for it; processors are discovered through a service file on the processor path, or on the class path if none is given; -proc:none turns it off.
- **Used for:** [annotation-processors](execution.md#annotation-processors)
- **Version:** Java SE 25
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### pdm2027hooks

PDM. ["Lifecycle and Hooks - PDM"](https://pdm-project.org/latest/usage/hooks/).

- **What it covers:** Lists the signals of each command, says that scripts may take the same names, and how to skip them.
- **Used for:** [uv-project](execution.md#uv-project)
- **Version:** latest
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### perl2026cpanm

MetaCPAN. ["cpanm - get, unpack build and install modules from CPAN - metacpan.org"](https://metacpan.org/dist/App-cpanminus/view/bin/cpanm).

- **What it covers:** Documents --installdeps, --look, --notest and the cpanfile option.
- **Used for:** [perl](execution.md#perl)
- **Version:** 1.7049
- **Date on the page:** 2026-03-17
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### perl2026makemaker

MetaCPAN. ["ExtUtils::MakeMaker - Create a module Makefile - metacpan.org"](https://metacpan.org/pod/ExtUtils::MakeMaker).

- **What it covers:** Describes the build steps and says top-level .PL files are run by default.
- **Used for:** [perl](execution.md#perl)
- **Version:** 7.78
- **Date on the page:** 2026-03-03
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### phpunit2027configuration

Sebastian Bergmann (PHPUnit). ["5. XML Configuration File - PHPUnit 13.4 Manual"](https://docs.phpunit.de/en/13.4/xml-configuration-file.html).

- **What it covers:** The bootstrap script is loaded before the tests, and that a suite may have one of its own, loaded only when that suite runs.
- **Used for:** [phpunit](execution.md#phpunit)
- **Version:** 13.4
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### pip2027download

Python Packaging Authority. ["pip download - pip documentation v26.3.1"](https://pip.pypa.io/en/stable/cli/pip_download/).

- **What it covers:** Download resolves like install, and lists its build options.
- **Used for:** [python-build](execution.md#python-build)
- **Version:** pip 26.3.1
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### pip2027installs

Python Packaging Authority. ["Secure installs - pip documentation v26.3.1"](https://pip.pypa.io/en/stable/topics/secure-installs/).

- **What it covers:** States that by default pip can run arbitrary code from distributions, and recommends only-binary with hashes.
- **Used for:** [python-build](execution.md#python-build)
- **Version:** pip 26.3.1
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### pip2027system

Python Packaging Authority. ["Build System Interface - pip documentation v26.3.1"](https://pip.pypa.io/en/stable/reference/build-system/).

- **What it covers:** Describes the hooks, the setuptools fallback for setup.py projects, the metadata step and its fallback to a full build, and what 25.3 removed.
- **Used for:** [python-build](execution.md#python-build)
- **Version:** pip 26.3.1
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### pnpm2027build

pnpm. ["Build Settings"](https://pnpm.io/settings/build).

- **What it covers:** Defines allowBuilds, strictDepBuilds, ignoreScripts and dangerouslyAllowAllBuilds with their defaults, and the settings that v11 removed. Gives install as the default and says that it runs an install when node_modules is out of date. Describes nodeOptions as a string handed to Node.js through NODE_OPTIONS.
- **Used for:** [npm-dependency-scripts](execution.md#npm-dependency-scripts), [pnpm-run-installs](execution.md#pnpm-run-installs)
- **Version:** pnpm 12.x
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### pnpm2027dependencies

pnpm. ["Config Dependencies"](https://pnpm.io/config-dependencies).

- **What it covers:** Describes where they are declared, their early installation, the ban on lifecycle scripts, and the automatic loading of plugin pnpmfiles.
- **Used for:** [pnpmfile](execution.md#pnpmfile)
- **Version:** pnpm 12.x
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### pnpm2027pnpmfile

pnpm. [".pnpmfile.mjs"](https://pnpm.io/pnpmfile).

- **What it covers:** Lists names, place, hooks and the commands that load the file since 12.3.0, and tells people who want no scripts to set ignorePnpmfile as well as --ignore-scripts.
- **Used for:** [pnpmfile](execution.md#pnpmfile)
- **Version:** pnpm 12.x
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### pnpm2027releases

pnpm. ["pnpm 11.0"](https://pnpm.io/blog/releases/11.0).

- **What it covers:** Announces allowBuilds as the single replacement, and the new strictDepBuilds default. The default of this setting changed to install. Maps each removed setting to its pmOnFail value.
- **Used for:** [pnpm-run-installs](execution.md#pnpm-run-installs)
- **Version:** pnpm 11.0
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### pnpm2027scripts

pnpm. ["Scripts"](https://pnpm.io/scripts).

- **What it covers:** Lists the scripts that an install runs for each workspace project, in order, and the root-only devPreinstall.
- **Used for:** [npm-root-scripts](execution.md#npm-root-scripts)
- **Version:** pnpm 12.x
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### poetry2027cli

Poetry. ["Commands"](https://python-poetry.org/docs/cli/).

- **What it covers:** Describes --no-root, --dry-run, lock and the table of required plugins.
- **Used for:** [uv-project](execution.md#uv-project)
- **Version:** 2.5
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### posit2027news

Posit. ["RStudio & Posit Workbench Release Notes"](https://docs.posit.co/ide/news/).

- **What it covers:** Shows that a project trust dialog and a Restricted Mode exist, through accessibility fixes to them.
- **Used for:** [r-profile](execution.md#r-profile)
- **Version:** 2026.12.1
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### precommit2027manual

pre-commit. ["pre-commit"](https://pre-commit.com/).

- **What it covers:** Covers the install command, the template folder, local hooks, when environments are built, and how to skip.
- **Used for:** [hook-managers](execution.md#hook-managers)
- **Version:** 4.7.0
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### prettier2027configuration

Prettier. ["Configuration File · Prettier"](https://prettier.io/docs/configuration).

- **What it covers:** Lists the accepted files in order and the upward search.
- **Used for:** [js-config](execution.md#js-config)
- **Version:** stable
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### pylint2027options

Pylint. ["Standard Checkers - Pylint 4.2.1 documentation"](https://pylint.readthedocs.io/en/stable/user_guide/configuration/all-options.html).

- **What it covers:** Describes init-hook as Python code to execute, with no default, and load-plugins as modules to load.
- **Used for:** [python-linters](execution.md#python-linters)
- **Version:** 4.2.1
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### pytest2027plugins

pytest. ["Writing plugins - pytest documentation"](https://docs.pytest.org/en/stable/how-to/writing_plugins.html).

- **What it covers:** Gives the loading order at start-up, the reach of a conftest.py, and the plugins variable.
- **Used for:** [pytest](execution.md#pytest)
- **Version:** 9.x
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### python2015pep

Python Software Foundation. ["PEP 517"](https://peps.python.org/pep-0517/).

- **What it covers:** Defines backend-path, requires the paths to stay within the source tree, and suggests a fresh subprocess for each hook.
- **Used for:** [python-build](execution.md#python-build)
- **Date on the page:** 2015-09-30
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### python2027cmdline

Python Software Foundation. ["1. Command line and environment - Python 3.15.3 documentation"](https://docs.python.org/3/using/cmdline.html).

- **What it covers:** For each way of starting Python which folder goes first, and what -P, -I and PYTHONSAFEPATH do.
- **Used for:** [python-path](execution.md#python-path)
- **Version:** 3.15.3
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### python2027site

Python Software Foundation. ["site - Site-specific configuration hook - Python 3.15.3 documentation"](https://docs.python.org/3/library/site.html).

- **What it covers:** Describes both file types, the timetable for dropping import lines, the two customize modules and -S.
- **Used for:** [python-pth](execution.md#python-pth)
- **Version:** 3.15.3
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### python2027warnings

Python Software Foundation. ["Security Considerations - Python 3.15.3 documentation"](https://docs.python.org/3/library/security_warnings.html).

- **What it covers:** Recommends -I, or -P where that is not possible, against unsafe entries.
- **Used for:** [python-path](execution.md#python-path)
- **Version:** 3.15.3
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### r2027exts

R Core Team. ["Writing R Extensions"](https://stat.ethz.ch/R-manual/R-devel/doc/manual/R-exts.html).

- **What it covers:** When configure, cleanup and install.libs.R run, and warns about code that runs at installation time.
- **Used for:** [r-install](execution.md#r-install)
- **Version:** R-devel
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### r2027startup

R Core Team. ["R: Initialization at Start of an R Session"](https://stat.ethz.ch/R-manual/R-devel/library/base/html/Startup.html).

- **What it covers:** Describes the startup order, the current folder's precedence, .First, and the switches.
- **Used for:** [r-profile](execution.md#r-profile)
- **Version:** 4.7.0 (development)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### rake2027rdoc

Rake. ["command_line_usage - Rake -- Ruby Make"](https://ruby.github.io/rake/doc/command_line_usage_rdoc.html).

- **What it covers:** Describes the listing and dry-run options, the auto-import of .rake files and the search in parent folders.
- **Used for:** [rakefile](execution.md#rakefile)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### redhat2027package

Red Hat. ["package.json (extension manifest)"](https://raw.githubusercontent.com/redhat-developer/vscode-java/main/package.json).

- **What it covers:** Declares limited support for untrusted workspaces, the restricted settings, the activation files and importer defaults.
- **Used for:** [vscode-extensions](execution.md#vscode-extensions)
- **Version:** 1.60.0
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### rspec2027options

RSpec. ["Rspec"](https://rspec.info/features/3-12/rspec-core/configuration/read-options-from-file/).

- **What it covers:** Lists the option files and their order, shows ERB inside .rspec, and says a custom options file replaces the project one.
- **Used for:** [ruby-tools](execution.md#ruby-tools)
- **Version:** 3.12
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### rubocop2027configuration

RuboCop. ["Configuration :: RuboCop Docs"](https://docs.rubocop.org/rubocop/latest/configuration.html).

- **What it covers:** Config files go through the ERB template engine first.
- **Used for:** [ruby-tools](execution.md#ruby-tools)
- **Version:** 1.93
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### rubygems2026released

RubyGems. ["4.1.0 Released - RubyGems Blog"](https://blog.rubygems.org/2026/11/16/4.1.0-released.html).

- **What it covers:** Lists new plugin hooks for Gemfile evaluation. Names the release that added the switches.
- **Used for:** [ruby-extensions](execution.md#ruby-extensions)
- **Version:** RubyGems and Bundler 4.1.0
- **Date on the page:** 2026-11-16
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### rubygems2027config

RubyGems. ["bundle config - RubyGems Guides"](https://guides.rubygems.org/command-reference/bundle-config/).

- **What it covers:** Lists the plugins and no_install_plugin settings. Gives the order of settings (local, environment, global, defaults), the file's place, and the variable that ignores it. Lists the matching Bundler settings.
- **Used for:** [gemfile](execution.md#gemfile)
- **Version:** Bundler 4.1.4
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### rubygems2027gemfile

RubyGems. ["gemfile - RubyGems Guides"](https://guides.rubygems.org/gemfile).

- **What it covers:** The Gemfile is evaluated as Ruby code and describes eval_gemfile, gemspec, and git and path gems. Extensions of path gems are not compiled, unlike git gems.
- **Used for:** [gemfile](execution.md#gemfile)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### rubygems2027plugins

RubyGems. ["How to write a Bundler plugin - RubyGems Guides"](https://guides.rubygems.org/bundler_plugins/).

- **What it covers:** Bundle install installs plugins declared in the Gemfile and runs plugins.rb at that moment.
- **Used for:** [gemfile](execution.md#gemfile)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### rubygems2027security

RubyGems. ["Security - RubyGems Guides"](https://guides.rubygems.org/security/).

- **What it covers:** Warns that installing a gem runs its author's code.
- **Used for:** [ruby-extensions](execution.md#ruby-extensions)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### ruff2027faq

Astral. ["FAQ"](https://docs.astral.sh/ruff/faq/).

- **What it covers:** Ruff has no third-party plugins or custom rules so far, though a plugin system is within its scope.
- **Used for:** [python-linters](execution.md#python-linters)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### rust2027check

Rust project. ["cargo check - The Cargo Book"](https://doc.rust-lang.org/cargo/commands/cargo-check.html).

- **What it covers:** Check compiles the package and every dependency without the last code generation step.
- **Used for:** [cargo-build-script](execution.md#cargo-build-script)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### rust2027config

Rust project. ["Configuration - The Cargo Book"](https://doc.rust-lang.org/cargo/reference/config.html).

- **What it covers:** Lists the folders searched and what each setting executes, and says aliases cannot replace built-in commands.
- **Used for:** [cargo-config](execution.md#cargo-config)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### rust2027fetch

Rust project. ["cargo fetch - The Cargo Book"](https://doc.rust-lang.org/cargo/commands/cargo-fetch.html).

- **What it covers:** Describes a download-only command for the dependencies in the lock file.
- **Used for:** [cargo-build-script](execution.md#cargo-build-script)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### rust2027macros

Rust project. ["Procedural macros - The Rust Reference"](https://doc.rust-lang.org/reference/procedural-macros.html).

- **What it covers:** These macros run while compiling with the compiler's own resources, and so carry the same security concerns as build scripts.
- **Used for:** [cargo-proc-macro](execution.md#cargo-proc-macro)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### rust2027scripts

Rust project. ["Build Scripts - The Cargo Book"](https://doc.rust-lang.org/cargo/reference/build-scripts.html).

- **What it covers:** A build.rs in the package root is compiled and run just before the package is built, and that a links override prevents it from running.
- **Used for:** [cargo-build-script](execution.md#cargo-build-script)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### rustanalyzer2027configuration

rust-analyzer. ["Configuration - rust-analyzer"](https://rust-analyzer.github.io/book/configuration.html).

- **What it covers:** Gives the defaults of the build script, proc macro and check-on-save options and of the command overrides.
- **Used for:** [vscode-extensions](execution.md#vscode-extensions)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### rustanalyzer2027security

rust-analyzer. ["Security - rust-analyzer"](https://rust-analyzer.github.io/book/security.html).

- **What it covers:** Names build scripts among the ways the editor server runs project code by default. Names procedural macros as code the editor server runs by default. The Cargo config can replace rustc with any program.
- **Used for:** [vscode-extensions](execution.md#vscode-extensions)
- **Checked:** opened 2027-01-02, read in full

### rustup2027overrides

rustup. ["Overrides - The rustup book"](https://rust-lang.github.io/rustup/overrides.html).

- **What it covers:** Gives the order of overrides, the upward search, and the path setting, which is an absolute path and excludes channel.
- **Used for:** [rust-toolchain](execution.md#rust-toolchain)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### sbt2027layout

sbt. ["Build layout - The Book of sbt"](https://www.scala-sbt.org/2.x/docs/en/guide/build-layout.html).

- **What it covers:** Any .sbt file in the root describes the build; the project folder holds plugin declarations and Scala helper code.
- **Used for:** [sbt-ant](execution.md#sbt-ant)
- **Version:** 2.x
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### sbt2027reference

sbt. ["sbt - The Book of sbt"](https://www.scala-sbt.org/2.x/docs/en/reference/sbt.html).

- **What it covers:** The launcher script adds .jvmopts and .sbtopts of the current folder to the JVM and sbt options, and takes the sbt version from project/build.properties.
- **Used for:** [sbt-ant](execution.md#sbt-ant)
- **Version:** 2.x
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### scons2026man

SCons. ["SCons 4.11.1"](https://www.scons.org/doc/HTML/scons-man.html).

- **What it covers:** The files are Python; a site_init.py in the project's site folder is evaluated by itself; the help option needs the files processed and the no-exec option doesn't stop their Python code.
- **Used for:** [scons-conan](execution.md#scons-conan)
- **Version:** 4.11.1
- **Date on the page:** 2026-08-26
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### swift2027manifestloader

Swift project. ["swift-package-manager/Sources/PackageLoading/ManifestLoader.swift at main · swiftlang/swift-package-manager"](https://github.com/swiftlang/swift-package-manager/blob/main/Sources/PackageLoading/ManifestLoader.swift).

- **What it covers:** Shows the manifest being compiled and run, with the run step in a sandbox that is on by default.
- **Used for:** [swift-xcode](execution.md#swift-xcode)
- **Version:** main
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### swift2027tools

Swift project. ["swift-evolution/proposals/0303-swiftpm-extensible-build-tools.md"](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0303-swiftpm-extensible-build-tools.md).

- **What it covers:** Plugins use the sandbox that manifest parsing uses, which blocks the network and limits file writes. Describes when build tool plugins run, and the sandbox without network.
- **Used for:** [swift-xcode](execution.md#swift-xcode)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### task2027tasks

Task. ["Running tasks"](https://taskfile.dev/docs/guide/running-tasks).

- **What it covers:** A dry run prints commands but still resolves templates and dynamic variables; a Taskfile is also looked for in parent folders.
- **Used for:** [task-runners](execution.md#task-runners)
- **Version:** 3.55.0
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### task2027variables

Task. ["Variables"](https://taskfile.dev/docs/guide/variables).

- **What it covers:** Sh: variables are executed while the set of variables is being put together; global ones before any task runs.
- **Used for:** [task-runners](execution.md#task-runners)
- **Version:** 3.55.0
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### tox2027started

tox. ["Your first plugin - tox"](https://tox.wiki/en/4.67.9/plugin/getting_started.html).

- **What it covers:** A toxfile.py beside the config is loaded automatically when tox starts.
- **Used for:** [python-runners](execution.md#python-runners)
- **Version:** 4.67.9
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### uv2027settings

Astral. ["Settings"](https://docs.astral.sh/uv/reference/settings/).

- **What it covers:** No-build still builds editable requirements, and no-build-package still builds workspace projects.
- **Used for:** [uv-project](execution.md#uv-project)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### uv2027sync

Astral. ["Locking and syncing"](https://docs.astral.sh/uv/concepts/projects/sync/).

- **What it covers:** Uv run locks and syncs first, that lockfile readers such as uv tree update it, and describes the switches.
- **Used for:** [uv-project](execution.md#uv-project)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### vim2026options

Vim. ["Vim: options.txt"](https://vimhelp.org/options.txt.html).

- **What it covers:** Explains modelines, the limit to set, modelinestrict and the remaining small risk.
- **Used for:** [vim-modeline](execution.md#vim-modeline), [vim-exrc](execution.md#vim-exrc)
- **Version:** 9.2
- **Date on the page:** 2026-12-30
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### vitest2027config

Vitest. ["Configuring Vitest"](https://vitest.dev/config/).

- **What it covers:** Gives the search order of the two config names.
- **Used for:** [js-config](execution.md#js-config)
- **Version:** 5.1.2
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### vscode2026automatic

Microsoft. ["January 2026 (version 1.109)"](https://code.visualstudio.com/updates/v1_109).

- **What it covers:** Records that task.allowAutomaticTasks now starts as off where it used to start as on, and that terminals are blocked until the workspace is trusted.
- **Used for:** [vscode-tasks](execution.md#vscode-tasks)
- **Version:** 1.109
- **Date on the page:** 2026-02-04
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### vscode2026container

Microsoft. ["Create a Dev Container"](https://code.visualstudio.com/docs/devcontainers/create-dev-container).

- **What it covers:** Anyone who opens a repo with these files is offered to reopen it in a container, and that postCreateCommand runs once the container exists.
- **Used for:** [devcontainer-inside](execution.md#devcontainer-inside)
- **Date on the page:** 2026-12-15
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### vscode2026tasks

Microsoft. ["Integrate with External Tools via Tasks"](https://code.visualstudio.com/docs/debugtest/tasks).

- **What it covers:** Describes the folderOpen trigger, the two values of task.allowAutomaticTasks, the one-time question, and that an untrusted workspace never runs automatic tasks. Also lists Gulp, Grunt, Jake and npm as systems whose tasks are auto-detected.
- **Used for:** [vscode-tasks](execution.md#vscode-tasks)
- **Date on the page:** 2026-12-15
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### vscode2026trust

Microsoft. ["Visual Studio Code 1.126"](https://code.visualstudio.com/updates/v1_126).

- **What it covers:** States that new folders now start in Restricted Mode showing only the banner, by a changed default of the startup prompt setting.
- **Used for:** [vscode-tasks](execution.md#vscode-tasks)
- **Version:** 1.126
- **Date on the page:** 2026-06-24
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### vscode2027containers

Microsoft. ["Developing inside a Container"](https://code.visualstudio.com/docs/devcontainers/containers).

- **What it covers:** Explains at which point each way of opening a container asks for trust, and which ones skip the question.
- **Used for:** [devcontainer-initialize](execution.md#devcontainer-initialize)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### webpack2027configuration

webpack. ["Configuration"](https://webpack.js.org/configuration/).

- **What it covers:** A webpack.config.js in the root is used automatically, and how to name another.
- **Used for:** [js-config](execution.md#js-config)
- **Version:** 5
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### xai2027hooks

Grok Build (redirected from cursor.com/docs/hooks.md). ["Agents Window hooks"](https://docs.grok.com/build/agents-window/hooks.md).

- **What it covers:** Gives the project hook file, the events, the lack of a trust step in the Agents Window, and use in cloud agents.
- **Used for:** [other-agent-hooks](execution.md#other-agent-hooks)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached
- **Remark:** The docs of Cursor now lead to this address.

### yarn2027blog

Yarn. ["Blog - Yarn"](https://yarnpkg.com/blog).

- **What it covers:** Shows the project's post of 17 April 2026 saying that enableScripts is now false by default in 4.14.
- **Used for:** [npm-dependency-scripts](execution.md#npm-dependency-scripts)
- **Version:** Yarn 4.14
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### yarn2027scripts

Yarn. ["Lifecycle Scripts"](https://yarnpkg.com/advanced/lifecycle-scripts).

- **What it covers:** Describes which scripts run and when, the implicit node-gyp build, and prepack for git dependencies.
- **Used for:** [npm-root-scripts](execution.md#npm-root-scripts)
- **Version:** Yarn 6 preview
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### yarn2027tutorial

Yarn. ["Plugin Tutorial"](https://yarnpkg.com/advanced/plugin-tutorial).

- **What it covers:** Shows how a plugin file is listed in .yarnrc.yml and says that plugins load before Yarn starts.
- **Used for:** [yarn-path](execution.md#yarn-path)
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached

### yarn2027yarnrc

Yarn. ["Configuration options"](https://v3.yarnpkg.com/configuration/yarnrc/).

- **What it covers:** Defines yarnPath as the binary to run instead of any other, and ignorePath with default false. Gives true as the default of enableScripts at that time.
- **Used for:** [yarn-path](execution.md#yarn-path)
- **Version:** Yarn 3
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached
- **Remark:** The manual of Yarn 3. We could not open the one of Yarn 4, so our own test stands for it.

### zig2027build

Zig. ["Zig Build System Documentation"](https://ziglang.org/documentation/master/build.html).

- **What it covers:** Build.zig runs unsandboxed on the host, along with those of the dependencies, and that the help text comes from running it.
- **Used for:** [zig-nim](execution.md#zig-nim)
- **Version:** master
- **Checked:** opened 2027-01-02, read except for the last part, which was not reached
