# Changelog

What changed in each version, newest first. [How versions are numbered](docs/releasing.md#what-the-numbers-mean).

**Grades** lists what can give the same repo another grade than the version before. **Breaking** lists what can stop a script that uses shallnotparse.

## Unreleased

### Fixed

- `--deps` without GuardDog says how to install it. The plain `uv tool install guarddog` can fail on Python 3.14 and newer (#30)

## 0.2.0 - 2027-01-02

The first version with a number of its own. Everything before it called itself 0.1.0, so a report without a version is older than this.

### What it does

- Scans a repo for prompt injection and for code that runs by itself, and gives a grade from A to F (#9, #20, #21)
- Shows first how the repo runs code, for 27 languages and tools (#25)
- `--secrets`, `--malware` and `--full` also use Betterleaks, ClamAV and OSV-Scanner (#6)
- `--deps` also scans the source of every locked dependency, with GuardDog too (#17)
- `ai-review` has several AI models read a repo, and `--final` adds one that judges them (#10, #14)
- `.devcontainer/sandbox` scans a repo, or works on this one, without giving it your computer (#12)
- A cited [research collection](research/README.md), with a map of how each language runs code and the attacks that used it (#13, #22, #24, #26)

### Grades

If you scanned with the code of December 30 or earlier:

- An agent file is graded by what it asks for, not by its heading. Many repos with an `AGENTS.md` get a better grade, and one that says to approve every prompt gets a C at best (#9)
- Hooks and plugins of Copilot, Kiro and OpenCode count. A repo where one runs a command or its own code gets a C at best (#20)
- MCP servers in Claude Code plugins, Codex and OpenCode settings count as medium findings (#21)
- Downloading a program and starting it counts in every kind of build file and install script: high, so a C at best, where it runs by itself, and medium in a Makefile. A setting that puts a program from the repo in place of a tool counts too (#25)

### Added

- `--version` for `shallnotparse` and `ai-review`, and the version in every report (#27)
- New keys in the report, none renamed or removed: `tool` in each finding (#8), and `scanners`, `secrets`, `agent_files`, `dependencies`, `runs_code` (#25) and `version`
- Signed releases, built and published by GitHub, and [how to check one](docs/releasing.md#check-a-release) (#27)

### Fixed

- No crash on folders 1,000 deep or on long chains of links (#7, #15)
- Ctrl+C always stops `ai-review` (#15)
