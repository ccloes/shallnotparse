# How shallnotparse finds code that a repo runs

To work on a repo is to run its code, often earlier than you think. So the report starts with a section called "How this repo runs code". It lists what in the repo runs by itself, when that happens, and where one language hands off to another.

```text
How this repo runs code, riskiest first:

  On any command of that tool, even one that only looks
    - .yarnrc.yml:1: Yarn runs this file in place of itself. `yarn --version` is enough
      > .yarn/yarn.cjs

  On install
    - setup.py: pip and uv run it, also when they only download or plan. `pip install --dry-run .` is enough

  On build
    - Makefile and 1 more: Make runs it

  4 of these files are programs or name one in the repo. This scan can't judge what those do, so read them before you run anything.

  Languages: Python 68%, JavaScript 32%
    - UNUSUAL: Python hands off to JavaScript, on install: setup.py:3
      > subprocess.check_call(['node', 'build.js'])
```

## How it finds them

The scan reads every file as text. It runs nothing from the repo, and starts no build tool to ask what a project holds, because asking already runs code in many of them.

Each language or tool has a file of its own in [`shallnotparse/languages/`](../shallnotparse/languages). It lists the files to look for, and what in a settings file names a program. That comes from the [map](../research/execution.md), which cites the manual for each way in and has tried most of them with harmless samples. The tests scan those same samples, so the map and the scan can't say different things.

What the other checks find already, such as agent hooks and VS Code tasks, appears in the section too, but counts only once.

## How it ranks them

By when the code runs. The sooner and the less you expect it, the higher it stands:

1. **When you open the folder:** in an editor or a shell. You haven't decided anything yet.
2. **When a coding agent starts** in the folder.
3. **On any command of that tool:** also one that only looks, such as `yarn --version`.
4. **On install.**
5. **On build.**
6. **On test.**
7. **On a Git action,** such as a commit.
8. **When you run a task or start the program.** You asked for it.

Within each, files nearest to the top of the repo come first.

## What changes the grade

**Having a build file costs nothing.** Nearly every repo has one, so a grade that dropped for it would say nothing. Nor does a program in the repo where that is common, such as Yarn's own in `.yarn/releases`. What the file does can cost:

| Finding | Severity | What it means |
|---|---|---|
| `pipe-to-shell` | high, or medium for Make and other general build tools | What runs by itself pipes a download into a shell. Anywhere else it is medium at most, except in files for agents |
| `decode-and-run` | high | Code that decodes hidden text and runs it. This is high everywhere but in tests, docs and examples |
| `build-download` | high, or medium for Make and other general build tools | A file that runs by itself downloads a program or code and runs it in another way: it makes it executable, hands it to an interpreter or to `eval`. The scan sees both in one file, not that they belong together |
| `repo-program` | high or medium | A setting replaces a part of the tool with a program from the repo. The tables below say which |
| `language-handoff` | medium | A file that runs by itself starts another language in an unusual way, or code loads a compiled file that lies in the repo |

"Runs by itself" includes a file that is named in a command which runs by itself, such as `get.js` in `"postinstall": "node get.js"`. The scan takes that one step and no more. What runs only when you start it doesn't count, nor what runs in a container, such as `RUN` in a Dockerfile.

In tests, docs and examples, the same thing is one step less, because those often show bad examples. That doesn't help a file there that runs on test, such as `tests/conftest.py`, or that an install command names.

One thing gets one finding: these take the place of the vaguer `install-script` and `setup-py`.

Other checks lower the grade for what runs on opening, in agents, on install and through Git. The [README](../README.md#what-it-looks-for) lists them.

On 96 well-known repos (January 2027), three grades changed. The findings are right about what the code does, and as far as we know it is harmless there:

- **sentry-cli, B to C:** its npm install script fetches a program, and a Rust build script starts Swift.
- **lefthook, C to D:** its npm install script fetches a program.
- **Prometheus, A to B:** its Makefile fetches a tool.

In none of them did `pipe-to-shell` or `decode-and-run` become more serious because something runs by itself.

## When one language hands off to another

The section names the languages of a repo with their share of the source code, and each place where one starts another.

- **Normal ones are only a note.** Python builds its Rust part with maturin, Go its C part with cgo, and Node its C++ part with node-gyp. So is starting C compilers, Make or CMake from any language, and a program that starts another one when you use it.
- **Unusual ones are a warning.** A `setup.py` that starts Node gets one. So does Python code that loads a ready-made library from the repo, because nobody can review that as text.

The scan names the handoff and doesn't follow it. Code in the second language is checked as what it is, by the file for that language.

## What it can't see

- **What a program does.** For a build file that is a program, the scan knows patterns and no more. The section counts those files so that you know how much is left to read.
- **Names put together at run time,** or a program started through a shell script.
- **More than one step.** If `get.js` loads `lib/real.js`, the second file isn't taken as running by itself.
- **Dependencies.** Their install scripts are scanned only with `--deps` or `--include-deps`.
- **Languages without a file here,** such as Lua or Clojure. Shell scripts don't count as a language, because every language uses them.
- **Your own settings.** An editor or a shell may run more than usual because of something that you set up.

## Other tools that do this

[aeppo](https://pypi.org/project/aeppo/) and [RepoVet](https://pypi.org/project/repovet/) also sort what they find by when it runs, and according to their pages look deeper into what Python and JavaScript code does. [onopen](https://github.com/NULVEC/onopen) keeps to what runs on opening and installing, and leaves out Make, CMake and Gradle on purpose. All three are young. We read their pages in January 2027 and haven't tried them. None of the pages speaks of commands that only look, or warns when one language starts another.

## Each language and tool

"When" has the words of the ranking: `any` is any command of that tool. [Adding a language](adding-a-language.md) takes one more file.

<!-- Made by update-code-execution.py from here on -->

### .NET

| When | Files | What runs | In the map |
|---|---|---|---|
| any | `global.json` | .NET looks for its SDK in these folders first. `dotnet --version` is enough. A `repo-program` finding (medium) if it takes the .NET SDK, a program, from a folder that the repo names | [dotnet-sdk-path](../research/execution.md#dotnet-sdk-path) |
| install | `*.csproj`, `*.fsproj`, `*.vbproj`, `*.vcxproj`, `*.proj`, `*.targets`, `*.props` | MSBuild runs these targets first, whatever you asked for. `dotnet restore` is enough | [msbuild](../research/execution.md#msbuild) |
| build | `*.csproj`, `*.fsproj`, `*.vbproj`, `*.vcxproj`, `*.proj`, `*.targets`, `*.props` | MSBuild runs this command | [msbuild](../research/execution.md#msbuild) |
| build | `*.csproj`, `*.fsproj`, `*.vbproj`, `*.vcxproj`, `*.proj`, `*.targets`, `*.props` | MSBuild compiles and runs code in this file | [msbuild](../research/execution.md#msbuild) |
| build | `Directory.Build.props`, `Directory.Build.targets`, `Directory.Build.rsp`, `Directory.Solution.targets` | MSBuild adds it to every project below it. `dotnet restore` is enough | [msbuild-folder](../research/execution.md#msbuild-folder) |

Normal handoffs: any program of JavaScript started in `*.csproj`.

### Ansible

| When | Files | What runs | In the map |
|---|---|---|---|
| any | `ansible.cfg` | Ansible loads programs from here. An inventory can be one too. `ansible-playbook --syntax-check p.yml` is enough | [ansible](../research/execution.md#ansible) |

### C, C++ and general build tools

| When | Files | What runs | In the map |
|---|---|---|---|
| any | `tools/bazel` | Bazelisk runs this in place of Bazel. `bazel version` is enough | [bazel](../research/execution.md#bazel) |
| any | `.bazelrc` | Bazel starts this program | [bazel](../research/execution.md#bazel) |
| install | `conanfile.py` | Conan runs it. `conan inspect .` is enough | [scons-conan](../research/execution.md#scons-conan) |
| build | `Makefile`, `GNUmakefile`, `*.mk` | Make runs it | [make](../research/execution.md#make) |
| build | `Makefile`, `GNUmakefile`, `*.mk` | Make runs this as it reads the file. `make -n` is enough | [make](../research/execution.md#make) |
| build | `CMakeLists.txt` | CMake runs it before the build | [cmake](../research/execution.md#cmake) |
| build | `CMakeLists.txt`, `*.cmake` | CMake runs this command before the build | [cmake](../research/execution.md#cmake) |
| build | `configure`, `configure.ac`, `autogen.sh`, `bootstrap`, `build.ninja` | The first step of the build. `./configure --help` is enough | [autotools-meson-ninja](../research/execution.md#autotools-meson-ninja) |
| build | `meson.build` | Meson runs this command before the build | [autotools-meson-ninja](../research/execution.md#autotools-meson-ninja) |
| build | `MODULE.bazel`, `WORKSPACE`, `WORKSPACE.bazel`, `*.bzl` | Bazel runs this before the build | [bazel](../research/execution.md#bazel) |
| build | `SConstruct`, `SConscript` | SCons runs it. `scons -n` is enough | [scons-conan](../research/execution.md#scons-conan) |
| run | `justfile`, `.justfile`, `Taskfile.yml`, `Taskfile.yaml` | Every recipe also runs the commands that the file's values come from. `task --dry a` is enough | [task-runners](../research/execution.md#task-runners) |

### Coding agents

| When | Files | What runs | In the map |
|---|---|---|---|
| agent | found as `agent-hooks` or `agent-helper` | What the check says | [claude-code-settings](../research/execution.md#claude-code-settings) |
| agent | found as `agent-plugin-code` | What the check says | [other-agent-hooks](../research/execution.md#other-agent-hooks) |
| agent | found as `mcp-server` | What the check says | [agent-mcp-servers](../research/execution.md#agent-mcp-servers) |

No line for [codex-hooks](../research/execution.md#codex-hooks): shown with the hooks of Claude Code, because one check finds the hooks of every agent.

No line for [gemini-settings](../research/execution.md#gemini-settings): shown with the hooks of Claude Code, because one check finds the hooks of every agent.

### Dart and Flutter

| When | Files | What runs | In the map |
|---|---|---|---|
| build | `hook/build.dart`, `hook/link.dart` | Dart runs it, also before `dart run` and `dart test` | [dart](../research/execution.md#dart) |

Normal handoffs: C or C++ (`hook/build.dart`).

### Docker

| When | Files | What runs | In the map |
|---|---|---|---|
| build | `Dockerfile`, `*.Dockerfile`, `Containerfile` | Runs in a container while the image is built | [docker-build](../research/execution.md#docker-build) |
| run | `compose.yaml`, `compose.yml`, `docker-compose.yml`, `docker-compose.yaml` | Compose starts this program on your machine, or gives a container wide access to it | [docker-compose](../research/execution.md#docker-compose) |

### Editors and shells

| When | Files | What runs | In the map |
|---|---|---|---|
| open | `devcontainer.json`, `.devcontainer.json` | Runs inside the dev container | [devcontainer-inside](../research/execution.md#devcontainer-inside) |
| open | `mise.toml`, `.mise.toml`, `mise/config.toml`, `.config/mise.toml` | mise runs it once you trust the file, also after later changes | [mise](../research/execution.md#mise) |
| open | `.dir-locals.el`, `.dir-locals-2.el` | Emacs asks before it runs this | [emacs-dir-locals](../research/execution.md#emacs-dir-locals) |
| open | `.vimrc`, `.exrc`, `.nvim.lua`, `.nvimrc` | Vim or Neovim runs it, but only if you have switched `exrc` on | [vim-exrc](../research/execution.md#vim-exrc) |
| open | found as `editor-autorun` | VS Code runs this task, once you trust the folder | [vscode-tasks](../research/execution.md#vscode-tasks) |
| open | found as `devcontainer-host` | Runs on your machine before the dev container starts | [devcontainer-initialize](../research/execution.md#devcontainer-initialize) |
| open | found as `direnv` | direnv runs it, once you allow it | [direnv](../research/execution.md#direnv) |
| run | `.gdbinit` | GDB runs it, but only if your settings allow the folder | [gdb-init](../research/execution.md#gdb-init) |

No line for [vscode-extensions](../research/execution.md#vscode-extensions): they run the build files, which have a line of their own.

No line for [jetbrains-open](../research/execution.md#jetbrains-open): it runs the build files, which have a line of their own, and JetBrains doesn't name the file of its startup tasks.

No line for [visual-studio-open](../research/execution.md#visual-studio-open): it runs the project files, which have a line of their own.

No line for [vim-modeline](../research/execution.md#vim-modeline): it sets options and runs nothing.

### Elixir

| When | Files | What runs | In the map |
|---|---|---|---|
| build | `mix.exs` | Mix runs it. `mix help` is enough | [elixir](../research/execution.md#elixir) |
| build | `.formatter.exs` | Mix runs it, and so can your editor. `mix format --check-formatted` is enough | [elixir](../research/execution.md#elixir) |
| run | `.iex.exs` | IEx runs it when it starts in the folder | [elixir](../research/execution.md#elixir) |

Normal handoffs: Rust (`mix.exs`), C or C++ (`mix.exs`), any program of JavaScript started in `mix.exs`.

### Git

| When | Files | What runs | In the map |
|---|---|---|---|
| open | found as `git-config` | `git status` runs it, and many shell prompts call that | [git-config](../research/execution.md#git-config) |
| install | found as `submodules` | Brings in other repos, each with ways of its own | [git-submodules](../research/execution.md#git-submodules) |
| git | `.husky/*` | A Git hook, once `npm install` has set Husky up | [hook-managers](../research/execution.md#hook-managers) |
| git | `.pre-commit-config.yaml` | pre-commit runs this, once you install its hooks | [hook-managers](../research/execution.md#hook-managers) |
| git | `lefthook.yml`, `.lefthook.yml` | Lefthook runs this, once its hooks are installed | [hook-managers](../research/execution.md#hook-managers) |
| git | found as `git-hook` | Git runs this hook | [git-hooks](../research/execution.md#git-hooks) |

No line for [git-bare-inside](../research/execution.md#git-bare-inside): the scan looks into such folders too, so its settings show up as Git settings.

No line for [git-attributes](../research/execution.md#git-attributes): it runs only what your own Git settings name.

No line for [github-actions](../research/execution.md#github-actions): it runs on GitHub's machines. The check in ci_agents.py reads the workflows.

### Go

| When | Files | What runs | In the map |
|---|---|---|---|
| run | `*.go` | `go generate` runs this | [go-generate](../research/execution.md#go-generate) |

Normal handoffs: C or C++ (`*.go`).

No line for [go-build](../research/execution.md#go-build): building runs nothing from the repo.

No line for [go-test](../research/execution.md#go-test): tests run the code that they test, in every language.

No line for [go-toolchain](../research/execution.md#go-toolchain): the program comes from Go's own servers.

### Haskell

| When | Files | What runs | In the map |
|---|---|---|---|
| build | `Setup.hs`, `Setup.lhs` | Cabal runs it | [haskell](../research/execution.md#haskell) |
| build | `*.hs` | Runs inside the compiler. `ghc -fno-code A.hs` is enough | [haskell](../research/execution.md#haskell) |
| run | `.ghci` | GHCi runs it when it starts in the folder | [haskell](../research/execution.md#haskell) |

Normal handoffs: C or C++ (`*.cabal`).

### Java and other JVM languages

| When | Files | What runs | In the map |
|---|---|---|---|
| any | `gradle.properties` | Gradle starts Java with this. `gradle help` is enough. A `repo-program` finding (high) if it starts a program or an agent from the repo in place of plain Java | [gradle-properties](../research/execution.md#gradle-properties) |
| any | `.mvn/jvm.config` | Maven starts Java with this. `mvn --version` is enough. A `repo-program` finding (high) if it starts a program or an agent from the repo in place of plain Java | [maven-folder](../research/execution.md#maven-folder) |
| any | `.mvn/extensions.xml` | Maven downloads and loads this extension | [maven-folder](../research/execution.md#maven-folder) |
| build | `build.gradle`, `build.gradle.kts`, `settings.gradle`, `settings.gradle.kts` | Gradle runs it before any task. `gradle help` is enough | [gradle-scripts](../research/execution.md#gradle-scripts) |
| build | `gradlew`, `mvnw` | The build tool's wrapper, which downloads the tool. `./gradlew --version` is enough | [build-wrappers](../research/execution.md#build-wrappers) |
| build | `gradle-wrapper.properties`, `maven-wrapper.properties` | The wrapper downloads and runs this | [build-wrappers](../research/execution.md#build-wrappers) |
| build | `pom.xml` | Maven runs commands or scripts with this plugin. `mvn validate` is enough | [maven-plugins](../research/execution.md#maven-plugins) |
| build | `build.sbt`, `project/*.sbt`, `build.xml` | sbt or Ant runs it | [sbt-ant](../research/execution.md#sbt-ant) |

Normal handoffs: C or C++ (`build.gradle`, `build.gradle.kts`), JavaScript (`pom.xml`, `build.gradle`, `build.gradle.kts`), any program of JavaScript started in `*.gradle`, any program of JavaScript started in `*.gradle.kts`.

No line for [annotation-processors](../research/execution.md#annotation-processors): they come in compiled jars of dependencies.

### JavaScript and TypeScript

| When | Files | What runs | In the map |
|---|---|---|---|
| any | `.npm-extension.mjs`, `.npm-extension.cjs` | npm loads it. `npm ls` is enough | [npm-extension](../research/execution.md#npm-extension) |
| any | `.pnpmfile.cjs`, `.pnpmfile.mjs` | pnpm loads it, also with `--ignore-scripts`. `pnpm list` is enough | [pnpmfile](../research/execution.md#pnpmfile) |
| any | `.yarnrc.yml`, `.yarnrc` | Yarn runs this file in place of itself. `yarn --version` is enough | [yarn-path](../research/execution.md#yarn-path) |
| any | `.yarnrc.yml` | Yarn loads these plugins. `yarn --version` is enough | [yarn-path](../research/execution.md#yarn-path) |
| any | `.corepack.env` | Corepack gets the package manager from any web address that `packageManager` names, and runs it. `corepack yarn --version` is enough. A `repo-program` finding (high) if it lets the repo name any web address for the package manager | [corepack](../research/execution.md#corepack) |
| install | `package.json`, `pnpm-workspace.yaml` | The repo allows the install scripts of these packages | [npm-dependency-scripts](../research/execution.md#npm-dependency-scripts) |
| install | `binding.gyp` | npm builds it, with commands that it may hold | [binding-gyp](../research/execution.md#binding-gyp) |
| install | `.npmrc` | npm starts this program. `npm install --ignore-scripts` is enough. A `repo-program` finding (high) if it starts a program from the repo in place of a tool | [npmrc](../research/execution.md#npmrc) |
| install | found as `install-script` | What the check says | [npm-root-scripts](../research/execution.md#npm-root-scripts) |
| build | `vite.config.*`, `webpack.config.*`, `rollup.config.*`, `next.config.*`, `babel.config.js`, `babel.config.cjs`, `postcss.config.*`, `gulpfile.*`, `gruntfile.*` | The build tool runs it | [js-config](../research/execution.md#js-config) |
| build | `eslint.config.*`, `.eslintrc.js`, `.eslintrc.cjs`, `.prettierrc.js`, `.prettierrc.cjs`, `prettier.config.*` | The linter or formatter runs it, and so can your editor. `eslint --print-config a.js` is enough | [js-config](../research/execution.md#js-config) |
| test | `vitest.config.*`, `jest.config.*`, `playwright.config.*`, `cypress.config.*`, `karma.conf.js` | The test tool runs it. `jest --showConfig` is enough | [js-config](../research/execution.md#js-config) |
| test | `bunfig.toml` | Bun runs this before the program or the tests | [bun-preload](../research/execution.md#bun-preload) |

Normal handoffs: C or C++ (`binding.gyp`), Rust (`package.json`), any program of Python started in `binding.gyp`.

No line for [npx-local](../research/execution.md#npx-local): node_modules is scanned only with --include-deps.

No line for [pnpm-run-installs](../research/execution.md#pnpm-run-installs): what it runs are the install scripts, which have a line.

### Julia

| When | Files | What runs | In the map |
|---|---|---|---|
| install | `deps/build.jl` | Julia runs it when the package is installed | [julia](../research/execution.md#julia) |

### Nim

| When | Files | What runs | In the map |
|---|---|---|---|
| build | `config.nims`, `*.nimble` | The compiler or Nimble runs it. `nim dump` is enough | [nim](../research/execution.md#nim) |

### Nix

| When | Files | What runs | In the map |
|---|---|---|---|
| run | `flake.nix`, `shell.nix`, `default.nix` | Nix runs this in your shell | [nix](../research/execution.md#nix) |

### OCaml

| When | Files | What runs | In the map |
|---|---|---|---|
| install | `*.opam` | opam runs these commands | [ocaml](../research/execution.md#ocaml) |
| build | `dune` | Dune runs this command | [ocaml](../research/execution.md#ocaml) |

Normal handoffs: C or C++ (`dune`).

### Perl

| When | Files | What runs | In the map |
|---|---|---|---|
| install | `Makefile.PL`, `Build.PL`, `cpanfile` | The first step of a Perl build | [perl](../research/execution.md#perl) |

### PHP

| When | Files | What runs | In the map |
|---|---|---|---|
| install | `composer.json` | Composer runs these scripts. `composer dump-autoload` is enough | [composer-scripts](../research/execution.md#composer-scripts) |
| install | `composer.json` | The repo allows these Composer plugins. `composer show` is enough | [composer-plugins](../research/execution.md#composer-plugins) |
| test | `phpunit.xml`, `phpunit.xml.dist`, `phpunit.dist.xml` | PHPUnit runs this file first. `phpunit --list-tests` is enough | [phpunit](../research/execution.md#phpunit) |

### Python

| When | Files | What runs | In the map |
|---|---|---|---|
| any | `argparse.py` at the top of the repo, `ast.py` at the top of the repo, and 49 more names of Python's own modules | Python takes it for its own module of that name when it runs in this folder. `python3 -c 'import json'` is enough | [python-path](../research/execution.md#python-path) |
| any | `mypy.ini`, `.mypy.ini`, `setup.cfg`, `pyproject.toml`, `.pylintrc`, `pylintrc`, `.flake8`, `tox.ini` | The linter or type checker runs it. `mypy a.py` is enough | [python-linters](../research/execution.md#python-linters) |
| any | found as `python-pth` | Runs each time Python starts, if it lies in an environment | [python-pth](../research/execution.md#python-pth) |
| install | `setup.py` | pip and uv run it, also when they only download or plan. `pip install --dry-run .` is enough | [python-build](../research/execution.md#python-build) |
| install | `pyproject.toml` | pip and uv run a build program that lies in the repo | [python-build](../research/execution.md#python-build) |
| install | `hatch_build.py`, `pdm_build.py` | Runs when the project is built, which `uv run` does first. `uv run true` is enough | [uv-project](../research/execution.md#uv-project) |
| install | `pyproject.toml` | Poetry or PDM runs it | [uv-project](../research/execution.md#uv-project) |
| build | `conf.py` | Sphinx runs it | [python-runners](../research/execution.md#python-runners) |
| test | `conftest.py` | pytest runs it. `pytest --collect-only` is enough | [pytest](../research/execution.md#pytest) |
| test | `toxfile.py`, `noxfile.py` | tox or Nox runs it. `nox --list` is enough | [python-runners](../research/execution.md#python-runners) |
| test | `tox.ini` | tox runs these commands | [python-runners](../research/execution.md#python-runners) |
| run | `tasks.py` at the top of the repo | Invoke runs it, if you use Invoke. `invoke --list` is enough | [python-runners](../research/execution.md#python-runners) |

Normal handoffs: Rust (`pyproject.toml`), C or C++ (`pyproject.toml`, `setup.py`).

No line for [jupyter](../research/execution.md#jupyter): opening a notebook runs nothing.

### R

| When | Files | What runs | In the map |
|---|---|---|---|
| open | `.Rprofile` | R runs it when it starts in the folder, and so does RStudio. `Rscript -e 0` is enough | [r-profile](../research/execution.md#r-profile) |
| install | `DESCRIPTION` | R runs the code of this package when it is installed | [r-install](../research/execution.md#r-install) |
| install | `src/install.libs.R`, `configure.win` | R runs it when the package is installed | [r-install](../research/execution.md#r-install) |

Normal handoffs: Rust (`src/Makevars`, `src/Makevars.in`, `src/Makevars.win`).

### Ruby

| When | Files | What runs | In the map |
|---|---|---|---|
| any | `rubygems_plugin.rb` | RubyGems runs it with every command, once this gem is installed. `gem list` is enough | [rubygems-plugin](../research/execution.md#rubygems-plugin) |
| install | `Gemfile`, `gems.rb`, `*.gemspec` | Bundler runs it. `bundle list` is enough | [gemfile](../research/execution.md#gemfile) |
| install | `extconf.rb` | Runs when the gem is installed | [ruby-extensions](../research/execution.md#ruby-extensions) |
| build | `Rakefile`, `*.rake` | Rake runs it. `rake -T` is enough | [rakefile](../research/execution.md#rakefile) |
| test | `.rubocop.yml`, `.rspec` | RuboCop or RSpec runs this Ruby code. `rubocop --version` is enough | [ruby-tools](../research/execution.md#ruby-tools) |
| test | `.rubocop.yml`, `.rspec` | RuboCop or RSpec loads this file. `rubocop --version` is enough | [ruby-tools](../research/execution.md#ruby-tools) |
| run | `.irbrc` | IRB runs it when it starts in the folder | [ruby-tools](../research/execution.md#ruby-tools) |

Normal handoffs: C or C++ (`extconf.rb`), Rust (`extconf.rb`), any program of JavaScript started in `*rake*`.

### Rust

| When | Files | What runs | In the map |
|---|---|---|---|
| any | `.cargo/config.toml`, `.cargo/config` | Cargo starts this program. `cargo tree` is enough. A `repo-program` finding (medium) if it starts a program from the repo in place of a tool | [cargo-config](../research/execution.md#cargo-config) |
| any | `rust-toolchain.toml`, `rust-toolchain` | Cargo and rustc are taken from this folder. `cargo --version` is enough. A `repo-program` finding (medium) if it takes Cargo and the compiler from a folder that the repo names | [rust-toolchain](../research/execution.md#rust-toolchain) |
| build | `build.rs` | Cargo compiles and runs it, also when it only checks the code. `cargo check` is enough | [cargo-build-script](../research/execution.md#cargo-build-script) |
| build | `Cargo.toml` | Cargo compiles and runs this file, also when it only checks the code. `cargo check` is enough | [cargo-build-script](../research/execution.md#cargo-build-script) |
| build | `Cargo.toml` | Runs inside the compiler. `cargo check` is enough | [cargo-proc-macro](../research/execution.md#cargo-proc-macro) |

Normal handoffs: C or C++ (`*.rs`).

### Swift and Xcode

| When | Files | What runs | In the map |
|---|---|---|---|
| install | `Podfile` | CocoaPods runs it | [cocoapods](../research/execution.md#cocoapods) |
| install | `*.podspec` | CocoaPods runs this after the download | [cocoapods](../research/execution.md#cocoapods) |
| build | `Package.swift` | Swift runs it to learn what the package holds | [swift-xcode](../research/execution.md#swift-xcode) |
| build | `project.pbxproj` | Xcode runs this script | [swift-xcode](../research/execution.md#swift-xcode) |

Normal handoffs: any program of JavaScript started in `project.pbxproj`, any program of Ruby started in `project.pbxproj`.

### Terraform and OpenTofu

| When | Files | What runs | In the map |
|---|---|---|---|
| run | `*.tf` | Terraform runs a program with this, in `plan` already if it is `external`. `terraform plan` is enough | [terraform](../research/execution.md#terraform) |

### Vagrant

| When | Files | What runs | In the map |
|---|---|---|---|
| run | `Vagrantfile` | Vagrant runs it on your machine, not only inside the virtual one. `vagrant status` is enough | [vagrant](../research/execution.md#vagrant) |

### Zig

| When | Files | What runs | In the map |
|---|---|---|---|
| build | `build.zig` | Zig compiles and runs it. `zig build --help` is enough | [zig](../research/execution.md#zig) |

Normal handoffs: C or C++ (`build.zig`).

<!-- to here -->
