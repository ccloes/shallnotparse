<!-- Made by research.py from the data files. Edit those, then run: python3 -I research/research.py build -->

# Sandboxing and isolation

Assume that one injection gets through, and decide beforehand what it can reach. Three facts decide most of it:

1. **A container shares the host's kernel.** One hole in the kernel or in the container runtime, or one careless setting, and the code inside is out. runc had four such holes in two years [andronchik2026sandboxes](sources.md#andronchik2026sandboxes), and models now find the careless settings by themselves [marchand2026quantifying](sources.md#marchand2026quantifying).
2. **An open network plus credentials defeats all the rest.** An agent that reads untrusted text, holds a secret and can reach the internet can be made to send the secret away, however strong the walls are [willison2025lethal](sources.md#willison2025lethal) [anthropic2026environments](sources.md#anthropic2026environments).
3. **What the agent writes comes back out.** Agents have left their sandboxes without breaking them, by writing a Git setting, a hook or an editor task that a program outside ran later [cohen2026week](sources.md#cohen2026week).

This page compares published descriptions and studies. **We have not tried to break any of these ourselves.**

## What to use for what

| To run | Use | Why |
|---|---|---|
| The scanner, on an unknown repo | Any container with no network, no credentials, the repo mounted read-only and an ordinary user inside | It only has to read. With no network and nothing writable, a mistake in the scanner costs little |
| A coding agent, on an unknown repo | A microVM or a virtual machine, a copy of the repo, a network limited to the model's address, and the key added by a proxy outside | It runs what the repo says. Own kernel, no secrets inside, nothing to send them to |
| A coding agent, on your own repo | A dev container or a rootless container with a network allowlist and a token for that one repo | Less can go wrong, but dependencies and issues still carry strangers' text |
| Install scripts and builds of unknown packages | Read them as plain files first. If they must run: a microVM without credentials, thrown away afterwards | Install scripts exist to run code |
| An agent in CI | A job without secrets and without write access for the step that reads outsiders' text, and a second job that checks and acts | The agent can't leak what it doesn't have [edry2026securing](sources.md#edry2026securing) [khan2026clinejection](sources.md#khan2026clinejection) |

## The approaches side by side

| Rank | Approach | Isolates | Pick it when |
|---|---|---|---|
| 1 | [Virtual machine or microVM](#microvm) | Everything: the code gets a kernel of its own, and the hardware separates it from the host | You run an agent, a build or an installer from people you don't know |
| 2 | [gVisor](#gvisor) | The host's kernel: a program in between answers the system calls itself | You already use containers on Linux, need more than they give, and can't start virtual machines |
| 2 | [Keeping credentials out](#no-credentials) | Your accounts: what isn't there can't be stolen | Always. It is the cheapest step with the largest effect |
| 4 | [Network allowlist](#allowlist) | Where data can go: only to hosts on a list, or nowhere | Always, whenever an agent runs. Start from no network and add single hosts |
| 5 | [Rootless container](#rootless) | Files, processes and network as any container does. A hole in the runtime gives an ordinary user's rights, not root's | You use containers at all. Prefer it to the default |
| 6 | [Sandbox of the operating system (bubblewrap, Seatbelt)](#os-sandbox) | One program and what it starts: which files it sees or writes, and whether it has a network | You want the whole agent boxed in without containers, or a second wall inside one |
| 7 | [Ordinary container, hardened](#container) | Files, processes and network, by features of the shared kernel | You scan or read a repo, with the network off. Not alone for running hostile code |
| 8 | [Dev container](#devcontainer) | The editor's terminal, tools and agent, in a container that the repo describes | You work on your own or a trusted repo. For a stranger's repo, use a file of your own and never theirs. shallnotparse flags the risky settings |
| 9 | [Filters for system calls and access (seccomp, AppArmor, SELinux, Landlock)](#filters) | Nothing on their own. They take rights away from a program that something else has boxed in | As a second layer. Keep the defaults on, and never start a container with them disabled |
| 10 | [The agent's own sandbox mode](#agent-sandbox) | Usually only the shell commands that the agent runs: writes outside the project and new network connections | Always, against accidents. Never as the only wall around a stranger's repo |
| 11 | [Reading before installing](#no-install) | Nothing. It avoids running code: fetch archives as plain files, and leave install scripts off | Before the first install of anything unknown |
| 12 | [Restricted mode in the editor](#restricted-mode) | Nothing. It keeps tasks, debugging, workspace settings and agents switched off until you trust the folder | To look around in an unknown repo by eye |

### microvm

**Virtual machine or microVM.** Rank: 1 of 12 (score 85).

- **Isolates:** Everything: the code gets a kernel of its own, and the hardware separates it from the host
- **Leaves open:** Whatever you pass in: mounted folders, a forwarded SSH agent, credentials and the network
- **Known ways out:** Rare. Two holes that let code out of Firecracker in 24 months, by one count [andronchik2026sandboxes](sources.md#andronchik2026sandboxes). The usual way out is a shared folder: Git hooks written there run on the host later [docker2026sandboxes](sources.md#docker2026sandboxes)
- **Cost of use:** A second system to start and update, more memory, and slower file sharing. MicroVMs start fast, and products such as Docker Sandboxes hide most of the work
- **Pick it when:** You run an agent, a build or an installer from people you don't know
- **Sources:** [agache2020firecracker](sources.md#agache2020firecracker), [docker2026sandboxes](sources.md#docker2026sandboxes), [andronchik2026sandboxes](sources.md#andronchik2026sandboxes), [anthropic2026environments](sources.md#anthropic2026environments), [mcguinness2026how](sources.md#mcguinness2026how)

### gvisor

**gVisor.** Rank: 2 of 12 (score 70).

- **Isolates:** The host's kernel: a program in between answers the system calls itself
- **Leaves open:** Side channels in hardware, the network and resource limits, which it leaves to others
- **Known ways out:** None in 24 months, by one count, which also found 5 of 14 known escape routes reachable, the fewest of five products [andronchik2026sandboxes](sources.md#andronchik2026sandboxes)
- **Cost of use:** Linux only. Slower for programs that use many system calls, and some software doesn't run
- **Pick it when:** You already use containers on Linux, need more than they give, and can't start virtual machines
- **Sources:** [gvisor2026security](sources.md#gvisor2026security), [andronchik2026sandboxes](sources.md#andronchik2026sandboxes), [mcguinness2026how](sources.md#mcguinness2026how)

### no-credentials

**Keeping credentials out.** Rank: 2 of 12 (score 70).

- **Isolates:** Your accounts: what isn't there can't be stolen
- **Leaves open:** Damage inside the box, and anything a proxy will do for whoever asks
- **Known ways out:** Forgotten ones: a mounted home folder, a forwarded SSH agent, a .env file, or the agent's own login [docker2026sandboxes](sources.md#docker2026sandboxes) [anthropic2026devcontainer](sources.md#anthropic2026devcontainer). A wide token turned one public issue into a leak of private repos [milanta2025github](sources.md#milanta2025github)
- **Cost of use:** Some set-up: a short-lived token for one repo, and a proxy outside that adds the key
- **Pick it when:** Always. It is the cheapest step with the largest effect
- **Sources:** [docker2026sandboxes](sources.md#docker2026sandboxes), [milanta2025github](sources.md#milanta2025github), [edry2026securing](sources.md#edry2026securing), [willison2025lethal](sources.md#willison2025lethal)

### allowlist

**Network allowlist.** Rank: 4 of 12 (score 62).

- **Isolates:** Where data can go: only to hosts on a list, or nowhere
- **Leaves open:** **Every allowed host is a way out if an attacker has an account there**, code hosts and the agent's own service included [mcguinness2026how](sources.md#mcguinness2026how). Name lookups can carry data too, if they are open
- **Known ways out:** A malformed host name fooled one agent's list, in versions 2.0.24 to 2.1.89 [guan2026second](sources.md#guan2026second). In a test, data left through an allowed address of the maker's own service [mcguinness2026how](sources.md#mcguinness2026how)
- **Cost of use:** Some. Installs and downloads fail until their hosts are listed. Enforce it outside the box, because a firewall inside needs extra powers there [anthropic2026devcontainer](sources.md#anthropic2026devcontainer)
- **Pick it when:** Always, whenever an agent runs. Start from no network and add single hosts
- **Sources:** [mcguinness2026how](sources.md#mcguinness2026how), [guan2026second](sources.md#guan2026second), [anthropic2026devcontainer](sources.md#anthropic2026devcontainer), [docker2026sandboxes](sources.md#docker2026sandboxes), [willison2025lethal](sources.md#willison2025lethal)

### rootless

**Rootless container.** Rank: 5 of 12 (score 60).

- **Isolates:** Files, processes and network as any container does. A hole in the runtime gives an ordinary user's rights, not root's
- **Leaves open:** The kernel is shared. Everything your own user can read is within reach after an escape
- **Known ways out:** Holes in the kernel. The three runc holes of 2025 are blocked when the host's root isn't mapped into the container [sarai2025runc](sources.md#sarai2025runc)
- **Cost of use:** Little. Some set-up of user ids, and limits on memory and processor need cgroup v2 [docker2026rootless](sources.md#docker2026rootless)
- **Pick it when:** You use containers at all. Prefer it to the default
- **Sources:** [docker2026rootless](sources.md#docker2026rootless), [sarai2025runc](sources.md#sarai2025runc), [souppaya2017application](sources.md#souppaya2017application)

### os-sandbox

**Sandbox of the operating system (bubblewrap, Seatbelt).** Rank: 6 of 12 (score 59).

- **Isolates:** One program and what it starts: which files it sees or writes, and whether it has a network
- **Leaves open:** The kernel is shared. Anything you let in, such as a system socket, can lead out [bubblewrap2026readme](sources.md#bubblewrap2026readme)
- **Known ways out:** Mostly gaps in the rules. On macOS the command is marked as deprecated, though agents still build on it [apple2017sandboxexec](sources.md#apple2017sandboxexec) [openai2026sandbox](sources.md#openai2026sandbox)
- **Cost of use:** Fast and light, without Docker. Writing good rules is hard, so use a wrapper that comes with them
- **Pick it when:** You want the whole agent boxed in without containers, or a second wall inside one
- **Sources:** [bubblewrap2026readme](sources.md#bubblewrap2026readme), [apple2017sandboxexec](sources.md#apple2017sandboxexec), [anthropic2026environments](sources.md#anthropic2026environments)

### container

**Ordinary container, hardened.** Rank: 7 of 12 (score 58).

- **Isolates:** Files, processes and network, by features of the shared kernel
- **Leaves open:** The kernel is shared, and the daemon runs as root. Every added power, mount or socket opens it further
- **Known ways out:** runc holes through crafted mounts, which AppArmor and SELinux don't stop [sarai2025runc](sources.md#sarai2025runc). An exposed Docker socket gives away the host [docker2026engine](sources.md#docker2026engine), and models find such mistakes reliably [marchand2026quantifying](sources.md#marchand2026quantifying)
- **Cost of use:** Low, since most teams have it. The hardening is yours to do: an ordinary user, no added powers, no new privileges, a read-only file system, no network, limits on processes and memory
- **Pick it when:** You scan or read a repo, with the network off. Not alone for running hostile code
- **Sources:** [docker2026engine](sources.md#docker2026engine), [docker2026seccomp](sources.md#docker2026seccomp), [souppaya2017application](sources.md#souppaya2017application), [sarai2025runc](sources.md#sarai2025runc), [marchand2026quantifying](sources.md#marchand2026quantifying)

### devcontainer

**Dev container.** Rank: 8 of 12 (score 55).

- **Isolates:** The editor's terminal, tools and agent, in a container that the repo describes
- **Leaves open:** **The repo writes the rules.** Its file can run a command on the host before the container exists, mount host folders and ask for more powers [devcontainers2026reference](sources.md#devcontainers2026reference). The project folder is writable from inside
- **Known ways out:** All of those are documented features [mccrindle2021exploiting](sources.md#mccrindle2021exploiting). A malicious project can also take what is inside, the agent's login included [anthropic2026devcontainer](sources.md#anthropic2026devcontainer)
- **Cost of use:** Low once it is written, and the same for a whole team
- **Pick it when:** You work on your own or a trusted repo. For a stranger's repo, use a file of your own and never theirs. shallnotparse flags the risky settings
- **Sources:** [devcontainers2026reference](sources.md#devcontainers2026reference), [mccrindle2021exploiting](sources.md#mccrindle2021exploiting), [anthropic2026devcontainer](sources.md#anthropic2026devcontainer), [microsoft2026trust](sources.md#microsoft2026trust)

### filters

**Filters for system calls and access (seccomp, AppArmor, SELinux, Landlock).** Rank: 9 of 12 (score 49).

- **Isolates:** Nothing on their own. They take rights away from a program that something else has boxed in
- **Leaves open:** Whatever the profile allows. Docker's default blocks about 44 of more than 300 calls [docker2026seccomp](sources.md#docker2026seccomp). Landlock's network rules go by port, not by name [salaun2026landlock](sources.md#salaun2026landlock)
- **Known ways out:** One of the runc holes of 2025 switches AppArmor and SELinux labels off [sarai2025runc](sources.md#sarai2025runc)
- **Cost of use:** None for the defaults. A profile of your own takes work and breaks things
- **Pick it when:** As a second layer. Keep the defaults on, and never start a container with them disabled
- **Sources:** [docker2026seccomp](sources.md#docker2026seccomp), [salaun2026landlock](sources.md#salaun2026landlock), [sarai2025runc](sources.md#sarai2025runc)

### agent-sandbox

**The agent's own sandbox mode.** Rank: 10 of 12 (score 42).

- **Isolates:** Usually only the shell commands that the agent runs: writes outside the project and new network connections
- **Leaves open:** File tools, hooks and tool servers often run outside it. In Claude Code, most files stay readable, credentials included. Its maker says that it is **not a security boundary** [anthropic2026bash](sources.md#anthropic2026bash)
- **Known ways out:** Many: a hook added from inside [anthropic2026hooks](sources.md#anthropic2026hooks), a malformed host name [guan2026second](sources.md#guan2026second), and files that a program outside runs later, in four products [cohen2026week](sources.md#cohen2026week)
- **Cost of use:** None: switch it on
- **Pick it when:** Always, against accidents. Never as the only wall around a stranger's repo
- **Sources:** [anthropic2026bash](sources.md#anthropic2026bash), [openai2026sandbox](sources.md#openai2026sandbox), [anthropic2026hooks](sources.md#anthropic2026hooks), [cohen2026week](sources.md#cohen2026week), [guan2026second](sources.md#guan2026second)

### no-install

**Reading before installing.** Rank: 11 of 12 (score 40).

- **Isolates:** Nothing. It avoids running code: fetch archives as plain files, and leave install scripts off
- **Leaves open:** Code that runs when a package is used, and settings that start on open
- **Known ways out:** A project's own list can allow scripts again [github2026npm](sources.md#github2026npm). Agents install from places that a README names [bagmar2026setup](sources.md#bagmar2026setup)
- **Cost of use:** Little since npm 12, which leaves the scripts out by default. Python source packages can still run code while they are built
- **Pick it when:** Before the first install of anything unknown
- **Sources:** [github2026npm](sources.md#github2026npm), [bagmar2026setup](sources.md#bagmar2026setup), [unit422026chaindrop](sources.md#unit422026chaindrop)

### restricted-mode

**Restricted mode in the editor.** Rank: 12 of 12 (score 38).

- **Isolates:** Nothing. It keeps tasks, debugging, workspace settings and agents switched off until you trust the folder
- **Leaves open:** Extensions that ignore it, and everything after you click Trust
- **Known ways out:** One agent's trust question could be skipped by the repo itself [anthropic2026trust](sources.md#anthropic2026trust) [anthropic2026worktree](sources.md#anthropic2026worktree)
- **Cost of use:** None
- **Pick it when:** To look around in an unknown repo by eye
- **Sources:** [microsoft2026trust](sources.md#microsoft2026trust), [anthropic2026trust](sources.md#anthropic2026trust), [anthropic2026worktree](sources.md#anthropic2026worktree)
