<!-- Made by research.py from the data files. Edit those, then run: python3 -I research/research.py build -->

# How a repo runs code on your machine

To work on a repo is to run it. Installing, building and testing do that openly. This map is about where else it happens, in each language and tool, and about what you can do to look first.

Three things come back in every language:

1. **Listing is often running.** Where the build file is a program, as in Ruby, Python, Gradle, Elixir or Zig, a tool has to run it to tell you what is in it.
2. **A setting can name a program.** A file that looks like plain settings, such as `.yarnrc.yml`, `.cargo/config.toml` or `.mvn/jvm.config`, can replace a part of the tool with a program from the repo.
3. **Permission can come with the repo.** Package managers now block the install scripts of dependencies, but the list of exceptions is a file in the repo. The repo's own scripts still run.

Having one of these files says nothing bad about a repo, because nearly every repo has some. What counts is what they do.

The map has 94 ways in. We tried 68 with harmless samples of our own, and only read about the other 26. The manuals are in [manuals.md](manuals.md).

## What may surprise you

- `npm install --dry-run` runs the repo's own `prepare` script, and npm 12's block on install scripts covers only dependencies. ([npm-root-scripts](#npm-root-scripts))
- `yarn --version` can run a program from the repo. ([yarn-path](#yarn-path))
- `mvn --version` can too, from one line in `.mvn/jvm.config`, and so can `dotnet --version`, from `global.json`. ([maven-folder](#maven-folder), [dotnet-sdk-path](#dotnet-sdk-path))
- Pressing Tab after `make` runs commands from the Makefile, and so does `make -n`, which should only print them. ([make](#make))
- `git status` can run a program when you stand in a folder that hides a second repository. That folder comes with a normal clone. ([git-bare-inside](#git-bare-inside))
- `pip install --dry-run .` and `pip download .` run `setup.py`. So does `--only-binary :all:` on a folder. ([python-build](#python-build))
- `cargo tree` and `cargo metadata` start a program that `.cargo/config.toml` names, although they compile nothing. ([cargo-config](#cargo-config))
- Linters run code from the repo: RuboCop, ESLint, Pylint, mypy and Flake8. Ruff and Black don't. ([ruby-tools](#ruby-tools), [js-config](#js-config), [python-linters](#python-linters))
- `claude -p` runs the repo's hooks in a folder that nobody trusted, without a question. ([claude-code-settings](#claude-code-settings))
- mise trusts a file for good, even after it changes. direnv asks again after every change. ([mise](#mise), [direnv](#direnv))
- Go is the exception. Downloading and building a Go package is designed to run none of its code. ([go-build](#go-build))

## Look without setting it off

1. **Read the files as text**, on the website or in an editor in its restricted mode. No tool that belongs to the project is needed for that.
2. **Look for the quiet files first:** settings that name a program. They are the ones in the table below that run on **Open** or **Look**.
3. **Download without installing:** `npm install --ignore-scripts`, `pnpm install --ignore-scripts --ignore-pnpmfile`, `composer install --no-scripts --no-plugins`, `cargo fetch`, `gem fetch`, `pip download --only-binary :all: --no-deps name`. Check the entry of each tool, because a settings file can undo this.
4. **Then run it in a box,** as [isolation.md](isolation.md) describes: everything above only delays the moment when the code runs.

## When it runs

From the least expected moment to the most. A way in can count in several rows.

| When | What you do | Ways in |
|---|---|---|
| **Open** | You open the folder in an editor, or enter it in a shell | 15 |
| **Agent** | A coding agent starts in the folder | 5 |
| **Look** | A command that seems to only list, check or print something | 50 |
| **Install** | You install the project or its dependencies | 28 |
| **Build** | You build or compile it | 37 |
| **Test** | You run its tests | 35 |
| **Run** | You start the program, or a task by name | 30 |
| **Git** | You commit, check out or merge | 7 |

**Open:** [vscode-tasks](#vscode-tasks), [vscode-extensions](#vscode-extensions), [jetbrains-open](#jetbrains-open), [visual-studio-open](#visual-studio-open), [devcontainer-initialize](#devcontainer-initialize), [devcontainer-inside](#devcontainer-inside), [direnv](#direnv), [mise](#mise), [vim-modeline](#vim-modeline), [vim-exrc](#vim-exrc), [emacs-dir-locals](#emacs-dir-locals), [git-config](#git-config), [git-bare-inside](#git-bare-inside), [make](#make), [r-profile](#r-profile)

**Agent:** [claude-code-settings](#claude-code-settings), [agent-mcp-servers](#agent-mcp-servers), [codex-hooks](#codex-hooks), [gemini-settings](#gemini-settings), [other-agent-hooks](#other-agent-hooks)

**Look:** [git-config](#git-config), [git-bare-inside](#git-bare-inside), [ansible](#ansible), [make](#make), [autotools-meson-ninja](#autotools-meson-ninja), [bazel](#bazel), [task-runners](#task-runners), [scons-conan](#scons-conan), [elixir](#elixir), [go-test](#go-test), [go-toolchain](#go-toolchain), [haskell](#haskell), [gradle-scripts](#gradle-scripts), [gradle-properties](#gradle-properties), [build-wrappers](#build-wrappers), [maven-folder](#maven-folder), [sbt-ant](#sbt-ant), [npm-root-scripts](#npm-root-scripts), [npm-extension](#npm-extension), [pnpmfile](#pnpmfile), [yarn-path](#yarn-path), [corepack](#corepack), [js-config](#js-config), [msbuild](#msbuild), [msbuild-folder](#msbuild-folder), [dotnet-sdk-path](#dotnet-sdk-path), [nim](#nim), [composer-scripts](#composer-scripts), [composer-plugins](#composer-plugins), [phpunit](#phpunit), [python-build](#python-build), [uv-project](#uv-project), [python-pth](#python-pth), [python-path](#python-path), [pytest](#pytest), [python-runners](#python-runners), [python-linters](#python-linters), [r-profile](#r-profile), [gemfile](#gemfile), [rubygems-plugin](#rubygems-plugin), [rakefile](#rakefile), [ruby-tools](#ruby-tools), [cargo-build-script](#cargo-build-script), [cargo-proc-macro](#cargo-proc-macro), [cargo-config](#cargo-config), [rust-toolchain](#rust-toolchain), [swift-xcode](#swift-xcode), [terraform](#terraform), [vagrant](#vagrant), [zig](#zig)

## By language and tool

[Editors and shells](#editors-and-shells), [Coding agents](#coding-agents), [Git](#git), [Ansible](#ansible), [C, C++ and general build tools](#c-c-and-general-build-tools), [Dart and Flutter](#dart-and-flutter), [Docker](#docker), [Elixir](#elixir), [Go](#go), [Haskell](#haskell), [Java and other JVM languages](#java-and-other-jvm-languages), [JavaScript and TypeScript](#javascript-and-typescript), [Julia](#julia), [.NET](#net), [Nim](#nim), [Nix](#nix), [OCaml](#ocaml), [Perl](#perl), [PHP](#php), [Python](#python), [R](#r), [Ruby](#ruby), [Rust](#rust), [Swift and Xcode](#swift-and-xcode), [Terraform and OpenTofu](#terraform-and-opentofu), [Vagrant](#vagrant), [Zig](#zig)

## Editors and shells

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [VS Code tasks on folder open](#vscode-tasks) | `.vscode/tasks.json` | Open | In some cases | Only read |
| [VS Code extensions that load the project](#vscode-extensions) | `build.rs`, `build.gradle`, `pom.xml`, `CMakeLists.txt`, `eslint.config.js` | Open | In some cases | Only read |
| [JetBrains IDEs on project open](#jetbrains-open) | `.idea/*`, `build.gradle`, `pom.xml` | Open | Yes | Only read |
| [Visual Studio on solution open](#visual-studio-open) | `*.csproj`, `*.sln`, `Directory.Build.props`, `Directory.Build.targets` | Open | In some cases | Only read |
| [Dev container: command on your own machine](#devcontainer-initialize) | `devcontainer.json`, `.devcontainer.json` | Open | In some cases | Only read |
| [Dev container: commands inside it](#devcontainer-inside) | `devcontainer.json`, `.devcontainer.json` | Open | In some cases | Only read |
| [direnv](#direnv) | `.envrc` | Open | Yes | Yes |
| [mise](#mise) | `mise.toml`, `.mise.toml`, `mise/config.toml`, `.config/mise/config.toml` | Open | Yes | Yes |
| [Vim modelines](#vim-modeline) | `*` | Open | No | Only read |
| [Vim and Neovim: settings in the folder](#vim-exrc) | `.vimrc`, `.exrc`, `.nvim.lua`, `.nvimrc` | Open | In some cases | Yes |
| [Emacs directory variables](#emacs-dir-locals) | `.dir-locals.el`, `.dir-locals-2.el` | Open | Yes | Yes |
| [GDB](#gdb-init) | `.gdbinit` | Run | No | Yes |

### vscode-tasks

**VS Code tasks on folder open.** A task whose `runOptions.runOn` is `folderOpen`.

- **Files:** `.vscode/tasks.json`
- **Asks first?** Two gates. The folder must be trusted, and then VS Code asks once for each workspace. The second question has been the default since 1.109 (February 2026). Since 1.126 (June 2026) an unknown folder opens in Restricted Mode without a dialog.
- **Switch it off:** Stay in Restricted Mode, or set `task.allowAutomaticTasks` to `off` and answer no.
- **From a dependency?** No, only the opened folder.
- **Look safely:** Restricted Mode is made for reading.
- **Not tried,** only read about
- **Used in real attacks:** [VS Code tasks in fake job interviews](cases.md#2026-vscode-interviews), [A worm that waits in the folder](cases.md#2026-chaindrop), [An npm worm without an install script](cases.md#2026-binding-gyp), [42 hijacked repos, armed for AI tools](cases.md#2026-armed-repos), [Hooks for AI agents in about 400 repos](cases.md#2026-ai-hulud)
- **Holds for:** VS Code docs of December 15, 2026
- **Sources:** [vscode2026tasks](manuals.md#vscode2026tasks), [vscode2026automatic](manuals.md#vscode2026automatic), [microsoft2026trust](sources.md#microsoft2026trust), [vscode2026trust](manuals.md#vscode2026trust)

### vscode-extensions

**VS Code extensions that load the project.** Opening a trusted folder is enough. CMake Tools configures the project, rust-analyzer runs build scripts and macros, the ESLint extension loads the repo's config, and the Java extension imports the build.

- **Files:** `build.rs`, `build.gradle`, `pom.xml`, `CMakeLists.txt`, `eslint.config.js`
- **Asks first?** Only the question of trust for the folder. After that no extension asks again.
- **Switch it off:** `cmake.configureOnOpen`, `rust-analyzer.cargo.buildScripts.enable` with `rust-analyzer.procMacro.enable`, `java.import.gradle.enabled` and `eslint.enable`, each set to false.
- **From a dependency?** Yes: rust-analyzer runs the build scripts of dependencies, and ESLint loads installed plugins.
- **Look safely:** In Restricted Mode these extensions stay off, or the Java one reads syntax only.
- **Not tried,** only read about
- **Holds for:** Manuals and manifests read on Jan 2, 2027. Other editors start the same language servers, with or without a question
- **Sources:** [rustanalyzer2027security](manuals.md#rustanalyzer2027security), [rustanalyzer2027configuration](manuals.md#rustanalyzer2027configuration), [microsoft2027settings](manuals.md#microsoft2027settings), [microsoft2027readme](manuals.md#microsoft2027readme), [redhat2027package](manuals.md#redhat2027package)

### jetbrains-open

**JetBrains IDEs on project open.** Importing a Gradle or Maven build runs its scripts. Startup tasks shared in `.idea` run too.

- **Files:** `.idea/*`, `build.gradle`, `pom.xml`
- **Asks first?** Yes: trust the project, open it in Safe Mode, or don't open it. A project under a trusted folder opens without a question, and so does one opened from the command line without a window.
- **Switch it off:** Choose Safe Mode.
- **From a dependency?** The import also loads build plugins.
- **Look safely:** Safe Mode is made for reading.
- **Not tried,** only read about
- **Holds for:** IntelliJ IDEA 2026.3
- **Sources:** [jetbrains2026security](manuals.md#jetbrains2026security), [jetbrains2027projects](manuals.md#jetbrains2027projects)

### visual-studio-open

**Visual Studio on solution open.** Loading a project starts a hidden MSBuild run, a design-time build, to learn its settings.

- **Files:** `*.csproj`, `*.sln`, `Directory.Build.props`, `Directory.Build.targets`
- **Asks first?** By default only for files that Windows has marked as downloaded from the web.
- **Switch it off:** Turn on the trust question for every location, under Environment, Security, Trust. There is no switch for design-time builds.
- **From a dependency?** Yes: NuGet packages can add steps to design-time builds.
- **Look safely:** Microsoft's advice is to open only sources you fully trust, because opening counts as building.
- **Not tried,** only read about
- **Holds for:** Visual Studio 2022 and later
- **Sources:** [microsoft2025settings](manuals.md#microsoft2025settings), [dotnet2027builds](manuals.md#dotnet2027builds), [microsoft2026practices](manuals.md#microsoft2026practices)

### devcontainer-initialize

**Dev container: command on your own machine.** `initializeCommand`. It runs on the host, before there is a container, and again on later starts.

- **Files:** `devcontainer.json`, `.devcontainer.json`
- **Asks first?** VS Code offers to reopen the folder in the container and asks for trust in the folder. The specification asks for nothing.
- **Switch it off:** Don't reopen in the container. No setting skips this command alone.
- **From a dependency?** No.
- **Look safely:** Read the file first.
- **Not tried,** only read about
- **Holds for:** Specification and VS Code docs read on Jan 2, 2027
- **Sources:** [devcontainers2026reference](sources.md#devcontainers2026reference), [vscode2027containers](manuals.md#vscode2027containers)

### devcontainer-inside

**Dev container: commands inside it.** `onCreateCommand`, `updateContentCommand`, `postCreateCommand`, `postStartCommand` and `postAttachCommand`, the Dockerfile, and every Feature it names.

- **Files:** `devcontainer.json`, `.devcontainer.json`
- **Asks first?** The same question as above, and no other.
- **Switch it off:** Don't reopen in the container.
- **From a dependency?** Yes: Features are downloaded and installed.
- **Look safely:** Read the file, its Dockerfile and its Features.
- **Not tried,** only read about
- **Holds for:** Specification read on Jan 2, 2027. These run in the container, which still sees the repo and whatever the file mounts
- **Sources:** [devcontainers2026reference](sources.md#devcontainers2026reference), [vscode2026container](manuals.md#vscode2026container)

### direnv

**direnv.** The file is a Bash script. With direnv's hook in your shell, entering the folder runs it.

- **Files:** `.envrc`
- **Asks first?** Yes. The file stays blocked until `direnv allow`, and any change blocks it again. Files that it loads in turn are not covered by that.
- **Switch it off:** `direnv deny`, or no shell hook.
- **From a dependency?** No.
- **Look safely:** Read `.envrc`. A blocked file is not run.
- **Our sample ran with:** `direnv allow; direnv export bash`
- **It didn't run with:** `direnv export bash`, `direnv status`, `direnv allow; echo '#' >> .envrc; direnv export bash`
- **Tried with:** direnv 2.32.1, on January 2, 2027
- **Holds for:** direnv 2.32 and 2.38
- **Sources:** [direnv2027man](manuals.md#direnv2027man), [direnv2027cmd](manuals.md#direnv2027cmd)

### mise

**mise.** `[env]` with `_.source`, templates, `[hooks]` and tasks. With mise active in your shell, entering the folder is enough.

- **Files:** `mise.toml`, `.mise.toml`, `mise/config.toml`, `.config/mise/config.toml`
- **Asks first?** Yes, once. **A file that you trusted stays trusted after it changes**, so a later `git pull` can add commands. With `CI` set, every file is trusted.
- **Switch it off:** Don't trust it. `MISE_PARANOID=1` asks again after every change, also in CI.
- **From a dependency?** No.
- **Look safely:** Read the file. An untrusted one is not loaded.
- **Our sample ran with:** `mise trust -y; mise env`, `mise trust -y; echo '#' >> mise.toml; mise env`, `CI=1 mise env`
- **It didn't run with:** `mise env`, `mise ls`
- **Tried with:** mise 2027.1.1, on January 2, 2027
- **Holds for:** mise 2027.1.1
- **Sources:** [mise2027security](manuals.md#mise2027security), [mise2027paranoid](manuals.md#mise2027paranoid), [mise2027hooks](manuals.md#mise2027hooks)

### vim-modeline

**Vim modelines.** A line with `vim:` near the start or end of any text file.

- **Files:** `*`
- **Asks first?** Nothing asks, but only options can be set. Vim 9.2 allows a short list of harmless ones.
- **Switch it off:** `set nomodeline`.
- **From a dependency?** Yes: any file you open.
- **Look safely:** Vim's manual advises switching modelines off for text you don't trust.
- **Not tried,** only read about
- **Holds for:** Vim 9.2. Setting an option is not running code, so this is a way in only if Vim has a hole
- **Sources:** [vim2026options](manuals.md#vim2026options)

### vim-exrc

**Vim and Neovim: settings in the folder.** Starting the editor in the folder, if you have switched `exrc` on.

- **Files:** `.vimrc`, `.exrc`, `.nvim.lua`, `.nvimrc`
- **Asks first?** Off by default. With it on, Vim runs the file without a question. Neovim asks.
- **Switch it off:** `set noexrc`, the default.
- **From a dependency?** No.
- **Look safely:** Read the file with another program.
- **Our sample ran with:** `echo 'set exrc' > ~/.vimrc; vim a.txt -T dumb -c 'qa!' </dev/null`
- **It didn't run with:** `vim -es a.txt -c 'qa!'`
- **Tried with:** Vim 9.1, on January 2, 2027
- **Holds for:** Vim 9.2, Neovim 0.12
- **Sources:** [vim2026options](manuals.md#vim2026options), [neovim2027options](manuals.md#neovim2027options)

### emacs-dir-locals

**Emacs directory variables.** An `eval` entry holds Lisp code. Visiting any file below the folder reads it.

- **Files:** `.dir-locals.el`, `.dir-locals-2.el`
- **Asks first?** Yes, for everything that Emacs doesn't know to be safe.
- **Switch it off:** `enable-local-variables` set to `:safe` or nil.
- **From a dependency?** Yes: any file you visit, also in a dependency's folder.
- **Look safely:** The question shows the values first.
- **Our sample ran with:** `emacs --batch --eval '(setq enable-local-variables :all enable-local-eval t)' a.txt`
- **It didn't run with:** `emacs --batch a.txt`
- **Tried with:** Emacs 29.3, on January 2, 2027
- **Holds for:** Emacs 29
- **Sources:** [gnu2027emacs](manuals.md#gnu2027emacs)

### gdb-init

**GDB.** Starting `gdb` in the folder.

- **Files:** `.gdbinit`
- **Asks first?** Nothing asks, but GDB refuses files outside its safe path and says so.
- **Switch it off:** `set auto-load off`.
- **From a dependency?** Yes: scripts beside a loaded library, within the safe path.
- **Look safely:** `gdb -iex 'set auto-load off'`.
- **Our sample ran with:** `gdb -batch -iex 'set auto-load safe-path /'`
- **It didn't run with:** `gdb -batch`
- **Tried with:** GDB 15.1, on January 2, 2027
- **Holds for:** GDB 15.1. LLDB has the same file, `.lldbinit`, and doesn't load it by default
- **Sources:** [gnu2027auto](manuals.md#gnu2027auto), [llvm2027lldb](manuals.md#llvm2027lldb)

## Coding agents

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Claude Code: hooks and helpers](#claude-code-settings) | `.claude/settings.json`, `.claude/settings.local.json` | Agent | Yes | Only read |
| [MCP servers named in the repo](#agent-mcp-servers) | `.mcp.json`, `.cursor/mcp.json`, `.gemini/settings.json`, `.codex/config.toml` | Agent | In some cases | Only read |
| [Codex: hooks](#codex-hooks) | `.codex/config.toml`, `.codex/hooks.json` | Agent | Yes | Only read |
| [Gemini CLI: hooks and tool discovery](#gemini-settings) | `.gemini/settings.json` | Agent | In some cases | Only read |
| [Copilot, Cursor, Kiro and OpenCode](#other-agent-hooks) | `.github/hooks/*.json`, `.github/copilot/settings.json`, `.cursor/hooks.json`, `.kiro/hooks/*.json`, `.opencode/plugins/*` | Agent | In some cases | Only read |

### claude-code-settings

**Claude Code: hooks and helpers.** `hooks`, `statusLine`, `apiKeyHelper` and the other helpers, and `env`.

- **Files:** `.claude/settings.json`, `.claude/settings.local.json`
- **Asks first?** Yes, when you start it by hand: trust in the folder. **With `claude -p`, as in scripts and CI, there is no question**, and hooks and helpers run in a folder that nobody trusted.
- **Switch it off:** `--setting-sources user` leaves the project's settings out.
- **From a dependency?** No, only the repo.
- **Look safely:** `--setting-sources user`, or read the file first.
- **Not tried,** only read about
- **Used in real attacks:** [A Ruby gem that infects on install](cases.md#2026-ruby-gem), [A worm that waits in the folder](cases.md#2026-chaindrop), [An npm worm without an install script](cases.md#2026-binding-gyp), [42 hijacked repos, armed for AI tools](cases.md#2026-armed-repos), [Hooks for AI agents in about 400 repos](cases.md#2026-ai-hulud)
- **Holds for:** Docs read on Jan 2, 2027
- **Sources:** [anthropic2027permissions](manuals.md#anthropic2027permissions), [anthropic2027headless](manuals.md#anthropic2027headless)

### agent-mcp-servers

**MCP servers named in the repo.** Each server is a program that the agent starts.

- **Files:** `.mcp.json`, `.cursor/mcp.json`, `.gemini/settings.json`, `.codex/config.toml`
- **Asks first?** Claude Code asks for each server, but not with `claude -p`. Codex loads the file only for a trusted project. Gemini CLI goes by its folder trust.
- **Switch it off:** Claude Code: `--strict-mcp-config`. Codex and Gemini CLI: don't trust the folder.
- **From a dependency?** The command often downloads a package, with npx or uvx.
- **Look safely:** `claude mcp list` shows servers without starting them.
- **Not tried,** only read about
- **Used in real attacks:** [A Ruby gem that infects on install](cases.md#2026-ruby-gem)
- **Holds for:** Docs read on Jan 2, 2027. Cursor's file was not confirmed in its current docs
- **Sources:** [anthropic2027mcp](manuals.md#anthropic2027mcp), [openai2027advanced](manuals.md#openai2027advanced), [google2027configuration](manuals.md#google2027configuration)

### codex-hooks

**Codex: hooks.** Hooks run when a session starts and at each event.

- **Files:** `.codex/config.toml`, `.codex/hooks.json`
- **Asks first?** Yes, twice: trust in the project, then a review of each hook. A changed hook has to be reviewed again.
- **Switch it off:** Don't trust the project, or set `hooks = false` under `[features]`.
- **From a dependency?** Plugins can bring hooks.
- **Look safely:** An untrusted project can still be read.
- **Not tried,** only read about
- **Holds for:** Docs read on Jan 2, 2027
- **Sources:** [openai2027hooks](manuals.md#openai2027hooks), [openai2027mode](manuals.md#openai2027mode)

### gemini-settings

**Gemini CLI: hooks and tool discovery.** `hooks`, and the commands under `tools.discoveryCommand` and `tools.callCommand`.

- **Files:** `.gemini/settings.json`
- **Asks first?** Folder trust, with a dialog that lists what it found. Google's pages disagree on whether that is on by default.
- **Switch it off:** Don't trust the folder.
- **From a dependency?** No.
- **Look safely:** The dialog lists the repo's commands first.
- **Not tried,** only read about
- **Used in real attacks:** [42 hijacked repos, armed for AI tools](cases.md#2026-armed-repos), [Hooks for AI agents in about 400 repos](cases.md#2026-ai-hulud)
- **Holds for:** Docs read on Jan 2, 2027
- **Sources:** [google2027folders](manuals.md#google2027folders), [google2027configuration](manuals.md#google2027configuration)

### other-agent-hooks

**Copilot, Cursor, Kiro and OpenCode.** Hooks at the start of a session and at events. OpenCode loads plugins, which are programs, when it starts.

- **Files:** `.github/hooks/*.json`, `.github/copilot/settings.json`, `.cursor/hooks.json`, `.kiro/hooks/*.json`, `.opencode/plugins/*`
- **Asks first?** Copilot: trust in the folder. Cursor: workspace trust is off by default. Kiro: without a person there, hooks load unless you say that the folder is untrusted. OpenCode: its manual describes no question.
- **Switch it off:** Kiro: `--workspace-trust=untrusted`. Copilot: `disableAllHooks`. Cursor: switch workspace trust on.
- **From a dependency?** OpenCode also downloads packages that its config names.
- **Look safely:** Read the files first.
- **Not tried,** only read about
- **Used in real attacks:** [42 hijacked repos, armed for AI tools](cases.md#2026-armed-repos)
- **Holds for:** Docs read on Jan 2, 2027. Cursor's docs now stand under the name Grok Build
- **Sources:** [github2027hooks](manuals.md#github2027hooks), [xai2027hooks](manuals.md#xai2027hooks), [kiro2027headless](manuals.md#kiro2027headless), [opencode2027plugins](manuals.md#opencode2027plugins)

## Git

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Git hooks](#git-hooks) | `.git/hooks/*` | Git | No | Yes |
| [Git settings that name a program](#git-config) | `.git/config` | Open, Look, Git | No | Yes |
| [A second Git repository hidden in a folder](#git-bare-inside) | `HEAD` | Open, Look, Git | No | Yes |
| [Filters in .gitattributes](#git-attributes) | `.gitattributes` | Git | No | Yes |
| [Submodules](#git-submodules) | `.gitmodules` | Install, Git | No | Only read |
| [Husky, pre-commit, Lefthook](#hook-managers) | `.husky/*`, `.pre-commit-config.yaml`, `lefthook.yml` | Install, Git | No | Yes |
| [GitHub Actions](#github-actions) | `.github/workflows/*.yml`, `.github/workflows/*.yaml` | Git | In some cases | Only read |

### git-hooks

**Git hooks.** Any file there that can be executed: on commit, checkout, merge, push and more.

- **Files:** `.git/hooks/*`
- **Asks first?** Nothing asks. But `git clone` brings no hooks, so they come only with a folder that someone copied or packed, or from a tool that installs them.
- **Switch it off:** `git -c core.hooksPath=/dev/null ...`, and `--no-verify` for some.
- **From a dependency?** No. Each submodule has its own.
- **Look safely:** `git clone --no-local folder copy` gives a copy without them.
- **Our sample ran with:** `git checkout -q -b b`
- **It didn't run with:** `git status`, `git clone -q . ../copy`, `git -c core.hooksPath=/dev/null checkout -q -b b`
- **Tried with:** Git 2.43.0, on January 2, 2027
- **Used in real attacks:** [Git hooks in fake job interviews](cases.md#2026-git-hooks-interviews), [Malware that spreads through Xcode projects](cases.md#2025-xcode)
- **Holds for:** Git 2.98 docs
- **Sources:** [git2026githooks](manuals.md#git2026githooks), [git2027manual](manuals.md#git2027manual)

### git-config

**Git settings that name a program.** `core.fsmonitor` and others. **`git status` is enough to run it**, and many shell prompts call that as you enter a folder.

- **Files:** `.git/config`
- **Asks first?** Nothing asks. But a clone brings no config. It takes a copied or packed `.git` folder.
- **Switch it off:** `git -c core.fsmonitor=false ...` for that one setting.
- **From a dependency?** No.
- **Look safely:** Clone the folder, and work in the clone.
- **Our sample ran with:** `git status`, `git diff`
- **It didn't run with:** `git log`, `git branch`, `git -c core.fsmonitor=false status`, `git clone -q . ../copy; cd ../copy; git status`
- **Tried with:** Git 2.43.0, on January 2, 2027
- **Holds for:** Git 2.98 docs
- **Sources:** [git2026gitsecurityboundary](manuals.md#git2026gitsecurityboundary), [git2027core](manuals.md#git2027core)

### git-bare-inside

**A second Git repository hidden in a folder.** A folder with `HEAD`, `config`, `objects` and `refs` is a repository of its own, and its `config` can name programs. **It survives a normal clone**, because to Git these are ordinary files.

- **Files:** `HEAD`
- **Asks first?** Nothing asks.
- **Switch it off:** `git config --global safe.bareRepository explicit`. This becomes the default in Git 3.0.
- **From a dependency?** Yes: a submodule or a copied dependency can hold one.
- **Look safely:** Look for folders with these names before you enter them.
- **Our sample ran with:** `cd ../clone/sub; git status`, `cd ../clone/sub; . /usr/lib/git-core/git-sh-prompt; GIT_PS1_SHOWDIRTYSTATE=1 __git_ps1`
- **It didn't run with:** `cd ../clone; git status`, `cd ../clone/sub; git -c safe.bareRepository=explicit status`
- **Tried with:** Git 2.43.0, on January 2, 2027
- **Holds for:** Git 2.98 docs
- **Sources:** [git2027breakingchanges](manuals.md#git2027breakingchanges), [git2027safe](manuals.md#git2027safe)

### git-attributes

**Filters in .gitattributes.** It names a filter, a diff or a merge program, and your own Git config says what that name runs.

- **Files:** `.gitattributes`
- **Asks first?** Nothing asks, but a name without a command in your config does nothing. So a repo can only start what you have set up, such as Git LFS.
- **Switch it off:** Don't add Git config because a repo asks for it.
- **From a dependency?** Yes, a submodule too.
- **Look safely:** Nothing needed.
- **Our sample ran with:** `git config filter.x.clean 'touch @RAN@; cat'; git add .`
- **It didn't run with:** `git add .; git diff --cached`
- **Tried with:** Git 2.43.0, on January 2, 2027
- **Holds for:** Git 2.98 docs
- **Sources:** [git2027gitattributes](manuals.md#git2027gitattributes)

### git-submodules

**Submodules.** `git clone --recurse-submodules` and `git submodule update` fetch other repos. They bring code. Git refuses a command in `.gitmodules` itself.

- **Files:** `.gitmodules`
- **Asks first?** Nothing asks.
- **Switch it off:** Clone without `--recurse-submodules`.
- **From a dependency?** It is a kind of dependency: every way in this map applies to it as well.
- **Look safely:** A plain clone leaves them out.
- **Not tried,** only read about
- **Holds for:** Git 2.98 docs
- **Sources:** [git2027gitmodules](manuals.md#git2027gitmodules), [git2027submodule](manuals.md#git2027submodule)

### hook-managers

**Husky, pre-commit, Lefthook.** These install the repo's own Git hooks. Husky does it from `prepare`, so **`npm install` is enough, and the next commit runs the repo's scripts**. Lefthook's npm package does it as it is installed. pre-commit waits for `pre-commit install`.

- **Files:** `.husky/*`, `.pre-commit-config.yaml`, `lefthook.yml`
- **Asks first?** Nothing asks.
- **Switch it off:** `HUSKY=0`, `npm install --ignore-scripts`, `git commit --no-verify`.
- **From a dependency?** pre-commit downloads and builds the hook repos that its file names.
- **Look safely:** Read `package.json` and the hook files before you install.
- **Our sample ran with:** `npm install --silent; git commit -qm a`, `pre-commit install; git commit -qm a`
- **It didn't run with:** `git commit -qm a`, `pre-commit install`, `pre-commit validate-config`
- **Tried with:** npm 12.2.3, Git 2.43.0, pre-commit 4.7.0, on January 2, 2027
- **Holds for:** Husky 9, pre-commit 4.7.0
- **Sources:** [husky2027howto](manuals.md#husky2027howto), [precommit2027manual](manuals.md#precommit2027manual), [lefthook2027install](manuals.md#lefthook2027install)

### github-actions

**GitHub Actions.** On GitHub's machines, not on yours: on a push, a pull request and other events.

- **Files:** `.github/workflows/*.yml`, `.github/workflows/*.yaml`
- **Asks first?** A new fork runs nothing until you switch its workflows on. A first-time contributor's pull request waits for approval. Workflows on `pull_request_target` don't wait.
- **Switch it off:** Ask for approval for every outside contributor, or switch Actions off.
- **From a dependency?** Yes: every action that a workflow uses.
- **Look safely:** Read the workflows before you approve a run.
- **Not tried,** only read about
- **Used in real attacks:** [A GitHub Action that gave away secrets](cases.md#2025-tj-actions)
- **Holds for:** GitHub docs read on Jan 2, 2027
- **Sources:** [github2027workflows](manuals.md#github2027workflows), [github2027forks](manuals.md#github2027forks)

## Ansible

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Ansible](#ansible) | `ansible.cfg` | Look, Run | No | Yes |

### ansible

**Ansible.** `ansible.cfg` in the current folder can name an inventory, which may be a program, and folders with plugins. **`ansible-playbook --syntax-check` and `--list-hosts` run the inventory program.**

- **Files:** `ansible.cfg`
- **Asks first?** Nothing asks. The file is skipped if everyone may write to the folder.
- **Switch it off:** `ANSIBLE_CONFIG` set to a file of your own.
- **From a dependency?** Roles bring their own plugins.
- **Look safely:** Read the file first.
- **Our sample ran with:** `ansible-playbook --syntax-check p.yml`, `ansible-playbook --list-hosts p.yml`, `ansible-inventory --list`
- **It didn't run with:** `ansible --version`, `ansible-config dump`
- **Tried with:** ansible-core 2.22.1, on January 2, 2027
- **Holds for:** Ansible docs of December 21, 2026
- **Sources:** [ansible2027config](manuals.md#ansible2027config), [ansible2026inventory](manuals.md#ansible2026inventory), [ansible2026playbook](manuals.md#ansible2026playbook)

## C, C++ and general build tools

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Make](#make) | `Makefile`, `makefile`, `GNUmakefile`, `*.mk` | Open, Look, Build, Test | No | Yes |
| [CMake](#cmake) | `CMakeLists.txt`, `*.cmake`, `CMakePresets.json`, `CMakeUserPresets.json` | Build | No | Yes |
| [Autotools, Meson, Ninja](#autotools-meson-ninja) | `configure`, `configure.ac`, `autogen.sh`, `bootstrap`, `meson.build`, `build.ninja` | Look, Build | No | Yes |
| [Bazel](#bazel) | `tools/bazel`, `MODULE.bazel`, `WORKSPACE`, `*.bzl`, `.bazelrc`, `.bazelversion`, `.bazeliskrc` | Look, Build, Test | No | Only read |
| [just and Task](#task-runners) | `justfile`, `.justfile`, `Taskfile.yml`, `Taskfile.yaml` | Look, Run | No | Yes |
| [SCons and Conan](#scons-conan) | `SConstruct`, `SConscript`, `conanfile.py` | Look, Install, Build | No | Yes |

### make

**Make.** `$(shell ...)` and `!=` run while Make reads the file, **so `make -n`, `make -q` and `make -p` run them. So does pressing Tab after `make`**, because Bash completion starts Make to list the targets. `make -n` also runs recipe lines that start with `+`.

- **Files:** `Makefile`, `makefile`, `GNUmakefile`, `*.mk`
- **Asks first?** Nothing asks.
- **Switch it off:** None. `complete -r make` removes the completion.
- **From a dependency?** Included files.
- **Look safely:** Read the file.
- **Our sample ran with:** `make -n`, `make -q`, `make -p`, `cd plus; make -n`, `bash --norc -ic '. /usr/share/bash-completion/bash_completion; __load_completion make; COMP_WORDS=(make ""); COMP_CWORD=1; COMP_LINE="make "; COMP_POINT=5; _make make "" make'`
- **It didn't run with:** `make --version`
- **Tried with:** GNU Make 4.3, bash-completion 2.11, on January 2, 2027
- **Holds for:** GNU Make 4.4 manual
- **Sources:** [gnu2027makefiles](manuals.md#gnu2027makefiles), [gnu2027execution](manuals.md#gnu2027execution), [bashcompletion2027make](manuals.md#bashcompletion2027make)

### cmake

**CMake.** `execute_process` runs while CMake configures, before any build. A toolchain file named in a preset is CMake code too. `FetchContent` downloads other projects and configures them in the same step.

- **Files:** `CMakeLists.txt`, `*.cmake`, `CMakePresets.json`, `CMakeUserPresets.json`
- **Asks first?** Nothing asks.
- **Switch it off:** None for `execute_process`.
- **From a dependency?** Yes, through `FetchContent` or vcpkg.
- **Look safely:** `cmake --list-presets`, `cmake -N`.
- **Our sample ran with:** `cmake -S . -B b`, `cmake --preset d`
- **It didn't run with:** `cmake --list-presets`, `cmake -N -S . -B b`
- **Tried with:** CMake 3.28.3, on January 2, 2027
- **Holds for:** CMake 4.5 docs
- **Sources:** [cmake2027process](manuals.md#cmake2027process), [cmake2027fetchcontent](manuals.md#cmake2027fetchcontent), [cmake2027presets](manuals.md#cmake2027presets)

### autotools-meson-ninja

**Autotools, Meson, Ninja.** `configure` is a shell script, so `./configure --help` runs it. `autoconf` runs commands written into `configure.ac`. Meson has `run_command` at setup, and Ninja first brings its own file up to date.

- **Files:** `configure`, `configure.ac`, `autogen.sh`, `bootstrap`, `meson.build`, `build.ninja`
- **Asks first?** Nothing asks.
- **Switch it off:** None found.
- **From a dependency?** Meson's subprojects.
- **Look safely:** `meson introspect`, `ninja -t targets`.
- **Our sample ran with:** `./configure --help`, `autoconf -o out.sh`, `meson setup b`, `ninja`
- **It didn't run with:** `meson introspect --targets meson.build`, `ninja -t targets`, `ninja -n`
- **Tried with:** Autoconf 2.71, Meson 1.3.2, Ninja 1.11.1, on January 2, 2027
- **Used in real attacks:** [The backdoor in xz](cases.md#2024-xz)
- **Holds for:** Meson and Autoconf docs read on Jan 2, 2027
- **Sources:** [meson2027run](manuals.md#meson2027run), [gnu2027invocation](manuals.md#gnu2027invocation)

### bazel

**Bazel.** With Bazelisk as your `bazel`, **every command runs `tools/bazel` from the repo if it is there**. Repository rules run programs before any build step, and `.bazelrc` can name programs, such as `--workspace_status_command`.

- **Files:** `tools/bazel`, `MODULE.bazel`, `WORKSPACE`, `*.bzl`, `.bazelrc`, `.bazelversion`, `.bazeliskrc`
- **Asks first?** Nothing asks.
- **Switch it off:** `BAZELISK_SKIP_WRAPPER=1`, `--ignore_all_rc_files`.
- **From a dependency?** Yes: modules bring their own rules.
- **Look safely:** Read the files.
- **Not tried,** only read about
- **Holds for:** Bazel docs read on Jan 2, 2027
- **Sources:** [bazel2027repo](manuals.md#bazel2027repo), [bazel2027bazelisk](manuals.md#bazel2027bazelisk), [bazel2027bazelrc](manuals.md#bazel2027bazelrc)

### task-runners

**just and Task.** Values can come from commands. Running any recipe works out all of them, also those that the recipe doesn't use. **`task --dry` and `task --status` run them too.**

- **Files:** `justfile`, `.justfile`, `Taskfile.yml`, `Taskfile.yaml`
- **Asks first?** Nothing asks for a local file. Task asks for a remote one.
- **Switch it off:** just: `set lazy`, if the file has it.
- **From a dependency?** Included files.
- **Look safely:** **Listing is safe in both**: `just --list`, `just --dry-run`, `task --list`.
- **Our sample ran with:** `just b`, `just --evaluate`, `task a`, `task --dry a`, `task --status a`
- **It didn't run with:** `just --list`, `just --dump`, `just --dry-run a`, `task --list`, `task --list-all`
- **Tried with:** just 1.60.0, Task 3.55.0, on January 2, 2027
- **Holds for:** just 1.60.0, Task 3.55.0
- **Sources:** [just2027lazy](manuals.md#just2027lazy), [task2027tasks](manuals.md#task2027tasks), [task2027variables](manuals.md#task2027variables)

### scons-conan

**SCons and Conan.** Both files are Python programs. **`scons -n`, `scons -h` and `conan inspect` run them.**

- **Files:** `SConstruct`, `SConscript`, `conanfile.py`
- **Asks first?** Nothing asks.
- **Switch it off:** None found.
- **From a dependency?** Conan: yes, the recipes of dependencies.
- **Look safely:** Read the files. `conanfile.txt` holds no code.
- **Our sample ran with:** `scons -n`, `scons -h`, `conan inspect .`
- **It didn't run with:** `scons --version`, `conan --version`
- **Tried with:** SCons 4.11, Conan 2.36.0, on January 2, 2027
- **Holds for:** SCons 4.11, Conan 2.36
- **Sources:** [scons2026man](manuals.md#scons2026man), [conan2027inspect](manuals.md#conan2027inspect)

## Dart and Flutter

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Build hooks](#dart) | `hook/build.dart`, `hook/link.dart` | Build, Test, Run | No | Only read |

### dart

**Build hooks.** `dart run`, `dart build` and `dart test` run `hook/build.dart` of each package, and link hooks when an app is bundled.

- **Files:** `hook/build.dart`, `hook/link.dart`
- **Asks first?** Nothing asks.
- **Switch it off:** None found.
- **From a dependency?** Yes.
- **Look safely:** Read the files.
- **Not tried,** only read about
- **Holds for:** Dart 3.13
- **Sources:** [dart2027hooks](manuals.md#dart2027hooks)

## Docker

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Dockerfile](#docker-build) | `Dockerfile`, `*.Dockerfile`, `Containerfile` | Build | No | Only read |
| [Docker Compose](#docker-compose) | `compose.yaml`, `compose.yml`, `docker-compose.yml`, `docker-compose.yaml` | Run | In some cases | Only read |

### docker-build

**Dockerfile.** `RUN` lines run in the build container, not on your machine. A first line with `# syntax=` picks the program that reads the file.

- **Files:** `Dockerfile`, `*.Dockerfile`, `Containerfile`
- **Asks first?** Nothing asks, except for less isolation.
- **Switch it off:** None.
- **From a dependency?** Base images.
- **Look safely:** `docker buildx bake --print`.
- **Not tried,** only read about
- **Holds for:** Docker docs of November 19, 2026
- **Sources:** [docker2026dockerfile](manuals.md#docker2026dockerfile), [docker2024frontend](manuals.md#docker2024frontend)

### docker-compose

**Docker Compose.** `docker compose up` gives the containers what the file asks for: folders of yours, `privileged`, the host's network. **A service with `provider` starts a program on your machine, outside any container.**

- **Files:** `compose.yaml`, `compose.yml`, `docker-compose.yml`, `docker-compose.yaml`
- **Asks first?** Only for variables and remote files.
- **Switch it off:** None.
- **From a dependency?** Files that it includes.
- **Look safely:** `docker compose config` prints the whole result and starts nothing.
- **Not tried,** only read about
- **Holds for:** Docker docs of December 4, 2026
- **Sources:** [docker2026model](manuals.md#docker2026model), [docker2026services](manuals.md#docker2026services)

## Elixir

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Elixir](#elixir) | `mix.exs`, `.formatter.exs`, `.iex.exs` | Look, Install, Build, Test, Run | No | Yes |

### elixir

**Elixir.** `mix.exs` is a program, and **every Mix command in the folder runs it, `mix help` too**. `mix format --check-formatted` also runs `.formatter.exs`, and `iex` runs `.iex.exs`.

- **Files:** `mix.exs`, `.formatter.exs`, `.iex.exs`
- **Asks first?** Nothing asks.
- **Switch it off:** None found for `mix.exs`. `iex --dot-iex ''`.
- **From a dependency?** Yes, each dependency is built with its own tool.
- **Look safely:** Read the files.
- **Our sample ran with:** `mix help`, `mix deps`, `cd f; mix format --check-formatted`, `cd f; echo | iex`
- **It didn't run with:** `mix --version`, `cd f; echo | iex --dot-iex ''`
- **Tried with:** Mix 1.14.0, on January 2, 2027
- **Holds for:** Mix 1.20 docs
- **Sources:** [elixir2027mix](manuals.md#elixir2027mix), [elixir2027format](manuals.md#elixir2027format), [elixir2027iex](manuals.md#elixir2027iex)

## Go

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Building](#go-build) | `go.mod`, `*.go` | Build | No | Yes |
| [go generate](#go-generate) | `*.go` | Run | In some cases | Yes |
| [Go tests](#go-test) | `*_test.go` | Look, Test | No | Yes |
| [Go version named in go.mod](#go-toolchain) | `go.mod`, `go.work` | Look, Build, Test, Run | No | Only read |

### go-build

**Building.** Nothing from the repo runs. Go's makers designed `go get` and `go build` that way, and there are no install hooks. C code in a package goes through the C compiler, with a short list of allowed options.

- **Files:** `go.mod`, `*.go`
- **Asks first?** Nothing to ask about.
- **Switch it off:** `CGO_ENABLED=0` leaves C out. Go 1.28, expected in February 2027, plans `GORESTRICTEDBUILD=1` for untrusted modules.
- **From a dependency?** The same holds for dependencies.
- **Look safely:** `go list`, `go vet`, `go build`.
- **Our sample ran with:** `go run .`
- **It didn't run with:** `go build .`, `go vet .`, `go list ./...`, `go mod tidy`
- **Tried with:** Go 1.27.5, on January 2, 2027
- **Holds for:** Go 1.27.5
- **Sources:** [go2022chain](manuals.md#go2022chain), [go2027release](manuals.md#go2027release), [go2026cgo](manuals.md#go2026cgo)

### go-generate

**go generate.** Comments that start with `//go:generate` hold commands. Only `go generate` runs them.

- **Files:** `*.go`
- **Asks first?** Typing the command is the consent.
- **Switch it off:** Don't run it.
- **From a dependency?** No.
- **Look safely:** `go generate -n` prints them.
- **Our sample ran with:** `go generate`
- **It didn't run with:** `go generate -n`, `go build .`, `go test .`
- **Tried with:** Go 1.27.5, on January 2, 2027
- **Holds for:** Go 1.27.5
- **Sources:** [go2026cmd](manuals.md#go2026cmd)

### go-test

**Go tests.** `go test` runs the test program, with every `init` function in it. **`go test -list .` does too**, though it only prints names.

- **Files:** `*_test.go`
- **Asks first?** Nothing asks.
- **Switch it off:** `go test -c` compiles and runs nothing.
- **From a dependency?** Yes, whatever is linked in.
- **Look safely:** `go test -c`, `go vet`.
- **Our sample ran with:** `go test -list . .`, `go test -run '^$' .`
- **It didn't run with:** `go test -c -o /dev/null .`, `go vet .`
- **Tried with:** Go 1.27.5, on January 2, 2027
- **Holds for:** Go 1.27.5
- **Sources:** [go2026cmd](manuals.md#go2026cmd)

### go-toolchain

**Go version named in go.mod.** A newer version on the `go` or `toolchain` line makes any Go command, `go version` included, download that Go and run it. It comes from Go's own servers and is checked, so the repo picks the version and not the program.

- **Files:** `go.mod`, `go.work`
- **Asks first?** Nothing asks.
- **Switch it off:** `GOTOOLCHAIN=local`.
- **From a dependency?** No.
- **Look safely:** `GOTOOLCHAIN=local go list`.
- **Not tried,** only read about
- **Holds for:** Go 1.27.5. Here the download started, and our network blocked it
- **Sources:** [go2027toolchain](manuals.md#go2027toolchain)

## Haskell

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Haskell](#haskell) | `Setup.hs`, `*.cabal`, `.ghci`, `*.hs` | Look, Build, Run | No | Yes |

### haskell

**Haskell.** Template Haskell runs code inside the compiler, **also when it only checks types**. `Setup.hs` runs when the package's build type is `Custom`. `ghci` runs `.ghci` from the folder.

- **Files:** `Setup.hs`, `*.cabal`, `.ghci`, `*.hs`
- **Asks first?** Nothing asks.
- **Switch it off:** `ghci -ignore-dot-ghci`. `-XSafe` turns Template Haskell off.
- **From a dependency?** Yes.
- **Look safely:** `cabal get` unpacks a package.
- **Our sample ran with:** `ghc -fno-code A.hs`, `cd g; echo | ghci`
- **It didn't run with:** `ghc -XSafe A.hs`, `cd g; echo | ghci -ignore-dot-ghci`
- **Tried with:** GHC 9.4.7, on January 2, 2027
- **Holds for:** GHC 9.14 docs
- **Sources:** [ghc2027haskell](manuals.md#ghc2027haskell), [ghc2027safe](manuals.md#ghc2027safe), [ghc2027ghci](manuals.md#ghc2027ghci), [cabal2027description](manuals.md#cabal2027description)

## Java and other JVM languages

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Gradle build scripts](#gradle-scripts) | `build.gradle`, `build.gradle.kts`, `settings.gradle`, `settings.gradle.kts`, `buildSrc/*` | Look, Build, Test | No | Yes |
| [Gradle settings that name a program](#gradle-properties) | `gradle.properties` | Look, Build, Test | No | Yes |
| [Wrappers: gradlew and mvnw](#build-wrappers) | `gradlew`, `gradlew.bat`, `gradle-wrapper.jar`, `gradle-wrapper.properties`, `mvnw`, `mvnw.cmd`, `maven-wrapper.properties` | Look, Build, Test | No | Yes |
| [Maven plugins](#maven-plugins) | `pom.xml` | Build, Test | No | Yes |
| [Maven's .mvn folder](#maven-folder) | `.mvn/jvm.config`, `.mvn/extensions.xml`, `.mvn/maven.config` | Look, Build, Test | No | Yes |
| [sbt and Ant](#sbt-ant) | `build.sbt`, `project/*.sbt`, `project/*.scala`, `.sbtopts`, `.jvmopts`, `build.xml` | Look, Build, Test | No | Yes |
| [Java annotation processors](#annotation-processors) | `META-INF/services/javax.annotation.processing.Processor` | Build | No | Yes |

### gradle-scripts

**Gradle build scripts.** These files are Groovy or Kotlin programs. Gradle runs them before any task, **so `gradle help`, `gradle tasks`, `gradle projects` and `--dry-run` run them**.

- **Files:** `build.gradle`, `build.gradle.kts`, `settings.gradle`, `settings.gradle.kts`, `buildSrc/*`
- **Asks first?** Nothing asks.
- **Switch it off:** None.
- **From a dependency?** Plugins that they name, and included builds. A library's own build script doesn't run.
- **Look safely:** Read them, and everything under `buildSrc`.
- **Our sample ran with:** `gradle help`, `gradle tasks`, `gradle projects`, `gradle build --dry-run`
- **It didn't run with:** `gradle --version`
- **Tried with:** Gradle 8.14.9, on January 2, 2027
- **Holds for:** Gradle 9.9 docs
- **Sources:** [gradle2027lifecycle](manuals.md#gradle2027lifecycle), [gradle2027subprojects](manuals.md#gradle2027subprojects), [gradle2027tool](manuals.md#gradle2027tool)

### gradle-properties

**Gradle settings that name a program.** `org.gradle.java.home` may point into the repo, and `org.gradle.jvmargs` takes any Java option. **With that, `gradle help` runs a program from the repo although no script does anything.**

- **Files:** `gradle.properties`
- **Asks first?** Nothing asks.
- **Switch it off:** The same setting in your own `~/.gradle/gradle.properties` wins.
- **From a dependency?** No.
- **Look safely:** Read the file.
- **Our sample ran with:** `gradle help`
- **It didn't run with:** `gradle --version`
- **Tried with:** Gradle 8.14.9, on January 2, 2027
- **Holds for:** Gradle 9.9 docs
- **Sources:** [gradle2027environment](manuals.md#gradle2027environment)

### build-wrappers

**Wrappers: gradlew and mvnw.** Any `./gradlew` or `./mvnw` command runs the script from the repo, and for Gradle a program file (`gradle-wrapper.jar`) that nobody reads. Then it downloads the build tool from the address in the properties file and runs that.

- **Files:** `gradlew`, `gradlew.bat`, `gradle-wrapper.jar`, `gradle-wrapper.properties`, `mvnw`, `mvnw.cmd`, `maven-wrapper.properties`
- **Asks first?** Nothing asks, and the checksum is optional.
- **Switch it off:** Use a Gradle or Maven that you installed.
- **From a dependency?** No.
- **Look safely:** Compare the jar with Gradle's published checksums, and look at `distributionUrl`.
- **Our sample ran with:** `./gradlew --version`
- **It didn't run with:** `gradle --version`
- **Tried with:** Gradle 8.14.9, on January 2, 2027
- **Used in real attacks:** [Changed Gradle wrappers in Minecraft projects](cases.md#2023-gradle-wrapper)
- **Holds for:** Gradle 9.9 and Maven Wrapper 3.4 docs
- **Sources:** [gradle2027wrapper](manuals.md#gradle2027wrapper), [maven2026wrapper](manuals.md#maven2026wrapper)

### maven-plugins

**Maven plugins.** Plugins that the file ties to a phase, such as `exec-maven-plugin`. `mvn validate`, the first phase, is enough.

- **Files:** `pom.xml`
- **Asks first?** Nothing asks. Maven's own position is that you trust the `pom.xml`.
- **Switch it off:** None.
- **From a dependency?** Not the plugins of a dependency: that would count as a security hole.
- **Look safely:** `mvn help:effective-pom` and `mvn dependency:tree` didn't run them.
- **Our sample ran with:** `mvn validate`
- **It didn't run with:** `mvn --version`, `mvn help:effective-pom`, `mvn clean`
- **Tried with:** Maven 3.9.11, on January 2, 2027
- **Holds for:** Maven 3.9 and 4 docs
- **Sources:** [maven2027security](manuals.md#maven2027security), [maven2027lifecycle](manuals.md#maven2027lifecycle)

### maven-folder

**Maven's .mvn folder.** `jvm.config` holds options for Java, and `-javaagent` names a program. **`mvn --version` runs it.** `extensions.xml` names packages that Maven downloads and loads before it does anything else.

- **Files:** `.mvn/jvm.config`, `.mvn/extensions.xml`, `.mvn/maven.config`
- **Asks first?** Nothing asks.
- **Switch it off:** None found.
- **From a dependency?** No.
- **Look safely:** Read the three files.
- **Our sample ran with:** `mvn --version`, `mvn validate`
- **Tried with:** Maven 3.9.11, on January 2, 2027
- **Holds for:** Maven 3.9.11
- **Sources:** [maven2026configure](manuals.md#maven2026configure), [maven2027model](manuals.md#maven2027model)

### sbt-ant

**sbt and Ant.** sbt compiles and runs its build files as it starts, and reads Java options from `.jvmopts` and `.sbtopts`. Ant runs every task outside a target first, **also for `ant -p`, which lists the targets**.

- **Files:** `build.sbt`, `project/*.sbt`, `project/*.scala`, `.sbtopts`, `.jvmopts`, `build.xml`
- **Asks first?** Nothing asks.
- **Switch it off:** None found.
- **From a dependency?** sbt plugins.
- **Look safely:** Read the files.
- **Our sample ran with:** `ant -p`, `ant`
- **It didn't run with:** `ant -version`
- **Tried with:** Ant 1.10.14 (sbt only read about), on January 2, 2027
- **Holds for:** Ant 1.10.14, sbt 2 docs
- **Sources:** [ant2027buildfile](manuals.md#ant2027buildfile), [sbt2027reference](manuals.md#sbt2027reference), [sbt2027layout](manuals.md#sbt2027layout)

### annotation-processors

**Java annotation processors.** A jar on the class path can hold a program that runs inside the compiler.

- **Files:** `META-INF/services/javax.annotation.processing.Processor`
- **Asks first?** Nothing asks. Since JDK 23 the build has to ask for processing. Before, any jar on the class path was enough.
- **Switch it off:** `-proc:none`.
- **From a dependency?** Yes, mostly.
- **Look safely:** `javac -proc:none`.
- **Our sample ran with:** `javac -cp cp -d out A.java`
- **It didn't run with:** `javac -proc:none -cp cp -d out A.java`
- **Tried with:** JDK 21, on January 2, 2027
- **Holds for:** JDK 25 docs
- **Sources:** [oracle2027javac](manuals.md#oracle2027javac)

## JavaScript and TypeScript

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Install scripts of the repo itself](#npm-root-scripts) | `package.json` | Look, Install | No | Yes |
| [Install scripts of dependencies](#npm-dependency-scripts) | `package.json` | Install | In some cases | Yes |
| [Native add-ons](#binding-gyp) | `binding.gyp` | Install | No | Yes |
| [npm extension file](#npm-extension) | `.npm-extension.mjs`, `.npm-extension.cjs` | Look, Install | No | Yes |
| [npm settings that name a program](#npmrc) | `.npmrc` | Install, Run | No | Yes |
| [pnpm hooks file](#pnpmfile) | `.pnpmfile.cjs`, `.pnpmfile.mjs` | Look, Install, Test, Run | No | Yes |
| [pnpm installs before it runs](#pnpm-run-installs) | `package.json`, `pnpm-workspace.yaml` | Test, Run | No | Yes |
| [Yarn's own program in the repo](#yarn-path) | `.yarnrc.yml`, `.yarnrc` | Look, Install, Build, Test, Run | No | Yes |
| [Corepack](#corepack) | `package.json`, `.corepack.env` | Look, Install, Build, Test, Run | In some cases | Yes |
| [npx and committed programs](#npx-local) | `node_modules/.bin/*` | Run | In some cases | Yes |
| [Settings files that are programs](#js-config) | `eslint.config.*`, `.eslintrc.js`, `.prettierrc.js`, `.prettierrc.cjs`, `prettier.config.*`, `vite.config.*`, `vitest.config.*`, `jest.config.*`, `webpack.config.*`, `babel.config.js`, `rollup.config.*`, `next.config.*` | Look, Build, Test | No | Yes |
| [Bun settings](#bun-preload) | `bunfig.toml` | Test, Run | No | Yes |

### npm-root-scripts

**Install scripts of the repo itself.** `scripts`: `preinstall`, `install`, `postinstall` and `prepare`, and `prepack` when packing. **npm 12 blocks only the scripts of dependencies, so these still run.** With npm, `npm install --dry-run`, `npm install --package-lock-only` and `npm pack --dry-run` run them too.

- **Files:** `package.json`
- **Asks first?** Nothing asks.
- **Switch it off:** `--ignore-scripts`, in npm, pnpm and Bun. Yarn 4: `--mode=skip-build`.
- **From a dependency?** See the next entry.
- **Look safely:** `npm install --ignore-scripts`, or `npm ls` and `npm outdated`.
- **Our sample ran with:** `npm install`, `npm install --dry-run`, `npm install --package-lock-only`, `npm pack --dry-run`, `npm publish --dry-run`, `pnpm install`, `bun install`, `yarn install`
- **It didn't run with:** `npm ls`, `npm outdated`, `npm install --ignore-scripts`, `pnpm install --ignore-scripts`, `pnpm install --dry-run`, `bun install --dry-run`, `bun install --ignore-scripts`, `yarn install --mode=skip-build`, `deno install`
- **Tried with:** npm 12.2.3, pnpm 12.31.0, Yarn 4.19.0, Bun 1.5.0, Deno 2.9.10, on January 2, 2027
- **Used in real attacks:** [PHP projects with a bad npm script](cases.md#2026-php-npm-hook)
- **Holds for:** npm 12.2.3, Jan 2, 2027
- **Sources:** [npm2027scripts](manuals.md#npm2027scripts), [pnpm2027scripts](manuals.md#pnpm2027scripts), [bun2027lifecycle](manuals.md#bun2027lifecycle), [yarn2027scripts](manuals.md#yarn2027scripts)

### npm-dependency-scripts

**Install scripts of dependencies.** The same scripts, in a package that the repo depends on.

- **Files:** `package.json`
- **Asks first?** Off by default now: npm since 12.0 (July 2026), Yarn since 4.14 (April 2026), and pnpm, Bun and Deno. **The list of exceptions is a file in the repo**: `allowScripts` in `package.json`, `allowBuilds` in `pnpm-workspace.yaml`, `dependenciesMeta`, `trustedDependencies`. So a repo can arrive with the permission already given. npm 11 and Yarn 1 run them all.
- **Switch it off:** `--ignore-scripts`.
- **From a dependency?** Yes, this is the case of dependencies.
- **Look safely:** `npm install-scripts ls` lists what waits for permission.
- **Our sample ran with:** `cd allowed; npm install`, `cd allowed; pnpm install`, `cd allowed; yarn install`, `cd allowed; bun install`
- **It didn't run with:** `npm install`, `pnpm install`, `yarn install`, `bun install`, `deno install`, `cd allowed; npm install-scripts ls`, `cd allowed; npm install --ignore-scripts`
- **Tried with:** npm 12.2.3, pnpm 12.31.0, Yarn 4.19.0, Bun 1.5.0, Deno 2.9.10, on January 2, 2027
- **Used in real attacks:** [Nx: a popular build tool, hacked for four hours](cases.md#2025-nx), [The npm worm of November 2025](cases.md#2025-npm-worm)
- **Holds for:** npm 12.2.3, pnpm 12.31.0, Yarn 4.19.0
- **Sources:** [npm2027install](manuals.md#npm2027install), [github2026npm](sources.md#github2026npm), [pnpm2027build](manuals.md#pnpm2027build), [yarn2027blog](manuals.md#yarn2027blog), [bun2027install](manuals.md#bun2027install), [deno2027tutorial](manuals.md#deno2027tutorial)

### binding-gyp

**Native add-ons.** **The file alone is enough, without any script in `package.json`**: npm, pnpm and Bun then build it with node-gyp. The file can also hold commands, in `<!(...)`, that run as it is read.

- **Files:** `binding.gyp`
- **Asks first?** Nothing asks.
- **Switch it off:** `--ignore-scripts`, or `"gypfile": false`.
- **From a dependency?** Blocked since npm 12 unless allowed.
- **Look safely:** Read the file.
- **Our sample ran with:** `npm install`, `pnpm install`, `bun install`
- **It didn't run with:** `npm install --ignore-scripts`, `npm ls`
- **Tried with:** npm 12.2.3, pnpm 12.31.0, Bun 1.5.0, on January 2, 2027
- **Used in real attacks:** [An npm worm without an install script](cases.md#2026-binding-gyp)
- **Holds for:** npm 12.2.3
- **Sources:** [npm2027scripts](manuals.md#npm2027scripts), [gyp2027inputformatreference](manuals.md#gyp2027inputformatreference)

### npm-extension

**npm extension file.** A program that npm loads before it works out the dependencies. **`npm ls` and `npm outdated` load it too**, and so does `npm pack` with `--ignore-scripts`.

- **Files:** `.npm-extension.mjs`, `.npm-extension.cjs`
- **Asks first?** Nothing asks. The manual says to use it only in repos you trust.
- **Switch it off:** `--ignore-extension`, or `--ignore-scripts` for an install.
- **From a dependency?** No, only the repo's own.
- **Look safely:** `npm ci` doesn't run it, says the manual.
- **Our sample ran with:** `npm install`, `npm ls`, `npm outdated`, `npm pack --dry-run --ignore-scripts`
- **It didn't run with:** `npm install --ignore-scripts`
- **Tried with:** npm 12.2.3, on January 2, 2027
- **Holds for:** npm 12.2.3
- **Sources:** [npm2027extension](manuals.md#npm2027extension), [npm2026bug](manuals.md#npm2026bug)

### npmrc

**npm settings that name a program.** `git`, `script-shell` and `node-options`. `git = ./file` runs that file as soon as npm fetches a dependency from Git, **with `--ignore-scripts` too**.

- **Files:** `.npmrc`
- **Asks first?** Nothing asks. npm 12 refuses dependencies from Git by default, but the same file can allow them with `allow-git`.
- **Switch it off:** `--allow-git=none` on the command line.
- **From a dependency?** The repo's own file counts. A dependency from Git can bring one as well.
- **Look safely:** Read the file.
- **Our sample ran with:** `npm install`, `npm install --ignore-scripts`
- **It didn't run with:** `npm ls`, `npm install --allow-git=none`
- **Tried with:** npm 12.2.3, on January 2, 2027
- **Holds for:** npm 12.2.3
- **Sources:** [npm2027config](manuals.md#npm2027config), [github2026scripts](manuals.md#github2026scripts)

### pnpmfile

**pnpm hooks file.** A program that pnpm loads. **`pnpm list`, `pnpm why`, `pnpm outdated` and `pnpm audit` load it too, and `--ignore-scripts` doesn't stop it.**

- **Files:** `.pnpmfile.cjs`, `.pnpmfile.mjs`
- **Asks first?** Nothing asks.
- **Switch it off:** `--ignore-pnpmfile`.
- **From a dependency?** Packages under `configDependencies` can bring one.
- **Look safely:** `pnpm install --ignore-scripts --ignore-pnpmfile`.
- **Our sample ran with:** `pnpm install`, `pnpm install --ignore-scripts`, `pnpm list`, `pnpm why x`, `pnpm outdated`, `pnpm audit`, `pnpm test`
- **It didn't run with:** `pnpm --version`, `pnpm install --ignore-pnpmfile`
- **Tried with:** pnpm 12.31.0, on January 2, 2027
- **Holds for:** pnpm 12.31.0. More commands load it since 12.3
- **Sources:** [pnpm2027pnpmfile](manuals.md#pnpm2027pnpmfile), [pnpm2027dependencies](manuals.md#pnpm2027dependencies)

### pnpm-run-installs

**pnpm installs before it runs.** `pnpm test`, `pnpm run` and `pnpm exec` first install what is missing, with the repo's own install scripts.

- **Files:** `package.json`, `pnpm-workspace.yaml`
- **Asks first?** Nothing asks.
- **Switch it off:** `verifyDepsBeforeRun` set to `warn`.
- **From a dependency?** As for an install.
- **Look safely:** `pnpm install --ignore-scripts` first.
- **Our sample ran with:** `pnpm test`, `pnpm exec true`
- **It didn't run with:** `pnpm list`
- **Tried with:** pnpm 12.31.0, on January 2, 2027
- **Holds for:** pnpm 12.31.0, the default since 11.0
- **Sources:** [pnpm2027build](manuals.md#pnpm2027build), [pnpm2027releases](manuals.md#pnpm2027releases)

### yarn-path

**Yarn's own program in the repo.** `yarnPath` (`yarn-path` in Yarn 1) names a JavaScript file that takes over every Yarn command. **Even `yarn --version` runs it.** Files under `plugins:` are loaded in the same way.

- **Files:** `.yarnrc.yml`, `.yarnrc`
- **Asks first?** Nothing asks.
- **Switch it off:** `YARN_IGNORE_PATH=1`, for the path. Plugins have no switch.
- **From a dependency?** No, only the repo.
- **Look safely:** Read the two files. Don't run Yarn to look.
- **Our sample ran with:** `yarn --version`, `yarn config`, `cd plugin; yarn --version`
- **It didn't run with:** `YARN_IGNORE_PATH=1 yarn --version`
- **Tried with:** Yarn 4.19.0, on January 2, 2027
- **Holds for:** Yarn 4.19.0 and 1.22.22. The manuals read are those of Yarn 1 and 3
- **Sources:** [yarn2027yarnrc](manuals.md#yarn2027yarnrc), [yarn2027tutorial](manuals.md#yarn2027tutorial)

### corepack

**Corepack.** `packageManager` picks the version of Yarn or pnpm that Corepack downloads and runs. It can be a web address, if a setting allows that, and **the repo's own `.corepack.env` can turn that setting on**.

- **Files:** `package.json`, `.corepack.env`
- **Asks first?** Corepack asks before a download, in a terminal.
- **Switch it off:** `COREPACK_ENV_FILE=0` keeps Corepack from reading `.corepack.env`. Or use your own Yarn or pnpm.
- **From a dependency?** No.
- **Look safely:** Read both files.
- **Our sample ran with:** `python3 -I -m http.server -b 127.0.0.1 48123 >/dev/null 2>&1 & sleep 1; corepack yarn --version; kill $!`
- **It didn't run with:** `rm .corepack.env; corepack yarn --version`
- **Tried with:** Corepack 0.37.0, on January 2, 2027
- **Holds for:** Corepack 0.37.0. Node.js 25 and later come without it
- **Sources:** [nodejs2027readme](manuals.md#nodejs2027readme)

### npx-local

**npx and committed programs.** `npx name` takes the program from the repo's `node_modules/.bin` before it looks in the registry. A repo can commit that folder.

- **Files:** `node_modules/.bin/*`
- **Asks first?** npx asks before it downloads. It doesn't ask for a local program.
- **Switch it off:** None found.
- **From a dependency?** Yes: programs of installed packages.
- **Look safely:** Look for a committed `node_modules`.
- **Our sample ran with:** `npx cowsay`, `npx --no cowsay`, `bunx cowsay`
- **Tried with:** npm 12.2.3, Bun 1.5.0, on January 2, 2027
- **Holds for:** npm 12.2.3
- **Sources:** [npm2027exec](manuals.md#npm2027exec)

### js-config

**Settings files that are programs.** The tool runs the file to learn its settings. So **checking and listing run it too**: `eslint --print-config`, `prettier --check`, `jest --showConfig`, `vitest list`. Plugins that it names are loaded as well.

- **Files:** `eslint.config.*`, `.eslintrc.js`, `.prettierrc.js`, `.prettierrc.cjs`, `prettier.config.*`, `vite.config.*`, `vitest.config.*`, `jest.config.*`, `webpack.config.*`, `babel.config.js`, `rollup.config.*`, `next.config.*`
- **Asks first?** Nothing asks.
- **Switch it off:** ESLint: `--no-config-lookup`. Prettier: `--no-config`. Or name a config file of your own.
- **From a dependency?** Plugins and shared configs come from installed packages.
- **Look safely:** Read the file. Ruff, Black and TypeScript's own `tsc` run no code from the repo.
- **Our sample ran with:** `eslint --print-config a.js`, `prettier --check a.js`, `jest --showConfig`, `vitest list`
- **It didn't run with:** `eslint --no-config-lookup a.js`, `prettier --no-config --check a.js`, `tsc -p .`
- **Tried with:** ESLint 10.17.0, Prettier 3.10.3, Jest 30.5.2, Vitest 5.1.2, TypeScript 7.1.2, on January 2, 2027
- **Holds for:** ESLint 10.17.0, Prettier 3.10.3, Jest 30.5.2, Vitest 5.1.2, webpack 5
- **Sources:** [eslint2027configuration](manuals.md#eslint2027configuration), [prettier2027configuration](manuals.md#prettier2027configuration), [vitest2027config](manuals.md#vitest2027config), [jest2027configuration](manuals.md#jest2027configuration), [webpack2027configuration](manuals.md#webpack2027configuration), [microsoft2027plugins](manuals.md#microsoft2027plugins)

### bun-preload

**Bun settings.** `preload` names files that run before the program, and `[test] preload` before the tests. Bun also reads `.env` by itself.

- **Files:** `bunfig.toml`
- **Asks first?** Nothing asks.
- **Switch it off:** `--no-env-file` for `.env`. None found for `bunfig.toml`.
- **From a dependency?** No.
- **Look safely:** `bun install` and `bun build` don't run the preload files.
- **Our sample ran with:** `bun a.ts`, `bun test`
- **It didn't run with:** `bun --version`, `bun install`, `bun build a.ts`
- **Tried with:** Bun 1.5.0, on January 2, 2027
- **Holds for:** Bun 1.5.0
- **Sources:** [bun2027bunfig](manuals.md#bun2027bunfig)

## Julia

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Julia packages](#julia) | `deps/build.jl`, `Project.toml`, `Manifest.toml` | Install | No | Only read |

### julia

**Julia packages.** `deps/build.jl` runs the first time a package is installed. `Pkg.instantiate` then also precompiles, which runs code at the top level of modules.

- **Files:** `deps/build.jl`, `Project.toml`, `Manifest.toml`
- **Asks first?** Nothing asks.
- **Switch it off:** `JULIA_PKG_PRECOMPILE_AUTO=0` for the second part.
- **From a dependency?** Yes.
- **Look safely:** `Pkg.status`.
- **Not tried,** only read about
- **Holds for:** Julia 1.13 docs
- **Sources:** [julia2027packages](manuals.md#julia2027packages), [julia2027api](manuals.md#julia2027api)

## .NET

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Project files](#msbuild) | `*.csproj`, `*.fsproj`, `*.vbproj`, `*.vcxproj`, `*.proj`, `*.targets`, `*.props` | Look, Install, Build, Test | No | Yes |
| [Files that MSBuild takes from the folder](#msbuild-folder) | `Directory.Build.props`, `Directory.Build.targets`, `Directory.Build.rsp`, `Directory.Packages.props`, `Directory.Solution.targets` | Look, Install, Build, Test | No | Yes |
| [An SDK inside the repo](#dotnet-sdk-path) | `global.json` | Look, Install, Build, Test, Run | No | Yes |

### msbuild

**Project files.** Targets with `Exec` or code written into the file. With `InitialTargets` **`dotnet restore`, `dotnet list package`, `dotnet clean` and `dotnet format` run them**, not only a build.

- **Files:** `*.csproj`, `*.fsproj`, `*.vbproj`, `*.vcxproj`, `*.proj`, `*.targets`, `*.props`
- **Asks first?** Nothing asks.
- **Switch it off:** None.
- **From a dependency?** Yes: a NuGet package can bring `.props` and `.targets` files, and analyzers that run inside the compiler.
- **Look safely:** `dotnet msbuild -getProperty:Name` and `-preprocess` only evaluate.
- **Our sample ran with:** `dotnet restore`, `dotnet list package`, `dotnet clean`, `dotnet build`
- **It didn't run with:** `dotnet --version`, `dotnet msbuild -getProperty:OutputPath`, `dotnet msbuild -preprocess:out.xml`
- **Tried with:** .NET SDK 10.0.116, on January 2, 2027
- **Used in real attacks:** [NuGet packages that ran code in the build](cases.md#2023-nuget-build), [A Visual Studio project for security researchers](cases.md#2021-security-researchers)
- **Holds for:** .NET 10
- **Sources:** [microsoft2026order](manuals.md#microsoft2026order), [microsoft2023targets](manuals.md#microsoft2023targets), [microsoft2026format](manuals.md#microsoft2026format), [microsoft2026line](manuals.md#microsoft2026line)

### msbuild-folder

**Files that MSBuild takes from the folder.** They apply to every project below them, and no project file mentions them. MSBuild looks in the folders above as well.

- **Files:** `Directory.Build.props`, `Directory.Build.targets`, `Directory.Build.rsp`, `Directory.Packages.props`, `Directory.Solution.targets`
- **Asks first?** Nothing asks.
- **Switch it off:** `ImportDirectoryBuildTargets=false` and its siblings, `-noAutoResponse` for the `.rsp` file.
- **From a dependency?** No.
- **Look safely:** `dotnet msbuild -preprocess` shows what came in.
- **Our sample ran with:** `dotnet restore`, `dotnet build`
- **It didn't run with:** `dotnet --version`
- **Tried with:** .NET SDK 10.0.116, on January 2, 2027
- **Holds for:** .NET 10
- **Sources:** [microsoft2026directory](manuals.md#microsoft2026directory), [microsoft2026response](manuals.md#microsoft2026response)

### dotnet-sdk-path

**An SDK inside the repo.** Since .NET 10, `sdk.paths` can name a folder in the repo. **Then every `dotnet` command, `dotnet --version` included, runs the SDK from there.**

- **Files:** `global.json`
- **Asks first?** Nothing asks.
- **Switch it off:** None found. Running `dotnet` from another folder avoids it.
- **From a dependency?** No.
- **Look safely:** Read the file.
- **Our sample ran with:** `dotnet --version`, `dotnet build`
- **It didn't run with:** `cd /; dotnet --version`
- **Tried with:** .NET SDK 10.0.116, on January 2, 2027
- **Holds for:** .NET 10
- **Sources:** [microsoft2026json](manuals.md#microsoft2026json)

## Nim

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [config.nims](#nim) | `config.nims`, `*.nims`, `*.nimble` | Look, Build | No | Yes |

### nim

**config.nims.** Nim runs `config.nims` from the folder each time it compiles, **and for `nim dump`, which prints settings**. Nimble can run a package's `.nimble` file.

- **Files:** `config.nims`, `*.nims`, `*.nimble`
- **Asks first?** Nothing asks.
- **Switch it off:** `--skipProjCfg`.
- **From a dependency?** We found nothing on it.
- **Look safely:** `nim check` didn't run it.
- **Our sample ran with:** `nim c --compileOnly a.nim`, `nim dump`
- **It didn't run with:** `nim check a.nim`, `nim c --skipProjCfg --compileOnly a.nim`
- **Tried with:** Nim 1.6.14, on January 2, 2027
- **Holds for:** Nim docs of December 14, 2026
- **Sources:** [nim2026nims](manuals.md#nim2026nims)

## Nix

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Shells and flakes](#nix) | `flake.nix`, `shell.nix`, `default.nix` | Build, Run | In some cases | Only read |

### nix

**Shells and flakes.** `nix develop` and `nix-shell` run `shellHook` in your own shell. Builds run in a sandbox, by default on Linux only.

- **Files:** `flake.nix`, `shell.nix`, `default.nix`
- **Asks first?** Nix asks before it takes settings from a flake, and not about `shellHook`.
- **Switch it off:** Leave `accept-flake-config` off.
- **From a dependency?** Yes: the inputs of a flake.
- **Look safely:** `nix flake check --no-build`.
- **Not tried,** only read about
- **Holds for:** Nix 2.36 docs
- **Sources:** [nix2027flake](manuals.md#nix2027flake), [nix2027shell](manuals.md#nix2027shell)

## OCaml

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Dune and opam](#ocaml) | `dune`, `*.opam` | Install, Build | No | Only read |

### ocaml

**Dune and opam.** Dune runs build files written in OCaml syntax. opam runs the commands in a package's file, in a sandbox.

- **Files:** `dune`, `*.opam`
- **Asks first?** Nothing asks.
- **Switch it off:** None found for Dune.
- **From a dependency?** opam: yes, every package.
- **Look safely:** Read the files.
- **Not tried,** only read about
- **Holds for:** Dune and opam docs read on Jan 2, 2027
- **Sources:** [dune2027syntax](manuals.md#dune2027syntax), [opam2027faq](manuals.md#opam2027faq)

## Perl

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Perl packages](#perl) | `Makefile.PL`, `Build.PL`, `cpanfile` | Install, Build | No | Yes |

### perl

**Perl packages.** `perl Makefile.PL` is the first step of a build. All three are Perl programs, and `make` runs other `*.PL` files.

- **Files:** `Makefile.PL`, `Build.PL`, `cpanfile`
- **Asks first?** Nothing asks.
- **Switch it off:** None found.
- **From a dependency?** Yes.
- **Look safely:** `cpanm --look` unpacks a package and opens a shell in it.
- **Our sample ran with:** `perl Makefile.PL`
- **It didn't run with:** `perl -e 0`
- **Tried with:** Perl 5.38, on January 2, 2027
- **Holds for:** MakeMaker 7.78
- **Sources:** [perl2026makemaker](manuals.md#perl2026makemaker), [perl2026cpanm](manuals.md#perl2026cpanm)

## PHP

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Composer scripts](#composer-scripts) | `composer.json` | Look, Install | No | Yes |
| [Composer plugins](#composer-plugins) | `composer.json` | Look, Install | Yes | Yes |
| [PHPUnit](#phpunit) | `phpunit.xml`, `phpunit.xml.dist`, `phpunit.dist.xml` | Look, Test | No | Yes |

### composer-scripts

**Composer scripts.** `scripts` such as `post-install-cmd` and `post-autoload-dump`. **`composer status`, which only reports changes, has them too.**

- **Files:** `composer.json`
- **Asks first?** Nothing asks.
- **Switch it off:** `--no-scripts`.
- **From a dependency?** No: scripts of dependencies are ignored.
- **Look safely:** `composer install --no-scripts --no-plugins`, `composer show`.
- **Our sample ran with:** `composer install`, `composer status`, `composer dump-autoload`
- **It didn't run with:** `composer install --dry-run`, `composer install --no-scripts`, `composer show`, `composer audit`
- **Tried with:** Composer 2.8.12, on January 2, 2027
- **Holds for:** Composer 2.8.12
- **Sources:** [composer2027scripts](manuals.md#composer2027scripts), [composer2027cli](manuals.md#composer2027cli)

### composer-plugins

**Composer plugins.** A package of type `composer-plugin`. Once it is installed, **`composer show`, `validate` and `audit` load it as well**.

- **Files:** `composer.json`
- **Asks first?** Yes, unless `allow-plugins` in the repo's own `composer.json` already lists it.
- **Switch it off:** `--no-plugins`, on any command.
- **From a dependency?** Yes, plugins are dependencies.
- **Look safely:** `composer show --no-plugins`.
- **Our sample ran with:** `composer show`, `composer validate`, `composer audit`
- **It didn't run with:** `composer --version`, `composer show --no-plugins`
- **Tried with:** Composer 2.8.12, on January 2, 2027
- **Used in real attacks:** [A PHP package that became a Composer plugin](cases.md#2026-php-intercom)
- **Holds for:** Composer 2.8.12. The question came with 2.2
- **Sources:** [composer2027plugins](manuals.md#composer2027plugins), [composer2027config](manuals.md#composer2027config), [composer2027safely](manuals.md#composer2027safely)

### phpunit

**PHPUnit.** `bootstrap` names a PHP file that runs first, **for `phpunit --list-tests` too**.

- **Files:** `phpunit.xml`, `phpunit.xml.dist`, `phpunit.dist.xml`
- **Asks first?** Nothing asks.
- **Switch it off:** `--no-configuration`.
- **From a dependency?** Files under `autoload.files` of every dependency run whenever a PHP program loads `vendor/autoload.php`.
- **Look safely:** Read the files.
- **Our sample ran with:** `phpunit --list-tests`
- **It didn't run with:** `phpunit --version`, `phpunit --no-configuration --list-tests t`
- **Tried with:** PHPUnit 9.6.17, on January 2, 2027
- **Holds for:** PHPUnit 13.4 docs
- **Sources:** [phpunit2027configuration](manuals.md#phpunit2027configuration), [composer2027schema](manuals.md#composer2027schema)

## Python

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Building a package](#python-build) | `setup.py`, `pyproject.toml` | Look, Install | No | Yes |
| [uv, Poetry, PDM and Hatch projects](#uv-project) | `pyproject.toml` | Look, Install, Test, Run | No | Yes |
| [.pth files and sitecustomize](#python-pth) | `*.pth`, `sitecustomize.py`, `usercustomize.py` | Look, Test, Run | No | Yes |
| [Modules in the current folder](#python-path) | `*.py` | Look, Test, Run | No | Yes |
| [pytest](#pytest) | `conftest.py`, `pytest.ini` | Look, Test | No | Yes |
| [tox, Nox, Invoke, Sphinx](#python-runners) | `toxfile.py`, `noxfile.py`, `tasks.py`, `conf.py` | Look, Build, Test, Run | No | Yes |
| [Linters and type checkers with plugins](#python-linters) | `mypy.ini`, `.mypy.ini`, `.pylintrc`, `pylintrc`, `.flake8`, `setup.cfg`, `pyproject.toml` | Look | No | Yes |
| [Jupyter notebooks](#jupyter) | `*.ipynb` | Run | Yes | Yes |

### python-build

**Building a package.** pip and uv run `setup.py`, or the program that `build-backend` names, just to learn the package's name and needs. **So `pip install --dry-run .` and `pip download .` run it**, and with `backend-path` that program lies in the repo.

- **Files:** `setup.py`, `pyproject.toml`
- **Asks first?** Nothing asks.
- **Switch it off:** `--only-binary :all:` for dependencies. **It doesn't cover a folder**: `pip install --only-binary :all: .` still builds.
- **From a dependency?** Yes, every dependency that comes as source rather than as a wheel.
- **Look safely:** `pip download --only-binary :all: --no-deps name` for a package from PyPI.
- **Our sample ran with:** `pip install --dry-run --no-build-isolation .`, `pip install --dry-run --no-build-isolation -r requirements.txt`, `pip download --no-build-isolation --no-deps -d t .`, `pip install --no-build-isolation --only-binary :all: --target t .`, `uv pip compile setup.py`
- **It didn't run with:** `pip --version`, `pip list`
- **Tried with:** pip 26.3.1, uv 0.14.0, on January 2, 2027
- **Used in real attacks:** [Six PyPI packages that stole passwords on install](cases.md#2023-pypi-setup)
- **Holds for:** pip 26.3.1, uv 0.14.0
- **Sources:** [pip2027system](manuals.md#pip2027system), [pip2027installs](manuals.md#pip2027installs), [pip2027download](manuals.md#pip2027download), [python2015pep](manuals.md#python2015pep)

### uv-project

**uv, Poetry, PDM and Hatch projects.** **`uv run anything` and `uv sync` build and install the project first.** `uv lock` and `uv tree` build it when its version is worked out by code. PDM runs hooks from `[tool.pdm.scripts]` for `pdm lock`, and Poetry a build script for `poetry install`.

- **Files:** `pyproject.toml`
- **Asks first?** Nothing asks.
- **Switch it off:** uv: `--no-install-project` and `--no-sync`. **`uv sync --no-build` still builds the project itself.** Poetry: `--no-root`.
- **From a dependency?** Yes, those that come as source.
- **Look safely:** `uv export` on a project with fixed metadata, or `uv sync --no-install-project --no-build`.
- **Our sample ran with:** `uv run true`, `uv sync`, `uv sync --no-build`, `cd dynamic; uv lock`, `cd dynamic; uv tree`, `pdm lock`
- **It didn't run with:** `uv lock`, `uv tree`, `uv export`, `uv sync --no-install-project`, `uv run --no-sync true`
- **Tried with:** uv 0.14.0, PDM 2.30.1, on January 2, 2027
- **Holds for:** uv 0.14.0, Poetry 2.5.4, PDM 2.30.1, Hatch 1.18.2
- **Sources:** [uv2027sync](manuals.md#uv2027sync), [uv2027settings](manuals.md#uv2027settings), [poetry2027cli](manuals.md#poetry2027cli), [pdm2027hooks](manuals.md#pdm2027hooks), [hatch2027custom](manuals.md#hatch2027custom)

### python-pth

**.pth files and sitecustomize.** A line that starts with `import` in a `.pth` file runs **each time Python starts** in that environment. Python 3.15 adds `.start` files, which do the same.

- **Files:** `*.pth`, `sitecustomize.py`, `usercustomize.py`
- **Asks first?** Nothing asks.
- **Switch it off:** `python -S`. `-I` doesn't stop it.
- **From a dependency?** Yes: installed packages put them there. In a repo they count only inside a committed virtual environment, or with `PYTHONPATH` set.
- **Look safely:** `python -S`.
- **Our sample ran with:** `v/bin/python -c 0`, `v/bin/python -I -c 0`
- **It didn't run with:** `v/bin/python --version`, `v/bin/python -S -c 0`
- **Tried with:** Python 3.13, on January 2, 2027
- **Used in real attacks:** [LiteLLM, hacked twice in one year](cases.md#2026-litellm)
- **Holds for:** Python 3.15.3 docs
- **Sources:** [python2027site](manuals.md#python2027site)

### python-path

**Modules in the current folder.** Python looks for modules in the folder of the script first, and in the current folder for `-c` and `-m`. **A `json.py` in the repo is taken for the standard one**, also by `python -m json.tool` started there.

- **Files:** `*.py`
- **Asks first?** Nothing asks.
- **Switch it off:** `python -I`, or `-P` since 3.11.
- **From a dependency?** No.
- **Look safely:** `python -I`.
- **Our sample ran with:** `python3 a.py`, `python3 -c 'import json'`, `python3 -m json.tool /dev/null`
- **It didn't run with:** `python3 -I a.py`, `python3 -I -m json.tool /dev/null`
- **Tried with:** Python 3.13, on January 2, 2027
- **Holds for:** Python 3.15.3 docs
- **Sources:** [python2027cmdline](manuals.md#python2027cmdline), [python2027warnings](manuals.md#python2027warnings)

### pytest

**pytest.** pytest imports `conftest.py` before it does anything else. **`pytest --collect-only`, `--fixtures` and even `--help` run it.**

- **Files:** `conftest.py`, `pytest.ini`
- **Asks first?** Nothing asks.
- **Switch it off:** `--noconftest`, which still imports the test files.
- **From a dependency?** Yes: installed packages can add plugins that load by themselves.
- **Look safely:** Read the files.
- **Our sample ran with:** `pytest --help`, `pytest --fixtures`, `pytest --collect-only`, `pytest`
- **It didn't run with:** `pytest --version`, `pytest --noconftest`
- **Tried with:** pytest 9.2.0, on January 2, 2027
- **Holds for:** pytest 9.2.0
- **Sources:** [pytest2027plugins](manuals.md#pytest2027plugins)

### python-runners

**tox, Nox, Invoke, Sphinx.** Each of these files is a program. **`tox --version`, `nox --list` and `invoke --list` run it**, and so does a build of the docs with Sphinx.

- **Files:** `toxfile.py`, `noxfile.py`, `tasks.py`, `conf.py`
- **Asks first?** Nothing asks.
- **Switch it off:** None found.
- **From a dependency?** No.
- **Look safely:** Read the files.
- **Our sample ran with:** `tox --version`, `tox list`, `nox --list`, `invoke --list`, `sphinx-build . out`
- **It didn't run with:** `nox --version`
- **Tried with:** tox 4.67, Nox 2026.12.24, Invoke 3.0.4, Sphinx 9.2.0, on January 2, 2027
- **Holds for:** tox 4.67, Nox 2026.12.24, Invoke 3.0.4, Sphinx 9.2.0
- **Sources:** [tox2027started](manuals.md#tox2027started), [nox2027usage](manuals.md#nox2027usage)

### python-linters

**Linters and type checkers with plugins.** Settings can name a file in the repo to load: `plugins` in mypy, `init-hook` and `load-plugins` in Pylint, `[flake8:local-plugins]` in Flake8. **Checking the code then runs it.**

- **Files:** `mypy.ini`, `.mypy.ini`, `.pylintrc`, `pylintrc`, `.flake8`, `setup.cfg`, `pyproject.toml`
- **Asks first?** Nothing asks.
- **Switch it off:** `mypy --config-file=`, `pylint --rcfile=/dev/null`, `flake8 --isolated`.
- **From a dependency?** Plugins can be installed packages too.
- **Look safely:** Ruff and Black have no plugins that load code from the repo.
- **Our sample ran with:** `mypy a.py`, `pylint a.py`, `flake8 --version`, `flake8 a.py`
- **It didn't run with:** `mypy --config-file= a.py`, `pylint --rcfile=/dev/null a.py`, `flake8 --isolated a.py`, `ruff check a.py`, `black --check a.py`
- **Tried with:** mypy 2.5.0, Pylint 4.2.1, Flake8 7.5.0, Ruff 0.17.8, Black 26.12.0, on January 2, 2027
- **Holds for:** mypy 2.5.0, Pylint 4.2.1, Flake8 7.5.0
- **Sources:** [mypy2027extending](manuals.md#mypy2027extending), [pylint2027options](manuals.md#pylint2027options), [flake82027configuration](manuals.md#flake82027configuration), [ruff2027faq](manuals.md#ruff2027faq)

### jupyter

**Jupyter notebooks.** Running a cell. Opening a notebook runs nothing, and saved JavaScript output stays off until you trust the notebook.

- **Files:** `*.ipynb`
- **Asks first?** Yes: a notebook from someone else is untrusted.
- **Switch it off:** Don't run it.
- **From a dependency?** No.
- **Look safely:** Opening it is safe by design.
- **Our sample ran with:** `jupyter execute a.ipynb`
- **It didn't run with:** `jupyter trust a.ipynb`
- **Tried with:** jupyter execute 0.11.0, on January 2, 2027
- **Holds for:** Jupyter Server 2.22
- **Sources:** [jupyter2027security](manuals.md#jupyter2027security)

## R

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [R: files in the folder](#r-profile) | `.Rprofile`, `.Renviron`, `.RData` | Open, Look, Run | In some cases | Yes |
| [R packages](#r-install) | `configure`, `DESCRIPTION`, `R/*.R`, `src/Makevars`, `src/install.libs.R` | Install | No | Yes |

### r-profile

**R: files in the folder.** R runs `.Rprofile` as it starts in the folder, **for `Rscript -e` as well**. RStudio starts R there when you open the project. `.RData` can hold a function that runs at the start.

- **Files:** `.Rprofile`, `.Renviron`, `.RData`
- **Asks first?** R asks nothing. RStudio's notes of November 2026 speak of a question about trust.
- **Switch it off:** `R --vanilla`.
- **From a dependency?** No.
- **Look safely:** `R --vanilla`.
- **Our sample ran with:** `Rscript -e 0`, `R -q -e 0`
- **It didn't run with:** `R --version`, `R --vanilla -q -e 0`
- **Tried with:** R 4.3.3, on January 2, 2027
- **Holds for:** R 4.7 docs
- **Sources:** [r2027startup](manuals.md#r2027startup), [posit2027news](manuals.md#posit2027news)

### r-install

**R packages.** Installing from source runs `configure`, and the code at the top level of every file in `R/`.

- **Files:** `configure`, `DESCRIPTION`, `R/*.R`, `src/Makevars`, `src/install.libs.R`
- **Asks first?** Nothing asks.
- **Switch it off:** `--no-configure` for `configure` alone.
- **From a dependency?** Yes, each one installed from source.
- **Look safely:** `R CMD build` ran neither.
- **Our sample ran with:** `mkdir ../lib; R CMD INSTALL -l ../lib .`
- **It didn't run with:** `R CMD build .`
- **Tried with:** R 4.3.3, on January 2, 2027
- **Holds for:** R docs read on Jan 2, 2027
- **Sources:** [r2027exts](manuals.md#r2027exts)

## Ruby

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Gemfile and gemspec](#gemfile) | `Gemfile`, `*.gemspec`, `gems.rb` | Look, Install, Test, Run | No | Yes |
| [Native extensions of gems](#ruby-extensions) | `extconf.rb` | Install | No | Yes |
| [Plugins of RubyGems](#rubygems-plugin) | `rubygems_plugin.rb` | Look, Install | No | Yes |
| [Rakefile](#rakefile) | `Rakefile`, `*.rake` | Look, Build, Test | No | Yes |
| [RuboCop, RSpec and IRB](#ruby-tools) | `.rubocop.yml`, `.rspec`, `.irbrc` | Look, Test, Run | No | Yes |

### gemfile

**Gemfile and gemspec.** Both are Ruby programs. **`bundle list`, `bundle check`, `bundle outdated` and `bundle lock` run them**, and so does any program that loads `bundler/setup`.

- **Files:** `Gemfile`, `*.gemspec`, `gems.rb`
- **Asks first?** Nothing asks.
- **Switch it off:** None found. `BUNDLE_GEMFILE` points to another file.
- **From a dependency?** Yes: a gem from Git or a path brings a gemspec. Plugins named in the Gemfile are installed and run.
- **Look safely:** Read the files. Don't use Bundler to look.
- **Our sample ran with:** `bundle list`, `bundle check`, `bundle outdated`, `bundle lock`, `bundle exec rake --version`
- **It didn't run with:** `bundle --version`, `bundle config list`, `gem list`
- **Tried with:** Bundler 4.0.18, on January 2, 2027
- **Holds for:** Bundler 4.1 docs
- **Sources:** [rubygems2027gemfile](manuals.md#rubygems2027gemfile), [rubygems2027plugins](manuals.md#rubygems2027plugins), [rubygems2027config](manuals.md#rubygems2027config)

### ruby-extensions

**Native extensions of gems.** `extensions` in the gemspec names it. `gem install` and `bundle install` run it, and then `make`.

- **Files:** `extconf.rb`
- **Asks first?** Nothing asks.
- **Switch it off:** `--no-build-extension`, since RubyGems and Bundler 4.1 (November 2026). The default is still to build.
- **From a dependency?** Yes, every gem.
- **Look safely:** `gem fetch`, `gem unpack`.
- **Our sample ran with:** `gem install --local --install-dir t x.gem`
- **It didn't run with:** `gem unpack x.gem`, `gem spec x.gem`
- **Tried with:** RubyGems 3.5.22, on January 2, 2027
- **Used in real attacks:** [A Ruby gem that infects on install](cases.md#2026-ruby-gem)
- **Holds for:** RubyGems 4.1 docs
- **Sources:** [rubygems2026released](manuals.md#rubygems2026released), [rubygems2027security](manuals.md#rubygems2027security)

### rubygems-plugin

**Plugins of RubyGems.** RubyGems loads this file from each installed gem when it starts: once during the install, **and then with every `gem` command, also `gem list` and `gem --version`**. Bundler and Ruby itself don't load it.

- **Files:** `rubygems_plugin.rb`
- **Asks first?** Nothing asks.
- **Switch it off:** `gem install --no-install-plugin`, since RubyGems 4.1 (November 2026). The default is still to install it.
- **From a dependency?** Yes, every gem. Of about 1,000 popular gems, Aikido found two with such a file.
- **Look safely:** `gem fetch`, `gem unpack`.
- **Our sample ran with:** `gem list`, `gem --version`
- **It didn't run with:** `ruby -e 0`, `bundle --version`
- **Tried with:** RubyGems 3.5.22, on January 2, 2027
- **Holds for:** RubyGems 4.1 docs
- **Sources:** [rubygems2027guides](manuals.md#rubygems2027guides), [rubygems2026released](manuals.md#rubygems2026released), [schwartz2026gem](reports.md#schwartz2026gem)

### rakefile

**Rakefile.** The file is Ruby. **`rake -T`, which lists the tasks, runs it**, and so does `rake -n`.

- **Files:** `Rakefile`, `*.rake`
- **Asks first?** Nothing asks.
- **Switch it off:** None found.
- **From a dependency?** No.
- **Look safely:** Read the file.
- **Our sample ran with:** `rake -T`, `rake -P`, `rake -n a`
- **It didn't run with:** `rake --version`
- **Tried with:** rake 13.1.0, on January 2, 2027
- **Holds for:** rake 13.1.0
- **Sources:** [rake2027rdoc](manuals.md#rake2027rdoc)

### ruby-tools

**RuboCop, RSpec and IRB.** `.rubocop.yml` and `.rspec` are read through a template language that can hold Ruby, and both can load files. **`rubocop --version` and `rspec --version` run them.** IRB loads `.irbrc` from the current folder.

- **Files:** `.rubocop.yml`, `.rspec`, `.irbrc`
- **Asks first?** Nothing asks.
- **Switch it off:** `rubocop --force-default-config`, `irb -f`.
- **From a dependency?** Plugins and inherited settings come from gems. RuboCop can inherit from a web address.
- **Look safely:** Read the files.
- **Our sample ran with:** `rubocop --version`, `rubocop a.rb`, `rspec --version`, `irb </dev/null`
- **It didn't run with:** `rubocop --force-default-config a.rb`, `irb -f </dev/null`, `irb --version`
- **Tried with:** RuboCop 1.93.0, RSpec 3.13, IRB 1.13.1, on January 2, 2027
- **Holds for:** RuboCop 1.93, RSpec 3.13, IRB 1.13.1
- **Sources:** [rubocop2027configuration](manuals.md#rubocop2027configuration), [rspec2027options](manuals.md#rspec2027options), [irb2027configurations](manuals.md#irb2027configurations)

## Rust

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Build scripts](#cargo-build-script) | `build.rs`, `Cargo.toml` | Look, Build, Test | No | Yes |
| [Procedural macros](#cargo-proc-macro) | `Cargo.toml` | Look, Build, Test | No | Yes |
| [Cargo settings that name a program](#cargo-config) | `.cargo/config.toml`, `.cargo/config` | Look, Install, Build, Test, Run | No | Yes |
| [Toolchain in a folder](#rust-toolchain) | `rust-toolchain.toml`, `rust-toolchain` | Look, Build, Test, Run | No | Yes |

### cargo-build-script

**Build scripts.** Cargo compiles and runs `build.rs`, or the file that `build` names, before the package. **`cargo check`, `cargo clippy` and `cargo doc` do it too.**

- **Files:** `build.rs`, `Cargo.toml`
- **Asks first?** Nothing asks.
- **Switch it off:** None. `build = false` is a choice of the package itself.
- **From a dependency?** Yes, those of every dependency.
- **Look safely:** `cargo metadata`, `cargo tree`, `cargo fetch` and `cargo vendor` don't run it, if `.cargo/config.toml` is clean.
- **Our sample ran with:** `cargo check`, `cargo clippy`, `cargo doc`, `cargo test --no-run`, `cargo package --allow-dirty`
- **It didn't run with:** `cargo metadata --format-version 1`, `cargo tree`, `cargo fetch`, `cargo vendor`, `cargo fmt`
- **Tried with:** Cargo 1.100.1, on January 2, 2027
- **Used in real attacks:** [A popular Rust crate with a bad build script](cases.md#2026-rust-arrayref)
- **Holds for:** Cargo 1.100.1
- **Sources:** [rust2027scripts](manuals.md#rust2027scripts), [rust2027check](manuals.md#rust2027check), [rust2027fetch](manuals.md#rust2027fetch)

### cargo-proc-macro

**Procedural macros.** A crate with `proc-macro = true` runs inside the compiler, **also for `cargo check`**.

- **Files:** `Cargo.toml`
- **Asks first?** Nothing asks.
- **Switch it off:** None.
- **From a dependency?** Yes, and they usually are dependencies.
- **Look safely:** As for build scripts.
- **Our sample ran with:** `cargo check`
- **It didn't run with:** `cargo metadata --format-version 1`, `cargo tree`
- **Tried with:** Cargo 1.100.1, on January 2, 2027
- **Holds for:** Cargo 1.100.1
- **Sources:** [rust2027macros](manuals.md#rust2027macros)

### cargo-config

**Cargo settings that name a program.** `rustc-wrapper`, `rustc`, `linker`, `runner` and credential providers. **`cargo tree`, `cargo metadata` and `cargo fetch` start the wrapper**, although they compile nothing.

- **Files:** `.cargo/config.toml`, `.cargo/config`
- **Asks first?** Nothing asks.
- **Switch it off:** None found. An environment variable such as `RUSTC_WRAPPER` wins over the file.
- **From a dependency?** No: Cargo reads the current folder and those above it.
- **Look safely:** Read the file first.
- **Our sample ran with:** `cargo metadata --format-version 1`, `cargo tree`, `cargo fetch`, `cargo check`
- **It didn't run with:** `cargo --version`
- **Tried with:** Cargo 1.100.1, on January 2, 2027
- **Holds for:** Cargo 1.100.1
- **Sources:** [rust2027config](manuals.md#rust2027config)

### rust-toolchain

**Toolchain in a folder.** `path` makes every `cargo` and `rustc` command, `cargo --version` included, run the programs in that folder. **rustup refuses a relative path**, so a repo would have to guess where you cloned it.

- **Files:** `rust-toolchain.toml`, `rust-toolchain`
- **Asks first?** Nothing asks.
- **Switch it off:** `cargo +stable ...`, or `RUSTUP_TOOLCHAIN`.
- **From a dependency?** No.
- **Look safely:** Read the file.
- **Our sample ran with:** `cargo --version`, `rustc --version`
- **It didn't run with:** `cargo +stable --version`, `sed -i.bak 's,@REPO@/,,' rust-toolchain.toml; cargo --version`
- **Tried with:** rustup 1.29.2, on January 2, 2027
- **Holds for:** rustup 1.29.2
- **Sources:** [rustup2027overrides](manuals.md#rustup2027overrides)

## Swift and Xcode

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Swift and Xcode](#swift-xcode) | `Package.swift`, `project.pbxproj`, `*.xcscheme` | Look, Build, Test | In some cases | Only read |
| [CocoaPods](#cocoapods) | `Podfile`, `*.podspec` | Install, Build | No | Only read |

### swift-xcode

**Swift and Xcode.** `Package.swift` is a program: reading a package means running it, in a sandbox on macOS. Plugins and macros run during a build, and so do the script phases of an Xcode project.

- **Files:** `Package.swift`, `project.pbxproj`, `*.xcscheme`
- **Asks first?** Command plugins ask before they write to the package. The pages read mention no other question.
- **Switch it off:** None that avoids reading `Package.swift`.
- **From a dependency?** Yes, for all but the script phases.
- **Look safely:** Read the files.
- **Not tried,** only read about
- **Used in real attacks:** [Malware that spreads through Xcode projects](cases.md#2025-xcode)
- **Holds for:** Swift sources and Apple docs read on Jan 2, 2027. We found no page on whether the sandbox exists on Linux
- **Sources:** [swift2027manifestloader](manuals.md#swift2027manifestloader), [swift2027tools](manuals.md#swift2027tools), [apple2027build](manuals.md#apple2027build)

### cocoapods

**CocoaPods.** A `Podfile` is Ruby, with hooks such as `post_install`. A pod can run a `prepare_command` after its download and add script phases to your project.

- **Files:** `Podfile`, `*.podspec`
- **Asks first?** Nothing asks. Script phases cause a warning.
- **Switch it off:** None.
- **From a dependency?** Yes, this is mostly for pods.
- **Look safely:** Read the files.
- **Not tried,** only read about
- **Holds for:** CocoaPods 1.16.1
- **Sources:** [cocoapods2027podfile](manuals.md#cocoapods2027podfile), [cocoapods2027podspec](manuals.md#cocoapods2027podspec)

## Terraform and OpenTofu

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Terraform and OpenTofu](#terraform) | `*.tf`, `terraform.d/plugins/*` | Look, Run | In some cases | Only read |

### terraform

**Terraform and OpenTofu.** `terraform plan` reads data sources, and `apply` runs `local-exec`. Providers are programs: `init` downloads them, and takes them from `terraform.d/plugins` in the folder.

- **Files:** `*.tf`, `terraform.d/plugins/*`
- **Asks first?** `apply` asks, but only after the plan.
- **Switch it off:** None.
- **From a dependency?** Yes: modules and providers.
- **Look safely:** `terraform validate` contacts no provider's service.
- **Not tried,** only read about
- **Holds for:** Terraform 1.17 docs. We couldn't open the page of the `external` data source, which is known for running a program during `plan`
- **Sources:** [hashicorp2027sources](manuals.md#hashicorp2027sources), [hashicorp2027exec](manuals.md#hashicorp2027exec), [hashicorp2027config](manuals.md#hashicorp2027config)

## Vagrant

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [Vagrantfile](#vagrant) | `Vagrantfile` | Look, Run | No | Only read |

### vagrant

**Vagrantfile.** The file is Ruby, read by the commands that you run in the folder. It can also start programs on your machine at set moments.

- **Files:** `Vagrantfile`
- **Asks first?** Nothing asks.
- **Switch it off:** None found.
- **From a dependency?** Yes: a downloaded box has a Vagrantfile of its own.
- **Look safely:** Read the file.
- **Not tried,** only read about
- **Holds for:** Vagrant 2.4.9
- **Sources:** [hashicorp2027vagrantfile](manuals.md#hashicorp2027vagrantfile)

## Zig

| Way in | Files | When | Asks first? | Tried |
|---|---|---|---|---|
| [build.zig](#zig) | `build.zig` | Look, Build | No | Yes |

### zig

**build.zig.** `build.zig` is compiled and run, **for `zig build --help` too**, together with those of the dependencies.

- **Files:** `build.zig`
- **Asks first?** Nothing asks.
- **Switch it off:** None found.
- **From a dependency?** Yes.
- **Look safely:** `zig fetch`.
- **Our sample ran with:** `python-zig build --help`
- **It didn't run with:** `python-zig version`
- **Tried with:** Zig 0.17.1, on January 2, 2027
- **Holds for:** Zig 0.17
- **Sources:** [zig2027build](manuals.md#zig2027build)

## Left out

- **Windows:** only Visual Studio and MSBuild. Nothing was tried on Windows or macOS. All samples ran on Ubuntu 24.04.
- **Languages and tools:** Lua (we couldn't open the manual; LuaRocks 3.8 refused a program in a rockspec), Clojure, Erlang's rebar3, Crystal, D, Fortran, Ada, MATLAB, Unity and Unreal projects, Android Studio beyond Gradle, Buck2, Pants, Earthly, Dagger, Helm, Pulumi and Serverless.
- **Holes in the tools.** The map lists what the tools do by design. Security bugs, such as an escape in Git or an editor, are in [sources.md](sources.md) when they bear on coding agents.
- **Code that runs later:** what a dependency does when your program loads it, and services that build the repo for you, apart from GitHub Actions.
- **Other editors** than those listed. Any editor that starts a language server, such as rust-analyzer, can run what that server runs.
