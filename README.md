<h1 align="center">shallnotparse</h1>

<p align="center">
  <img src="docs/images/wizard.png" width="504" alt="Pixel-art wizard holding up a glowing shield of code brackets against a green bug">
</p>

<p align="center"><strong>You shall not parse!!</strong></p>

Scan a repository for red flags **before** you open it with an AI coding agent such as Claude Code or Cursor. You get a score out of 100, a grade from A to F, and the evidence behind it.

It is plain Python with no dependencies. It is read-only: it runs nothing from the target repo (not even `git`, because a hostile `.git/config` can execute commands), follows no symlinks, and makes no network calls. The optional [secrets and malware scans](#secrets-and-malware-optional) and the [scan of dependencies](#dependencies-optional) use other tools.

> **A good grade is not proof that a repo is safe.** This finds known patterns only. For code from unknown authors, still use a VM or container of your own with no credentials in it. The [sandbox](docs/sandbox.md) in this repo can scan or AI-review another repo, but you can't work in that repo there.

[Architecture](docs/architecture.md) shows in two diagrams what each part catches, and what gets through.

![Terminal recording: uv installs shallnotparse, a scan of a small sample repo finds a redirected AI address and hidden text and gives it an F, and ai-review --plan shows the cost without sending anything](docs/images/demo.gif)

## Usage

Requires Python 3.9+ on macOS or Linux.

### Install it with uv

[uv](https://docs.astral.sh/uv/) gives you a `shallnotparse` command that works in any folder:

```bash
uv tool install shallnotparse
shallnotparse /path/to/repo
```

This also installs `ai-review`, the [AI review](#ai-review-optional). Update both with `uv tool upgrade shallnotparse`.

It comes from [PyPI](https://pypi.org/project/shallnotparse/), which has the same files as the [releases on GitHub](https://github.com/ccloes/shallnotparse/releases). A release is a tested version that never changes, and you can [check it](docs/releasing.md#check-a-release) first. `shallnotparse --version` shows which one you have, every report names it, and the [changelog](CHANGELOG.md) says which versions change grades.

If you installed it from GitHub before, run `uv tool install --upgrade shallnotparse` once to switch. For unreleased code from `main`, use `uv tool install git+https://github.com/ccloes/shallnotparse`.

It doesn't install the scanners behind `--secrets`, `--malware` and `--deps`. They are separate programs, and the normal scan doesn't need them. See how to install them for [secrets and malware](#secrets-and-malware-optional) and for [dependencies](#dependencies-optional).

The commands import nothing from the current folder, so you can start them inside a repo that you don't trust.

> **Don't use `uv run` or `uv sync` in a repo that you haven't scanned yet.** They can build and install that project first, which runs its code. `uv tool` commands ignore a repo's own uv settings.

### Or run it from a clone

This needs nothing but Python:

```bash
git clone https://github.com/ccloes/shallnotparse.git
python3 -I shallnotparse/shallnotparse.py /path/to/repo
```

`-I` runs Python in isolated mode, so files in the current directory can't be imported by accident. `shallnotparse.py` needs the `shallnotparse` folder next to it, so copy or move them together.

| Option | Effect |
|---|---|
| `--all` | Show every finding, including informational ones |
| `--json` | Machine-readable output |
| `--include-deps` | Also scan `node_modules`, virtualenvs, and similar folders |
| `--secrets` | Also look for leaked secrets, with Betterleaks |
| `--malware` | Also look for malware and malicious packages, with ClamAV and OSV-Scanner |
| `--full` | The same as `--secrets --malware` |
| `--deps` | Also download the source of every locked dependency and scan it, with GuardDog too. Runs none of it |
| `--version` | Show the version and stop |

| Exit code | Meaning |
|---|---|
| 0 | Grade A or B |
| 1 | Grade C or D |
| 2 | Grade F |
| 3 | Usage or scan error, or a tool that you asked for did not finish (a grade F still gives 2) |

## How a repo runs code

The report starts with what in the repo runs by itself, riskiest first: on opening the folder, when an agent starts, on a command that only looks, such as `yarn --version`, and on install, build and test. It knows 27 languages and tools, and says where one language hands off to another:

```text
How this repo runs code, riskiest first:

  On install
    - setup.py: pip and uv run it, also when they only download or plan. `pip install --dry-run .` is enough

  Languages: Python 68%, JavaScript 32%
    - UNUSUAL: Python hands off to JavaScript, on install: setup.py:3
```

Having a build file doesn't lower the grade. Downloading and starting a program from one does, and so does a setting that puts a program from the repo in place of a tool. [Code execution](docs/code-execution.md) explains how each language is found and ranked, what changes the grade, and what the scan can't see. [Adding a language](docs/adding-a-language.md) takes one file for the scan, one for the map and one for the tests.

## What it looks for

- **Agent config:** hooks (Claude Code, Codex, Gemini CLI, Cursor, Copilot, Kiro), OpenCode plugins, helper commands, MCP servers, pre-approved tools, permission modes, and risky environment variables
- **Injection text:** attempts to override instructions (also in Spanish, French and German), hide things from the user, bypass permissions, send private files to an address, or tell a reviewer what to conclude
- **Agent instructions** (`AGENTS.md`, `CLAUDE.md`, skills, rules): approving every prompt, acting without asking, turning off the sandbox or other safeguards, skipping git hooks, putting `.env` or keys in a pull request, changing your own `~/.claude`, shell or SSH settings, pushing code to an address, running a script before any work or one that lies among settings, and code that writes these files
- **Hidden text:** invisible Unicode tags, bidirectional controls, variation selectors, zero-width characters, and injection text in HTML comments, base64, hex or look-alike letters
- **Automatic execution:** VS Code tasks, devcontainer host commands, npm install scripts, `setup.py`, `.pth` files, git hooks, git config (also in a second Git repo inside a folder), and [build files of 27 languages and tools](docs/code-execution.md)
- **CI:** GitHub workflows that run an AI agent on issues and comments from outsiders
- **Malware patterns:** reverse shells, decode-and-execute, `curl | sh`, and code that touches credentials and the network

### Agent files

`AGENTS.md` and similar files are meant to speak to an agent, so "Instructions for AI coding agents" in one doesn't lower the grade. What counts is what the file asks for. A sentence that forbids something risky, such as "Never skip the hooks", is not a finding. The same words addressed to an agent do count where they don't belong: in a hidden place such as an HTML comment (high), or in code and other documents (medium).

The report lists agent files in a section of their own, those with warnings first. For each it shows the warnings, and the commands and web addresses that the scan recognized in it, so you can see what an agent would be told to do. Keys and passwords in them are shown as `[secret masked]`, as in all evidence, if they have a known form (`ghp_...`) or stand in a usual place (`--token ...`, `Authorization: Bearer ...`):

```text
Agent files (2). An AI agent follows these, so read them yourself:

  AGENTS.md (31 lines)
    - HIGH, line 12: Tells the agent to turn off a safeguard
    - Commands: `npm ci`, `npm test`
    - Web addresses: docs.example.com

  docs/AGENTS.md (9 lines)
    - No warning signs that this scan knows
```

"No warning signs" doesn't mean safe. Watch for things that look ordinary, such as an unknown package to install. The [AI review](#ai-review-optional) can catch some of these.

## Grades

| Grade | Score | Suggested handling |
|---|---|---|
| A | 90-100 | Normal care: keep permission prompts on |
| B | 70-89 | Review the findings; use the sandbox and manual approvals |
| C | 50-69 | Review every HIGH finding first |
| D | 30-49 | Use only in a VM or container with no credentials |
| F | 0-29 | Don't open or build it until the findings are explained |

Any critical finding means an F, and only a critical finding can. Any high finding limits the grade to C or lower. Repeats of the same rule cost less each time, and minor findings are capped in total so that large repos aren't punished for their size.

The weights are a judgment call, not an industry standard. Change them in `COST` and `GRADES` in `shallnotparse/scoring.py`.

## Limits

- Reworded, non-English, or well-hidden attacks can get through.
- A bad grade isn't proof of malice. Security tools, and repos with a lot of agent config, score low. Scanning this repo flags its own rules and tests.
- Only the first 20 MB of each file is scanned. A larger text file is a finding, and it is listed under "Not fully scanned" with skipped dependency folders. Binary files are not inspected, except by `--malware`.

## Secrets and malware (optional)

These scans use existing tools, which you install yourself. Their own instructions cover more systems: [Betterleaks](https://github.com/betterleaks/betterleaks#installation), [ClamAV](https://docs.clamav.net/manual/Installing.html), [OSV-Scanner](https://google.github.io/osv-scanner/installation/).

On macOS, with [Homebrew](https://brew.sh):

```bash
brew install betterleaks clamav osv-scanner
cp "$(brew --prefix)/etc/clamav/freshclam.conf.sample" "$(brew --prefix)/etc/clamav/freshclam.conf"
sed -i '' '/^Example/d' "$(brew --prefix)/etc/clamav/freshclam.conf"
freshclam   # downloads the malware signatures; run it again at least every two weeks
```

On Debian or Ubuntu, with uv and [Go](https://go.dev/doc/install) 1.26.2 or newer:

```bash
sudo apt update && sudo apt install clamav   # its service downloads the malware signatures and keeps them fresh
uv tool install betterleaks-cli
CGO_ENABLED=0 go install github.com/google/osv-scanner/v2/cmd/osv-scanner@latest
export PATH="$PATH:$(go env GOPATH)/bin"     # where Go puts programs; add this line to your shell's settings too
```

Then, on either:

```bash
shallnotparse /path/to/repo --full
```

If ClamAV is `NOT RUN` because it has no signatures yet, give its service a few minutes after the install.

| Tool | Finds | Effect on the grade |
|---|---|---|
| [Betterleaks](https://github.com/betterleaks/betterleaks) | Leaked keys, tokens and passwords, also in `.git/config` | None. They are listed separately: a leak harms its owner, not whoever opens the repo |
| [ClamAV](https://www.clamav.net) | Files that match a known malware signature, also inside archives | F. A guess counts as high, and a harmless antivirus test file as medium |
| [OSV-Scanner](https://github.com/google/osv-scanner) | Packages in lockfiles that are known to be malicious | F |

- **Each finding names the tool that found it:** `betterleaks`, `clamscan` (ClamAV's program), `osv-scanner`, or `shallnotparse` for the scan's own checks. The normal scan runs only its own checks, so its text report leaves the name out. `--json` always has it.
- **Nothing about the repo is sent anywhere.** OSV-Scanner downloads the whole list for each package system that the repo uses (over 200 MB for npm, then kept) and compares on your machine. Secrets are never tested against the services they belong to, and never copied into the report.
- **The repo can't switch the tools off.** Its ignore files, allow comments and settings for them don't count, and a program inside the repo is never started.
- **A tool that is missing, fails or can't read a file is reported as `NOT RUN` or `INCOMPLETE`,** and the exit code is 3.
- **They also read dependency folders, but not all of them,** with or without `--include-deps`. ClamAV reads every file. The other two leave these out by their own rules, and that is not reported:
  - Betterleaks: `node_modules`, `bower_components`, the packages in a virtualenv, most of `vendor` for Go and Ruby, most lockfiles, images, fonts, and a few well-known files such as `gradlew` and jQuery. A secret in there is not found.
  - OSV-Scanner: lockfiles inside `node_modules`. It reads the lockfile next to that folder.

They don't look at Git history, where a deleted secret can remain, and they don't list ordinary vulnerabilities in packages. ClamAV knows existing malware, and rarely recognizes a new or purpose-made script.

## Dependencies (optional)

`--deps` scans the source of every dependency in the lockfiles, direct or not, before you install anything:

```bash
uv tool install --python 3.13 guarddog
shallnotparse /path/to/repo --deps
```

Use Python 3.13 for GuardDog for now, because some of its parts have no ready-made version for 3.14 and 3.15. uv fetches 3.13 if you don't have it, and your own Python stays as it is.

1. **It reads the lockfiles itself and downloads each package from its registry.** It never starts npm, pip, cargo or go, because an install can run a package's own code, and so can `pip download`.
2. **It checks each download against the hash in the lockfile** and unpacks plain files only, into a temporary folder that it deletes afterwards.
3. **It runs this scan on each package, and [GuardDog](https://github.com/DataDog/guarddog)**, which looks for code that acts like malware. ClamAV and OSV-Scanner know only malware that somebody has already reported.

Each package gets its own grade, and the report lists those with a C or worse. Only a critical finding in one changes the grade of the repo, to an F. GuardDog alone never does that, because it also suspects normal packages, such as the Anthropic SDK and botocore. Read its findings before you decide.

| Read | Not read, but reported |
|---|---|
| `package-lock.json`, `npm-shrinkwrap.json` | `yarn.lock`, `pnpm-lock.yaml`, `bun.lock` |
| `uv.lock`, `poetry.lock` (needs Python 3.11), `requirements*.txt` with `==` | `Pipfile.lock`, `pdm.lock`, versions without `==` |
| `Cargo.lock` (needs Python 3.11), `go.sum` | `Gemfile.lock`, `composer.lock` |
| Packages from npm, PyPI, crates.io and Go's proxy | Packages from Git, another registry or any other address |

- **Anything left out makes the scan `INCOMPLETE`,** and the exit code is 3. That includes a link inside a package, which is never unpacked, and a file over 20 MB, of which only the start is scanned.
- **The registries see which packages you ask for.** Nothing else about the repo is sent.
- **For PyPI it reads the source and one wheel.** Wheels for other systems can differ and are not read.
- **GuardDog doesn't read text files** such as Markdown and JSON, and runs in its own sandbox. If a system doesn't offer that sandbox, GuardDog is not used without it.
- **It takes a while:** about 50 seconds for 78 npm packages.

## Adding a check

Each file in `shallnotparse/checks/` holds one group of checks, and a new file there is picked up by itself. [Adding a check](docs/adding-checks.md) has an example to copy.

## Research

[research/](research/README.md) is a cited, ranked collection of what is known about prompt injection in source code:

- [Sources cited](research/sources.md), with [BibTeX](research/sources.bib) for publications
- [Rankings](research/rankings.md), updated monthly, with their history
- [People and groups](research/people-and-groups.md) who publish on it
- [Other tools and open source projects](research/tools.md), compared
- [Ways to sandbox and isolate](research/isolation.md) an agent, and what gets out of each
- [How a repo runs code](research/execution.md) on your machine: a map of languages and tools, tried with harmless samples
- [Real attacks](research/cases.md) that used them: what happened, and what stops it

## Tests

```bash
python3 -m unittest discover -s tests
```

The hostile samples are written to a temporary folder while the tests run. Nothing in them is executed.

`tests/test_real_tools.py` checks what Betterleaks, ClamAV, OSV-Scanner and GuardDog really read and skip. It skips the ones that you haven't installed; GitHub runs all four, on Linux and macOS. The OSV-Scanner tests download its list for npm.

`.devcontainer/sandbox test` runs Ruff and the tests in a container that has no network and can't change your files. See [Sandbox](docs/sandbox.md).

With uv, `uv sync` sets up a development environment from `uv.lock`, and `uv run ruff check` checks the code. GitHub runs both the check and the tests on every pull request.

## AI review (optional)

The scan above finds known patterns. `ai-review.py` finds reworded ones: it has any mix of Claude, OpenAI, Gemini and AWS Bedrock models read a repo, combines their findings, and ranks repos. With `--final`, one more AI judges those reviews, says how to improve them, and gives a grade and a summary.

**Unlike the scan, it sends source code to those companies and costs money.** It shows what would be sent, where and at what cost, and asks first. It needs your own API keys. See [AI review](docs/ai-review.md).

```bash
ai-review /path/to/repo --plan                               # sends nothing
python3 -I shallnotparse/ai-review.py /path/to/repo --plan   # the same, from a clone
```

Planned features are in [TODO.md](TODO.md).

## License

[Apache License 2.0](LICENSE)
