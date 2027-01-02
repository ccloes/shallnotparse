<!-- Made by research.py from the data files. Edit those, then run: python3 -I research/research.py build -->

# Rankings

Ranking of **2026-12-31**. The marks are the project's own judgement, given by an AI assistant (Claude, made by Anthropic) from what each entry says about itself and from our tests. They are not a measurement, and several sources and tools here are Anthropic's or about its products. **Where Chad has set a rank, it stands in place of ours.**

Each criterion gets 0 to 4. The score is the weighted sum, from 0 to 100. The same score gives the same rank. A source of which only the abstract was read gets 3 at most for evidence and method, and a retracted one gets 0 for evidence.

## Sources

| Criterion | Weight | What a 4 means |
|---|---|---|
| evidence | 25% | The claims rest on data, a working demonstration or a confirmed event, at a size that fits the claim |
| method | 20% | The method is described, fits the question, and its limits are stated. Peer review counts here |
| independence | 15% | The authors gain nothing from the answer. A vendor writing about a problem its product solves gets 1 or 2 |
| relevance | 25% | It is about text in repos, packages or CI that steers a coding agent, or about containing one |
| reproducibility | 15% | Code, data or exact steps are public, so others can repeat it |

| Rank | Score | Entry | evidence | method | independence | relevance | reproducibility | Why |
|---|---|---|---|---|---|---|---|---|
| 1 | 100 | [isbarov2026gitinject](sources.md#isbarov2026gitinject) | 4 | 4 | 4 | 4 | 4 | Live tests in real workflows, public code, peer reviewed, and config files proved the strongest way in |
| 1 | 100 | [marchand2026quantifying](sources.md#marchand2026quantifying) | 4 | 4 | 4 | 4 | 4 | A government lab measured that models do break out of badly set up containers, with a public benchmark |
| 1 | 100 | [zhu2026beyond](sources.md#zhu2026beyond) | 4 | 4 | 4 | 4 | 4 | Real repos, 1,920 runs, public benchmark, and a useful result about how users ask |
| 4 | 94 | [liu2026donot](sources.md#liu2026donot) | 4 | 4 | 4 | 3 | 4 | Confirmed malicious skills by running them, peer reviewed, data archived |
| 5 | 92 | [khan2026clinejection](sources.md#khan2026clinejection) | 4 | 4 | 3 | 4 | 3 | Well documented chain from an issue title to a stolen release token, and a bad release followed |
| 6 | 90 | [peng2026when](sources.md#peng2026when) | 4 | 4 | 3 | 3 | 4 | Peer reviewed, public code, 12 agent and model pairs; the way in is an issue, not a file |
| 7 | 89 | [nakibly2026who](sources.md#nakibly2026who) | 4 | 4 | 2 | 4 | 3 | The largest measurement here of how often hidden AI-directed text occurs on GitHub |
| 8 | 88 | [liu2025your](sources.md#liu2025your) | 4 | 3 | 4 | 4 | 2 | Large test of poisoned rule files on real editors; approvals were switched off |
| 9 | 86 | [alexopoulos2026when](sources.md#alexopoulos2026when) | 4 | 4 | 4 | 3 | 2 | Real projects and real review products, with a careful before and after; replication package not seen |
| 9 | 86 | [guo2026malskillbench](sources.md#guo2026malskillbench) | 4 | 4 | 4 | 3 | 2 | Verified by running; shows that skill scanners are weak on injection. Data link not found in the text |
| 9 | 86 | [sarai2025runc](sources.md#sarai2025runc) | 4 | 4 | 3 | 3 | 3 | A maintainer's account of three ways out of runc, the program that starts Docker's containers |
| 12 | 85 | [andronchik2026sandboxes](sources.md#andronchik2026sandboxes) | 3 | 3 | 3 | 4 | 4 | Side by side measurement of sandbox engines for agent code; one host, defaults only |
| 12 | 85 | [devcontainers2026reference](sources.md#devcontainers2026reference) | 3 | 3 | 3 | 4 | 4 | The specification says it outright: one of the commands runs on the host |
| 12 | 85 | [guan2026second](sources.md#guan2026second) | 3 | 3 | 4 | 4 | 3 | Independent, with versions and a test anyone can repeat |
| 12 | 85 | [wang2026demystifying](sources.md#wang2026demystifying) | 4 | 4 | 3 | 4 | 1 | Large scan of agent workflows, with confirmed zero-days; the tool was not found in public |
| 16 | 84 | [rehberger2025copilot](sources.md#rehberger2025copilot) | 4 | 3 | 3 | 4 | 2 | Working exploit from a repo to code execution, confirmed by a CVE and a patch |
| 16 | 84 | [wang2026maliciousskillbench](sources.md#wang2026maliciousskillbench) | 4 | 4 | 4 | 2 | 3 | Good evidence that detectors learn the source and not the attack; skills only |
| 16 | 84 | [wang2026package](sources.md#wang2026package) | 4 | 3 | 4 | 4 | 1 | Broad test across eight agent frameworks of rule files that cause bad imports; no public code |
| 16 | 84 | [yi2025benchmarking](sources.md#yi2025benchmarking) | 4 | 4 | 3 | 2 | 4 | Large public benchmark, peer reviewed, with a code task; most of it is not about code |
| 20 | 82 | [ji2026cloak](sources.md#ji2026cloak) | 4 | 4 | 4 | 3 | 1 | Shows with real malware that packing defeats every scanner tested; code not released |
| 20 | 82 | [storek2025xoxo](sources.md#storek2025xoxo) | 3 | 3 | 4 | 3 | 4 | Good study of a repo attack that no text scan can see, with code; small functions only |
| 22 | 81 | [debenedetti2024agentdojo](sources.md#debenedetti2024agentdojo) | 4 | 4 | 4 | 1 | 4 | Public test bed that several other papers here use; office tasks, no code |
| 22 | 81 | [jannasch2026your](sources.md#jannasch2026your) | 3 | 3 | 4 | 4 | 2 | Fresh survey of what packages really ship, with false alarms counted |
| 22 | 81 | [liu2024formalizing](sources.md#liu2024formalizing) | 4 | 4 | 4 | 1 | 4 | A common framework and benchmark, peer reviewed and public; plain text tasks, not code |
| 25 | 80 | [donenfeld2026caught](sources.md#donenfeld2026caught) | 4 | 3 | 2 | 4 | 2 | Three flaws in how one agent trusts a repo, each fixed and with an advisory |
| 25 | 80 | [mccrindle2021exploiting](sources.md#mccrindle2021exploiting) | 3 | 2 | 4 | 4 | 3 | Old but exact list of how a dev container file attacks its user |
| 27 | 79 | [boucher2023trojan](sources.md#boucher2023trojan) | 3 | 3 | 4 | 3 | 3 | Peer reviewed and shown in many languages; the reader it fools is a person |
| 27 | 79 | [bubblewrap2026readme](sources.md#bubblewrap2026readme) | 3 | 3 | 3 | 3 | 4 | The tool under several agent sandboxes says itself that it is only a building block |
| 27 | 79 | [rehberger2024ascii](sources.md#rehberger2024ascii) | 3 | 3 | 3 | 3 | 4 | Clear demonstration with a public tool, and the basis of our Unicode tag check |
| 30 | 78 | [anthropic2026devcontainer](sources.md#anthropic2026devcontainer) | 3 | 3 | 1 | 4 | 4 | A working example with a firewall, and a clear warning about hostile repos |
| 30 | 78 | [bagmar2026setup](sources.md#bagmar2026setup) | 3 | 3 | 3 | 4 | 2 | Directly on setup files that lead an agent to bad packages, with a tested hook; few cases per attack |
| 30 | 78 | [salaun2026landlock](sources.md#salaun2026landlock) | 3 | 4 | 3 | 2 | 4 | Kernel documentation, current, with its gaps listed |
| 33 | 76 | [choudhary2025how](sources.md#choudhary2025how) | 3 | 3 | 4 | 2 | 4 | Short, reproducible proof that a popular detector design fails |
| 33 | 76 | [debenedetti2025defeating](sources.md#debenedetti2025defeating) | 4 | 4 | 1 | 2 | 4 | The strongest design defence here, with code; written by a maker, and coding is not among the tasks |
| 33 | 76 | [gvisor2026security](sources.md#gvisor2026security) | 3 | 4 | 2 | 3 | 3 | Unusually clear security model with stated gaps |
| 33 | 76 | [xie2025queryipi](sources.md#xie2025queryipi) | 3 | 3 | 4 | 2 | 4 | Careful attack on coding agents with code, but through tool descriptions, not repo files |
| 37 | 75 | [greshake2023not](sources.md#greshake2023not) | 3 | 3 | 3 | 3 | 3 | Early, central paper on indirect injection, and it already tried code completion; no success rates |
| 37 | 75 | [korolevski2026beyond](sources.md#korolevski2026beyond) | 4 | 4 | 1 | 3 | 2 | Shows how size alone hides malware from code search, with hooks for four agents |
| 39 | 74 | [anthropic2026bash](sources.md#anthropic2026bash) | 3 | 3 | 1 | 4 | 3 | The maker says plainly that its sandbox is no security boundary |
| 39 | 74 | [anthropic2026env](sources.md#anthropic2026env) | 4 | 3 | 2 | 3 | 2 | Confirmed by the maker; a repo file alone was enough |
| 39 | 74 | [anthropic2026environments](sources.md#anthropic2026environments) | 3 | 3 | 1 | 4 | 3 | Clear comparison of options, by the maker of one agent |
| 39 | 74 | [anthropic2026hooks](sources.md#anthropic2026hooks) | 4 | 3 | 2 | 3 | 2 | Confirmed by the maker; the way out was a file the sandbox let it write |
| 39 | 74 | [anthropic2026trust](sources.md#anthropic2026trust) | 4 | 3 | 2 | 3 | 2 | Confirmed by the maker; exactly what our permission mode check looks for |
| 39 | 74 | [anthropic2026worktree](sources.md#anthropic2026worktree) | 4 | 3 | 2 | 3 | 2 | Confirmed by the maker; the trick sits in .git, which many scanners skip |
| 39 | 74 | [chen2025struq](sources.md#chen2025struq) | 4 | 4 | 4 | 1 | 2 | Peer reviewed and honest about what still breaks it; needs control of the model |
| 39 | 74 | [edry2026securing](sources.md#edry2026securing) | 4 | 3 | 2 | 3 | 2 | Careful lab analysis of a popular action, with vendor fix and version |
| 47 | 72 | [kim2026attack](sources.md#kim2026attack) | 3 | 4 | 4 | 3 | 0 | Broad and systematic, and it compares what real coding agents defend against |
| 47 | 72 | [nasr2025attacker](sources.md#nasr2025attacker) | 4 | 4 | 3 | 2 | 1 | Broke 12 published defences, most above 90%. The strongest reason not to trust a filter |
| 47 | 72 | [spracklen2025we](sources.md#spracklen2025we) | 3 | 3 | 4 | 2 | 3 | Large, peer reviewed measurement of a neighbouring risk that injection now builds on |
| 50 | 71 | [agache2020firecracker](sources.md#agache2020firecracker) | 3 | 3 | 1 | 3 | 4 | Peer reviewed design of the microVM under AWS Lambda, by its maker, with public code |
| 50 | 71 | [docker2026engine](sources.md#docker2026engine) | 3 | 3 | 2 | 3 | 3 | Maintainers' own list of what a container does and doesn't protect |
| 50 | 71 | [schuster2021you](sources.md#schuster2021you) | 3 | 3 | 4 | 3 | 1 | Showed early that public repos can steer a coding assistant; through training, not at run time |
| 50 | 71 | [wu2026alibi](sources.md#wu2026alibi) | 3 | 3 | 4 | 3 | 1 | Strong adaptive attack with a cheap defence that works; two bug classes only |
| 54 | 70 | [cohen2026week](sources.md#cohen2026week) | 3 | 3 | 1 | 4 | 2 | Escapes from four agents' sandboxes, several with fixes and advisories |
| 54 | 70 | [gao2026delegation](sources.md#gao2026delegation) | 3 | 3 | 2 | 4 | 1 | Clean experiment with a finding users can act on; few models, and code not found |
| 54 | 70 | [github2025warning](sources.md#github2025warning) | 3 | 2 | 2 | 3 | 4 | The platform's own record of its fix |
| 54 | 70 | [socket2026trapdoor](sources.md#socket2026trapdoor) | 3 | 3 | 1 | 4 | 2 | Real packages that plant hidden text in agent files, on three registries at once |
| 54 | 70 | [unit422026chaindrop](sources.md#unit422026chaindrop) | 4 | 3 | 1 | 3 | 2 | Thorough analysis of a worm that starts from agent hooks |
| 59 | 68 | [chowdhury2026pkgscanarena](sources.md#chowdhury2026pkgscanarena) | 1 | 2 | 4 | 4 | 3 | The benchmark nearest to scanning packages with a model; results not seen |
| 59 | 68 | [docker2026sandboxes](sources.md#docker2026sandboxes) | 2 | 3 | 1 | 4 | 3 | Made for agents, and frank about what is still shared |
| 59 | 68 | [fu2026cari](sources.md#fu2026cari) | 3 | 3 | 3 | 3 | 1 | Shows a channel that a repo scan can't see, at scale; toy apps and no public code |
| 59 | 68 | [microsoft2026trust](sources.md#microsoft2026trust) | 3 | 3 | 2 | 3 | 2 | States what the editor blocks before you trust a folder, agents included |
| 63 | 66 | [day2026workspace](sources.md#day2026workspace) | 2 | 2 | 4 | 4 | 1 | Peer reviewed and on our exact subject, but its page gives no rates and we read only that |
| 63 | 66 | [li2026repoguardbench](sources.md#li2026repoguardbench) | 2 | 2 | 4 | 4 | 1 | The closest benchmark to our question, but small local models and only the abstract read |
| 63 | 66 | [maloyan2026prompt](sources.md#maloyan2026prompt) | 2 | 2 | 4 | 4 | 1 | The survey on our exact subject; its own counts differ between abstract and text |
| 63 | 66 | [mcguinness2026how](sources.md#mcguinness2026how) | 3 | 3 | 1 | 4 | 1 | A maker describes its own failures, with numbers |
| 63 | 66 | [rashidi2026balkanization](sources.md#rashidi2026balkanization) | 2 | 2 | 4 | 4 | 1 | Short map of the field that names what nobody has measured; single author, no experiments |
| 68 | 65 | [chennabasappa2025llamafirewall](sources.md#chennabasappa2025llamafirewall) | 3 | 3 | 1 | 2 | 4 | Measured, open and in use at its maker; its checks see text at run time, not a repo |
| 68 | 65 | [docker2026rootless](sources.md#docker2026rootless) | 3 | 3 | 2 | 2 | 3 | Clear on what running without root removes |
| 68 | 65 | [docker2026seccomp](sources.md#docker2026seccomp) | 3 | 3 | 2 | 2 | 3 | Exact description of the default filter |
| 68 | 65 | [github2026npm](sources.md#github2026npm) | 3 | 3 | 2 | 2 | 3 | Official notice of the change that removes the most common way to run code at install |
| 68 | 65 | [liu2026agentskills](sources.md#liu2026agentskills) | 3 | 3 | 3 | 2 | 2 | Large, early survey of skills; flags, not confirmed attacks |
| 68 | 65 | [noirotferrand2026npm](sources.md#noirotferrand2026npm) | 3 | 2 | 1 | 4 | 2 | A real package built against AI scanners; its effect on scanners was not tested |
| 68 | 65 | [wang2026landscape](sources.md#wang2026landscape) | 3 | 3 | 4 | 2 | 1 | Solid survey plus a benchmark; agents in general, one model |
| 75 | 64 | [openai2026sandbox](sources.md#openai2026sandbox) | 2 | 3 | 1 | 4 | 2 | Names the mechanism on each system; says little about gaps |
| 75 | 64 | [pezo2026promptmink](sources.md#pezo2026promptmink) | 3 | 3 | 1 | 3 | 2 | Long campaign tracked across packages; that agents were the target is a reading |
| 75 | 64 | [thornton2026can](sources.md#thornton2026can) | 3 | 3 | 2 | 3 | 1 | A rare negative result with 14,000 evaluations, but the comments did not adapt |
| 78 | 61 | [beurerkellner2025design](sources.md#beurerkellner2025design) | 2 | 3 | 3 | 3 | 1 | Practical patterns with a section on coding agents; no experiments |
| 78 | 61 | [daelman2025promptpwnd](sources.md#daelman2025promptpwnd) | 3 | 2 | 1 | 4 | 1 | Found the CI pattern in real projects, and Google fixed one within days |
| 78 | 61 | [souppaya2017application](sources.md#souppaya2017application) | 3 | 3 | 4 | 2 | 0 | A standards body on container risk; from 2017, before agents |
| 81 | 60 | [beurerkellner2026toxicskills](sources.md#beurerkellner2026toxicskills) | 3 | 3 | 1 | 3 | 1 | Early count of bad skills, made with the maker's own scanner |
| 81 | 60 | [willison2025lethal](sources.md#willison2025lethal) | 2 | 2 | 3 | 3 | 2 | A clear rule of thumb for users, and code hosts are among its examples |
| 83 | 59 | [karliner2025rules](sources.md#karliner2025rules) | 2 | 2 | 1 | 4 | 2 | Early report on poisoned rule files, after which GitHub changed its site |
| 83 | 59 | [liu2023prompt](sources.md#liu2023prompt) | 3 | 3 | 4 | 1 | 1 | Broad test on real apps; not about code, and no code found |
| 83 | 59 | [milanta2025github](sources.md#milanta2025github) | 3 | 2 | 1 | 3 | 2 | The case that made toxic flows known, with a full trace; one scenario |
| 86 | 55 | [chismon2025prompt](sources.md#chismon2025prompt) | 2 | 3 | 4 | 2 | 0 | Plain advice from a government body: plan for injection, don't expect a cure |
| 86 | 55 | [vassilev2025adversarial](sources.md#vassilev2025adversarial) | 3 | 3 | 4 | 1 | 0 | The official vocabulary, from a standards body |
| 88 | 54 | [owasp2025agentic](sources.md#owasp2025agentic) | 2 | 2 | 4 | 2 | 1 | Common list of agent risks, with supply chain in it; we read the announcement |
| 88 | 54 | [owasp2025llm01](sources.md#owasp2025llm01) | 2 | 2 | 4 | 2 | 1 | A common reference; general and without evidence of its own |
| 90 | 51 | [hines2024defending](sources.md#hines2024defending) | 2 | 3 | 1 | 2 | 2 | Simple idea, but tested by its maker on weak attacks and later broken |
| 90 | 51 | [lakshmanan2026websites](sources.md#lakshmanan2026websites) | 2 | 1 | 3 | 3 | 1 | Only a news report could be read; no theft confirmed |
| 90 | 51 | [perez2022ignore](sources.md#perez2022ignore) | 2 | 2 | 3 | 1 | 3 | Early paper on the attack, with a public framework; GPT-3 only and not about code |
| 90 | 51 | [wang2026whenskills](sources.md#wang2026whenskills) | 1 | 1 | 4 | 4 | 0 | Exactly our case of hidden comments, but two models and no counts |
| 90 | 51 | [willison2022prompt](sources.md#willison2022prompt) | 2 | 2 | 3 | 1 | 3 | Named the problem and saw why quoting doesn't fix it; not about code |
| 95 | 50 | [apple2017sandboxexec](sources.md#apple2017sandboxexec) | 2 | 2 | 2 | 2 | 2 | Shows that macOS agents rely on a tool Apple calls deprecated; an old copy on a third party's site |
| 96 | 49 | [singh2026shaihulud](sources.md#singh2026shaihulud) | 2 | 2 | 1 | 3 | 1 | Useful timeline of the worm family; mostly retells other reports |
| 97 | 44 | [wallace2024instruction](sources.md#wallace2024instruction) | 3 | 3 | 1 | 1 | 0 | Training method from a model maker; no code and no numbers on sizes |

Not ranked yet: [bustan2026ironwallet](sources.md#bustan2026ironwallet), [harush2026wallet](sources.md#harush2026wallet), [ossf2026mcpfetchkit](sources.md#ossf2026mcpfetchkit), [constantin2026github](sources.md#constantin2026github), [likhith2026litellm](sources.md#likhith2026litellm), [li2026carried](sources.md#li2026carried), [kumar2026security](sources.md#kumar2026security), [paz2026skillspector](sources.md#paz2026skillspector), [anthropic2026manifest](sources.md#anthropic2026manifest), [openai2026mcp](sources.md#openai2026mcp), [opencode2026mcp](sources.md#opencode2026mcp), [lempert2026hulud](sources.md#lempert2026hulud), [likhith2026mcp](sources.md#likhith2026mcp), [safedep2026four](sources.md#safedep2026four), [microsoft2026label](sources.md#microsoft2026label), [microsoft2026local](sources.md#microsoft2026local), [aws2026kiro](sources.md#aws2026kiro), [chaklosh2026when](sources.md#chaklosh2026when), [github2026hooks](sources.md#github2026hooks), [microsoft2026agenthooks](sources.md#microsoft2026agenthooks), [kiro2026hooks](sources.md#kiro2026hooks), [opencode2026plugins](sources.md#opencode2026plugins).

## Tools

| Criterion | Weight | What a 4 means |
|---|---|---|
| relevance | 30% | Reads a whole repo for text and settings that steer a coding agent |
| evidence | 25% | Results measured by someone other than the maker, or by us, and good ones |
| safe_use | 20% | Works offline, runs nothing from the repo, and says what it sends out |
| upkeep | 15% | Clear licence, recent release, more than one maintainer |
| candour | 10% | States what it misses |

| Rank | Score | Entry | relevance | evidence | safe_use | upkeep | candour | Why |
|---|---|---|---|---|---|---|---|---|
| 1 | 74 | [skill-scanner](tools.md#skill-scanner) | 2 | 3 | 3 | 4 | 4 | Few false alarms and honest figures, but made for skills: it caught 5 of our 36 |
| 2 | 70 | [shallnotparse](tools.md#shallnotparse) | 4 | 1 | 4 | 1 | 4 | Covers the whole repo offline and lists its gaps. Only its maker has measured it, and it missed most reworded attacks |
| 3 | 66 | [ctxsentry](tools.md#ctxsentry) | 3 | 1 | 4 | 2 | 4 | Reads the whole repo offline and says what gets past it; perfect scores only on its own samples |
| 3 | 66 | [ipi-scan](tools.md#ipi-scan) | 2 | 3 | 3 | 2 | 4 | From the best field study, with its data public; hidden text on GitHub only |
| 3 | 66 | [skillspector](tools.md#skillspector) | 2 | 3 | 2 | 4 | 3 | Best pattern scanner in our test by a little, with more false alarms, and it sends content out by default |
| 6 | 61 | [guarddog](tools.md#guarddog) | 1 | 3 | 3 | 4 | 2 | Mature malware scanner that runs sandboxed; doesn't look for text aimed at AI |
| 6 | 61 | [repo-inject-guard](tools.md#repo-inject-guard) | 3 | 1 | 3 | 2 | 4 | Close to our aim, reads issues too, and always says what it did not inspect |
| 8 | 60 | [mirsad](tools.md#mirsad) | 3 | 1 | 4 | 1 | 3 | Whole repo, offline, and links an instruction to its effect; one early release |
| 8 | 60 | [zizmor](tools.md#zizmor) | 1 | 2 | 4 | 4 | 2 | Careful linter for GitHub Actions; no rule about agents that we could find |
| 10 | 55 | [ghost-scan](tools.md#ghost-scan) | 2 | 1 | 4 | 1 | 4 | Offline and frank; one commit |
| 10 | 55 | [promptwarden](tools.md#promptwarden) | 2 | 1 | 4 | 1 | 4 | Offline, small and frank; three commits old |
| 12 | 54 | [agentcheck](tools.md#agentcheck) | 2 | 1 | 3 | 2 | 4 | Clear about its limits, with a small field check by its maker |
| 12 | 54 | [cloneguard](tools.md#cloneguard) | 3 | 1 | 2 | 2 | 3 | Closest in aim: scans before launch and while the agent runs; only its maker has measured it |
| 12 | 54 | [gh-prompt-scan](tools.md#gh-prompt-scan) | 2 | 1 | 3 | 2 | 4 | Small and clear about its limits; workflows only |
| 15 | 52 | [agentshield](tools.md#agentshield) | 2 | 1 | 3 | 3 | 2 | Wide rules for one agent's settings; made for your own setup rather than a stranger's repo |
| 15 | 52 | [sisakulint](tools.md#sisakulint) | 2 | 1 | 3 | 3 | 2 | Has five rules for agents in workflows, more than any other linter we read |
| 17 | 50 | [agentic-actions-auditor](tools.md#agentic-actions-auditor) | 2 | 1 | 2 | 3 | 3 | Careful method for agents in CI from a respected firm; an agent carries it out, so results vary |
| 18 | 49 | [llamafirewall](tools.md#llamafirewall) | 1 | 3 | 2 | 2 | 2 | Measured in a paper, but it guards an app at run time |
| 19 | 48 | [parry-guard](tools.md#parry-guard) | 1 | 1 | 3 | 3 | 3 | Run-time guard with local models that treats doubt as unsafe; early |
| 20 | 46 | [mcp-scanner](tools.md#mcp-scanner) | 1 | 1 | 2 | 4 | 3 | Current and documented, for tool servers rather than repos |
| 21 | 45 | [medusa](tools.md#medusa) | 2 | 1 | 2 | 3 | 1 | Very wide, with a repo mode; loud claims, own numbers that disagree, and a strong copyleft licence |
| 22 | 44 | [claude-hooks](tools.md#claude-hooks) | 1 | 1 | 3 | 2 | 3 | Easy extra warning inside one agent; patterns only, and it doesn't block |
| 23 | 42 | [code-threat-scan](tools.md#code-threat-scan) | 2 | 1 | 3 | 1 | 1 | Same question as ours, before running a stranger's repo; no limits or results stated |
| 23 | 42 | [ramparts](tools.md#ramparts) | 1 | 1 | 2 | 3 | 3 | For tool servers, by a company; read from its package page |
| 25 | 41 | [agent-scan](tools.md#agent-scan) | 1 | 1 | 1 | 4 | 3 | Good for what is installed on a machine; needs an account and sends content out |
| 26 | 39 | [ai-infra-guard](tools.md#ai-infra-guard) | 1 | 1 | 1 | 4 | 2 | Broad and active, but mostly for running systems, with little said about data |
| 27 | 38 | [cleaner-code](tools.md#cleaner-code) | 2 | 1 | 2 | 1 | 1 | Adds a local model to eight checks; claims without figures, and two licences named |
| 28 | 32 | [clawcare](tools.md#clawcare) | 1 | 1 | 2 | 1 | 2 | Skills and shell commands only, by its own list; young project |

## Isolation approaches

| Criterion | Weight | What a 4 means |
|---|---|---|
| strength | 30% | Holds even when the code inside is hostile and the kernel has bugs |
| coverage | 25% | Covers the whole agent: commands, file tools, hooks, MCP servers and the network |
| evidence | 20% | Independent study, a standard or a long public record backs it |
| secrets | 15% | Keeps credentials and data from leaving, even after a successful injection |
| ease | 10% | Little work to set up and to live with |

| Rank | Score | Entry | strength | coverage | evidence | secrets | ease | Why |
|---|---|---|---|---|---|---|---|---|
| 1 | 85 | [microvm](isolation.md#microvm) | 4 | 4 | 4 | 2 | 1 | The only option here with a kernel of its own. Secrets still depend on what you pass in |
| 2 | 70 | [gvisor](isolation.md#gvisor) | 3 | 3 | 4 | 1 | 2 | Strong record and a clear model, at the price of compatibility |
| 2 | 70 | [no-credentials](isolation.md#no-credentials) | 3 | 2 | 3 | 4 | 2 | Works even when every wall fails |
| 4 | 62 | [allowlist](isolation.md#allowlist) | 2 | 2 | 3 | 4 | 2 | The wall that stops theft. Weak only where the list is long |
| 5 | 60 | [rootless](isolation.md#rootless) | 2 | 3 | 3 | 1 | 3 | Removes the worst outcome of a container escape for little work |
| 6 | 59 | [os-sandbox](isolation.md#os-sandbox) | 2 | 3 | 2 | 2 | 3 | Light and able to cover the whole agent, but only as good as its rules |
| 7 | 58 | [container](isolation.md#container) | 1 | 3 | 4 | 1 | 3 | Well studied, and the studies show how it fails |
| 8 | 55 | [devcontainer](isolation.md#devcontainer) | 1 | 3 | 3 | 1 | 4 | The easiest to live with, and no protection from the repo that supplies it |
| 9 | 49 | [filters](isolation.md#filters) | 2 | 1 | 4 | 0 | 3 | Useful layers that isolate nothing by themselves |
| 10 | 42 | [agent-sandbox](isolation.md#agent-sandbox) | 1 | 1 | 3 | 1 | 4 | Worth switching on, but bypassed again and again |
| 11 | 40 | [no-install](isolation.md#no-install) | 1 | 1 | 3 | 1 | 3 | Closes the commonest door, but only that one |
| 12 | 38 | [restricted-mode](isolation.md#restricted-mode) | 1 | 1 | 2 | 1 | 4 | Free and useful for reading, and gone after one click |

## People and groups

Their tables are in [people-and-groups.md](people-and-groups.md).

## History

Every ranking is a file in [history](history) that is never changed afterwards. Together they are one long table for charts: date, list, id, rank, score, marks, Chad's rank, change, reason.

| Date | Change | Ranked |
|---|---|---|
| [2026-12-31](history/2026-12-31.csv) | First ranking | 97 sources, 28 tools, 12 isolation, 95 groups, 83 people |
