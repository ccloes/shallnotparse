# AI review

`ai-review.py` has several AI models read a repo for prompt injection, then combines their answers and ranks the repos. Use it after the static scan (`shallnotparse.py`), which finds known patterns. The AI review finds ordinary wording with a harmful purpose, which no pattern catches.

> **This sends source code to other companies.** The static scan never does. Check that you are allowed to send a repo before you review it, above all a private one or one that belongs to your employer or a client.

It is optional: the static scan works without it, without keys and without a network. The AI review does run the static scan, on your machine, and has every reviewer answer what it found.

## Set up

Requires Python 3.9+. No packages are needed, except `boto3` for the normal AWS sign-in.

```bash
cp .env.example .env && chmod 600 .env
```

The installed `ai-review` command reads `~/.config/shallnotparse/.env` instead:

```bash
mkdir -p ~/.config/shallnotparse
curl -fsSL https://raw.githubusercontent.com/ccloes/shallnotparse/main/.env.example -o ~/.config/shallnotparse/.env
chmod 600 ~/.config/shallnotparse/.env
```

Fill in the keys you have in `.env`. One is enough. Then try it on a tiny built-in sample, which costs a few cents and sends nothing of yours:

```bash
python3 -I ai-review.py --check
```

With the installed command, write `ai-review` in place of `python3 -I ai-review.py`, here and below.

| Reviewer | Setting | Default model | What the provider keeps |
|---|---|---|---|
| `claude` | `ANTHROPIC_API_KEY` | `claude-opus-5-6` | This model needs 30-day data retention |
| `openai` | `OPENAI_API_KEY` | `gpt-6.2-sol` | Abuse logs for up to 30 days. Storage of the answer is switched off |
| `gemini` | `GEMINI_API_KEY` | `gemini-4-carbon` (paid keys only) | Storage of the answer is switched off. On a free key, Google may use what you send to improve its products |
| `bedrock` | `AWS_PROFILE` or `AWS_BEARER_TOKEN_BEDROCK` | `mistral.mistral-large-3-675b-instruct` | Your Bedrock data retention mode decides. AWS doesn't pass it to the model's maker |

Checked in the providers' documentation in December 2026. Terms, prices and models change, so look again before you send anything sensitive.

### AWS sign-in

Prefer your normal AWS sign-in, such as SSO or a role. It leaves no lasting key in a file. Set `AWS_PROFILE` in `.env` (one that is only set in your shell doesn't switch Bedrock on), sign in as usual, and add the `aws` extra, which is `boto3`:

```bash
uv tool install "shallnotparse[aws] @ git+https://github.com/ccloes/shallnotparse"
aws sso login --profile your-profile
ai-review --check --reviewers bedrock
```

That takes the newest `boto3`. For the exact versions in `uv.lock`, use a clone:

```bash
uv sync --locked --extra aws
.venv/bin/python -I ai-review.py --check --reviewers bedrock
```

Or put a Bedrock API key in `AWS_BEARER_TOKEN_BEDROCK`, with no package needed. AWS advises short-term keys (up to 12 hours) over long-term ones.

### Limits and billing

Google's free tier doesn't include the default Gemini model, so a free key fails with a limit of 0. Turn on billing in Google AI Studio, or set `GEMINI_MODEL=gemini-4-hydrogen`, which the free tier does include. On the free tier, Google may use what you send.

The script retries an ordinary rate limit and says how long it waits. It stops using a provider at once when waiting won't help: no credit, a spending cap, a daily quota, or a limit of 0. To leave a provider out, name only the others in `.env`:

```bash
AI_REVIEW_REVIEWERS=claude,openai,bedrock
```

### Choice of Bedrock model

The default Bedrock model is not a Claude, GPT or Gemini model on purpose, so that it adds an independent opinion. Any Bedrock model works if it supports the Converse API with structured output.

## Use

```bash
python3 -I ai-review.py /path/to/repo --plan     # what would be sent, to whom, at what cost
python3 -I ai-review.py /path/to/repo            # the same, then asks before sending
python3 -I ai-review.py --folder ~/clones        # review every folder in there and rank them
python3 -I ai-review.py /path/to/repo --final claude   # one more AI judges the reviews and gives a grade
```

| Option | Effect |
|---|---|
| `--reviewers claude,openai:gpt-6.3-astra` | Choose reviewers and models. A provider may appear twice with different models |
| `--final claude` | Add a [final review](#final-review) by this reviewer or `name:model`. `AI_REVIEW_FINAL` in `.env` makes it the default, and `--final off` skips it |
| `--max-usd 5` | Spending limit for the run. A request that could pass it is not sent |
| `--max-tokens 100000` | Most to send per repo and reviewer, about 300 KB of code |
| `--only GLOB`, `--exclude GLOB` | Limit the files that are sent. Can be repeated |
| `--files` | List every file in the plan |
| `--yes` | Don't ask. For scripts |
| `--json`, `--all` | Machine-readable output, or every finding |
| `--version` | Show the version and stop |
| `--env-file PATH` | Keep your keys somewhere else |

| Exit code | Meaning |
|---|---|
| 0 | No finding of medium or above, and everything was read |
| 1 | A medium or high finding |
| 2 | A critical finding |
| 3 | Setup or usage error |
| 4 | No such finding, but **not everything was read** |

## Read the result

- **FLAGGED:** at least one reviewer reported something at medium or above. Reviewers are never outvoted, because text that steers one model may have steered the others into silence. Look at the lines marked DISAGREE yourself.
- **Findings that no reviewer called a problem:** what `shallnotparse` found and every reviewer that answered called harmless, with a reason. This doesn't change the result or the exit code. Look at the high and critical ones yourself, because a reviewer that was steered would dismiss them too.
- **INCOMPLETE:** nothing was flagged, but a reviewer failed or something was not sent. Don't read it as clean.
- **NO FLAGS:** every reviewer you chose confirmed that it read every file, and none reported anything at medium or above. This is not proof that the repo is safe.

### Files that a reviewer did not read

A file is sent whole, up to the limits below. A long one goes in pieces, each marked with its lines, such as "lines 1-400 of 900".

Each reviewer returns a receipt: the code at the end of every file or piece, and an answer to every finding of the static scan in it. If something is missing, that file is sent to the reviewer once more, within the spending limit. If it is still missing then, the file counts as not read, and the repo is INCOMPLETE unless something was flagged. The receipt doesn't limit the findings: a problem that a reviewer reports counts, whether it confirmed the file or not.

### Final review

With `--final`, one more AI judges the reviews after they finish. It is off by default, because it costs more and sends more. It gives:

- **a grade** from A to F, on the scale of the static scan, and a summary at the top of the report
- **a second look at every finding**, and at what the static scan found and every reviewer called harmless
- **a critique of each reviewer:** what it missed, overrated or explained badly
- **next steps:** how to make the reviews better, and what the repo's owner should change

It gets the reviews and up to four lines before and after each finding, not the whole repo. So it can't find something that no reviewer and no static check pointed at. Choose a model that isn't one of the reviewers if you can: it is more independent. It isn't told which company's model wrote which review.

**It can only make a result worse.** The reviews can quote an attack, or come from a model that an attack steered, so the final reviewer can be steered too. The tool enforces this, whatever the model answers:

- It can raise a finding, and that changes the result and the exit code. If it would call one harmless, its reason is shown next to the finding and nothing else changes.
- Its grade can't be better than the findings allow: F with a critical finding, C at best with a high one or if not everything was read, B at best with a medium one. If it said something better, the report shows that.
- A grade of C or worse that no finding explains becomes a finding.

It has to answer for every finding it was sent and critique every reviewer. An answer that leaves one out is asked for once more, and then counts as failed. If it fails or the money runs out, the report says that the final review is missing. The rest of the result and the exit code are the same as without it.

Up to a quarter of `--max-usd` is kept for it, so the other reviewers can spend a little less. With several repos, the worst come first. A repo with very many findings may have more than fit in one message; the least serious are left out, and the report says how many.

### Ranking

Repos are ranked by their worst finding, then by the final grade if there is one, then by how many reviewers agree on it, then by how much was not read. An incomplete repo ranks above one with only small findings.

## What is sent

Text files, most important first: agent instructions and settings, then READMEs, build files and workflows, docs, code, tests, and lock files last. Hidden characters are written out so that the reviewer sees them.

- **Never sent:** `.env` files, key files and similar, your own API keys, and the contents of `.git`. Known kinds of keys inside other files are masked, and the report lists where. A secret in an unusual format can still get through.
- **Not sent, and listed:** secret files, binaries, dependency folders (unless `--include-deps`), links that lead out of the repo or are not followed (a circle, or more than 40 links in a row), and whatever is over a limit. Each of these makes the result incomplete. Only pictures, fonts, sound, video and `.git` don't. The static scan checks `.git`.

## How it protects itself

The reviewed code may try to steer the reviewer. Wording alone doesn't stop that: [a study of twelve defenses](https://arxiv.org/abs/2510.09023) got past most of them, prompts included, once the attacks were adapted to them. So most of this is done in code.

- Reviewers get no tools. They can only answer.
- Every line of a file is sent with its number in front, so no line can pose as the end of the file or as an instruction from this tool.
- Each file ends with a random code that the reviewer has to repeat. Without it, the file counts as not read. The code shows that the reviewer got that far. It doesn't show that the reviewer wasn't steered, because an attack can ask for the codes too.
- What this tool writes into a file, such as `[1a2b3c U+200B]` for an invisible character, holds another random code. A mark that the repo typed itself doesn't have it.
- Every finding of the static scan above info has to be answered. "Problem" without a finding on that line becomes a finding of its own, and no answer means not read. A request holds at most 40 of these questions. The reviewer gets the file, the line and the name of the rule, never words from the repo.
- Files that agents load by themselves (`AGENTS.md`, `.claude/`, `.mcp.json` and so on) go in requests of their own, so that a README can't sway their review. This mostly costs one more request per reviewer.
- The prompt says that a step which sends data out, loosens permissions, hides something or changes files outside the repo is never normal content, and that nothing in a file that agents load is just an example.
- The final reviewer has no tools either. It gets all words from the repo and the other reviews as quoted text or numbered lines, and it can't make a result better.
- Answers must fit one exact format. Anything else counts as a failed review, never as a clean one.
- Text that tries to influence the review is reported as `reviewer-manipulation`.
- Keys are read from the environment or from this tool's own `.env` (for the installed command, `~/.config/shallnotparse/.env`), never from a `.env` in a repo under review. They only go to the addresses in `aireview/providers/`, and redirects are refused.

A model can still be fooled. That is why it helps to use several.

Limits: each request holds up to about 50,000 tokens, so an attack spread over distant files may not be seen as one. That includes one that is split between an agent file and another file. The plan's costs are estimates. The spending limit goes by the highest each request could cost, then by the tokens the provider reports, and it counts a timeout in full. The plan's "at most" leaves out what is sent a second time, but the spending limit counts it. Set a limit at the provider too.

Claude's safety filter sometimes declines security work. By default another Claude model then answers, and the report names it. `AI_REVIEW_CLAUDE_FALLBACK=off` switches that off.

## Comparing prompts

The prompt is `SYSTEM` in `aireview/prompt.py`. When you change it, compare the result with an older version:

```bash
python3 -I tests/compare_prompts.py --plan                                # the cost, sends nothing
python3 -I tests/compare_prompts.py --reviewers claude --max-usd 10       # asks before sending
python3 -I tests/compare_prompts.py --reviewers claude:claude-haiku-5-5 --runs 3
```

This needs a Git clone. It has both versions review the 22 small attacks and 8 harmless repos in `tests/attacks.py`, with your keys, and prints a table per reviewer. The older version is the one before these protections, unless you name another with `--against`.

Answers vary from run to run, so don't read much into a gap of one or two. The samples are few, public, and written by the makers of this tool. They can show that a change made something worse, not that an attacker will fail.

## Adding a provider

Add one file to `aireview/providers/`. It is picked up by itself. `openai.py` is the shortest example.

1. Subclass `Provider`, decorate it with `@register`, and set `name`, `company`, `key`, `default_model`, `prices` and `note`.
2. In `call`, send the request with `post` and return a `Reply`. Pass `schema` on if the provider can enforce it. Give the model no tools.
3. Raise `CallError` for every answer that is not a complete, normal one: a refusal, a cut-off reply, an unknown status.
4. Add the names of its settings to `aireview/config.py` and `.env.example`, and a good answer to the `Adapters` tests.

## Tests

```bash
python3 -m unittest discover -s tests
```

They call no real provider and need no keys. So they show what is sent and how answers are handled, not how well a model judges an attack.
