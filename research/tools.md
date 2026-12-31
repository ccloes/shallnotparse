<!-- Made by research.py from the data files. Edit those, then run: python3 -I research/research.py build -->

# Tools and open source projects

28 tools that look for prompt injection in source code, or close to it. The data is in [tools.bib](tools.bib). What a tool checks and misses comes from its own page unless it says that we tested it, and a maker's accuracy figures are reported as the maker's. **shallnotparse is ours, so read its rank with that in mind.**

| Rank | Tool | Maker | Licence | Latest release | Sends code out? | How we checked it |
|---|---|---|---|---|---|---|
| 1 | [Cisco Skill Scanner](#skill-scanner) | Cisco AI Defense | Apache-2.0 | 2.3.4 (2026-12-21) | Not by default | Yes |
| 2 | [shallnotparse](#shallnotparse) | Chad Cloes | Apache-2.0 | None yet (0.1.0 in the repo) | No | Yes |
| 3 | [ctxsentry](#ctxsentry) | EivinDDu | MIT | 0.5.0 (2026-09-08) | No, by its page | No |
| 3 | [ipi-scan](#ipi-scan) | Gabi Nakibly and Zvika Babo | MIT | None | Hidden text goes to OpenAI or Anthropic, unless you use the detect-only option | No |
| 3 | [NVIDIA SkillSpector](#skillspector) | NVIDIA | Apache-2.0 | 2.14.0 (date not found; installed 2026-12-30) | Yes by default: content goes to NVIDIA's AI service | Yes |
| 6 | [GuardDog](#guarddog) | Datadog | Apache-2.0 | 3.2.0 (2026-08-12) | Names of packages to their registries | Yes |
| 6 | [repo-inject-guard](#repo-inject-guard) | zhengqiuyang | MIT | One tag, no date read | Reads issues from GitHub | No |
| 8 | [mirsad](#mirsad) | gqnxx | MIT | 0.1.0 (2026-04-29) | No, by its page | No |
| 8 | [zizmor](#zizmor) | William Woodruff | MIT | 1.34.0 (installed 2026-12-30; date not found) | No, with its offline option | On one workflow with version 1.34.0 |
| 10 | [Ghost-Scan](#ghost-scan) | AnvitDevadiga | MIT | None | No, by its page | No |
| 10 | [PromptWarden](#promptwarden) | Paulo Chastinet | MIT | None (0.1.0 in its README) | No, by its page | No |
| 12 | [agentcheck](#agentcheck) | Dhanush Nehru | MIT | 0.3.0 (2026-11-14) | Its page mentions no network use | No |
| 12 | [CloneGuard](#cloneguard) | prodnull | Apache-2.0 | 0.6.0 (2026-04-09) | Not stated | No |
| 12 | [gh-prompt-scan](#gh-prompt-scan) | panther-0707 | MIT | 0.1.5 (2026-06-13) | Its page mentions no network use | No |
| 15 | [AgentShield](#agentshield) | Affaan Mustafa | MIT | 1.6.0 (2026-09-10) | Not by default | No |
| 15 | [sisakulint](#sisakulint) | sisaku-security | Apache-2.0 | Not shown on the page | Asks GitHub about the versions of actions | No |
| 17 | [agentic-actions-auditor](#agentic-actions-auditor) | Trail of Bits | CC-BY-SA-4.0 | None | Whatever your agent sends to its model | No |
| 18 | [LlamaFirewall](#llamafirewall) | Meta | Not stated on the pages we read | 1.0.3 (2025-05-29) | Downloads models | No |
| 19 | [parry-guard](#parry-guard) | vaporif | MIT | 0.1.8 (2026-10-11) | Downloads models from Hugging Face | No |
| 20 | [Cisco MCP Scanner](#mcp-scanner) | Cisco AI Defense | Apache-2.0 | 4.8.9 (2026-12-15) | Depends on the options: an AI provider, Cisco's service, or file hashes to VirusTotal | No |
| 21 | [Medusa](#medusa) | Pantheon Security | AGPL-3.0-or-later | 2026.7.0 (2026-06-24) | Its secrets scan says no | No |
| 22 | [claude-hooks](#claude-hooks) | Lasso Security | MIT | None | No calls to a service, by its page | No |
| 23 | [code-threat-scan](#code-threat-scan) | Krushi Raj Tula | MIT (code) | None | Its page calls the scan offline | No |
| 23 | [Ramparts](#ramparts) | Javelin | Apache-2.0 | 0.8.10 (2026-10-01) | Contacts the servers it scans | No |
| 25 | [Snyk Agent Scan](#agent-scan) | Snyk | Apache-2.0 (the client) | 0.7.5 (2026-12-22) | Yes | No |
| 26 | [AI-Infra-Guard](#ai-infra-guard) | Tencent Zhuque Lab | Apache-2.0, with attribution terms | 4.6.13 (2026-12-03) | Skill scans go to the AI provider you choose | No |
| 27 | [CodeSafer (cleaner-code)](#cleaner-code) | goldmembrane | MIT or ISC (its page names both) | None | Its page says no, but also names a server for its free quota | No |
| 28 | [ClawCare](#clawcare) | AgentSafety | Apache-2.0 | None shown | Its dashboard says no | No |

### skill-scanner

[Cisco Skill Scanner](https://github.com/cisco-ai-defense/skill-scanner), by Cisco AI Defense.

- **What it is:** Scanner for agent skills, with rules, data flow and an optional AI judge
- **Rank:** 1 of 28 (score 74)
- **Checks:** Injection text, theft of data and malicious code in skills. A lenient mode reads any Markdown in a repo
- **Doesn't check:** Reworded attacks and CI workflows, in our test. Its README says that its rules alone block 7.7% of malicious skills
- **Licence:** Apache-2.0
- **Latest release:** 2.3.4 (2026-12-21)
- **Last activity:** 2026-12-21 (release)
- **Sends code out:** Not by default. The AI judge, VirusTotal and OSV options do. The judge can be a local model
- **How we checked it:** Yes. Version 2.3.4 without AI: 5 of 36 planted attacks, 1 of 28 clean samples flagged
- **Next to shallnotparse:** A second opinion on Markdown with few false alarms. Doesn't read agent hooks or CI
- **Interest:** Cisco sells an AI security service that the tool can call.
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-28

### shallnotparse

[shallnotparse](https://github.com/ccloes/shallnotparse), by Chad Cloes.

- **What it is:** This project: a scanner for a repo before you open it with a coding agent, plus an optional review by several AI models
- **Rank:** 2 of 28 (score 70)
- **Checks:** Agent settings, hooks and tool servers, injection text in any text file, hidden characters, code that runs on open or install, CI workflows with agents, and patterns of malware
- **Doesn't check:** Most reworded attacks, text that arrives at run time, pictures and compiled files, and Git history. It has never been tested by anyone else
- **Licence:** Apache-2.0
- **Latest release:** None yet (0.1.0 in the repo)
- **Last activity:** 2026-12-31
- **Sends code out:** No. The optional AI review does, after asking
- **How we checked it:** Yes. Its predecessor caught 14 of 36 planted attacks and flagged 7 of 28 clean samples (December 30, 2026). The present version has more checks and was not measured again on unseen samples
- **Next to shallnotparse:** This is it
- **Interest:** We make it, so our marks for it are not independent.
- **Checked:** opened 2026-12-31

### ctxsentry

[ctxsentry](https://github.com/EivinDDu/ctxsentry), by EivinDDu.

- **What it is:** Offline scanner for injection in the text of a repo
- **Rank:** 3 of 28 (score 66)
- **Checks:** Overrides, theft of data, hidden and encoded text, tool server settings and file names
- **Doesn't check:** New wording without a known marker, by its own page
- **Licence:** MIT
- **Latest release:** 0.5.0 (2026-09-08)
- **Last activity:** 2026-09-08 (release)
- **Sends code out:** No, by its page
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Very close to ours for text. It also checks file names, which ours doesn't
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-28
- **Remark:** We read its page on PyPI.

### ipi-scan

[ipi-scan](https://github.com/rdwr-gabin/github-ipi-in-the-wild), by Gabi Nakibly and Zvika Babo.

- **What it is:** The research tool behind [nakibly2026who](sources.md#nakibly2026who)
- **Rank:** 3 of 28 (score 66)
- **Checks:** Hidden text in issues, pull requests, comments and READMEs on GitHub
- **Doesn't check:** Visible text, and every other file in a repo
- **Licence:** MIT
- **Latest release:** None
- **Last activity:** Not shown on the page (2 commits)
- **Sends code out:** Hidden text goes to OpenAI or Anthropic, unless you use the detect-only option
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Reads issues and comments, which ours doesn't
- **Interest:** The authors work at Radware, a security company.
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-13

### skillspector

[NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector), by NVIDIA.

- **What it is:** Scanner for agent skills with 71 patterns and an AI analysis
- **Rank:** 3 of 28 (score 66)
- **Checks:** Hooks, tool server settings, hidden text, risky code and known vulnerable dependencies
- **Doesn't check:** Reworded attacks, in our test. Reads at most 1 MB of a file. Its README says that a scan without AI is not a full scan
- **Licence:** Apache-2.0
- **Latest release:** 2.14.0 (date not found; installed 2026-12-30)
- **Last activity:** Not shown on the pages we read
- **Sends code out:** Yes by default: content goes to NVIDIA's AI service. Without AI, package names still go to OSV.dev
- **How we checked it:** Yes. Version 2.14.0 without AI: 15 of 36 planted attacks, 11 of 28 clean samples flagged
- **Next to shallnotparse:** Similar reach, more alarms on ordinary comments. Use it as a second opinion with the AI switched off
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-26

### guarddog

[GuardDog](https://github.com/DataDog/guarddog), by Datadog.

- **What it is:** Finds malicious packages by code patterns and metadata
- **Rank:** 6 of 28 (score 61)
- **Checks:** Malware in npm, PyPI, Go, Rust and Ruby packages, GitHub Actions and VS Code extensions
- **Doesn't check:** Text aimed at AI: 0 of 26 in our test, which is not its purpose
- **Licence:** Apache-2.0
- **Latest release:** 3.2.0 (2026-08-12)
- **Last activity:** 2026-08-12 (release)
- **Sends code out:** Names of packages to their registries. The code is analysed on your machine, in a sandbox without network
- **How we checked it:** Yes. Version 3.2.0: 0 of 26 planted attacks, 0 of 20 clean samples flagged
- **Next to shallnotparse:** Complements ours for dependencies
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-29

### repo-inject-guard

[repo-inject-guard](https://github.com/zhengqiuyang/repo-inject-guard), by zhengqiuyang.

- **What it is:** Scanner for the files and issue text that agents read by themselves
- **Rank:** 6 of 28 (score 61)
- **Checks:** Agent files for six agents, and issues, pull requests and comments, where it weighs who wrote them
- **Doesn't check:** READMEs, code comments, and hooks or tasks that run by themselves are not in its list of files
- **Licence:** MIT
- **Latest release:** One tag, no date read
- **Last activity:** 2026-10-19 (newest commit)
- **Sends code out:** Reads issues from GitHub. Otherwise not stated
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Its verdict before cloning is the same idea as ours. It adds issues, and ours adds settings, code and encodings
- **Checked:** opened 2026-12-31

### mirsad

[mirsad](https://github.com/gqnxx/mirsad), by gqnxx.

- **What it is:** Offline scanner for text in a repo that steers agents
- **Rank:** 8 of 28 (score 60)
- **Checks:** Text that hijacks an agent, hidden instructions, shell commands aimed at agents and risky settings, joined with what they could reach
- **Doesn't check:** Gives no rates. Calls itself no replacement for review
- **Licence:** MIT
- **Latest release:** 0.1.0 (2026-04-29)
- **Last activity:** 2026-04-29 (release)
- **Sends code out:** No, by its page
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Its joining of instruction, capability and effect is an idea for our agent file grading
- **Checked:** opened 2026-12-31
- **Remark:** We read its page on PyPI.

### zizmor

[zizmor](https://docs.zizmor.sh), by William Woodruff.

- **What it is:** Static analysis of GitHub Actions and Dependabot settings
- **Rank:** 8 of 28 (score 60)
- **Checks:** Injection into templates, dangerous triggers, excessive permissions and unpinned actions
- **Doesn't check:** Steps that hand outsiders' text to an agent. We saw no such rule in most of its rule list; the end of the page was not read
- **Licence:** MIT
- **Latest release:** 1.34.0 (installed 2026-12-30; date not found)
- **Last activity:** 2026-11-22 (release 1.33.1)
- **Sends code out:** No, with its offline option
- **How we checked it:** On one workflow with version 1.34.0. It flagged permissions and pinning, not the AI step
- **Next to shallnotparse:** Run both on a repo with workflows
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-30

### ghost-scan

[Ghost-Scan](https://github.com/AnvitDevadiga/Ghost-Scan), by AnvitDevadiga.

- **What it is:** Offline scanner for hidden text and poisoned agent files
- **Rank:** 10 of 28 (score 55)
- **Checks:** 26 rules: invisible characters, look-alike letters, tool poisoning, exfiltration by picture address and hooks
- **Doesn't check:** What a tool server sends later, and new wording
- **Licence:** MIT
- **Latest release:** None
- **Last activity:** Not shown on the page (1 commit)
- **Sends code out:** No, by its page
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Its rule for data leaving through a picture's address is one to compare with ours
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-28

### promptwarden

[PromptWarden](https://github.com/paulochastinet/promptwarden), by Paulo Chastinet.

- **What it is:** Offline scanner for skills, rule files and tool server settings
- **Rank:** 10 of 28 (score 55)
- **Checks:** 30 rules for hidden characters, injection, dangerous commands, theft of data and permissions
- **Doesn't check:** Reworded, split or non-English attacks, by its own list
- **Licence:** MIT
- **Latest release:** None (0.1.0 in its README)
- **Last activity:** 2026-10-02 (newest commit seen)
- **Sends code out:** No, by its page
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** A smaller tool with the same approach
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-27

### agentcheck

[agentcheck](https://github.com/DhanushNehru/agentcheck), by Dhanush Nehru.

- **What it is:** Scanner for agent instruction files and tool server settings
- **Rank:** 12 of 28 (score 54)
- **Checks:** 14 rules for hidden characters, theft of secrets, injection phrases and dangerous commands
- **Doesn't check:** Attacks in plain language, by its own list. Reads no other files
- **Licence:** MIT
- **Latest release:** 0.3.0 (2026-11-14)
- **Last activity:** 2026-11-14 (release)
- **Sends code out:** Its page mentions no network use
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Its maker reports no findings on 270 real rule files; that is a test worth copying
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-18

### cloneguard

[CloneGuard](https://github.com/prodnull/cloneguard), by prodnull.

- **What it is:** Protection for coding agents in four layers, from a repo scan to hooks
- **Rank:** 12 of 28 (score 54)
- **Checks:** 240 patterns and a small local model on repo text, instruction files and tool output, plus installs of packages that don't exist
- **Doesn't check:** Only watches unless you switch blocking on. Cursor and Windsurf are untested, by its own page
- **Licence:** Apache-2.0
- **Latest release:** 0.6.0 (2026-04-09)
- **Last activity:** 2026-04-09 (newest commit in a copy of 2026-10-15)
- **Sends code out:** Not stated. The model runs on your machine
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Same first step as ours, plus hooks. Its maker reports 94.3% F1 for the model; we have not checked that
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-19

### gh-prompt-scan

[gh-prompt-scan](https://github.com/panther-0707/gh-prompt-scan), by panther-0707.

- **What it is:** Linter for GitHub workflows that use AI
- **Rank:** 12 of 28 (score 54)
- **Checks:** Outsiders' text in shell steps, in prompts, and in the model's answer when it reaches a shell
- **Doesn't check:** Secrets under unusual names and complex expressions, by its own list
- **Licence:** MIT
- **Latest release:** 0.1.5 (2026-06-13)
- **Last activity:** 2026-06-13 (release)
- **Sends code out:** Its page mentions no network use
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Its rule on the model's answer reaching a shell is one that ours lacks
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-28
- **Remark:** We read its page on PyPI.

### agentshield

[AgentShield](https://github.com/affaan-m/agentshield), by Affaan Mustafa.

- **What it is:** Audit of a Claude Code setup with a grade
- **Rank:** 15 of 28 (score 52)
- **Checks:** Secrets, permissions, hooks, tool servers and injection in agent files, with 268 rules by its own count
- **Doesn't check:** Its page gives no detection or false alarm rates, and prose in skills is covered less
- **Licence:** MIT
- **Latest release:** 1.6.0 (2026-09-10)
- **Last activity:** 2026-09-10 (release)
- **Sends code out:** Not by default. Options send settings to Anthropic, OrcaRouter or npm
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Overlaps with agent_settings.py
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-09

### sisakulint

[sisakulint](https://github.com/sisaku-security/sisakulint), by sisaku-security.

- **What it is:** Static analysis of GitHub Actions with automatic fixes
- **Rank:** 15 of 28 (score 52)
- **Checks:** Five rules for AI steps: open triggers, too many tools, outsiders' text in the prompt, unsafe sandbox and order of steps
- **Doesn't check:** Text that enters by other parameters. Only workflows are read
- **Licence:** Apache-2.0
- **Latest release:** Not shown on the page
- **Last activity:** Not shown on the page
- **Sends code out:** Asks GitHub about the versions of actions
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Overlaps with ci_agents.py. Worth comparing on the same workflows
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-13

### agentic-actions-auditor

[agentic-actions-auditor](https://trailofbits.com/skills/agentic-actions-auditor/), by Trail of Bits.

- **What it is:** A skill, so text and not a program, with which an agent audits GitHub workflows
- **Rank:** 17 of 28 (score 50)
- **Checks:** Nine ways that outsiders' text reaches Claude, Gemini, Codex or GitHub's AI step in a workflow
- **Doesn't check:** Other CI systems, and anything beyond one level of nested workflows
- **Licence:** CC-BY-SA-4.0
- **Latest release:** None
- **Last activity:** 2026-11-06 (newest commit in a copy of 2026-11-11)
- **Sends code out:** Whatever your agent sends to its model
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Deeper than our ci_agents.py on workflows, but needs a model
- **Checked:** opened 2026-12-31

### llamafirewall

[LlamaFirewall](https://github.com/meta-llama/PurpleLlama/tree/main/LlamaFirewall), by Meta.

- **What it is:** Library of guards for apps that use agents, described in [chennabasappa2025llamafirewall](sources.md#chennabasappa2025llamafirewall)
- **Rank:** 18 of 28 (score 49)
- **Checks:** Text on its way to a model, whether the agent still follows the user, and insecure generated code
- **Doesn't check:** Repos as such, agent settings and hidden files
- **Licence:** Not stated on the pages we read
- **Latest release:** 1.0.3 (2025-05-29)
- **Last activity:** 2025-05-29 (release)
- **Sends code out:** Downloads models. One guard sends the conversation to Together's service
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** A layer for later: it checks what reaches the agent
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-28
- **Remark:** We read its page on PyPI and the paper.

### parry-guard

[parry-guard](https://github.com/vaporif/parry-guard), by vaporif.

- **What it is:** Injection scanner for the hooks of coding agents
- **Rank:** 19 of 28 (score 48)
- **Checks:** Hidden characters, known phrases, secrets, and a local classifier on what the agent reads. Also shell commands that send data out
- **Doesn't check:** Not tested on Windows. Its page warns of bugs and false alarms, and gives no rates
- **Licence:** MIT
- **Latest release:** 0.1.8 (2026-10-11)
- **Last activity:** 2026-10-11 (release)
- **Sends code out:** Downloads models from Hugging Face. Its page describes no sending of content
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Works while the agent runs; ours works before
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-30
- **Remark:** We read its page on PyPI.

### mcp-scanner

[Cisco MCP Scanner](https://github.com/cisco-ai-defense/mcp-scanner), by Cisco AI Defense.

- **What it is:** Scanner for MCP tool servers
- **Rank:** 20 of 28 (score 46)
- **Checks:** Descriptions of tools and prompts, server code, packages and known vulnerabilities
- **Doesn't check:** Agent files and ordinary text in a repo
- **Licence:** Apache-2.0
- **Latest release:** 4.8.9 (2026-12-15)
- **Last activity:** 2026-12-15 (release)
- **Sends code out:** Depends on the options: an AI provider, Cisco's service, or file hashes to VirusTotal
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Covers what a tool server says at run time, which a repo scan can't see
- **Interest:** Cisco sells an AI security service that the tool can call.
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-01

### medusa

[Medusa](https://github.com/Pantheon-Security/medusa), by Pantheon Security.

- **What it is:** Security scanner for AI projects that bundles many analysers
- **Rank:** 21 of 28 (score 45)
- **Checks:** Poisoned editor and agent files, tool servers, secrets and ordinary code flaws. It can clone and scan a remote repo
- **Doesn't check:** Its page lists no blind spots. Figures for its own false alarm filter differ within the page
- **Licence:** AGPL-3.0-or-later
- **Latest release:** 2026.7.0 (2026-06-24)
- **Last activity:** 2026-06-24 (release)
- **Sends code out:** Its secrets scan says no. Not stated for the rest
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Similar aim. A test on our samples would be useful
- **Interest:** The maker plans a paid version.
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-08
- **Remark:** We read its page on PyPI.

### claude-hooks

[claude-hooks](https://github.com/lasso-security/claude-hooks), by Lasso Security.

- **What it is:** Hook for Claude Code that checks what its tools return
- **Rank:** 22 of 28 (score 44)
- **Checks:** More than 50 patterns in files, web pages and command output that the agent reads
- **Doesn't check:** New wording. It warns the agent and doesn't stop it
- **Licence:** MIT
- **Latest release:** None
- **Last activity:** 2026-01-08 (newest commit in a copy of 2026-10-08)
- **Sends code out:** No calls to a service, by its page
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Works while the agent runs; ours works before
- **Interest:** Lasso sells AI security.
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-11

### code-threat-scan

[code-threat-scan](https://github.com/krushiraj/code-threat-scan), by Krushi Raj Tula.

- **What it is:** Offline triage script for an unknown repo, with a hook for agents
- **Rank:** 23 of 28 (score 42)
- **Checks:** Git hooks, editor tasks, install scripts, CI injection, hidden characters, droppers, and text aimed at AI reviewers
- **Doesn't check:** Its page has no section on limits
- **Licence:** MIT (code)
- **Latest release:** None
- **Last activity:** Not shown on the page (2 commits)
- **Sends code out:** Its page calls the scan offline
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Similar list for code that runs by itself; less on agent settings
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-06

### ramparts

[Ramparts](https://github.com/getjavelin/ramparts), by Javelin.

- **What it is:** Scanner for MCP tool servers
- **Rank:** 23 of 28 (score 42)
- **Checks:** Poisoned tool descriptions, command injection and data leaving, with rules and a model
- **Doesn't check:** Reads descriptions and settings only, and calls itself imperfect
- **Licence:** Apache-2.0
- **Latest release:** 0.8.10 (2026-10-01)
- **Last activity:** 2026-10-01 (release)
- **Sends code out:** Contacts the servers it scans. Not stated which AI service it uses
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Covers tool servers, which ours only sees as settings
- **Interest:** Javelin sells AI security.
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-14
- **Remark:** We read its page on docs.rs.

### agent-scan

[Snyk Agent Scan](https://github.com/snyk/agent-scan), by Snyk.

- **What it is:** Finds the agents, skills and tool servers on your machine and checks them. Formerly mcp-scan by Invariant Labs
- **Rank:** 25 of 28 (score 41)
- **Checks:** Injection, handling of secrets and malware in installed skills and tool servers
- **Doesn't check:** Its page doesn't describe scanning a whole repo
- **Licence:** Apache-2.0 (the client)
- **Latest release:** 0.7.5 (2026-12-22)
- **Last activity:** 2026-12-22 (release)
- **Sends code out:** Yes. Names, settings, tool descriptions and skill content go to Snyk, with secrets removed. It can also start the servers it checks
- **How we checked it:** No. It needs a token and sends content out
- **Next to shallnotparse:** Complements ours: it looks at your machine, we look at the repo
- **Interest:** Snyk sells agent security products.
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-27

### ai-infra-guard

[AI-Infra-Guard](https://github.com/Tencent/AI-Infra-Guard), by Tencent Zhuque Lab.

- **What it is:** Red-team platform for AI systems, with a web interface
- **Rank:** 26 of 28 (score 39)
- **Checks:** Skills, MCP servers, known flaws in AI services, and jailbreaks
- **Doesn't check:** Its page doesn't describe a check for injection in an ordinary repo. It has no login of its own and should not face the internet
- **Licence:** Apache-2.0, with attribution terms
- **Latest release:** 4.6.13 (2026-12-03)
- **Last activity:** 2026-12-03 (release)
- **Sends code out:** Skill scans go to the AI provider you choose. Its page doesn't say what else
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Little overlap
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-07

### cleaner-code

[CodeSafer (cleaner-code)](https://github.com/goldmembrane/cleaner-code), by goldmembrane.

- **What it is:** Local tool server that scans code for hidden threats
- **Rank:** 27 of 28 (score 38)
- **Checks:** Invisible and look-alike characters, poisoned rule files, packages with misleading names and disguised payloads
- **Doesn't check:** Its page lists none, and claims no misses on the patterns it covers
- **Licence:** MIT or ISC (its page names both)
- **Latest release:** None
- **Last activity:** Not shown on the page (26 commits)
- **Sends code out:** Its page says no, but also names a server for its free quota
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Overlaps with hidden_text.py
- **Interest:** The maker sells paid plans.
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-11

### clawcare

[ClawCare](https://github.com/AgentSafety/ClawCare), by AgentSafety.

- **What it is:** Scanner for skills and plug-ins, with a guard on shell commands
- **Rank:** 28 of 28 (score 32)
- **Checks:** Command injection, theft of credentials, more rights than needed and injection text
- **Doesn't check:** Application code, READMEs and CI, by its own page
- **Licence:** Apache-2.0
- **Latest release:** None shown
- **Last activity:** Not shown on the page (23 commits)
- **Sends code out:** Its dashboard says no. Not stated for the scanner
- **How we checked it:** No. Read its page only
- **Next to shallnotparse:** Little overlap beyond skills
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-10
