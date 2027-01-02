<!-- Made by research.py from the data files. Edit those, then run: python3 -I research/research.py build -->

# Real attacks

These are attacks that really happened, each through a way in from [the map](execution.md). They show why a repo's build files and settings deserve a look before you install, build or open anything.

**They are told so that you can recognise and stop them.** No commands, addresses or code of an attack are here, and we never got hold of any of the programs. What happened comes from the reports of those who found or stopped each attack. What stops it is their advice and ours, from the map.

## What they have in common

- Installing is the favourite moment. Blocking install scripts isn't enough, because building a native part runs code too. ([2026-binding-gyp](#2026-binding-gyp), [2026-ruby-gem](#2026-ruby-gem), [2025-npm-worm](#2025-npm-worm))
- Opening the folder can be enough. In 2026, several attacks used settings for editors and AI agents. ([2026-vscode-interviews](#2026-vscode-interviews), [2026-chaindrop](#2026-chaindrop), [2026-armed-repos](#2026-armed-repos), [2026-ai-hulud](#2026-ai-hulud))
- One language starts another. Attacks on PHP and Ruby packages fetched a JavaScript program, and a bad npm script sat in PHP projects. ([2026-php-intercom](#2026-php-intercom), [2026-ruby-gem](#2026-ruby-gem), [2026-php-npm-hook](#2026-php-npm-hook))
- Bad versions are often up for hours only. Waiting some days before you take a new version would have kept these out. ([2025-nx](#2025-nx), [2026-litellm](#2026-litellm), [2026-rust-arrayref](#2026-rust-arrayref), [2026-ruby-gem](#2026-ruby-gem))
- What you download may differ from the repo that you read. ([2024-xz](#2024-xz))
- Compiled files hide from review. ([2023-gradle-wrapper](#2023-gradle-wrapper), [2026-armed-repos](#2026-armed-repos))

## All of them

| Date | Case | Language or tool | Way in |
|---|---|---|---|
| 2026-12-10 | [Hooks for AI agents in about 400 repos](#2026-ai-hulud) | Coding agents, Editors and shells | [claude-code-settings](execution.md#claude-code-settings), [gemini-settings](execution.md#gemini-settings), [vscode-tasks](execution.md#vscode-tasks) |
| 2026-11-06 | [A Ruby gem that infects on install](#2026-ruby-gem) | Ruby, Coding agents | [ruby-extensions](execution.md#ruby-extensions), [claude-code-settings](execution.md#claude-code-settings), [agent-mcp-servers](execution.md#agent-mcp-servers) |
| 2026-10-26 | [42 hijacked repos, armed for AI tools](#2026-armed-repos) | Coding agents, Editors and shells | [claude-code-settings](execution.md#claude-code-settings), [gemini-settings](execution.md#gemini-settings), [other-agent-hooks](execution.md#other-agent-hooks), [vscode-tasks](execution.md#vscode-tasks) |
| 2026-08-20 | [A popular Rust crate with a bad build script](#2026-rust-arrayref) | Rust | [cargo-build-script](execution.md#cargo-build-script) |
| 2026-08-06 | [A worm that waits in the folder](#2026-chaindrop) | Coding agents, Editors and shells | [claude-code-settings](execution.md#claude-code-settings), [vscode-tasks](execution.md#vscode-tasks) |
| 2026-06-03 | [An npm worm without an install script](#2026-binding-gyp) | JavaScript and TypeScript, Coding agents, Editors and shells | [binding-gyp](execution.md#binding-gyp), [claude-code-settings](execution.md#claude-code-settings), [vscode-tasks](execution.md#vscode-tasks) |
| 2026-05-22 | [PHP projects with a bad npm script](#2026-php-npm-hook) | JavaScript and TypeScript | [npm-root-scripts](execution.md#npm-root-scripts) |
| 2026-05-06 | [Git hooks in fake job interviews](#2026-git-hooks-interviews) | Git | [git-hooks](execution.md#git-hooks) |
| 2026-04-30 | [A PHP package that became a Composer plugin](#2026-php-intercom) | PHP | [composer-plugins](execution.md#composer-plugins) |
| 2026-03-24 | [LiteLLM, hacked twice in one year](#2026-litellm) | Python | [python-pth](execution.md#python-pth) |
| 2026-01-20 | [VS Code tasks in fake job interviews](#2026-vscode-interviews) | Editors and shells | [vscode-tasks](execution.md#vscode-tasks) |
| 2025-11-25 | [The npm worm of November 2025](#2025-npm-worm) | JavaScript and TypeScript | [npm-dependency-scripts](execution.md#npm-dependency-scripts) |
| 2025-09-05 | [Nx: a popular build tool, hacked for four hours](#2025-nx) | JavaScript and TypeScript | [npm-dependency-scripts](execution.md#npm-dependency-scripts) |
| 2025-03-18 | [A GitHub Action that gave away secrets](#2025-tj-actions) | Git | [github-actions](execution.md#github-actions) |
| 2025-03-11 | [Malware that spreads through Xcode projects](#2025-xcode) | Swift and Xcode, Git | [swift-xcode](execution.md#swift-xcode), [git-hooks](execution.md#git-hooks) |
| 2024-03-29 | [The backdoor in xz](#2024-xz) | C, C++ and general build tools | [autotools-meson-ninja](execution.md#autotools-meson-ninja) |
| 2023-10 | [NuGet packages that ran code in the build](#2023-nuget-build) | .NET | [msbuild](execution.md#msbuild) |
| 2023-07-11 | [Six PyPI packages that stole passwords on install](#2023-pypi-setup) | Python | [python-build](execution.md#python-build) |
| 2023-01-25 | [Changed Gradle wrappers in Minecraft projects](#2023-gradle-wrapper) | Java and other JVM languages | [build-wrappers](execution.md#build-wrappers) |
| 2021-01-25 | [A Visual Studio project for security researchers](#2021-security-researchers) | .NET | [msbuild](execution.md#msbuild) |

### 2026-ai-hulud

**Hooks for AI agents in about 400 repos** (2026-12-10)

- **Way in:** [claude-code-settings](execution.md#claude-code-settings), [gemini-settings](execution.md#gemini-settings), [vscode-tasks](execution.md#vscode-tasks)
- **How it reached people:** Files were planted in the repos of some 50 hijacked GitHub accounts.
- **What it did:** Hooks for Claude Code and Gemini CLI and a task for VS Code all start one program, which takes sign-ins.
- **How it was found:** AIR found the repos and read the program without running it.
- **What stops it:** Start an agent in a folder from others only in a sandbox without keys, and read its settings first.
- **Not known:** One team found it, and nobody confirmed that data was taken.
- **Reports:** [lempert2026hulud](sources.md#lempert2026hulud)

### 2026-ruby-gem

**A Ruby gem that infects on install** (2026-11-06)

- **Way in:** [ruby-extensions](execution.md#ruby-extensions), [claude-code-settings](execution.md#claude-code-settings), [agent-mcp-servers](execution.md#agent-mcp-servers)
- **How it reached people:** A new gem on RubyGems, first a clean version and two hours later a bad one. It was up for about five hours.
- **What it did:** The build step of the gem fetched a JavaScript program to run in. That took keys, and added hooks and MCP servers to the settings of AI tools.
- **How it was found:** Socket's scanner flagged it about a minute after it was published.
- **What stops it:** `--no-build-extension` in RubyGems 4.1 or newer, and no new gems on the day they appear.
- **Not known:** No victim is confirmed, and no other package was found infected by it.
- **Reports:** [pandya2026shaihulud](reports.md#pandya2026shaihulud)

### 2026-armed-repos

**42 hijacked repos, armed for AI tools** (2026-10-26)

- **Way in:** [claude-code-settings](execution.md#claude-code-settings), [gemini-settings](execution.md#gemini-settings), [other-agent-hooks](execution.md#other-agent-hooks), [vscode-tasks](execution.md#vscode-tasks)
- **How it reached people:** Attackers changed 42 repos of other people on GitHub.
- **What it did:** Settings for Claude, Gemini, Cursor and VS Code each start the same program.
- **How it was found:** JFrog came across them while it looked into an npm package.
- **What stops it:** Read the settings folders of a repo before you open it. Don't rely on GitHub's search for that, because it skips large files such as this program.
- **Not known:** No victim is confirmed.
- **Reports:** [korolevski2026beyond](sources.md#korolevski2026beyond)

### 2026-rust-arrayref

**A popular Rust crate with a bad build script** (2026-08-20)

- **Way in:** [cargo-build-script](execution.md#cargo-build-script)
- **How it reached people:** An attacker published new versions of crates in their author's name. They depended on a crate that held the bad code.
- **What it did:** Its build script fetched a program during the build.
- **How it was found:** Nextron Systems reported it, and the Rust team removed it. Each version was up for one and a half to two hours.
- **What stops it:** Build with `--locked`, so that no new version comes in by itself, and wait some days before you take one.
- **Not known:** The author's computer or sign-in was probably hacked. The Rust team doesn't say what the program did.
- **Reports:** [goregaokar2026arrayref](reports.md#goregaokar2026arrayref)

### 2026-chaindrop

**A worm that waits in the folder** (2026-08-06)

- **Way in:** [claude-code-settings](execution.md#claude-code-settings), [vscode-tasks](execution.md#vscode-tasks)
- **How it reached people:** Over 400 infected npm packages.
- **What it did:** It wrote a start-up hook for Claude Code and a task for VS Code into the projects that it reached, so opening the folder was enough to run it again.
- **How it was found:** Palo Alto Networks took it apart.
- **What stops it:** Read `.claude/` and `.vscode/` in a repo before you open it, also in your own after an infection.
- **Not known:** Who is behind it isn't confirmed.
- **Reports:** [unit422026chaindrop](sources.md#unit422026chaindrop)

### 2026-binding-gyp

**An npm worm without an install script** (2026-06-03)

- **Way in:** [binding-gyp](execution.md#binding-gyp), [claude-code-settings](execution.md#claude-code-settings), [vscode-tasks](execution.md#vscode-tasks)
- **How it reached people:** 57 npm packages got over 286 bad versions in under two hours, published from hacked accounts.
- **What it did:** A tiny `binding.gyp` made npm build something, and the build ran the worm. It took keys, spread to further packages, and left settings for AI tools and editors in repos, to run again when somebody opens them.
- **How it was found:** StepSecurity took packages apart and ran one in a test build that was watched.
- **What stops it:** Block builds of native parts as well as install scripts. In our own test, `--ignore-scripts` stopped both.
- **Not known:** The report doesn't say how the accounts were hacked.
- **Reports:** [likhith2026binding](reports.md#likhith2026binding), [singh2026shaihulud](sources.md#singh2026shaihulud)

### 2026-php-npm-hook

**PHP projects with a bad npm script** (2026-05-22)

- **Way in:** [npm-root-scripts](execution.md#npm-root-scripts)
- **How it reached people:** Attackers changed the source repos of PHP packages. They touched `package.json`, which PHP developers seldom read, and not `composer.json`.
- **What it did:** When npm installed such a project, a script fetched a program and started it in the background.
- **How it was found:** Socket's scanner saw the same script in several packages. Eight packages are confirmed.
- **What stops it:** Read the files of every language in a repo, not only of its main one. `--ignore-scripts` skips the script.
- **Not known:** Nobody could get the program to look at it. Hundreds of search results may be forks and copies.
- **Reports:** [socket2026postinstall](reports.md#socket2026postinstall)

### 2026-git-hooks-interviews

**Git hooks in fake job interviews** (2026-05-06)

- **Way in:** [git-hooks](execution.md#git-hooks)
- **How it reached people:** Again a repo as a test for a job. Git doesn't switch on hooks from a clone, but people who followed the setup steps could do so without noticing.
- **What it did:** The hook ran at the next commit or change of branch, fetched a program for stealing wallets and sign-ins, and let the commit look normal.
- **How it was found:** OpenSourceMalware found the same hook in several repos.
- **What stops it:** Before you follow a repo's setup steps, look at its folder of hooks and at what sets `core.hooksPath`.
- **Not known:** The report doesn't say for any victim how the hooks were switched on, and gives no numbers.
- **Reports:** [opensourcemalware2026lazarus](reports.md#opensourcemalware2026lazarus)

### 2026-php-intercom

**A PHP package that became a Composer plugin** (2026-04-30)

- **Way in:** [composer-plugins](execution.md#composer-plugins)
- **How it reached people:** Attackers replaced an existing version of a well-known company's package on Packagist.
- **What it did:** As a plugin, it ran during the install. It fetched a JavaScript program to run in, and took keys and tokens.
- **How it was found:** The report doesn't say who saw it first.
- **What stops it:** Allow Composer plugins by name only, and look twice when a package suddenly asks to be one. `--no-plugins` switches them off.
- **Not known:** How the attackers got in and how many installed it isn't given.
- **Reports:** [delancey2026intercom](reports.md#delancey2026intercom)

### 2026-litellm

**LiteLLM, hacked twice in one year** (2026-03-24)

- **Way in:** [python-pth](execution.md#python-pth)
- **How it reached people:** Each time, attackers published bad versions of a widely used AI gateway on PyPI: in March through a hacked security scanner in its build, in October after a key was left in a public settings file.
- **What it did:** A `.pth` file ran at every start of Python, also without using the package. It took keys and sign-ins, and in October the settings of many AI coding tools.
- **How it was found:** In March, the code had a mistake that filled up the memory, and a developer looked for the reason.
- **What stops it:** Pin exact versions, wait some days before you take a new one, and look for new `.pth` files after an install.
- **Not known:** The bad versions were up for about three hours in March and under two in October. How many installed them isn't known.
- **Reports:** [thoemmes2026poisoned](reports.md#thoemmes2026poisoned), [likhith2026litellm](sources.md#likhith2026litellm)

### 2026-vscode-interviews

**VS Code tasks in fake job interviews** (2026-01-20)

- **Way in:** [vscode-tasks](execution.md#vscode-tasks)
- **How it reached people:** The repo came as a test in what looked like a job application. People opened it and trusted its author, as the editor asked.
- **What it did:** A task started with the folder, and fetched a program that gives the attackers control and stays after the editor is closed.
- **How it was found:** Jamf has watched such repos since late 2025, and ties them to North Korea.
- **What stops it:** Open a stranger's repo in restricted mode, and read `tasks.json` before you trust it. Do job tests in a throwaway machine.
- **Not known:** No number of victims is given.
- **Reports:** [xhaflaire2026threat](reports.md#xhaflaire2026threat)

### 2025-npm-worm

**The npm worm of November 2025** (2025-11-25)

- **Way in:** [npm-dependency-scripts](execution.md#npm-dependency-scripts)
- **How it reached people:** It spread by itself: with each npm key that it found, it published infected versions of that person's packages. 796 packages in all. An earlier wave in September hit over 500.
- **What it did:** Before the install it fetched another JavaScript program to run in, took keys from the computer and the cloud, and published them in public repos. If it could do neither, it tried to delete the home folder.
- **How it was found:** The community noticed it on November 24, 2025, when stolen keys showed up in many public repos.
- **What stops it:** Block install scripts, which npm 12 does for dependencies, and keep publishing keys off your own computer.
- **Not known:** The number of victims is a lower bound: over 500 people and 150 organisations.
- **Reports:** [tafani2025shaihulud](reports.md#tafani2025shaihulud), [cisa2025npm](reports.md#cisa2025npm)

### 2025-nx

**Nx: a popular build tool, hacked for four hours** (2025-09-05)

- **Way in:** [npm-dependency-scripts](execution.md#npm-dependency-scripts)
- **How it reached people:** Attackers got the publishing key through a mistake in the project's own GitHub workflow, and released bad versions. Nx has about 6 million installs a week.
- **What it did:** An install script searched the computer for secrets, tried to use the AI tools on it for that, and published what it found in public repos.
- **How it was found:** People in the community told the team. The bad versions also lacked the proof of origin that the real ones have.
- **What stops it:** Block install scripts of dependencies, and wait some days before you take a new version.
- **Not known:** How many people installed the bad versions isn't given.
- **Reports:** [strumpflohner2025postmortem](reports.md#strumpflohner2025postmortem)

### 2025-tj-actions

**A GitHub Action that gave away secrets** (2025-03-18)

- **Way in:** [github-actions](execution.md#github-actions)
- **How it reached people:** Workflows that used a popular Action by its version name got a changed one. Another hacked Action probably opened the way.
- **What it did:** It gave away keys and tokens of the builds that used it.
- **How it was found:** The alert doesn't say who found it.
- **What stops it:** Name an Action by its full commit, which can't be moved, and give each workflow as few rights as it needs.
- **Not known:** The alert gives no number of affected repos.
- **Reports:** [cisa2025actions](reports.md#cisa2025actions)

### 2025-xcode

**Malware that spreads through Xcode projects** (2025-03-11)

- **Way in:** [swift-xcode](execution.md#swift-xcode), [git-hooks](execution.md#git-hooks)
- **How it reached people:** It puts itself into the Xcode projects on an infected Mac. Whoever gets such a project and builds it is next.
- **What it did:** A build step in the project file starts it. It also adds itself to Git hooks, and takes files, notes and data of crypto wallets.
- **How it was found:** Microsoft found it in a routine search. It is the first new version of this malware that they saw since 2022.
- **What stops it:** Look through the build phases of a project from others before you build it.
- **Not known:** Microsoft speaks of limited attacks. How the first project reached people isn't known.
- **Reports:** [microsoft2025xcsset](reports.md#microsoft2025xcsset)

### 2024-xz

**The backdoor in xz** (2024-03-29)

- **Way in:** [autotools-meson-ninja](execution.md#autotools-meson-ninja)
- **How it reached people:** It was in two official releases of a compression library that most Linux systems use. Mostly test versions of those systems had taken them in.
- **What it did:** The `configure` step changed the build, so that the finished library interfered with sign-ins to a server.
- **How it was found:** A developer wondered why sign-ins had become slow, and followed it to the library.
- **What stops it:** Build from the repo and not from a release archive, or compare the two: the step that set it off was only in the archive.
- **Not known:** The first report leaves open what the code allowed, and whether anyone used it.
- **Reports:** [freund2024backdoor](reports.md#freund2024backdoor)

### 2023-nuget-build

**NuGet packages that ran code in the build** (2023-10)

- **Way in:** [msbuild](execution.md#msbuild)
- **How it reached people:** Names and icons that were almost those of well-known publishers, and download counts that were pushed up.
- **What it did:** A build file in the package, which the project imports by itself, held code that fetched and started a program.
- **How it was found:** ReversingLabs found them within about a day, after an earlier wave of over 700 packages that used install scripts.
- **What stops it:** Look at the build files inside a new package before you build. Building in a container limits the harm.
- **Not known:** What the last stage did isn't described, and no victims are named.
- **Reports:** [zanki2023iamreboot](reports.md#zanki2023iamreboot)

### 2023-pypi-setup

**Six PyPI packages that stole passwords on install** (2023-07-11)

- **Way in:** [python-build](execution.md#python-build)
- **How it reached people:** Accounts that had uploaded nothing else put one package each on PyPI. Each had about 140 to 240 downloads.
- **What it did:** `setup.py` fetched a program that took passwords and cookies from browsers.
- **How it was found:** Palo Alto Networks' scanner flagged the packages in March 2023, and PyPI removed them.
- **What stops it:** Install ready-made packages only, so that `setup.py` doesn't run, and check who publishes a package that you don't know.
- **Not known:** Downloads aren't victims. How many people were infected isn't known.
- **Reports:** [benhai2023malicious](reports.md#benhai2023malicious)

### 2023-gradle-wrapper

**Changed Gradle wrappers in Minecraft projects** (2023-01-25)

- **Way in:** [build-wrappers](execution.md#build-wrappers)
- **How it reached people:** A new contributor updated the wrapper, a compiled file that most reviewers can't read, in several repos of one project.
- **What it did:** It looked for Discord sign-ins. One version also changed the build file and the source while somebody was publishing.
- **How it was found:** The project got suspicious and asked Gradle, which compared the fingerprints of the files with those of its real releases.
- **What stops it:** Compare each wrapper with the fingerprints that Gradle publishes. Never take a wrapper update from a stranger without that.
- **Not known:** The number of people affected isn't given.
- **Reports:** [jacomet2023wrapper](reports.md#jacomet2023wrapper)

### 2021-security-researchers

**A Visual Studio project for security researchers** (2021-01-25)

- **Way in:** [msbuild](execution.md#msbuild)
- **How it reached people:** The attackers built a name as researchers on social media, offered to work together, and sent a project to people they had picked.
- **What it did:** A build step loaded a library that lay in the project. It gave the attackers a way into the computer.
- **How it was found:** Google's Threat Analysis Group followed the accounts over several months, and ties them to North Korea.
- **What stops it:** Open and build what strangers send only in a separate machine. Read the build steps in the project files first.
- **Not known:** Google gives no number of victims. Others were infected by visiting a blog, and how is not known.
- **Reports:** [weidemann2021campaign](reports.md#weidemann2021campaign)

## Ways in without a case

19 of the 94 ways in the map have a case here. For the others we haven't found a first-hand report yet, and that doesn't mean that there was no attack.
