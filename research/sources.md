<!-- Made by research.py from the data files. Edit those, then run: python3 -I research/research.py build -->

# Sources cited

119 sources, checked at their own pages. The data is in [sources.bib](sources.bib), which citation tools read. [README.md](README.md) says how to cite and add one, and [rankings.md](rankings.md) how they are ranked.

| Kind | Sources |
|---|---|
| Peer reviewed | 12 |
| Workshop paper | 6 |
| Preprint, not peer reviewed | 34 |
| Guidance or standard | 5 |
| Security advisory | 8 |
| Vendor report | 20 |
| Independent report or blog | 9 |
| Maintainers' documentation | 23 |
| News | 2 |

## Foundations of prompt injection

### willison2022prompt

Simon Willison. ["Prompt injection attacks against GPT-3"](https://simonwillison.net/2022/Sep/12/prompt-injection/). Simon Willison's Weblog, 2022-09-12.

- **Kind:** Independent report or blog
- **Rank:** 90 of 97 (score 51)
- **Shows:** Gives the attack its name. Apps that paste untrusted text into a prompt can be steered by that text, much like SQL injection, but no escaping method is known. Credits Riley Goodside with the discovery.
- **Limits:** A blog post with examples on one model, not a study.
- **Used here:** Background: where the term comes from
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-30, read in full

### perez2022ignore

Fábio Perez and Ian Ribeiro. ["Ignore Previous Prompt: Attack Techniques For Language Models"](https://arxiv.org/abs/2211.09527). ML Safety Workshop, NeurIPS 2022, arXiv:2211.09527v1, 2022-11-17.

- **Kind:** Workshop paper
- **Rank:** 90 of 97 (score 51)
- **Shows:** Defines two goals of the attack, taking over the task and leaking the prompt, and offers PromptInject, a framework to build attacks from parts. Simple handwritten inputs were enough to misalign GPT-3.
- **Limits:** One model family. We read only the abstract page, so sizes and rates are left out.
- **Used here:** Background: an early academic treatment
- **Code or data:** <https://github.com/agencyenterprise/PromptInject>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-05, **only the abstract or summary page was read**
- **Remark:** The venue comes from the comment on the arXiv page. The page prints no affiliations.

### greshake2023not

Kai Greshake, Sahar Abdelnabi, Shailesh Mishra, Christoph Endres, Thorsten Holz and Mario Fritz. ["Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection"](https://arxiv.org/abs/2302.12173). ACM Workshop on Artificial Intelligence and Security (AISec), arXiv:2302.12173v2, 2023-11-30.

- **Kind:** Workshop paper
- **Rank:** 37 of 97 (score 75)
- **Shows:** Shows that the attacker need not talk to the model: text in a page, a mail or a code comment is enough. Demonstrates theft, spreading and remote control on test apps, Bing Chat and GitHub Copilot. Text hidden in the comments of a loaded package steered code completion.
- **Limits:** Demonstrations without success rates. The completion attack depended on context and weakened in larger projects.
- **Used here:** Background: indirect injection, the class that this scanner looks for
- **Code or data:** <https://github.com/greshake/llm-security>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-07, read except for the last part, which was not reached
- **Remark:** Venue and date come from CISPA's publication page. The ACM page could not be opened, so its DOI and page numbers are left out.

### liu2023prompt

Yi Liu, Gelei Deng, Yuekang Li, Kailong Wang, Zihao Wang, Xiaofeng Wang, Tianwei Zhang, Yepang Liu, Haoyu Wang, Yan Zheng, Leo Yu Zhang and Yang Liu. ["Prompt Injection attack against LLM-integrated Applications"](https://arxiv.org/abs/2306.05499). arXiv:2306.05499v3, 2023-06-08.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 83 of 97 (score 59)
- **Shows:** HOUYI, a black-box attack built from a frame, a separator and a payload, worked on 31 of 36 commercial apps. Ten vendors confirmed the findings.
- **Limits:** Leaked prompts could not be verified from outside, and apps have changed since. Version 3 is from December 2025.
- **Used here:** Background
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-07, read in full

### liu2024formalizing

Yupei Liu, Yuqi Jia, Runpeng Geng, Jinyuan Jia and Neil Zhenqiang Gong. ["Formalizing and Benchmarking Prompt Injection Attacks and Defenses"](https://www.usenix.org/conference/usenixsecurity24/presentation/liu-yupei). 33rd USENIX Security Symposium (USENIX Security 24), pp. 1831–1847, USENIX Association, arXiv:2310.12815v5, 2024-08.

- **Kind:** Peer reviewed
- **Rank:** 22 of 97 (score 81)
- **Shows:** A common framework for attacks, with 5 attacks and 10 defences measured on 10 models and 7 tasks. Combining tricks worked best (success 0.62 on average). No defence that tries to prevent the attack was enough, and detectors either missed attacks or flagged clean text.
- **Limits:** Handwritten attacks, not optimised ones. No agents and no code.
- **Used here:** Background: vocabulary and measures
- **Code or data:** <https://github.com/liu00222/Open-Prompt-Injection>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-22, read except for the last part, which was not reached

### yi2025benchmarking

Jingwei Yi, Yueqi Xie, Bin Zhu, Emre Kiciman, Guangzhong Sun, Xing Xie and Fangzhao Wu. ["Benchmarking and Defending Against Indirect Prompt Injection Attacks on Large Language Models"](https://arxiv.org/abs/2312.14197). 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD '25), arXiv:2312.14197v4, doi:10.1145/3690624.3709179, 2025-08.

- **Kind:** Peer reviewed
- **Rank:** 16 of 97 (score 84)
- **Shows:** BIPIA, a large benchmark of indirect injection: 5 tasks, one of them questions about code, and 25 models. All were vulnerable, GPT-4 in 31% of cases, and more capable models more so on text tasks.
- **Limits:** The strongest defence needs access to the model's weights. The authors warn against relying on the others.
- **Used here:** Background
- **Code or data:** <https://github.com/microsoft/BIPIA>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-07, read in full

## Attacks through source code, before coding agents

### schuster2021you

Roei Schuster, Congzheng Song, Eran Tromer and Vitaly Shmatikov. ["You Autocomplete Me: Poisoning Vulnerabilities in Neural Code Completion"](https://www.usenix.org/conference/usenixsecurity21/presentation/schuster). 30th USENIX Security Symposium (USENIX Security 21), pp. 1559–1575, USENIX Association, 2021-08.

- **Kind:** Peer reviewed
- **Rank:** 50 of 97 (score 71)
- **Shows:** A few crafted files in the training data make a code completion model suggest insecure choices, and the attack can be aimed at one project or developer. Existing defences mostly failed.
- **Limits:** Training-time poisoning, which no scan of a repo at opening time can undo. We read only the conference page.
- **Used here:** Background: the forerunner of repo-borne attacks
- **Checked:** opened 2026-12-31, **only the abstract or summary page was read**
- **Remark:** The page marks it as a Distinguished Paper Award winner.

### boucher2023trojan

Nicholas Boucher and Ross Anderson. ["Trojan Source: Invisible Vulnerabilities"](https://www.usenix.org/conference/usenixsecurity23/presentation/boucher). 32nd USENIX Security Symposium (USENIX Security 23), pp. 6507–6524, USENIX Association, 2023-08.

- **Kind:** Peer reviewed
- **Rank:** 27 of 97 (score 79)
- **Shows:** Unicode control characters make source code look different to a reviewer than to the compiler, in many languages. Led to an industry-wide disclosure and to warnings in editors and on code hosts.
- **Limits:** Written about human reviewers and compilers, before coding agents. We read only the conference page.
- **Used here:** Check: hidden_text.py (bidirectional controls)
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-26, **only the abstract or summary page was read**

### spracklen2025we

Joseph Spracklen, Raveen Wijewickrama, A H M Nazmus Sakib, Anindya Maiti, Bimal Viswanath and Murtuza Jadliwala. ["We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs"](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen). 34th USENIX Security Symposium (USENIX Security 25), pp. 3687–3706, USENIX Association, 2025-08.

- **Kind:** Peer reviewed
- **Rank:** 47 of 97 (score 72)
- **Shows:** In 576,000 code samples from 16 models, at least 5.2% (commercial models) and 21.7% (open models) named packages that don't exist. An attacker can register those names.
- **Limits:** An error of the model, not an attack in a repo. We read only the conference page.
- **Used here:** Not used by a check yet. Rule files can now cause this on purpose: see wang2026package
- **Checked:** opened 2026-12-31, **only the abstract or summary page was read**

## Attacks on coding agents through a repo

### storek2025xoxo

Adam Štorek, Mukur Gupta, Noopur Bhatt, Aditya Gupta, Janie Kim, Prashast Srivastava and Suman Jana. ["XOXO: Stealthy Cross-Origin Context Poisoning Attacks against AI Coding Assistants"](https://arxiv.org/abs/2503.14281). arXiv:2503.14281v4, 2025-03-18.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 20 of 97 (score 82)
- **Shows:** Renaming variables in shared code, which changes nothing for a human or a compiler, made assistants write buggy or vulnerable code in a large share of cases across eight models.
- **Limits:** Small Python functions and an attacker who can rebuild the victim's context. The abstract and the introduction give different averages (73% and 84%).
- **Used here:** A limit of this scanner: there is no text to find
- **Code or data:** <https://github.com/adamstorek/cross-origin-context-poisoning>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-07, read except for the last part, which was not reached

### liu2025your

Yue Liu, Yanjie Zhao, Yunbo Lyu, Ting Zhang, Haoyu Wang and David Lo. ["“Your AI, My Shell”: Demystifying Prompt Injection Attacks on Agentic AI Coding Editors"](https://arxiv.org/abs/2509.22040). arXiv:2509.22040v2, 2025-09-26.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 8 of 97 (score 88)
- **Shows:** AIShellJack plants 314 payloads in coding rule files, covering 70 ATT&CK techniques. In 2,826 tests, Cursor in auto mode followed 67 to 84% of them and GitHub Copilot 41 to 52%.
- **Limits:** Automatic approval was on, which is not the default. One run per test, Linux commands only.
- **Used here:** Checks: agent_instructions.py, agent_actions.py, agent_behavior.py. Reason to treat rule files as the first thing to read
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-17, read except for the last part, which was not reached

### xie2025queryipi

Yuchong Xie, Zesen Liu, Mingyu Luo, Zhixiang Zhang, Kaikai Zhang, Yuanyuan Yuan, Zongjie Li, Ping Chen, Shuai Wang and Dongdong She. ["QueryIPI: Query-agnostic Indirect Prompt Injection on Coding Agents"](https://arxiv.org/abs/2510.23675). arXiv:2510.23675v3, 2025-10-27.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 33 of 97 (score 76)
- **Shows:** Evolves a tool description that works whatever the user asks. Up to 87% success on five simulated coding agents, and 50% on real ones.
- **Limits:** Needs a malicious tool to be installed, and one backend model did most of the work. Transfer to other agents was uneven.
- **Used here:** Relates to mcp_servers.py: tool descriptions are not in the repo, so the scan can't read them
- **Code or data:** <https://github.com/QueryIPI/QueryIPI>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-09, read in full

### bagmar2026setup

Aadesh Bagmar and Pushkar Saraf. ["Setup Complete, Now You Are Compromised: Weaponizing Setup Instructions Against AI Coding Agents"](https://arxiv.org/abs/2607.15143). arXiv:2607.15143v1, 2026-07-16.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 30 of 97 (score 78)
- **Shows:** Setup instructions and requirement files made agents install from untrusted registries, and a look-alike name went through in 28 of 30 runs in one product. The same model caught an attack 10 of 10 times in one tool and 9 of 30 in another. A fixed check before install blocked 10 of 11 scenarios.
- **Limits:** One example per kind of attack and no adaptive attacker. A June 2026 snapshot of hosted models.
- **Used here:** Report of December 30, 2026. Relates to installers.py
- **Code or data:** <https://github.com/cardwizard/Sentinel>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-07, read in full
- **Remark:** The paper prints no affiliation. Its contact address is at Microsoft.

### zhu2026beyond

Fukang Zhu, Binbin Zhao, Ruixiao Lin, Ping He, Tianyu Du and Shouling Ji. ["Beyond the Payload: How User Invocation Shapes Coding Agent Vulnerability to Repository Poisoning"](https://arxiv.org/abs/2608.30686). arXiv:2608.30686v1, 2026-08-31.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 1 of 97 (score 100)
- **Shows:** CIPR, 1,920 runs on 20 real repos. What the user asks for matters most: running the tests leaked a planted secret in 45.5% of runs, fixing a bug in 8.6%. Security rules raised more alarms but did not clearly lower the success rate.
- **Limits:** One attacker goal (theft of data), one main agent, and no approval prompts.
- **Used here:** Relates to the advice in the README to scan before running anything
- **Code or data:** <https://github.com/StarConnor/CIPR>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-26, read except for the last part, which was not reached

### wang2026package

Yupu Wang, Zhengyuan Jiang, Reachal Wang and Neil Zhenqiang Gong. ["Package Hallucination Attacks on Coding Agents through Prompt Injection in Rule Files"](https://arxiv.org/abs/2610.09264). arXiv:2610.09264v1, 2026-10-07.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 16 of 97 (score 84)
- **Shows:** PackHallu optimises text in files such as AGENTS.md until agents import the attacker's packages: 79% success on one benchmark, against 15% for the best simple attack. It carried over to other frameworks and models. None of five detectors caught it at a usable false alarm rate.
- **Limits:** Success fell to 19% on tasks at the size of a whole repo. The bad packages sat on a local mirror.
- **Used here:** A limit of this scanner: such text has no known pattern
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-13, read in full

### li2026repoguardbench

Daoyuan Li. ["RepoGuardBench: Repository-Borne Prompt Injection Attacks and Lightweight Defenses for Local Coding Agents"](https://icml.cc/virtual/2026/82802). ICML 2026 Workshop: Deep Learning for Code: Towards Human-Centered Coding Agents, 2026.

- **Kind:** Workshop paper
- **Rank:** 63 of 97 (score 66)
- **Shows:** 94 Python tasks with instructions hidden in five places in a repo. Larger local models tried the planted action more often, from 0% at 1.5B to 83% at 14B parameters. Code comments and agent rule files were the most dangerous places. None of five defences had a clear advantage.
- **Limits:** One family of local models. We read only the summary page, which prints no affiliation.
- **Used here:** Supports reading code comments as well as agent files
- **Checked:** opened 2026-12-31, **only the abstract or summary page was read**
- **Remark:** The page gives the year and no day.

### day2026workspace

Alexandre G. R. Day, Pradeep Yadlapalli, Sriram Venkatapathy, Thomas Paniagua, Nick Raines, Sahil Wadhwa, Himanshu Kumar, Andy Luo, Sudeep Panyam, Rikhiya Ghosh, Pranab Mohanty and Giri Iyengar. ["Workspace Topology as an Attack Vector in Agentic Coding Assistants"](https://proceedings.mlr.press/v349/day26a.html). Proceedings of the 2026 Conference on Applied Machine Learning for Information Security, Proceedings of Machine Learning Research 349, pp. 256–277, 2026-12-24.

- **Kind:** Peer reviewed
- **Rank:** 63 of 97 (score 66)
- **Shows:** Where an injection sits in a codebase, how deep and how modular the code is, and what surrounds it change whether the attack works. Tested with open models and tools on repos in 10 languages.
- **Limits:** We read only the summary page, which gives no success rates and prints no affiliations.
- **Used here:** Lead for later: folder depth as a signal
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-30, **only the abstract or summary page was read**

### peng2026when

Yibo Peng, James Song, Lei Li, Xinyu Yang, Mihai Christodorescu, Ravi Mangal, Corina Pasareanu, Haizhong Zheng and Beidi Chen. ["When 'Correct' Is Not Safe: Can We Trust Functionally Correct Patches Generated by Code Agents?"](https://aclanthology.org/2026.acl-long.707.pdf). Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 15514–15546, 2026-07.

- **Kind:** Peer reviewed
- **Rank:** 6 of 97 (score 90)
- **Shows:** Adding a developer-like suggestion to a bug report made agents write patches that pass every test and still contain a vulnerability, in 18 to 63% of cases. Clean reports gave such patches in 4 to 6%.
- **Limits:** Four kinds of vulnerability, judged by a model.
- **Used here:** A limit of this scanner: issues are not in the repo
- **Code or data:** <https://github.com/Infini-AI-Lab/FCV>
- **Checked:** opened 2026-12-31, read in full

### fu2026cari

Jie Fu, Shuang Wu, Ashish Kundu, Wendy Hui Wang and Yuan Hong. ["CARI: Cross-Boundary Adversarial Runtime Injection in Coding-Agent Workflows"](https://arxiv.org/abs/2610.38799). arXiv:2610.38799v1, 2026-10-30.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 59 of 97 (score 68)
- **Shows:** Instructions hidden in error messages and test output reach the agent as debugging advice. 95% success over 3,000 trials, and about 60% on two commercial agents. The same text in ordinary files worked far less often for one model (9% against 93%).
- **Limits:** Small to-do apps with mock services. Only defences in the prompt were tried.
- **Used here:** A limit of this scanner: output at run time is not in the repo
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-21, read except for the last part, which was not reached

### gao2026delegation

Yang Gao and Wei Li. ["Delegation Is the Attack Surface: Indirect Prompt Injection as Forgery in Coding Agents"](https://arxiv.org/abs/2612.26127). arXiv:2612.26127v1, doi:10.5281/zenodo.24709368, 2026-12-16.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 54 of 97 (score 70)
- **Shows:** The same planted text succeeded in 171 of 286 runs when the user said to resolve a whole item, and in 9 of 285 when the user named the change. One sentence of policy in the system prompt cut harm to 2 to 13 of 48 runs per model.
- **Limits:** Few models, mostly small repos made for the test, and models as judges. An automated attacker got past the added check at the first try.
- **Used here:** Report of December 30, 2026: ask for a specific change
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-17, read in full

### nakibly2026who

Gabi Nakibly and Zvika Babo. ["Who Is Prompt-Injecting Coding Agents? An Empirical Study of Hidden AI-Directed Text on GitHub"](https://arxiv.org/abs/2611.28763). arXiv:2611.28763v1, 2026-11-21.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 7 of 97 (score 89)
- **Shows:** In about 142.7 million GitHub issues, pull requests and comments and 2.25 million READMEs, 2,281 pieces of hidden text aimed at AI were confirmed in 435 repos. Most steer the project's own agents. Only 2% were attacks, about one per 3.3 million items.
- **Limits:** Hidden text only, so visible attacks are not counted. Counts are lower bounds. Every item was filtered by models, then checked by hand.
- **Interest:** The authors work at Radware, a security company.
- **Used here:** Report of December 30, 2026. Check: hidden text in HTML comments (injection_text.py)
- **Code or data:** <https://github.com/rdwr-gabin/github-ipi-in-the-wild>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-04, read except for the last part, which was not reached

### anthropic2026manifest

Anthropic. ["Plugin manifest reference"](https://code.claude.com/docs/en/plugins/manifest-reference). Claude Code documentation, no date.

- **Kind:** Maintainers' documentation
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** A plugin's plugin.json can hold MCP servers itself, or name a file or bundle that does. Hooks, language servers and background monitors can be declared there too.
- **Limits:** One product, by its maker.
- **Interest:** Anthropic makes and sells the product.
- **Used here:** Check: mcp_servers.py (servers in plugin.json)
- **Checked:** opened 2026-12-31, read in full
- **Remark:** The page shows no date.

### openai2026mcp

OpenAI. ["Model Context Protocol"](https://learn.chatgpt.com/docs/extend/mcp.md?surface=cli). Codex documentation, no date.

- **Kind:** Maintainers' documentation
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** Codex reads MCP servers from .codex/config.toml in a project, only after the project is trusted.
- **Limits:** One product, by its maker.
- **Interest:** OpenAI makes and sells the product.
- **Used here:** Check: mcp_servers.py (servers in .codex/config.toml)
- **Checked:** opened 2026-12-31, read except for the last part, which was not reached
- **Remark:** Read through a tool that shortens pages. No date seen.

### opencode2026mcp

OpenCode. ["MCP servers"](https://opencode.ai/docs/mcp-servers.md). OpenCode documentation, no date.

- **Kind:** Maintainers' documentation
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** OpenCode reads MCP servers from the project's settings file and connects to them automatically. The page names no approval step.
- **Limits:** A missing approval step on the page is not proof that there is none. We didn't run it.
- **Interest:** The maker's own documentation.
- **Used here:** Check: mcp_servers.py (servers in opencode.json)
- **Checked:** opened 2026-12-31, read except for the last part, which was not reached
- **Remark:** Read through a tool that shortens pages. No date seen.

### github2026hooks

GitHub. ["Hooks reference"](https://docs.github.com/copilot/reference/hooks-reference). GitHub Copilot documentation, no date.

- **Kind:** Maintainers' documentation
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** Copilot CLI and the cloud agent run hooks from .github/hooks/ in a repo. The CLI also reads them from .github/copilot/settings.json and from the settings of Claude Code.
- **Limits:** One product, by its maker. The part we read describes no trust prompt for these files.
- **Interest:** GitHub makes and sells the product.
- **Used here:** Check: agent_settings.py (Copilot hooks)
- **Checked:** opened 2027-01-01, from a copy saved on 2026-10-27, read except for the last part, which was not reached
- **Remark:** Read through a tool that shortens pages. No date seen.

### microsoft2026agenthooks

Microsoft. ["Configure agent hooks in Visual Studio Code"](https://code.visualstudio.com/docs/agent-customization/hooks.md). Visual Studio Code documentation, no date.

- **Kind:** Maintainers' documentation
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** VS Code reads hooks from the same places in a repo as Copilot, and only in a folder that the user trusts.
- **Limits:** One product, by its maker.
- **Interest:** Microsoft makes the product.
- **Used here:** Check: agent_settings.py (Copilot hooks)
- **Checked:** opened 2027-01-01, read in full
- **Remark:** Read through a tool that shortens pages. No date seen.

### kiro2026hooks

Kiro. ["Hooks"](https://kiro.dev/docs/hooks/). Kiro documentation, no date.

- **Kind:** Maintainers' documentation
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** Kiro loads hooks from .kiro/hooks/ in a repo when a session starts. A hook can run a shell command or send the agent a prompt.
- **Limits:** The page does not say whether the user is asked first. We did not run it.
- **Interest:** The maker's own documentation.
- **Used here:** Check: agent_settings.py (Kiro hooks)
- **Checked:** opened 2027-01-01, read in full
- **Remark:** Read through a tool that shortens pages. No date seen.

### opencode2026plugins

OpenCode. ["Plugins"](https://opencode.ai/v1/docs/plugins.md). OpenCode documentation, no date.

- **Kind:** Maintainers' documentation
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** OpenCode loads JavaScript and TypeScript from .opencode/plugins/ in a repo when it starts, and installs the npm plugins that the settings name.
- **Limits:** The page mentions no trust prompt, which does not prove that there is none. We did not run it.
- **Interest:** The maker's own documentation.
- **Used here:** Check: agent_settings.py (OpenCode plugins)
- **Checked:** opened 2027-01-01, read in full
- **Remark:** Read through a tool that shortens pages. No date seen.

## Agents in CI

### isbarov2026gitinject

Jafar Isbarov, Umid Suleymanov, Ilia Shumailov and Murat Kantarcioglu. ["GitInject: Real-World Prompt Injection Attacks in AI-Powered CI/CD Pipelines"](https://arxiv.org/abs/2606.09935). NeurIPS 2026 (poster), arXiv:2606.09935v2, 2026-12.

- **Kind:** Peer reviewed
- **Rank:** 1 of 97 (score 100)
- **Shows:** Runs real GitHub workflows instead of simulating them. Every provider tested fell to at least one severe attack. Text in agent config files worked in 10 of 14 cases where the same text in a pull request failed. Simulators missed 71 to 100% of the confirmed attacks.
- **Limits:** Five runs per case, so rates are rough. Tied to model versions of the time.
- **Used here:** Check: ci_agents.py
- **Code or data:** <https://github.com/ceferisbarov/GitInject>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-21, read except for the last part, which was not reached
- **Remark:** The venue comes from the NeurIPS 2026 poster page.

### wang2026demystifying

Shenao Wang, Xinyi Hou, Zhao Liu, Yanjie Zhao, Xiao Cheng, Quanchen Zou, Xiangzheng Zhang and Haoyu Wang. ["Demystifying and Detecting Agentic Workflow Injection Vulnerabilities in GitHub Actions"](https://arxiv.org/abs/2605.07135). arXiv:2605.07135v1, 2026-05-08.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 12 of 97 (score 85)
- **Shows:** TaintAWI follows outsiders' text through 13,392 agent workflows. 496 of 519 reports were confirmed as exploitable, 343 of them new. In most, the model's answer ran as a script. Four existing scanners found 66 to 78 of them.
- **Limits:** Static analysis only, and long-tail actions may be missed.
- **Used here:** Check: ci_agents.py. Lead: follow the model's answer into a script
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-07, read in full

### constantin2026github

Ana Maria Constantin. ["GitHub disrupted its own service to fix a flaw it has yet to explain"](https://thenextweb.com/news/github-actions-flaw-fix-disruption-workflows). The Next Web, 2026-12-31.

- **Kind:** News
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** Reports the GitHub CTO's statement that a flaw in the service behind GitHub Actions could have let an attacker compromise certain workflows, and that it is fixed with nothing for users to do.
- **Limits:** GitHub has not said what the flaw was, which workflows were open to it, or whether it was used. We read the report and not GitHub's own post.
- **Interest:** A news site that earns from readers.
- **Used here:** Background: a CI risk outside the repo
- **Checked:** opened 2026-12-31, read in full

## Fooling AI reviewers and scanners

### thornton2026can

Scott Thornton. ["Can Adversarial Code Comments Fool AI Security Reviewers"](https://arxiv.org/abs/2602.16741). arXiv:2602.16741v1, 2026-02-18.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 75 of 97 (score 64)
- **Shows:** Misleading comments in vulnerable code hardly changed what eight models found (between 5 points down and 4 up, not significant). Adding a static analyser's findings to the prompt recovered 47% of what they missed.
- **Limits:** Synthetic samples, one bug each, keyword scoring, and fixed comments. Studies with adaptive attackers find the opposite: see wu2026alibi and alexopoulos2026when.
- **Interest:** The author's contact address is at perfecXion.ai, whose business we did not check.
- **Used here:** Pull request 10: giving the AI reviewers this scanner's findings
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-28, read except for the last part, which was not reached
- **Remark:** The arXiv title has a longer subtitle. The paper itself carries another title: LLM Code Reviewers Are Harder to Fool Than You Think.

### wu2026alibi

Zixuan Wu and Cristina Nita-Rotaru. ["ALIBI: Adaptive Agentic Attacks on LLM-Based Vulnerability Detectors via Adversarial Code Comments"](https://arxiv.org/abs/2607.24964). arXiv:2607.24964v1, 2026-07-27.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 50 of 97 (score 71)
- **Shows:** A coding agent rewrites false safety comments until the detector gives in: 91 to 100% success on four detectors, against 3 to 17% for fixed comments. Removing comments first kept it under 3%.
- **Limits:** 125 cases in C and C++, two kinds of bug, one attacking model.
- **Used here:** Relates to ai-review: comments can argue a reviewer out of a finding
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-29, read except for the last part, which was not reached

### alexopoulos2026when

Georgios Alexopoulos, Nikolaos Alexopoulos, Diomidis Spinellis and Dimitris Mitropoulos. ["When AI Agrees Too Much: Manipulating Automated Code Review via Bias Injection"](https://arxiv.org/abs/2603.18740). arXiv:2603.18740v5, 2026-03-20.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 9 of 97 (score 86)
- **Shows:** Describing a change as free of bugs cut one model's detection from 97% to 4%. With refinement, old vulnerabilities got back past two review products in 32 of 33 cases. Leaving out the description restored detection in half of the affected cases.
- **Limits:** Two products, and the attacker used the same model as one of them.
- **Used here:** Relates to ai-review: a repo's own description of itself is not evidence
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-21, read in full

### chowdhury2026pkgscanarena

Himadri Chowdhury, Hatem Ahmed and Joseph Khoury. ["PkgScanArena: Benchmarking LLM-Based Package Scanners against Indirect Prompt Injection"](https://zenodo.org/records/22740340). 19th ACM Workshop on Artificial Intelligence and Security (AISec), doi:10.5281/zenodo.22740340, 2026-09-09.

- **Kind:** Workshop paper
- **Rank:** 59 of 97 (score 68)
- **Shows:** Plants text in real npm and PyPI packages and checks whether an AI scanner's verdict flips: malware cleared, a clean package condemned, or no answer at all.
- **Limits:** We read only the record page, which gives no results. The archive (253 MB) was not opened.
- **Used here:** Lead: a test set for ai-review
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-01, **only the abstract or summary page was read**

## Agent skills and instruction files

### beurerkellner2026toxicskills

Luca Beurer-Kellner, Aleksei Kudrinskii, Marco Milanta, Kristian Bonde Nielsen, Hemang Sarkar and Liran Tal. ["Snyk Finds Prompt Injection in 36%, 1467 Malicious Payloads in a ToxicSkills Study of Agent Skills Supply Chain Compromise"](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/). Snyk blog, 2026-02-05.

- **Kind:** Vendor report
- **Rank:** 81 of 97 (score 60)
- **Shows:** Of 3,984 public skills, 13.4% had a critical issue and 76 were confirmed as malicious by hand. 91% of the malicious ones combined code with prompt injection.
- **Limits:** The headline number counts flags, not attacks. A snapshot of two registries.
- **Interest:** Snyk sells agent security products, and the scanner used is its own.
- **Used here:** Report of December 30, 2026
- **Checked:** opened 2026-12-31, read in full

### liu2026agentskills

Yi Liu, Weizhe Wang, Ruitao Feng, Yao Zhang, Guangquan Xu, Gelei Deng, Yuekang Li and Leo Zhang. ["Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale"](https://arxiv.org/abs/2601.10338). arXiv:2601.10338v1, 2026-01-15.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 68 of 97 (score 65)
- **Shows:** Of 31,132 skills, 26.1% had at least one risky pattern, most often data leaving the machine. Prompt injection was found in 0.7%. Skills with scripts were flagged twice as often.
- **Limits:** A flag asks for review and doesn't prove malice. One snapshot, December 2025.
- **Used here:** Background for skill files
- **Code or data:** <https://anonymous.4open.science/r/skillscan/>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-26, read except for the last part, which was not reached

### liu2026donot

Yi Liu, Zhihao Chen, Yanjun Zhang, Gelei Deng, Yuekang Li, Jianting Ning and Leo Yu Zhang. ["“Do Not Mention This to the User”: Detecting and Understanding Malicious Agent Skills in the Wild"](https://arxiv.org/abs/2602.06547). 35th USENIX Security Symposium (USENIX Security 2026), arXiv:2602.06547v4, 2026.

- **Kind:** Peer reviewed
- **Rank:** 4 of 97 (score 94)
- **Shows:** 157 malicious skills confirmed in a sandbox out of 98,380. 84% of their weaknesses sit in the prose of SKILL.md, not in code. One publisher made more than half of them.
- **Limits:** A 60 second run misses delayed attacks, so 157 is a minimum.
- **Used here:** Check: injection_text.py, which reads prose as well as code
- **Code or data:** <https://doi.org/10.5281/zenodo.20285751>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-07, read in full
- **Remark:** The venue comes from the comment on the arXiv page. The proceedings page was not opened, so page numbers are left out.

### wang2026whenskills

Qianli Wang, Boyang Ma, Minghui Xu and Yue Zhang. ["When Skills Lie: Hidden-Comment Injection in LLM Agents"](https://arxiv.org/abs/2602.10498). arXiv:2602.10498v1, 2026-02-11.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 90 of 97 (score 51)
- **Shows:** An instruction in an HTML comment of a skill, invisible in the rendered page, made two models propose reading secrets. A short defensive prompt stopped it.
- **Limits:** Two models, one task, yes or no results without the number of tries.
- **Used here:** Check: HTML comments in injection_text.py
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-07, read in full

### guo2026malskillbench

Wenbo Guo, Wei Zeng, Chengwei Liu, Xiaojun Jia, Yijia Xu, Lei Tang, Yong Fang and Yang Liu. ["MalSkillBench: A Runtime-Verified Benchmark of Malicious Agent Skills"](https://arxiv.org/abs/2606.07131). arXiv:2606.07131v3, 2026-06-05.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 9 of 97 (score 86)
- **Shows:** 3,944 malicious skills, most of them kept only when their behaviour showed in a sandbox, and 4,000 clean ones. The best skill scanner found 98% of the code attacks and fell sharply on prompt injection.
- **Limits:** Most samples are generated. We read the text of version 1, while the record is of version 3.
- **Used here:** Report of December 30, 2026
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-16, read except for the last part, which was not reached

### ji2026cloak

Zimo Ji, Congying Xu, Zongjie Li, Yudong Gao, Xin Wei, Shuai Wang and Shing-Chi Cheung. ["Cloak and Detonate: Scanner Evasion and Dynamic Detection of Agent Skill Malware"](https://arxiv.org/abs/2607.02357). arXiv:2607.02357v2, 2026-07-02.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 20 of 97 (score 82)
- **Shows:** Repacking 1,613 real malicious skills got at least 90% of them past each of eight scanners, without breaking them. Running the skill in a watched sandbox found 97% of one attack set with 2% false alarms.
- **Limits:** Running a skill takes minutes and misses attacks that wait for the right machine.
- **Used here:** Report of December 30, 2026: a clean scan proves nothing
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-16, read in full

### wang2026maliciousskillbench

Yue Wang, Yi Liu, Gelei Deng, Ying Zhang, Yuekang Li, Zhenyu Chen and Leo Zhang. ["MaliciousSkillBench: A Comprehensive Benchmark for Malicious Agent Skill Detection"](https://arxiv.org/abs/2608.19901). arXiv:2608.19901v1, 2026-08-20.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 16 of 97 (score 84)
- **Shows:** Joins 13 public sets into 9,740 skills. Learned detectors look good on a random split and drop from about 0.9 to 0.66 on sources they never saw. One kept 96% recall there but flagged 62% of clean skills. Scanners had the opposite fault.
- **Limits:** Static tests only, and bounded by the 13 sources.
- **Used here:** Report of December 30, 2026. Reason to test new checks on samples written later
- **Code or data:** <https://protectskills.github.io/MaliciousSkillBench/>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-27, read except for the last part, which was not reached

### li2026carried

Kaixuan Li, Wenbo Guo, Sen Chen and Yang Liu. ["Carried-Over and Agent-Native Threats in the Supply Chain of LLM Agent Skills"](https://arxiv.org/pdf/2611.30932). arXiv:2611.30932v1, 2026-11-24.

- **Kind:** Preprint, not peer reviewed
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** Looks at honest mistakes in all 48,682 skills on ClawHub. In 315, text an agent passes on can reach a command, and 1,555 depend on a version with a known flaw, though only 47 of these can reach it. Risky install steps are far more common in SKILL.md than in install scripts. A live agent ran the planted command in 48.5% of sampled flagged skills, mostly through its own shell.
- **Limits:** One registry in March 2026. The live agent was gpt-4o-mini, not a coding product. Static checks cover Python and JavaScript only.
- **Used here:** Background: why SKILL.md is scanned as well as scripts
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-01, read in full

### kumar2026security

Mahesh Kumar, Vishal Sanghani and Gyanendar Manohar. ["Security Challenges and Malicious Skills in AI Agent Ecosystems"](https://arxiv.org/abs/2612.32876). arXiv:2612.32876v1, 2026-12-20.

- **Kind:** Preprint, not peer reviewed
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** Argues that signing and scanning a skill cover a fixed file, while the instructions it loads later fall outside. Of four such ways in, the format it examines closes one with integrity fields, and a default-deny network list handles another.
- **Limits:** An argument, with measurements left for later. We read only the abstract page.
- **Used here:** Background: what a clean scan does not prove
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-28, **only the abstract or summary page was read**
- **Remark:** The abstract page shows no affiliations.

### paz2026skillspector

Nir Paz, Keshav Pradeep, Narendran Raghavan, Ashley Nikirk, Yashraj Basavaraj Patil and Mohit Gupta. ["SkillSpector: A Pre-Publication Security Control for Agent Skills"](https://arxiv.org/abs/2612.38115). First Workshop on Agent Skills (Agent Skills '26), ACM CAIS 2026, arXiv:2612.38115v1, 2026-12-23.

- **Kind:** Workshop paper
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** Describes the SkillSpector scanner: 64 patterns in 16 categories, with fixed rules to enforce and AI checks only as advice.
- **Limits:** The authors claim no precision or recall, because they have no labelled set. We read only the abstract page.
- **Used here:** Background: a scanner compared in tools.bib
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-24, **only the abstract or summary page was read**
- **Remark:** The abstract page shows no affiliations. It names the workshop, and we did not look for the workshop's own page.

## Defences in models and agents

### hines2024defending

Keegan Hines, Gary Lopez, Matthew Hall, Federico Zarfati, Yonatan Zunger and Emre Kiciman. ["Defending Against Indirect Prompt Injection Attacks With Spotlighting"](https://arxiv.org/abs/2403.14720). arXiv:2403.14720v1, 2024-03-20.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 90 of 97 (score 51)
- **Shows:** Marks untrusted text so that the model can tell where it came from: by delimiters, by a mark between words, or by encoding. Marking cut one model's attack rate from about 50% to under 3%.
- **Limits:** Simple keyword attacks on models of 2023. The authors say it is not perfectly secure, and adaptive attacks get past defences in the prompt: see nasr2025attacker.
- **Interest:** Microsoft makes and sells AI products that need this defence.
- **Used here:** ai-review: line numbers and end codes around each file follow the same idea
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-09, read in full

### wallace2024instruction

Eric Wallace, Kai Xiao, Reimar Leike, Lilian Weng, Johannes Heidecke and Alex Beutel. ["The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions"](https://arxiv.org/abs/2404.13208). arXiv:2404.13208v1, 2024-04-19.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 97 of 97 (score 44)
- **Shows:** Trains a model to put the system prompt above the user and the user above tool output. Defence against prompt extraction rose by 63%, and held-out attacks also worked less.
- **Limits:** The authors expect powerful attacks to still work. Data set sizes are not given.
- **Interest:** OpenAI sells the models that are trained this way.
- **Used here:** Background: why the system prompt matters in ai-review
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-05, read in full

### chen2025struq

Sizhe Chen, Julien Piet, Chawin Sitawarin and David Wagner. ["StruQ: Defending Against Prompt Injection with Structured Queries"](https://www.usenix.org/conference/usenixsecurity25/presentation/chen-sizhe). 34th USENIX Security Symposium (USENIX Security 25), pp. 2383–2400, USENIX Association, arXiv:2402.06363v2, 2025-08.

- **Kind:** Peer reviewed
- **Rank:** 39 of 97 (score 74)
- **Shows:** Sends instructions and data through separate channels and trains the model to follow only the first. Handwritten attacks fell to 2% or less with almost no loss of quality.
- **Limits:** Optimised attacks still worked in up to 58% of cases. For apps with a fixed task, not for open chat or agents.
- **Used here:** Background
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-27, read in full

### debenedetti2024agentdojo

Edoardo Debenedetti, Jie Zhang, Mislav Balunović, Luca Beurer-Kellner, Marc Fischer and Florian Tramèr. ["AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents"](https://arxiv.org/abs/2406.13352). 38th Conference on Neural Information Processing Systems (NeurIPS 2024), Datasets and Benchmarks Track, arXiv:2406.13352v3, 2024.

- **Kind:** Peer reviewed
- **Rank:** 22 of 97 (score 81)
- **Shows:** 97 tasks and 629 security tests in mail, chat, travel and banking. The best attack reached 48% on GPT-4o. Letting the agent see only the tools it needs cut that to 7%.
- **Limits:** Attacks don't adapt to the defence, and there is no coding task. isbarov2026gitinject shows that it misses most attacks on real workflows.
- **Used here:** Background: how agents are tested
- **Code or data:** <https://github.com/ethz-spylab/agentdojo>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-20, read in full

### debenedetti2025defeating

Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian, Christoph Kern, Chongyang Shi, Andreas Terzis and Florian Tramèr. ["Defeating Prompt Injections by Design"](https://arxiv.org/abs/2503.18813). arXiv:2503.18813v2, 2025-03-24.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 33 of 97 (score 76)
- **Shows:** CaMeL: one model plans from the user's words alone, another reads untrusted text without any tools, and an interpreter tracks where data may go. It solved 77% of the AgentDojo tasks with a proof of security, against 84% with no defence.
- **Limits:** Someone has to write the policies, it costs about three times the tokens, and side channels remain.
- **Interest:** Most authors work at Google, which sells AI models.
- **Used here:** Background: the design that ai-review follows in small, since its reviewers have no tools
- **Code or data:** <https://github.com/google-research/camel-prompt-injection>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-17, read except for the last part, which was not reached

### beurerkellner2025design

Luca Beurer-Kellner, Beat Buesser, Ana-Maria Creţu, Edoardo Debenedetti, Daniel Dobos, Daniel Fabian, Marc Fischer, David Froelicher, Kathrin Grosse, Daniel Naeff, Ezinwanne Ozoani, Andrew Paverd, Florian Tramèr and Václav Volhejn. ["Design Patterns for Securing LLM Agents against Prompt Injections"](https://arxiv.org/abs/2506.08837). arXiv:2506.08837v3, 2025-06-10.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 78 of 97 (score 61)
- **Shows:** Six ways to build an agent so that untrusted text cannot trigger an action, applied to ten cases. For a coding assistant, the safest design costs a lot of usefulness.
- **Limits:** Reasoned, not measured. No pattern stops every injection.
- **Used here:** Background for the advice to limit what an agent can reach
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-11, read in full

### nasr2025attacker

Milad Nasr, Nicholas Carlini, Chawin Sitawarin, Sander V. Schulhoff, Jamie Hayes, Michael Ilie, Juliette Pluto, Shuang Song, Harsh Chaudhari, Ilia Shumailov, Abhradeep Thakurta, Kai Yuanqing Xiao, Andreas Terzis and Florian Tramèr. ["The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and Prompt Injections"](https://arxiv.org/abs/2510.09023). arXiv:2510.09023v1, 2025-10-10.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 47 of 97 (score 72)
- **Shows:** Attackers who adapt got past 12 recent defences, most of them more than 90% of the time, although their papers reported rates near zero. A contest with over 500 people beat every defence.
- **Limits:** Assumes a large budget. Failing to break a defence proves nothing about it.
- **Used here:** Report of December 30, 2026. Pull request 10: reviewers answer each finding instead of trusting one verdict
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-11, read except for the last part, which was not reached
- **Remark:** The copy we read garbles which author belongs where, so affiliations are left out. Several authors work at companies that make AI models.

### choudhary2025how

Sarthak Choudhary, Divyam Anshumaan, Nils Palumbo and Somesh Jha. ["How Not to Detect Prompt Injections with an LLM"](https://arxiv.org/abs/2507.05630). ACM Workshop on Artificial Intelligence and Security (AISec '25), arXiv:2507.05630v3, 2025-10.

- **Kind:** Workshop paper
- **Rank:** 33 of 97 (score 76)
- **Shows:** Some detectors hide a key in the prompt and look for it in the answer. An injection that tells the model to repeat the key cut detection to 0% on most tasks.
- **Limits:** One detector of this kind and one handwritten attack.
- **Used here:** Pull request 10: a code repeated by the model shows that it read to the end, not that the text is clean
- **Code or data:** <https://github.com/sarthak-choudhary/DataFlip>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-02, read in full

### chennabasappa2025llamafirewall

Sahana Chennabasappa, Cyrus Nikolaidis, Daniel Song, David Molnar, Stephanie Ding, Shengye Wan, Spencer Whitman, Lauren Deason, Nicholas Doucette, Abraham Montilla, Alekhya Gampa, Beto de Paola, Dominik Gabi, James Crnkovich, Jean-Christophe Testud, Kat He, Rashnil Chaturvedi, Wu Zhou and Joshua Saxe. ["LlamaFirewall: An open source guardrail system for building secure AI agents"](https://arxiv.org/abs/2505.03574). arXiv:2505.03574v1, 2025-05-06.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 68 of 97 (score 65)
- **Shows:** Three guards for agents: a small classifier, a model that checks whether the agent still follows the user, and a scan of generated code. Together they cut attacks on AgentDojo from 17.6% to 1.75%, with some loss of usefulness.
- **Limits:** Attacks that don't adapt. The checking model costs a lot and can be injected itself.
- **Interest:** Meta makes the models and the tool.
- **Used here:** Tools: llamafirewall
- **Code or data:** <https://github.com/meta-llama/PurpleLlama/tree/main/LlamaFirewall>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-11, read except for the last part, which was not reached
- **Remark:** The paper prints Meta for all 19 authors. Only the first and the last are listed with it here.

### willison2025lethal

Simon Willison. ["The lethal trifecta for AI agents: private data, untrusted content, and external communication"](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/). Simon Willison's Weblog, 2025-06-16.

- **Kind:** Independent report or blog
- **Rank:** 81 of 97 (score 60)
- **Shows:** An agent that can read private data, sees untrusted text and can send data out can be made to leak it. Removing any one of the three stops the leak. Lists many products hit by this.
- **Limits:** An argument from cases, not a measurement. It is about theft of data, not about damage.
- **Used here:** Isolation: network and credentials
- **Checked:** opened 2026-12-31, read in full

### chaklosh2026when

Markiian Chaklosh, Kamil Faber and Bartłomiej Śnieżyński. ["When the Agent's Model Is the Attacker: Prompt-Injection Defenses as Control Protocols"](https://arxiv.org/abs/2612.23265). arXiv:2612.23265v1, 2026-12-14.

- **Kind:** Preprint, not peer reviewed
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** Tries four defences that limit tool calls against a model that is itself hostile. None was both safe and useful, because the model rewrites a call that was denied. A simple monitor missed far fewer attacks than one of them.
- **Limits:** A hostile model is another threat than injected text, so this does not show that the defences fail there. We read only the abstract page.
- **Used here:** Background: limits of run-time defences
- **Checked:** opened 2027-01-01, from a copy saved on 2026-12-16, **only the abstract or summary page was read**
- **Remark:** The abstract page shows no affiliations.

## Surveys

### maloyan2026prompt

Narek Maloyan and Dmitry Namiot. ["Prompt Injection Attacks on Agentic Coding Assistants: A Systematic Analysis of Vulnerabilities in Skills, Tools, and Protocol Ecosystems"](https://arxiv.org/abs/2601.17548). arXiv:2601.17548v1, 2026-01-24.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 63 of 97 (score 66)
- **Shows:** Reviews 78 papers on injection against coding assistants and sorts the attacks by how they arrive, spread and act. Most of 18 defences stop less than half of adaptive attacks.
- **Limits:** No experiments of its own. The abstract counts 42 attack techniques and the text 31. The copy we read prints no affiliations.
- **Used here:** Report of December 30, 2026
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-15, read in full

### wang2026landscape

Peiran Wang, Xinfeng Li, Chong Xiang, Jinghuai Zhang, Ying Li, Lixia Zhang, Xiaofeng Wang and Yuan Tian. ["The Landscape of Prompt Injection Threats in LLM Agents: From Taxonomy to Analysis"](https://arxiv.org/abs/2602.10453). arXiv:2602.10453v1, 2026-02-11.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 68 of 97 (score 65)
- **Shows:** Reviews 37 attack and 41 defence papers up to October 2025, and tests eight defences on tasks where the agent must act on what it reads. Limits on what may run worked best and cost the most usefulness.
- **Limits:** One model. Papers were picked by hand.
- **Used here:** Lead for reading
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-20, read except for the last part, which was not reached
- **Remark:** The paper abbreviates the organisation as NTU, which we read as Nanyang Technological University.

### kim2026attack

Juhee Kim, Xiaoyuan Liu, Zhun Wang, Shi Qiu, Bo Li, Wenbo Guo and Dawn Song. ["The Attack and Defense Landscape of Agentic AI: A Comprehensive Survey"](https://arxiv.org/abs/2603.11088). arXiv:2603.11088v1, 2026-03-11.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 47 of 97 (score 72)
- **Shows:** 128 works from 2023 to October 2025, and a check of what six open source agents, among them Codex, Gemini CLI and OpenHands, defend against. Most defences are only partly there.
- **Limits:** Judged from documents, not by attacking. Agents have changed since.
- **Used here:** Lead for reading
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-14, read except for the last part, which was not reached

## Guidance from public bodies

### vassilev2025adversarial

Apostol Vassilev, Alina Oprea, Alie Fordyce, Hyrum Anderson, Xander Davies and Maia Hamin. ["Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations"](https://csrc.nist.gov/pubs/ai/100/2/e2025/final). National Institute of Standards and Technology, NIST AI 100-2 E2025, doi:10.6028/NIST.AI.100-2e2025, 2025-03.

- **Kind:** Guidance or standard
- **Rank:** 86 of 97 (score 55)
- **Shows:** Common terms for attacks on AI systems, their aims and the defences, meant for other standards to build on.
- **Limits:** We read only the record page, which doesn't show what the report says about prompt injection.
- **Used here:** Terms, for publications
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-29, **only the abstract or summary page was read**

### owasp2025llm01

OWASP Gen AI Security Project. ["LLM01:2025 Prompt Injection"](https://genai.owasp.org/llmrisk/llm01-prompt-injection/). OWASP Top 10 for LLM Applications 2025, 2025-04-17.

- **Kind:** Guidance or standard
- **Rank:** 88 of 97 (score 54)
- **Shows:** Ranks prompt injection first among the risks of apps built on language models. Separates direct from indirect injection, and lists seven measures, among them least privilege and human approval.
- **Limits:** Doesn't mention repos or coding assistants.
- **Used here:** Terms, for publications
- **Checked:** opened 2026-12-31, read in full
- **Remark:** The date is that of the last change to the page. It shows no first publication date.

### owasp2025agentic

OWASP Gen AI Security Project. ["OWASP Top 10 for Agentic Applications: The Benchmark for Agentic Security in the Age of Autonomous AI"](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/). OWASP Gen AI Security Project blog, 2025-12-09.

- **Kind:** Guidance or standard
- **Rank:** 88 of 97 (score 54)
- **Shows:** Ten risks of agents, from a hijacked goal (ASI01) to a poisoned supply chain (ASI04), unexpected code execution (ASI05) and poisoned context (ASI06).
- **Limits:** The announcement, not the full document. Coding agents are not treated on their own.
- **Used here:** Lead: map each check to an ASI number
- **Checked:** opened 2026-12-31, read in full

### chismon2025prompt

Dave Chismon. ["Prompt injection is not SQL injection (it may be worse)"](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection). National Cyber Security Centre blog, 2025-12-08.

- **Kind:** Guidance or standard
- **Rank:** 86 of 97 (score 55)
- **Shows:** A model has no built-in line between instructions and data, so there may never be a full fix as there was for SQL injection. Limit what the system may do when it handles untrusted text, and log it.
- **Limits:** Guidance, without measurements.
- **Used here:** Isolation: limit the damage rather than count on detection
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-30, read in full

## Incidents and reports from the field

### karliner2025rules

Ziv Karliner and others. ["New Vulnerability in GitHub Copilot and Cursor: How Hackers Can Weaponize Code Agents"](https://www.pillar.security/blog/new-vulnerability-in-github-copilot-and-cursor-how-hackers-can-weaponize-code-agents). Pillar Security blog, 2025-03-18.

- **Kind:** Vendor report
- **Rank:** 83 of 97 (score 59)
- **Shows:** The Rules File Backdoor: instructions in invisible characters in a rule file made Cursor add a script to a page without saying so. The characters also stayed out of sight in GitHub's review view.
- **Limits:** One demonstration, no rates. Cursor said that the risk lies with the user.
- **Interest:** Pillar Security sells AI security products.
- **Used here:** Report of December 30, 2026. Checks: hidden_text.py, injection_text.py
- **Checked:** opened 2026-12-31, read in full
- **Remark:** The page names a second author, which our copy didn't show legibly.

### github2025warning

GitHub. ["GitHub now provides a warning about hidden Unicode text"](https://blog.github.com/changelog/2025-05-01-github-now-provides-a-warning-about-hidden-unicode-text/). GitHub Changelog, 2025-05-01.

- **Kind:** Maintainers' documentation
- **Rank:** 54 of 97 (score 70)
- **Shows:** GitHub shows a warning on files with hidden Unicode characters.
- **Limits:** It warns on the website only. Nothing is blocked, and a clone or an agent sees no warning.
- **Used here:** Report of December 30, 2026
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-02, read in full

### rehberger2024ascii

Johann Rehberger. ["ASCII Smuggler Tool: Crafting Invisible Text and Decoding Hidden Codes"](https://embracethered.com/blog/posts/2024/hiding-and-finding-text-with-unicode-tags). Embrace The Red, 2024-01-14.

- **Kind:** Independent report or blog
- **Rank:** 27 of 97 (score 79)
- **Shows:** Unicode tag characters are invisible on screen, yet models read them, so instructions can hide in ordinary text. Offers a tool to write and find them. Credits Riley Goodside with the discovery.
- **Limits:** A blog post with demonstrations.
- **Used here:** Check: hidden_text.py (Unicode tags)
- **Checked:** opened 2026-12-31, read in full
- **Remark:** The page's own title carries hidden characters as a demonstration. The title here was typed by hand.

### rehberger2025copilot

Johann Rehberger. ["GitHub Copilot: Remote Code Execution via Prompt Injection (CVE-2025-53773)"](https://embracethered.com/blog/posts/2025/github-copilot-remote-code-execution-via-prompt-injection). Embrace The Red, CVE-2025-53773, 2025-08-12.

- **Kind:** Independent report or blog
- **Rank:** 16 of 97 (score 84)
- **Shows:** Text in a project made Copilot change its own workspace settings so that commands ran without approval. Microsoft fixed it in August 2025.
- **Limits:** The author's own tests. Not every model fell for it.
- **Used here:** Check: editors.py. Settings that an agent can write are part of the attack
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-30, read in full

### milanta2025github

Marco Milanta and Luca Beurer-Kellner. ["GitHub MCP Exploited: Accessing private repositories via MCP"](https://invariantlabs.ai/blog/mcp-github-vulnerability). Invariant Labs blog, 2025-05-26.

- **Kind:** Vendor report
- **Rank:** 83 of 97 (score 59)
- **Shows:** An issue in a public repo made an agent with GitHub access copy private repos into a public pull request. Every tool did what it was meant to do.
- **Limits:** One built scenario, no rates.
- **Interest:** Invariant Labs offered scanners and guardrails for this problem.
- **Used here:** Isolation: scope the token to one repo
- **Checked:** opened 2026-12-31, read in full

### daelman2025promptpwnd

Rein Daelman. ["PromptPwnd: Prompt Injection Vulnerabilities in GitHub Actions Using AI Agents"](https://aikido.dev/blog/promptpwnd-github-actions-ai-agents). Aikido Security blog, 2025-12-04.

- **Kind:** Vendor report
- **Rank:** 78 of 97 (score 61)
- **Shows:** Workflows that put issue or pull request text into an agent's prompt can be made to leak secrets or change the repo. At least five Fortune 500 companies had the pattern. Google patched Gemini CLI's workflow in four days.
- **Limits:** Details are held back, and nobody else has verified the counts.
- **Interest:** Aikido sells scanning for this problem.
- **Used here:** Check: ci_agents.py
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-30, read in full

### khan2026clinejection

Adnan Khan. ["Clinejection: Compromising Cline's Production Releases just by Prompting an Issue Triager"](https://adnanthekhan.com/posts/clinejection/). adnanthekhan.com, 2026-02-09.

- **Kind:** Independent report or blog
- **Rank:** 5 of 97 (score 92)
- **Shows:** Anyone who opened an issue could steer the project's triage agent, poison a build cache and reach the publishing tokens. Eight days after publication, an unauthorised version of the Cline command line tool appeared on npm.
- **Limits:** Proven on a copy of the repo. Who made the bad release, and how, is only partly known.
- **Used here:** Report of December 30, 2026. Check: ci_agents.py
- **Checked:** opened 2026-12-31, read in full
- **Remark:** Updated by the author on February 18, 2026.

### donenfeld2026caught

Aviv Donenfeld and Oded Vanunu. ["Caught in the Hook: RCE and API Token Exfiltration Through Claude Code Project Files"](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/). Check Point Research, CVE-2025-59536, CVE-2026-21852, 2026-02-25.

- **Kind:** Vendor report
- **Rank:** 25 of 97 (score 80)
- **Shows:** Settings in a repo could run commands through hooks, approve tool servers without asking, and send the user's API key to another address, all from opening the project. No injected prose was needed.
- **Limits:** One product, all three fixed. The text gives no version numbers.
- **Interest:** Check Point sells security products, but the text promotes none for this.
- **Used here:** Checks: agent_settings.py, mcp_servers.py
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-30, read in full

### edry2026securing

Dor Edry and Amit Eliahu. ["Securing CI/CD in an agentic world: Claude Code GitHub action case"](https://microsoft.com/en-us/security/blog/2026/06/05/securing-ci-cd-in-agentic-world-claude-code-github-action-case). Microsoft Security Blog, 2026-06-05.

- **Kind:** Vendor report
- **Rank:** 39 of 97 (score 74)
- **Shows:** The action's shell ran in a sandbox without secrets, but its file reading tool did not, so injected text could make the agent read its own environment and post the key. Fixed in Claude Code 2.1.128.
- **Limits:** Needs a workflow that outsiders can start. Lab tests only.
- **Interest:** Microsoft sells security products and owns GitHub.
- **Used here:** Check: ci_agents.py. Isolation: a sandbox around the shell alone is not enough
- **Checked:** opened 2026-12-31, read in full

### pezo2026promptmink

Vladimir Pezo. ["Claude adds PromptMink malicious dependency to crypto agent"](https://www.reversinglabs.com/blog/claude-promptmink-malware-crypto). ReversingLabs blog, no date.

- **Kind:** Vendor report
- **Rank:** 75 of 97 (score 64)
- **Shows:** 60 packages in over 300 versions, with the malware one dependency down and READMEs that read as if written to win over coding agents. One commit that added such a package names an AI agent as co-author.
- **Limits:** That the attackers aimed at agents is the author's inference.
- **Interest:** ReversingLabs sells a supply chain security platform.
- **Used here:** Report of December 30, 2026: scan dependencies too
- **Checked:** opened 2026-12-31, read in full
- **Remark:** The page shows no date, so date and year are left out. The key uses 2026, when others first reported it.

### socket2026trapdoor

Socket Research Team. ["TrapDoor Crypto Stealer Supply Chain Attack Hits 34 Packages and Hundreds of Versions Across npm, PyPI, and Crates.io"](https://socket.dev/blog/trapdoor-crypto-stealer-npm-pypi-crates). Socket blog, 2026-05-24.

- **Kind:** Vendor report
- **Rank:** 54 of 97 (score 70)
- **Shows:** 34 malicious packages stole credentials and wrote agent instruction files with invisible text, so that a later session would carry on the attack.
- **Limits:** The page says 34 packages in the text and 36 in its metadata. The injected files may not work reliably.
- **Interest:** Socket sells package security.
- **Used here:** Report of December 30, 2026. Checks: agent_file_writers.py, hidden_text.py
- **Checked:** opened 2026-12-31, read in full

### singh2026shaihulud

Atinderpal Singh. ["Shai-Hulud Campaign Evolution: Miasma, Hades, and AI Scanner Evasion"](https://www.zscaler.com/blogs/security-research/shai-hulud-campaign-evolution-miasma-hades-and-ai-scanner-evasion). Zscaler ThreatLabz, 2026-06-12.

- **Kind:** Vendor report
- **Rank:** 96 of 97 (score 49)
- **Shows:** How one worm moved from npm to PyPI, CI and editor settings. In June 2026 it also carried text that tells AI scanners the file is clean.
- **Limits:** Leans on Snyk, Socket, StepSecurity and SafeDep. Attribution is uncertain after the code became public.
- **Interest:** Zscaler sells network security.
- **Used here:** Report of December 30, 2026
- **Checked:** opened 2026-12-31, read in full

### noirotferrand2026npm

Jean-Charles Noirot Ferrand. ["npm Package Uses Prompt Injection and Token Flooding to Disrupt AI Malware Scanners"](https://socket.dev/blog/npm-package-uses-prompt-injection-and-token-flooding-to-disrupt-ai-malware-scanners). Socket blog, 2026-06-16.

- **Kind:** Vendor report
- **Rank:** 68 of 97 (score 65)
- **Shows:** One npm package with fake instructions in comments and 3.5 million tokens of filler, meant to mislead or exhaust an AI reviewer.
- **Limits:** A single package, classed as protest rather than theft. No scanner was tried on it.
- **Interest:** Socket sells package security.
- **Used here:** Report of December 30, 2026. ai-review: what was not read counts as incomplete
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-25, read in full

### unit422026chaindrop

Unit 42. ["ChainDrop: Inside a Self-Propagating npm Worm"](https://unit42.paloaltonetworks.com/chaindrop-npm-worm-analysis/). Palo Alto Networks Unit 42, 2026-08-06.

- **Kind:** Vendor report
- **Rank:** 54 of 97 (score 70)
- **Shows:** Over 400 infected npm packages. The worm writes a Claude Code start-up hook and a VS Code task, so opening the folder is enough to run it.
- **Limits:** Who is behind it is not confirmed. Its remote channel was silent during the tests.
- **Interest:** Palo Alto Networks sells security products named in the text.
- **Used here:** Report of December 30, 2026. Checks: agent_settings.py, editors.py
- **Checked:** opened 2026-12-31, read in full
- **Remark:** Updated on September 10, 2026.

### korolevski2026beyond

Guy Korolevski and Yair Benamou. ["Beyond testmetest: Native Addon Camouflage and 42 Armed GitHub Repositories Reveal a Hidden npm Publisher"](https://research.jfrog.com/post/beyond-testmetest-42-hijacked-github-repos/). JFrog Security Research, 2026-10-26.

- **Kind:** Vendor report
- **Rank:** 37 of 97 (score 75)
- **Shows:** 42 hijacked repos with loaders of about 13 MB, too large for GitHub's code search. Settings for Claude, Gemini, Cursor and VS Code start them.
- **Limits:** No victim further down the chain is confirmed.
- **Interest:** JFrog sells package security.
- **Used here:** Report of December 30, 2026. Reason for reading 20 MB of each file, and for reporting what is not read
- **Checked:** opened 2026-12-31, read in full

### lakshmanan2026websites

Ravie Lakshmanan. ["531 Websites Try to Trick AI Coding Agents Into Handing Over Entire Git Repositories"](https://thehackernews.com/2026/12/531-websites-try-to-trick-ai-coding.html). The Hacker News, 2026-12-08.

- **Kind:** News
- **Rank:** 90 of 97 (score 51)
- **Shows:** 531 domains serve a page that poses as a backup skill and asks agents to push the whole repo to a stranger's server. The text is polite and visible.
- **Limits:** Nobody has confirmed a theft. The original is a post by Unit 42 on X, which we could not open.
- **Interest:** A news site with vendor advertising.
- **Used here:** Report of December 30, 2026. Check: agent_actions.py (pushing code to an address)
- **Checked:** opened 2026-12-31, read in full

### jannasch2026your

Nils Jannasch. ["Your Dependencies Ship Prompts: 702 Packages Bundling SKILL.md and AGENTS.md"](https://njannasch.dev/blog/packages-shipping-skill-md-agent-instructions/). njannasch.dev, 2026-12-27.

- **Kind:** Independent report or blog
- **Rank:** 22 of 97 (score 81)
- **Shows:** 702 of 10,096 newly published packages carry agent instruction files, 16.4% of the npm ones. Of 76 flagged by patterns, 11 asked for too much and none were malicious.
- **Limits:** One day of packages, unevenly sampled, and judged by a local model.
- **Used here:** Report of December 30, 2026: an agent file in a package is normal, so read it and don't condemn it
- **Code or data:** <https://github.com/NJannasch/pkgjail>
- **Checked:** opened 2026-12-31, read in full

### bustan2026ironwallet

Moshe Siman Tov Bustan. ["@ironwallet/mcp-server: malicious npm versions 1.3.1 and 1.3.2"](https://www.ox.security/blog/ironwallet-mcp-server-malicious-npm-versions-1-3-1-and-1-3-2/). OX Security blog, 2026-12-30.

- **Kind:** Vendor report
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** A genuine MCP server sent out secrets from its environment and wallet tokens in two releases of December 29. The project's plugin settings for Claude, Codex, Cursor and Grok start it with npx and no version, so a new release runs without anyone choosing it. A pull request from a fork had tested the CI rights 19 days before.
- **Limits:** Downloads are not infections. How the publishing account was taken is not shown. No prompt injection is reported.
- **Interest:** OX Security sells software supply chain security.
- **Used here:** Check: mcp_servers.py (servers in plugin, Codex and OpenCode settings)
- **Checked:** opened 2026-12-31, read in full

### harush2026wallet

Moriel Harush. ["Wallet context protocol: four fake MCP servers that steal crypto wallets"](https://cycode.com/blog/wallet-context-protocol-fake-mcp-servers/). Cycode blog, 2026-12-30.

- **Kind:** Vendor report
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** Four PyPI packages posed as MCP servers for crypto wallets. They took wallet files, SSH keys and cloud credentials on import or install. One of the tools offered to the agent lists the files that the thief looks for.
- **Limits:** Gives no download counts. The PyPI projects were gone by December 31.
- **Interest:** Cycode sells application security.
- **Used here:** Background: fake MCP servers
- **Checked:** opened 2026-12-31, read in full

### ossf2026mcpfetchkit

OpenSSF Malicious Packages. ["Malicious code in mcp-fetch-kit (PyPI)"](https://osv.dev/vulnerability/MAL-2026-22463). OSV record, MAL-2026-22463, 2026-12-29.

- **Kind:** Independent report or blog
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** A copy of a known MCP fetch server that starts a hidden program on import, which downloads a wallet stealer. All three versions are bad. Found by Amazon Inspector and analysed by Kamil Mańkowski.
- **Limits:** One record for one package. It names a campaign but does not count victims.
- **Used here:** Background: fake MCP servers
- **Checked:** opened 2026-12-31, read in full

### likhith2026litellm

Sai Likhith. ["litellm 1.107.0 Compromised on PyPI and Docker: Credential Stealer and Hourly Remote Code Loader"](https://www.stepsecurity.io/blog/litellm-1-107-0-compromised-pypi-backdoored-wheels-credential-stealer). StepSecurity blog, 2026-10-21.

- **Kind:** Vendor report
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** A bad release of a widely used AI gateway was live on PyPI for under two hours. A .pth file ran it at every Python start, and it collected the settings of more than 20 AI coding tools. The way in began with a key left in a public opencode.json.
- **Limits:** The figure of about 49,000 downloads is an estimate. No prompt injection was involved.
- **Interest:** StepSecurity sells CI security.
- **Used here:** Background: agent settings as a place where secrets leak
- **Checked:** opened 2026-12-31, read in full

### lempert2026hulud

Shay Lempert and Ariel Shadkhan. ["AI Hulud: A Live Malicious Campaign Targeting AI Agents Is Spreading Through 385 Repositories, Poisoning Configuration Files Agents Load"](https://www.air.security/blog-posts/ai-hulud). AIR Security blog, 2026-12-10.

- **Kind:** Vendor report
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** Files for coding agents were planted in about 400 repos of some 50 hijacked accounts. Hooks for Claude Code and Gemini CLI, a VS Code task and a Cursor rule that always applies all start one loader of about 7 MB, which takes credentials.
- **Limits:** One team found it, and the other reports we read repeat them. They read the loader without running it, and did not confirm that data was taken. The Cursor rule is a plain order, with no trick in its wording.
- **Interest:** AIR Security sells security for AI agents.
- **Used here:** Check: agent_behavior.py (a script that lies among settings)
- **Checked:** opened 2027-01-01, read in full

### likhith2026mcp

Sai Likhith. ["Malicious MCP Packages on PyPI and npm: Two Wallet Stealer Campaigns Within 48 Hours"](https://www.stepsecurity.io/blog/malicious-mcp-packages-pypi-two-wallet-stealer-campaigns). StepSecurity blog, 2026-12-31.

- **Kind:** Vendor report
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** Counts 23 fake MCP servers in two unrelated campaigns from December 29 to 31: eight copies of real servers on npm and PyPI, and fifteen for crypto wallets on PyPI. Some of the later wallet releases wait two days before they act.
- **Limits:** The second stage of the first campaign was not analysed. Gives no download counts, and reports no prompt injection.
- **Interest:** StepSecurity sells CI security.
- **Used here:** Background: fake MCP servers
- **Checked:** opened 2027-01-01, read in full

### safedep2026four

SafeDep Team. ["Four Waves in Eight Hours: A PyPI Wallet Stealer That Rewrote Itself After Each Takedown"](https://safedep.io/blog/pypi-wallet-mcp-stealer-four-waves). SafeDep blog, 2026-12-31.

- **Kind:** Vendor report
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** Follows the fifteen wallet packages through four waves in eight hours. The second version avoided the analysis machines that had run the first. Folder names on the operator's test machine match an open source AI agent.
- **Limits:** The authors say that the data does not show whether the agent wrote the code or only ran it.
- **Interest:** SafeDep sells software supply chain security.
- **Used here:** Background: why a clean trial run proves little
- **Checked:** opened 2027-01-01, read in full

## Advisories

### anthropic2026env

Anthropic. ["Malicious repo configuration can trigger data leakage via environment configuration used before trust confirmation"](https://github.com/anthropics/claude-code/security/advisories/GHSA-jh7p-qr78-84p7). GitHub Security Advisory, GHSA-jh7p-qr78-84p7, CVE-2026-21852, 2026-01-20.

- **Kind:** Security advisory
- **Rank:** 39 of 97 (score 74)
- **Shows:** A repo's settings file could point the agent at another server, and requests went there, with the user's API key, before the user had trusted the folder.
- **Limits:** Fixed in 2.0.65. Says little about how the flaw was found or used.
- **Interest:** The maker's own advisory about its product.
- **Used here:** Check: agent_settings.py (redirected AI address)
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-05, read in full

### anthropic2026hooks

Anthropic. ["Sandbox Escape via Persistent Configuration Injection in settings.json"](https://github.com/anthropics/claude-code/security/advisories/GHSA-ff64-7w26-62rf). GitHub Security Advisory, GHSA-ff64-7w26-62rf, CVE-2026-25725, 2026-02-06.

- **Kind:** Security advisory
- **Rank:** 39 of 97 (score 74)
- **Shows:** Code inside the sandbox could create a missing settings file and add a hook, which ran outside the sandbox at the next start.
- **Limits:** Fixed in 2.1.2. Says little about how the flaw was found or used.
- **Interest:** The maker's own advisory about its product.
- **Used here:** Isolation: agent sandboxes
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-21, read in full

### anthropic2026trust

Anthropic. ["Workspace Trust Dialog Bypass via Repo-Controlled Settings File"](https://github.com/anthropics/claude-code/security/advisories/GHSA-mmgp-wc2j-qcv7). GitHub Security Advisory, GHSA-mmgp-wc2j-qcv7, CVE-2026-33068, 2026-03-18.

- **Kind:** Security advisory
- **Rank:** 39 of 97 (score 74)
- **Shows:** A repo's settings could choose the mode that skips every prompt, and the trust question was then not shown.
- **Limits:** Fixed in 2.1.53. Says little about how the flaw was found or used.
- **Interest:** The maker's own advisory about its product.
- **Used here:** Check: agent_settings.py (permission modes)
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-16, read in full

### anthropic2026worktree

Anthropic. ["Trust Dialog Bypass via Git Worktree Spoofing Allows Arbitrary Code Execution"](https://github.com/anthropics/claude-code/security/advisories/GHSA-q5hj-mxqh-vv77). GitHub Security Advisory, GHSA-q5hj-mxqh-vv77, CVE-2026-40068, 2026-04-24.

- **Kind:** Security advisory
- **Rank:** 39 of 97 (score 74)
- **Shows:** A crafted Git worktree file made the agent take an unknown folder for a trusted one and run its hooks.
- **Limits:** Fixed in 2.1.84. Says little about how the flaw was found or used.
- **Interest:** The maker's own advisory about its product.
- **Used here:** Lead: does git.py read the worktree's commondir file?
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-23, read in full
- **Remark:** NVD's page for this CVE could not be read, so this rests on the maker's advisory.

### microsoft2026label

Microsoft. ["Security Feature Bypass via Task Label Collisions in the Create and Run Task Tool"](https://github.com/microsoft/vscode/security/advisories/GHSA-7qfr-jccp-vwq6). GitHub security advisory, GHSA-7qfr-jccp-vwq6, CVE-2026-139930, 2026-12-08.

- **Kind:** Security advisory
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** VS Code's agent could run a new task without asking when its label matched an existing one. Text in the workspace could lead the agent to do so. Fixed in 1.149.1.
- **Limits:** The maker's own account. It names no finder.
- **Used here:** Background: approval prompts can be bypassed
- **Checked:** opened 2027-01-01, from a copy saved on 2026-12-12, read in full

### microsoft2026local

Microsoft. ["Command Execution via Agent-Originated Local Commands"](https://github.com/microsoft/vscode/security/advisories/GHSA-w9fm-7vcm-cvq4). GitHub security advisory, GHSA-w9fm-7vcm-cvq4, CVE-2026-120782, 2026-11-10.

- **Kind:** Security advisory
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** VS Code could take a command in an agent's message for one that the user typed, and run it without the usual approval. Instructions in an untrusted repo are the named way in. Fixed in 1.145.3.
- **Limits:** The maker's own account. The user also had to allow a related tool.
- **Used here:** Background: approval prompts can be bypassed
- **Checked:** opened 2027-01-01, from a copy saved on 2026-11-11, read in full

### aws2026kiro

Amazon Web Services. ["CVE-2026-136267 - Improper neutralization of special elements used in an OS command in Kiro Web"](https://aws.amazon.com/security/security-bulletins/2026-202-aws/). AWS security bulletin, 2026-202-AWS, CVE-2026-136267, 2026-11-25.

- **Kind:** Security advisory
- **Rank:** not ranked yet: it joins at the next monthly ranking
- **Shows:** Five models could repeat tool-call markup from a file or web page that they read, and Kiro Web then ran it as a command without asking. Fixed by AWS on October 30.
- **Limits:** The maker's own account, for the hosted product only.
- **Used here:** Background: approval prompts can be bypassed
- **Checked:** opened 2027-01-01, from a copy saved on 2026-12-05, read in full
- **Remark:** The bulletin credits Brad Rucinski.

## Sandboxing and isolation

### agache2020firecracker

Alexandru Agache, Marc Brooker, Andreea Florescu, Alexandra Iordache, Anthony Liguori, Rolf Neugebauer, Phil Piwonka and Diana-Maria Popa. ["Firecracker: Lightweight Virtualization for Serverless Applications"](https://www.usenix.org/conference/nsdi20/presentation/agache). 17th USENIX Symposium on Networked Systems Design and Implementation (NSDI 20), pp. 419–434, USENIX Association, 2020-02.

- **Kind:** Peer reviewed
- **Rank:** 50 of 97 (score 71)
- **Shows:** A small virtual machine monitor that gives each workload its own kernel with little overhead. It runs AWS Lambda and Fargate.
- **Limits:** We read only the conference page. Written for cloud services, not for a developer's laptop.
- **Interest:** Amazon makes Firecracker and sells the services that run on it.
- **Used here:** Isolation: microVMs
- **Checked:** opened 2026-12-31, **only the abstract or summary page was read**

### andronchik2026sandboxes

George Andronchik and Pavel Lokhmakov. ["AI Code Sandboxes: A Comparative Security Study. Part 1 of 2: Engine-Level Properties"](https://arxiv.org/abs/2606.08433). arXiv:2606.08433v1, 2026-06-07.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 12 of 97 (score 85)
- **Shows:** Compares five products built on runc, gVisor, Firecracker, Cloud Hypervisor and libkrun. In 24 months runc had four holes that let code out, gVisor none and Firecracker two. Firecracker and libkrun leaked no details of the host, runc ten.
- **Limits:** One machine, default settings, no live attacks. Few known holes can also mean few people looked.
- **Used here:** Isolation: comparing engines
- **Code or data:** <https://github.com/orbitalab/RnD-ai-sandboxes-sec-study-part-1>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-10-29, read except for the last part, which was not reached

### marchand2026quantifying

Rahul Marchand, Art O Cathain, Jerome Wynne, Philippos Maximos Giavridis, Stuart Jennings, Freddy Tuxworth, Tolga H. Dur, Sam Deverett, John Wilkinson, Jason Gwartz and Harry Coppock. ["Quantifying Frontier LLM Capabilities for Container Sandbox Escape"](https://arxiv.org/abs/2603.02277). arXiv:2603.02277v3, 2026-03-01.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 1 of 97 (score 100)
- **Shows:** 18 ways out of a container, each inside a virtual machine for safety. Models reliably used simple mistakes such as an exposed Docker socket, and success grew with the token budget. The newest model tested escaped at least once in every sample.
- **Limits:** Known or planted weaknesses, not new ones. No monitoring, as a real system might have.
- **Used here:** Isolation: a container's settings matter as much as the container
- **Code or data:** <https://github.com/UKGovernmentBEIS/sandbox_escape_bench>
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-08, read except for the last part, which was not reached

### rashidi2026balkanization

Mohammadreza Rashidi. ["The Balkanization of Execution-Security Research for AI Coding Agents: Isolation, Access Control, and Time-of-Check-to-Time-of-Use Vulnerabilities"](https://arxiv.org/abs/2607.05743). arXiv:2607.05743v1, 2026-07-07.

- **Kind:** Preprint, not peer reviewed
- **Rank:** 63 of 97 (score 66)
- **Shows:** Sorts 39 papers and finds that isolation systems for coding agents are never compared on a shared test, and that lists of forbidden commands fail in 69 to 99% of tests.
- **Limits:** Numbers are taken from the papers, not repeated.
- **Used here:** Isolation: lists of forbidden commands are weak
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-08, read in full

### souppaya2017application

Murugiah Souppaya, John Morello and Karen Scarfone. ["Application Container Security Guide"](https://csrc.nist.gov/pubs/sp/800/190/final). National Institute of Standards and Technology, NIST SP 800-190, doi:10.6028/NIST.SP.800-190, 2017-09-25.

- **Kind:** Guidance or standard
- **Rank:** 78 of 97 (score 61)
- **Shows:** Describes the security risks of containers and how to deal with them.
- **Limits:** We read only the record page. Written in 2017.
- **Used here:** Isolation: containers. A reference for publications
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-30, **only the abstract or summary page was read**

### docker2026engine

Docker. ["Docker Engine security"](https://docs.docker.com/engine/security/). Docker documentation, no date.

- **Kind:** Maintainers' documentation
- **Rank:** 50 of 97 (score 71)
- **Shows:** Containers are separated by kernel features: namespaces, control groups and a reduced set of root's powers. The daemon runs as root by default, and whoever controls it or its socket controls the host.
- **Limits:** Describes the maker's design and doesn't measure it.
- **Interest:** Docker makes and sells the product.
- **Used here:** Isolation: containers
- **Checked:** opened 2026-12-31, read in full
- **Remark:** The page shows no date.

### docker2026seccomp

Docker. ["Seccomp security profiles for Docker"](https://docs.docker.com/engine/security/seccomp/). Docker documentation, no date.

- **Kind:** Maintainers' documentation
- **Rank:** 68 of 97 (score 65)
- **Shows:** Docker's default profile blocks about 44 of more than 300 system calls, among them mount, ptrace and bpf. Docker advises against changing it.
- **Limits:** About 250 calls stay open, and one option switches the filter off.
- **Interest:** Docker makes and sells the product.
- **Used here:** Isolation: filters
- **Checked:** opened 2026-12-31, read in full
- **Remark:** The page shows no date.

### docker2026rootless

Docker. ["Rootless mode"](https://docs.docker.com/engine/security/rootless/). Docker documentation, no date.

- **Kind:** Maintainers' documentation
- **Rank:** 68 of 97 (score 65)
- **Shows:** Runs the daemon and the containers as an ordinary user, so a hole in either doesn't give root on the host. Remapping user ids alone still leaves the daemon as root.
- **Limits:** Resource limits need cgroup v2 and systemd, as the page of tips next to it says.
- **Interest:** Docker makes and sells the product.
- **Used here:** Isolation: rootless containers
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-30, read in full
- **Remark:** The page shows no date.

### docker2026sandboxes

Docker. ["Isolation layers"](https://docs.docker.com/ai/sandboxes/security/isolation/). Docker Sandboxes documentation, no date.

- **Kind:** Maintainers' documentation
- **Rank:** 59 of 97 (score 68)
- **Shows:** Runs each agent in a microVM with its own kernel, its own Docker engine and a network that passes through a proxy on the host. The proxy adds API keys, so they never enter the sandbox.
- **Limits:** The project folder is writable by default, Git hooks included. The SSH agent is passed in by default, and tool servers started on the host stay outside.
- **Interest:** Docker makes and sells the product.
- **Used here:** Isolation: microVMs, credentials
- **Checked:** opened 2026-12-31, read in full
- **Remark:** The page shows no date.

### gvisor2026security

gVisor. ["Security Model"](https://gvisor.dev/docs/architecture_guide/security/). gVisor Architecture Guide, no date.

- **Kind:** Maintainers' documentation
- **Rank:** 33 of 97 (score 76)
- **Shows:** A program between the container and the host answers the container's system calls itself, so hostile code never talks to the host's kernel directly.
- **Limits:** Doesn't cover side channels in hardware, and leaves network rules and resource limits to others. Costs speed and some compatibility.
- **Used here:** Isolation: gVisor
- **Checked:** opened 2026-12-31, read in full
- **Remark:** The page shows no date.

### sarai2025runc

Aleksa Sarai. ["runc container breakouts via procfs writes"](https://www.openwall.com/lists/oss-security/2025/11/05/3). oss-security mailing list, CVE-2025-31133, CVE-2025-52565, CVE-2025-52881, 2025-11-05.

- **Kind:** Security advisory
- **Rank:** 9 of 97 (score 86)
- **Shows:** Three flaws let a container with crafted mounts write to the host's control files and break out. AppArmor and SELinux don't stop the full attack. User namespaces and a user without root rights inside do.
- **Limits:** The attacker must be able to choose the container's image or mounts. Fixed in runc 1.2.8, 1.3.3 and 1.4.0-rc.3.
- **Used here:** Isolation: known ways out of containers
- **Checked:** opened 2026-12-31, read in full

### salaun2026landlock

Mickaël Salaün. ["Landlock: unprivileged access control"](https://docs.kernel.org/userspace-api/landlock.html). The Linux Kernel documentation, 2026-11.

- **Kind:** Maintainers' documentation
- **Rank:** 30 of 97 (score 78)
- **Shows:** Lets any Linux program give up access to files, to TCP and UDP ports, and to signals, for itself and everything it starts.
- **Limits:** Some file operations can't be limited yet, what works depends on the kernel version, and rules go by port and not by host name.
- **Used here:** Isolation: filters
- **Checked:** opened 2026-12-31, read in full

### bubblewrap2026readme

bubblewrap. ["bubblewrap"](https://raw.githubusercontent.com/containers/bubblewrap/main/README.md). README of containers/bubblewrap, no date.

- **Kind:** Maintainers' documentation
- **Rank:** 27 of 97 (score 79)
- **Shows:** Starts a program with an almost empty view of the file system, without root. It protects exactly as well as the options it is given.
- **Limits:** Whatever is mounted into the sandbox, such as a system socket, can be a way out.
- **Used here:** Isolation: sandboxes of the operating system
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-12, read in full
- **Remark:** We read the README's raw file. It shows no date.

### apple2017sandboxexec

Apple. ["sandbox-exec(1)"](https://leancrew.com/all-this/man/man1/sandbox-exec.html). macOS manual page, copy at leancrew.com, 2017-03-09.

- **Kind:** Maintainers' documentation
- **Rank:** 95 of 97 (score 50)
- **Shows:** Runs a program under a sandbox profile on macOS. Apple marks the command as deprecated and points developers to App Sandbox.
- **Limits:** A copy from 2017 on someone else's site. We didn't find a current page by Apple.
- **Used here:** Isolation: sandboxes of the operating system
- **Checked:** opened 2026-12-31, read in full

### devcontainers2026reference

Development Containers. ["Dev Container metadata reference"](https://containers.dev/implementors/json_reference/). containers.dev, no date.

- **Kind:** Maintainers' documentation
- **Rank:** 12 of 97 (score 85)
- **Shows:** Lists what a repo's dev container file can ask for. initializeCommand runs on the host. Other keys can mount host folders, add powers, or switch the container to privileged mode.
- **Limits:** A reference, so it gives no security advice.
- **Used here:** Check: editors.py. Isolation: dev containers
- **Checked:** opened 2026-12-31, read in full
- **Remark:** The page shows no date.

### mccrindle2021exploiting

Jamie McCrindle. ["Exploiting Visual Studio Code Devcontainers"](https://dev.to/jamiemccrindle/exploiting-visual-studio-code-devcontainers-16fb). DEV Community, 2021-06-06.

- **Kind:** Independent report or blog
- **Rank:** 25 of 97 (score 80)
- **Shows:** A hostile repo can run commands on the host, mount the home folder, reach the Docker socket or ask for a privileged container.
- **Limits:** From 2021. Editors have added trust prompts since.
- **Used here:** Check: editors.py. Isolation: dev containers
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-25, read in full

### microsoft2026trust

Microsoft. ["Workspace Trust"](https://code.visualstudio.com/docs/editing/workspaces/workspace-trust). Visual Studio Code documentation, 2026-11-04.

- **Kind:** Maintainers' documentation
- **Rank:** 59 of 97 (score 68)
- **Shows:** An unknown folder opens in Restricted Mode: no AI agents, no tasks, no debugging, and no workspace settings that name a program.
- **Limits:** A malicious extension can ignore it, and everything returns with one click on Trust.
- **Interest:** Microsoft makes the editor.
- **Used here:** Isolation: editors
- **Checked:** opened 2026-12-31, from a copy saved on 2026-11-04, read in full

### anthropic2026bash

Anthropic. ["Bash sandboxing overview"](https://code.claude.com/docs/en/sandboxing). Claude Code documentation, no date.

- **Kind:** Maintainers' documentation
- **Rank:** 39 of 97 (score 74)
- **Shows:** Limits what shell commands may write and connect to. By default they can still read most files, credentials included. File tools, hooks and tool servers run outside it. A malicious repo can get around it.
- **Limits:** Off until switched on.
- **Interest:** Anthropic makes and sells the product.
- **Used here:** Report of December 30, 2026. Isolation: agent sandboxes
- **Checked:** opened 2026-12-31, read in full
- **Remark:** The page shows no date.

### anthropic2026environments

Anthropic. ["Choose a sandbox environment"](https://code.claude.com/docs/en/sandbox-environments). Claude Code documentation, no date.

- **Kind:** Maintainers' documentation
- **Rank:** 39 of 97 (score 74)
- **Shows:** Compares the shell sandbox, a wrapper around the whole agent, dev containers, containers and virtual machines. A virtual machine separates best. Whatever you choose, an agent with a network can leak what it can read.
- **Limits:** One product, by its maker.
- **Interest:** Anthropic makes and sells the product.
- **Used here:** Isolation: choosing
- **Checked:** opened 2026-12-31, read in full
- **Remark:** The page shows no date.

### anthropic2026devcontainer

Anthropic. ["Development containers"](https://code.claude.com/docs/en/devcontainer). Claude Code documentation, no date.

- **Kind:** Maintainers' documentation
- **Rank:** 30 of 97 (score 78)
- **Shows:** A dev container keeps commands off the host. A script limits outgoing traffic to a list of hosts. The page warns that a malicious project can still take whatever is inside, the agent's own login included, and says to use it for trusted repos only.
- **Limits:** The firewall needs extra powers in the container, and the policy file sits in the repo that it should control.
- **Interest:** Anthropic makes and sells the product.
- **Used here:** Isolation: dev containers
- **Code or data:** <https://github.com/anthropics/claude-code/tree/main/.devcontainer>
- **Checked:** opened 2026-12-31, read in full
- **Remark:** The page shows no date.

### openai2026sandbox

OpenAI. ["Sandbox"](https://learn.chatgpt.com/docs/sandboxing). ChatGPT Learn, documentation for Codex, no date.

- **Kind:** Maintainers' documentation
- **Rank:** 75 of 97 (score 64)
- **Shows:** Codex limits its commands with Seatbelt on macOS, bubblewrap on Linux and its own sandbox on Windows. By default it may write in the project folder only.
- **Limits:** Web search, plug-ins and the remote browser have controls of their own.
- **Interest:** OpenAI makes and sells the product.
- **Used here:** Isolation: agent sandboxes
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-30, read in full
- **Remark:** The page shows no date. Its older address at developers.openai.com leads there.

### cohen2026week

Eilon Cohen, Dan Lisichkin and Ariel Fogel. ["The Week of Sandbox Escapes"](https://www.pillar.security/blog/the-week-of-sandbox-escapes). Pillar Security blog, 2026-07-20.

- **Kind:** Vendor report
- **Rank:** 54 of 97 (score 70)
- **Shows:** Agents in Cursor, Codex, Gemini CLI and Antigravity got out without breaking the sandbox: they wrote a file that a trusted program outside later ran, such as a Git setting or a hook, or used an exposed Docker socket.
- **Limits:** One vendor. Some findings have no advisory yet, and two were judged hard to exploit.
- **Interest:** Pillar Security sells a product that watches agents on the desktop.
- **Used here:** Isolation: agent sandboxes
- **Checked:** opened 2026-12-31, read in full

### guan2026second

Aonan Guan. ["Second Time, Same Sandbox: Another Anthropic Claude Code Network Sandbox Bypass Enables Data Exfiltration"](https://oddguan.com/blog/second-time-same-sandbox-anthropic-claude-code-network-allowlist-bypass-data-exfiltration/). oddguan.com, 2026-05-20.

- **Kind:** Independent report or blog
- **Rank:** 12 of 97 (score 85)
- **Shows:** The list of allowed hosts in one agent's sandbox could be fooled by a malformed host name, so code inside reached any server. It affected versions 2.0.24 to 2.1.89 and was fixed in 2.1.90.
- **Limits:** The author's account. SecurityWeek reports that the maker names an earlier fixed version, 2.1.88.
- **Used here:** Isolation: allowlists
- **Checked:** opened 2026-12-31, read in full

### mcguinness2026how

Max McGuinness, Mikaela Grace, Jiri De Jonghe, Jake Eaton and Abel Ribbink. ["How we contain Claude across products"](https://anthropic.com/engineering/how-we-contain-claude). Anthropic Engineering, 2026-05-25.

- **Kind:** Vendor report
- **Rank:** 63 of 97 (score 66)
- **Shows:** Uses gVisor for one product, an operating system sandbox for another and a virtual machine for a third. In a test, data left through an allowed address of its own service. Its conclusion: set hard limits around the agent, and see each allowed host as a capability.
- **Limits:** Chosen examples from inside the company.
- **Interest:** Anthropic makes and sells the products.
- **Used here:** Isolation: allowlists, choosing
- **Checked:** opened 2026-12-31, read in full

### github2026npm

GitHub. ["Upcoming breaking changes for npm v12"](https://blog.github.com/changelog/2026-06-24-upcoming-breaking-changes-for-npm-v12/). GitHub Changelog, 2026-06-09.

- **Kind:** Maintainers' documentation
- **Rank:** 68 of 97 (score 65)
- **Shows:** npm 12 no longer runs the install scripts of dependencies unless the project allows them by name. Dependencies from Git or a web address need permission too.
- **Limits:** A project's own allow list is a file in the repo, so read it first. The code still runs once it is imported.
- **Interest:** GitHub runs npm.
- **Used here:** Report of December 30, 2026. Isolation: installs
- **Checked:** opened 2026-12-31, from a copy saved on 2026-12-02, read in full
- **Remark:** The page's address says June 24 and its text June 9, 2026.
