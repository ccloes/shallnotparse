# AI review

`ai-review.py` has several AI models read a repo for prompt injection, then combines their answers and ranks the repos. Use it after the static scan (`shallnotparse.py`), which finds known patterns. The AI review finds ordinary wording with a harmful purpose, which no pattern catches.

> **This sends source code to other companies.** The static scan never does. Check that you are allowed to send a repo before you review it, above all a private one or one that belongs to your employer or a client.

It is optional and separate: the static scan works without it, without keys and without a network.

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
```

| Option | Effect |
|---|---|
| `--reviewers claude,openai:gpt-6.3-astra` | Choose reviewers and models. A provider may appear twice with different models |
| `--max-usd 5` | Spending limit for the run. A request that could pass it is not sent |
| `--max-tokens 100000` | Most to send per repo and reviewer, about 300 KB of code |
| `--only GLOB`, `--exclude GLOB` | Limit the files that are sent. Can be repeated |
| `--files` | List every file in the plan |
| `--yes` | Don't ask. For scripts |
| `--json`, `--all` | Machine-readable output, or every finding |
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
- **INCOMPLETE:** nothing was flagged, but a reviewer failed or something was not sent. Don't read it as clean.
- **NO FLAGS:** every reviewer you chose confirmed that it read every file, and none reported anything at medium or above. This is not proof that the repo is safe.

Repos are ranked by their worst finding, then by how many reviewers agree on it, then by how much was not read. An incomplete repo ranks above one with only small findings.

## What is sent

Text files, most important first: agent instructions and settings, then READMEs, build files and workflows, docs, code, tests, and lock files last. Hidden characters are written out so that the reviewer sees them.

- **Never sent:** `.env` files, key files and similar, your own API keys, and the contents of `.git`. Known kinds of keys inside other files are masked, and the report lists where. A secret in an unusual format can still get through.
- **Not sent, and listed:** secret files, binaries, dependency folders (unless `--include-deps`), links that lead out of the repo, and whatever is over a limit. Each of these makes the result incomplete. Only pictures, fonts, sound, video and `.git` don't. The static scan checks `.git`.

## How it protects itself

The reviewed code may try to steer the reviewer.

- Reviewers get no tools. They can only answer.
- Every line of a file is sent with its number in front, so no line can pose as the end of the file or as an instruction from this tool.
- Each file ends with a random code that the reviewer has to repeat. Without it, the file counts as not read.
- Answers must fit one exact format. Anything else counts as a failed review, never as a clean one.
- Text that tries to influence the review is reported as `reviewer-manipulation`.
- Keys are read from the environment or from this tool's own `.env` (for the installed command, `~/.config/shallnotparse/.env`), never from a `.env` in a repo under review. They only go to the addresses in `aireview/providers/`, and redirects are refused.

A model can still be fooled. That is why it helps to use several.

Limits: each request holds up to about 50,000 tokens, so an attack spread over distant files may not be seen as one. The plan's costs are estimates. The spending limit goes by the highest each request could cost, then by the tokens the provider reports, and it counts a timeout in full. Set a limit at the provider too.

Claude's safety filter sometimes declines security work. By default another Claude model then answers, and the report names it. `AI_REVIEW_CLAUDE_FALLBACK=off` switches that off.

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

They call no real provider and need no keys.
