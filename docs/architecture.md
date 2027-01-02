# Architecture

How shallnotparse tries to protect you from a repo that you don't trust, and what gets through anyway.

**The scans and the AI review only warn you. Only the sandbox blocks anything.**

## From an unknown repo to your decision

Dashed boxes are off until you ask for them.

```mermaid
flowchart TB
    subgraph computer["Your computer"]
        repo["<b>A repo you don't trust</b><br>Downloaded, not opened"]
        scan["<b>Static scan</b><br>Finds known patterns, runs nothing"]
        extra["<b>Other scans</b><br>Secrets, malware, dependencies"]
        report["<b>Report</b><br>Grade, evidence, what was not read"]
        review["<b>AI review</b><br>Masks known keys, asks first"]
        you{{"<b>You decide</b>"}}
        opened["<b>You open it</b><br>Nothing here protects you now"]
    end

    registries["<b>Package registries</b>"]
    providers["<b>AI providers</b>"]

    repo -->|"read only"| scan
    scan --> report
    scan -->|"if you ask"| extra
    extra <-->|"names out,<br>source back"| registries
    extra --> report
    report -->|"if you ask"| review
    review <-->|"source code out,<br>opinions back"| providers
    report --> you
    review --> you
    you -->|"if you go ahead"| opened

    classDef optional stroke-dasharray: 5 4
    class extra,review optional
```

The AI review is a command of its own. It reads the repo itself, and runs the static scan again so that every reviewer has to answer what the scan found. `--yes` skips its question before sending.

| Part | What it catches | What gets through anyway | Code |
|---|---|---|---|
| Static scan | Known patterns: injection text, hidden text, settings and scripts that run by themselves, risky agent settings. It also lists [how the repo runs code](code-execution.md) | Reworded or new attacks, anything inside binary files, and what a build file that is a program really does. It lists most of what it didn't read, such as the rest of a file over 20 MB | `shallnotparse/` |
| Betterleaks (`--secrets`) | Leaked keys and passwords | They don't change the grade, and Git history isn't searched | `shallnotparse/external.py` |
| ClamAV and OSV-Scanner (`--malware`) | Malware and malicious packages that somebody has already reported | New or purpose-made malware | `shallnotparse/external.py` |
| Dependencies (`--deps`) | The same patterns as the static scan in the source of each locked package, and code that GuardDog suspects | Lockfiles it can't read and packages from elsewhere. It lists them | `shallnotparse/dependencies.py`, `shallnotparse/fetch_deps.py` |
| AI review (`ai-review`) | Ordinary wording with a harmful purpose | A model can be fooled, and may miss an attack that is spread over many files | `aireview/` |
| You | | Nothing stops you from opening a repo with an F | |

## The sandbox

`.devcontainer/sandbox` runs each command in a container. None of them can write to your folders, and none gets your home folder, SSH agent or Docker socket.

```mermaid
flowchart TB
    repo["<b>A repo you don't trust</b>"]
    keys["<b>Your API keys</b>"]
    own["<b>This repo</b>"]

    subgraph sandbox["Sandbox"]
        scan["<b>scan</b><br>No network"]
        aireview["<b>ai-review</b>"]
        claude["<b>claude</b><br>Works in a clone"]
        shell["<b>shell</b>, <b>test</b><br>No network"]
        squid["<b>Squid</b><br>Only lets through listed addresses"]
    end

    providers["<b>AI providers</b>"]

    repo -->|"read only"| scan
    repo -->|"read only"| aireview
    keys --> aireview
    own -->|"read only"| claude
    own -->|"read only"| shell
    aireview --> squid
    claude --> squid
    squid --> providers
```

- **`scan` and `ai-review`** read the repo that you name. `ai-review` is the only one that gets your API keys.
- **`shell` and `claude`** work in a clone of this repo that lives in Docker. Its commits come out only when you run `fetch`, for you to read. `claude` also holds the Claude Code sign-in that you make inside.
- **`test`** reads this folder as it is now, so also a `.env` in it, which it can't send anywhere.
- **Squid** runs in a container of its own, one for `ai-review` and one for `claude`. It decrypts the requests, so it sees the keys and the sign-in.

**There is no sandbox here for working in the repo that you scanned.** Use a virtual machine or container of your own for that.

What gets through: a hole in Docker or the kernel, data sent to an address on the list, and a bad commit that you bring out without reading it. [Sandbox](sandbox.md) has the details.

## Where shallnotparse itself comes from

Everything above trusts the scanner. A hijacked copy could give any repo an A, so releases are built by GitHub from a tag that the owner signed, and anyone can [check one](releasing.md#check-a-release) or build the same file. What gets through: someone who has the owner's GitHub sign-in, and anything on `main`, which is what `uv tool install git+https://...` gives you. [Releases](releasing.md#what-this-protects-against) has the details.

## What leaves your computer

| When | What | To |
|---|---|---|
| Static scan, `--secrets` | Nothing | |
| `--malware` | Nothing about the repo, except which package systems it uses. OSV-Scanner downloads the lists for those and compares on your computer | The server with OSV's public lists |
| `--deps` | Names and versions of packages | `registry.npmjs.org`, `pypi.org`, `files.pythonhosted.org`, `static.crates.io`, `proxy.golang.org` |
| `ai-review`, after you say yes | Source code, but no `.env` or key files, and with known kinds of keys masked. With `--final`, also the reviews. Each API key goes only to its own provider | Anthropic (`api.anthropic.com`), OpenAI (`api.openai.com`), Google (`generativelanguage.googleapis.com`), AWS (`bedrock-runtime.REGION.amazonaws.com`): those that you set up |
| `sandbox claude` | Whatever Claude Code reads in the clone | `api.anthropic.com`, `claude.ai`, `platform.claude.com` |

The first run of the sandbox also downloads its parts from Docker Hub, Debian, Alpine, PyPI and npm.
