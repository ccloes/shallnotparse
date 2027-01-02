<!-- Made by research.py from the data files. Edit those, then run: python3 -I research/research.py build -->

# Reports

19 first-hand reports behind [the real attacks](cases.md), by those who found or stopped them. Others are in [sources.md](sources.md), because they also bear on AI agents. The data is in [reports.bib](reports.bib). They are not ranked.

**These pages describe attacks in more detail than we do.** Read them, and run nothing that they show.

### weidemann2021campaign

Adam Weidemann. ["New campaign targeting security researchers"](https://blog.google/threat-analysis-group/new-campaign-targeting-security-researchers/).

- **Kind:** Vendor report. Google runs the accounts and services that were used.
- **Used for:** [2021-security-researchers](cases.md#2021-security-researchers)
- **Date on the page:** 2021-01-25
- **Checked:** opened 2027-01-02, from a copy saved on 2026-12-22, read in full

### jacomet2023wrapper

Louis Jacomet. ["Gradle Wrapper Attack Report"](https://blog.gradle.org/wrapper-attack-report).

- **Kind:** Maintainers' documentation
- **Used for:** [2023-gradle-wrapper](cases.md#2023-gradle-wrapper)
- **Date on the page:** 2023-01-25
- **Checked:** opened 2027-01-02, read in full
- **Remark:** Read from a saved copy of unknown age.

### benhai2023malicious

Shaul Ben Hai. ["Six Malicious Python Packages in the PyPI Targeting Windows Users"](https://unit42.paloaltonetworks.com/malicious-packages-in-pypi/).

- **Kind:** Vendor report. Palo Alto Networks sells protection against malware.
- **Used for:** [2023-pypi-setup](cases.md#2023-pypi-setup)
- **Date on the page:** 2023-07-11
- **Checked:** opened 2027-01-02, from a copy saved on 2026-11-28, read in full

### zanki2023iamreboot

Karlo Zanki. ["IAmReboot: Malicious NuGet packages exploit loophole in MSBuild integrations"](https://www.reversinglabs.com/blog/iamreboot-malicious-nuget-packages-exploit-msbuild-loophole).

- **Kind:** Vendor report. ReversingLabs sells scans of packages.
- **Used for:** [2023-nuget-build](cases.md#2023-nuget-build)
- **Checked:** opened 2027-01-02, read in full
- **Remark:** The page shows no date. It speaks of packages from October 2023. Read from a saved copy of unknown age.

### freund2024backdoor

Andres Freund. ["backdoor in upstream xz/liblzma leading to ssh server compromise"](https://openwall.com/lists/oss-security/2024/03/29/4).

- **Kind:** Independent report or blog
- **Used for:** [2024-xz](cases.md#2024-xz)
- **Date on the page:** 2024-03-29
- **Checked:** opened 2027-01-02, from a copy saved on 2027-01-01, read in full
- **Remark:** The first report, written while the code was still being studied.

### cisa2025actions

CISA. ["Supply Chain Compromise of Third-Party tj-actions/changed-files (CVE-2025-30066) and reviewdog/action-setup (CVE-2025-30154)"](https://www.cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-github-action-cve-2025-30066).

- **Kind:** Guidance or standard
- **Used for:** [2025-tj-actions](cases.md#2025-tj-actions)
- **Date on the page:** 2025-03-18
- **Checked:** opened 2027-01-02, read in full
- **Remark:** Updated on March 26, 2025. Read from a saved copy of unknown age.

### strumpflohner2025postmortem

Juri Strumpflohner. ["S1ngularity - What Happened, How We Responded, What We Learned"](https://nx.dev/blog/s1ngularity-postmortem).

- **Kind:** Maintainers' documentation
- **Used for:** [2025-nx](cases.md#2025-nx)
- **Date on the page:** 2025-09-05
- **Checked:** opened 2027-01-02, from a copy saved on 2027-01-01, read in full

### cisa2025npm

CISA. ["Widespread Supply Chain Compromise Impacting npm Ecosystem"](https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem).

- **Kind:** Guidance or standard
- **Used for:** [2025-npm-worm](cases.md#2025-npm-worm)
- **Date on the page:** 2025-09-23
- **Checked:** opened 2027-01-02, read in full
- **Remark:** Doesn't say which file started the worm. Read from a saved copy of unknown age.

### tafani2025shaihulud

Christophe Tafani-Dereeper and Sebastian Obregoso. ["The Shai-Hulud 2.0 npm worm: analysis, and what you need to know"](https://securitylabs.datadoghq.com/articles/shai-hulud-2.0-npm-worm/).

- **Kind:** Vendor report. Datadog sells security monitoring.
- **Used for:** [2025-npm-worm](cases.md#2025-npm-worm)
- **Date on the page:** 2025-11-25
- **Checked:** opened 2027-01-02, from a copy saved on 2027-01-01, read in full
- **Remark:** Updated on December 4, 2025.

### microsoft2025xcsset

Microsoft Threat Intelligence. ["New XCSSET malware adds new obfuscation, persistence techniques to infect Xcode projects"](https://www.microsoft.com/en-us/security/blog/2025/03/11/new-xcsset-malware-adds-new-obfuscation-persistence-techniques-to-infect-xcode-projects/).

- **Kind:** Vendor report. Microsoft sells protection against malware.
- **Used for:** [2025-xcode](cases.md#2025-xcode)
- **Date on the page:** 2025-03-11
- **Checked:** opened 2027-01-02, from a copy saved on 2026-12-29, read in full

### xhaflaire2026threat

Thijs Xhaflaire. ["Threat Actors Expand Abuse of Microsoft Visual Studio Code"](https://www.jamf.com/blog/threat-actors-expand-abuse-of-visual-studio-code/).

- **Kind:** Vendor report. Jamf sells protection for Macs.
- **Used for:** [2026-vscode-interviews](cases.md#2026-vscode-interviews)
- **Date on the page:** 2026-01-20
- **Checked:** opened 2027-01-02, from a copy saved on 2027-01-01, read in full

### thoemmes2026poisoned

Stephen Thoemmes. ["How a Poisoned Security Scanner Became the Key to Backdooring LiteLLM"](https://snyk.io/articles/poisoned-security-scanner-backdooring-litellm).

- **Kind:** Vendor report. Snyk sells scans of dependencies.
- **Used for:** [2026-litellm](cases.md#2026-litellm)
- **Date on the page:** 2026-03-24
- **Checked:** opened 2027-01-02, read in full
- **Remark:** Tells what Callum McMahon of FutureSearch found. Read from a saved copy of unknown age.

### delancey2026intercom

Jayson DeLancey. ["Malicious Intercom PHP Package Spreads Mini Shai-Hulud Attack to Packagist via Composer Plugin"](https://semgrep.dev/blog/2026/malicious-intercom-php-package-spreads-mini-shai-hulud-attack-to-packagist-via-composer-plugin).

- **Kind:** Vendor report. Semgrep sells scans of code and dependencies.
- **Used for:** [2026-php-intercom](cases.md#2026-php-intercom)
- **Date on the page:** 2026-04-30
- **Checked:** opened 2027-01-02, read in full
- **Remark:** Read from a saved copy of unknown age.

### opensourcemalware2026lazarus

OpenSourceMalware. ["Lazarus Group Using Git Hooks To Hide Malware"](https://opensourcemalware.com/blog/lazarus-group-uses-git-hooks-to-hide-malware).

- **Kind:** Independent report or blog
- **Used for:** [2026-git-hooks-interviews](cases.md#2026-git-hooks-interviews)
- **Date on the page:** 2026-05-06
- **Checked:** opened 2027-01-02, read in full
- **Remark:** Read from a saved copy of unknown age.

### socket2026postinstall

Socket Research Team. ["Malicious Postinstall Hook Found Across 700+ GitHub Repositories, Including Packagist and Node.js Projects"](https://www.socket.dev/blog/malicious-postinstall-hook-found-across-700-github-repos).

- **Kind:** Vendor report. Socket sells scans of packages.
- **Used for:** [2026-php-npm-hook](cases.md#2026-php-npm-hook)
- **Date on the page:** 2026-05-22
- **Checked:** opened 2027-01-02, from a copy saved on 2026-10-26, read in full
- **Remark:** The 700 in the title are search results. Eight packages are confirmed.

### likhith2026binding

Sai Likhith. ["Miasma npm Supply Chain Attack: Self-Spreading Worm via Phantom Gyp"](https://www.stepsecurity.io/blog/binding-gyp-npm-supply-chain-attack-spreads-like-worm).

- **Kind:** Vendor report. StepSecurity sells protection for builds.
- **Used for:** [2026-binding-gyp](cases.md#2026-binding-gyp)
- **Date on the page:** 2026-06-03
- **Checked:** opened 2027-01-02, from a copy saved on 2027-01-01, read in full

### goregaokar2026arrayref

Manish Goregaokar. ["Supply chain attack on arrayref"](https://blog.rust-lang.org/2026/08/20/supply-chain-attack-on-arrayref/).

- **Kind:** Maintainers' documentation
- **Used for:** [2026-rust-arrayref](cases.md#2026-rust-arrayref)
- **Date on the page:** 2026-08-20
- **Checked:** opened 2027-01-02, from a copy saved on 2027-01-01, read in full

### schwartz2026gem

Hunter Schwartz. ["Even gem list can run someone else's code"](https://www.aikido.dev/blog/gem-list-runs-someone-elses-code).

- **Kind:** Vendor report. Aikido sells scans of code and packages.
- **Used for:** [rubygems-plugin](execution.md#rubygems-plugin)
- **Date on the page:** 2026-11-05
- **Checked:** opened 2027-01-02, read in full
- **Remark:** Updated on November 24, 2026.

### pandya2026shaihulud

Kush Pandya. ["Shai-Hulud Descendant Surfaces in Malicious Ruby Gem That Steals Credentials and Poisons AI Tools"](https://socket.dev/blog/shai-hulud-descendant-malicious-ruby-gem).

- **Kind:** Vendor report. Socket sells scans of packages.
- **Used for:** [2026-ruby-gem](cases.md#2026-ruby-gem)
- **Date on the page:** 2026-11-06
- **Checked:** opened 2027-01-02, read in full
- **Remark:** Updated on November 9, 2026. Read from a saved copy of unknown age.
