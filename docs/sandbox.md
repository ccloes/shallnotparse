# Sandbox

Work on this repo, or scan another one, without giving the code in it your computer. It needs [Docker](https://docs.docker.com/get-started/get-docker/) 28 or newer with Compose, on macOS or Linux, Intel or Arm.

```bash
.devcontainer/sandbox test                 # Ruff and the tests, on your files as they are now
.devcontainer/sandbox scan ~/clones/repo   # scan a repo that you don't trust
.devcontainer/sandbox shell                # work in a clone of this repo
.devcontainer/sandbox claude               # Claude Code in that clone
.devcontainer/sandbox fetch                # get the commits made in there, to review
```

The first run builds the image, which takes a few minutes.

## Why

This repo is full of text that tries to steer AI agents, and it invites more. That text can come from:

- **Issues, comments and pull requests** from strangers
- **The attack samples** in `tests/`, and the rules in `shallnotparse/checks/` that quote attacks
- **A repo that you scan**
- **A package, base image or tool** whose release was hijacked

An agent that believes it, or a program that runs, can use whatever the person running it can use: the API keys in `.env`, Git and cloud sign-ins, SSH keys, the rest of the home folder, the Docker socket (which is as good as root), and the network to send it all out. It can also leave something behind that runs later outside the sandbox: a Git hook, `.vscode/tasks.json`, agent settings, a changed `.pyc` file.

So the sandboxes give it none of these to use. They don't try to recognize an attack.

## What each command can reach

| Command | Network | Your files | Your keys |
|---|---|---|---|
| `test` | None | This folder, read-only | None, except a `.env` in this folder (see below) |
| `scan` | None | The scanned repo and the scanner, read-only | None |
| `shell`, and the dev container | None | This repo's `.git`, read-only | None |
| `claude` | `api.anthropic.com`, `claude.ai`, `platform.claude.com` | This repo's `.git`, read-only | The Claude Code sign-in that you make inside |
| `ai-review` | The four AI providers | The scanned repo and the tool, read-only | The ones in your keys file |

`scan` has no network, so `--deps` can't download anything in there. It then says that the dependencies were not checked.

In all of them:

- **No folder of yours can be written to.** `shell` and `claude` share a clone that lives in a Docker volume.
- **A normal user** (not root), no Linux capabilities, no way to gain rights, Docker's filter on system calls, a read-only system, and limits on memory and processes.
- **No Docker socket, SSH agent, home folder or host network.**
- **Nothing runs on your computer by itself.** There is no `initializeCommand`. The `sandbox` script runs there, but only when you type it.

`claude` and `ai-review` have no route out of their own. They can only ask a second container, [Squid](https://www.squid-cache.org/), which passes on https requests to the names in `.devcontainer/allowed-*.txt`. It checks the name when a connection opens, in the TLS greeting, and in each request inside. The last one matters because many sites share servers: with an allowed connection, a program could otherwise ask those servers for another site.

To read the requests, Squid decrypts them and encrypts them again. So it sees the prompts, the API keys and the Claude Code sign-in that pass through. It runs on your computer and logs only times, addresses and sizes. It makes a new certificate at each start, which only the sandbox next to it trusts, and it still checks the real site's certificate. This design needs no extra rights, unlike a firewall inside the container, which needs `NET_ADMIN`.

Packages come from `uv.lock` while the image is built, with their hashes checked and without running any package's own code. That is why working needs no network.

## Work in the clone

`shell` and `claude` start from your last commit. Commit first: unsaved work and files that Git ignores, such as `.env`, don't go in. To bring in later commits of yours, run `git pull` in there.

Commit inside, then run `.devcontainer/sandbox fetch` outside. It brings the commits over as `sandbox/latest`, without hooks or Git settings. Read them before you check them out, and push from outside:

```bash
git diff HEAD...sandbox/latest
git switch -c my-change sandbox/latest
```

Look first at files that run by themselves: `.github/`, `.devcontainer/`, `.vscode/`, `.claude/` and `pyproject.toml`. Commits made inside have `sandbox` as their author. `git commit --amend --reset-author` puts your name on the last one.

The clone stays until `.devcontainer/sandbox reset`. If something in there may have gone wrong, reset it.

### With Claude Code

Sign in inside the sandbox, not by copying your sign-in. Keep the permission prompts on when it reads text from strangers. Opening web pages, connectors and `git push` don't work in there.

To use another agent, copy the `claude` and `claude-proxy` parts of `compose.yaml` and give it its own short list of names.

### With an editor

The safest way is your own editor for files that you trust, and the script for everything that runs.

`.devcontainer/devcontainer.json` opens the same clone, without a network, in tools that know [dev containers](https://containers.dev/). With the Dev Containers CLI:

```bash
devcontainer up --workspace-folder .
devcontainer exec --workspace-folder . bash
```

If the first one stops at `additional privileges requested`, [update Docker](https://github.com/docker/compose/issues/14285).

> **VS Code, Cursor and similar editors bring your sign-ins along.** When they open a container, they [forward your SSH agent, reuse your Git sign-in and copy your `.gitconfig`](https://code.visualstudio.com/remote/advancedcontainers/sharing-git-credentials) by themselves. This repo can't switch that off. Don't open the container that way when an agent or code that you don't trust runs in it.

If you do open it in VS Code:

1. In your **user** settings, set `dev.containers.gitCredentialHelperConfigLocation` to `none`, and `dev.containers.copyGitConfig`, `dev.containers.dockerCredentialHelper`, `github.gitAuthentication` and `git.terminalAuthentication` to `false`. For agent sessions, also switch off `chat.agentHost.devContainer.credentialForwarding.enabled`.
2. Quit VS Code and start it with an empty SSH agent: `ssh-agent code --wait .`. There was [no setting for this](https://github.com/microsoft/vscode-remote-release/issues/11413) in December 2026.
3. Read what `sandbox-check` prints when the container opens. It names what was forwarded.

Even then, [users report](https://github.com/microsoft/vscode-remote-release/issues/9466) that a program in the container can ask the editor for your Git sign-in. We haven't tested VS Code or the settings above.

## Scan and review

```bash
.devcontainer/sandbox scan ~/clones/repo --all
.devcontainer/sandbox ai-review ~/clones/repo --plan
```

Options go after the folder. `--secrets` and `--malware` don't work in there: their tools aren't in the image, and two of them need a network.

`ai-review` has to send code out and needs a key, so it never shares a sandbox with the scan or with an agent. It reads `~/.config/shallnotparse/.env`, or the file that you name in `SANDBOX_KEYS`. Use keys made for this alone, with a spending limit at the provider. The normal AWS sign-in doesn't work in there: use a short-term Bedrock API key.

Keep keys out of this folder. A `.env` in it is readable by `test`, which can't send it anywhere, and by everything that you run outside the sandbox.

## What this doesn't protect against

- **A container is not a virtual machine.** It shares a Linux kernel with the other containers, and on Linux with your whole computer. A hole in the kernel or in Docker can lead out. On a Mac, Docker's own virtual machine is in between. For code that you expect to be hostile, use a separate virtual machine, such as [Docker Sandboxes](https://docs.docker.com/ai/sandboxes/).
- **Allowed names can still carry data out.** Squid checks which site a request goes to, not what is in it. Hostile code in the `claude` sandbox could send this repo and your Claude Code sign-in to Anthropic [under the attacker's own API key](https://www.securityweek.com/claude-ai-apis-can-be-abused-for-data-exfiltration/). The list is short to keep that small, not to rule it out.
- **What you fetch.** A commit made by a fooled agent is as hostile as any other. The review is yours.
- **What you do outside.** An agent on your computer itself isn't in any sandbox, whatever the repo holds.
- **The people you trust with the build:** Docker, Debian, Alpine, Python, uv, and Anthropic for Claude Code. Base images and Claude Code are pinned by checksum. Git and Squid are the newest that Debian and Alpine have signed.
- **Changes to the sandbox itself.** A pull request can loosen it. Read changes in `.devcontainer/` before you run anything from a stranger's branch.

## How it is tested

`.devcontainer/sandbox check` tries to break out of each sandbox and prints every attempt: writing, gaining rights, direct connections over IPv4 and IPv6, lookups, and names, ports and tricks that the proxy must refuse.

GitHub does the same for every pull request and once a week, on Intel and Arm. It also checks that an ordinary container fails the check, that no lookup leaves the machine (with `tcpdump`), that work in the clone changes nothing outside, and that only `ai-review` gets the keys. Docker Desktop on a Mac isn't part of that, so run the check there once yourself.

After you change something in `.devcontainer/`:

```bash
SHALLNOTPARSE_SANDBOX=1 python3 -m unittest discover -s tests -p test_sandbox.py -v
```
