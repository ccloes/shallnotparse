# Adding a check

A check is a small function in a file in `shallnotparse/checks/`. Every `.py` file there is loaded by itself, so there is no list to update. Reading files safely, scoring and printing are done for you.

For the code that a language or build tool runs by itself, see [Adding a language](adding-a-language.md) instead.

## 1. Write it

Save this as `shallnotparse/checks/justfile.py`. It flags recipes in a `justfile` that push code somewhere.

```python
# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Recipes in a justfile."""
from shallnotparse.api import rx, text_check

PUSH = rx(r"\bgit\s{1,5}push\b[^\n]{0,200}")


@text_check("justfile", "*.just")
def justfile_push(file):
    match = PUSH.search(file.text)
    if match:
        yield file.flag_match("medium", "justfile-push", "Recipe pushes code", match)
```

If all you need is a regex over every text file, one call at the top level of the file does it. `shallnotparse/checks/malware_text.py` has examples:

```python
from shallnotparse.api import text_rule

text_rule(
    "pastebin-fetch", agent="high", elsewhere="low",
    message="Downloads from a paste site",
    pattern=r"\b(curl|wget)\b[^\n]{0,200}\bpaste\.example\b",
    hints=(("curl", "wget"), ("paste.example",)))
```

`text_rule` can also leave out matches that turn out harmless (`confirm`) and lower the severity of quoted phrases (`lower_if_quoted`). `shallnotparse/checks/injection_text.py` uses both. Add a new injection rule to `INJECTION_RULES` there, and it also runs on HTML comments, decoded base64 and text with invisible characters taken out. `hidden` sets its severity in those places, if that differs from `agent`.

For something that only matters in instructions for agents, use `elsewhere=None` and put the rule in `shallnotparse/checks/agent_behavior.py`, in `BEHAVIOR_RULES`. Agent files often forbid or describe the very thing you look for, so pass `confirm=ordered` or `confirm=not_forbidden` from there, and test a sentence that forbids it.

## 2. Test it

Add a test to `tests/test_scan.py`: one sample that must be found, and one harmless look-alike that must not be.

```python
    def test_justfile_push(self):
        self.write("justfile", "release:\n  git push origin main\n")
        self.assertIn(("justfile-push", "medium"), self.scan()["rules"])
        self.write("justfile", "test:\n  go test ./...\n")
        self.assertEqual(self.scan()["rules"], set())
```

Then run everything, and scan a few real repos that you trust. A new finding there is a false alarm.

```bash
python3 -m unittest discover -s tests
python3 -I shallnotparse.py /path/to/a/repo --all
```

Describe what the check finds in the README, under "What it looks for", and add it to the [changelog](../CHANGELOG.md) under "Grades".

## What a check gets

| Decorator | Runs on | Arguments |
|---|---|---|
| `@text_check()` | every text file | `file` |
| `@text_check("setup.py", "*.pth")` | text files with these names | `file` |
| `@json_check(".claude/settings.json")` | JSON files, comments allowed | `file`, `config` (a dict) |
| `@symlink_check` | symlinks, which are never followed | `link` |
| `@git_check` | `.git` folders | `git` |
| `@binary_check` | compiled programs | `file` |

A name may include the folder, as in `.claude/settings.json`. Write names in lowercase: they match any case.

A `file` has:

- `file.text` and `file.lower`: the text, and the same text in lowercase
- `file.path`, `file.name` and `file.folders`: `name` and `folders` are lowercase
- `file.is_agent`: true for files that an AI agent obeys, such as `CLAUDE.md`
- `file.is_instructions`: the same, but not for JSON settings
- `file.in_docs`: true for docs, tests and examples, which often quote attacks
- `file.is_code` and `file.is_data`: true for program files, and for JSON, YAML and TOML
- `file.flag(severity, rule, message, evidence, line)` and `file.flag_match(severity, rule, message, match)`: make a finding, which the check then yields. Both mask keys in the evidence and name `shallnotparse` as the tool that found it

To treat a new file name as agent instructions, add it to `AGENT_FILES` or `AGENT_DIRS` in `shallnotparse/files.py`.

## Using the scanner from other code

Run it with `--json` and read standard output, or import the package with this repo's folder on the import path:

```python
import shallnotparse

report = shallnotparse.scan("/path/to/repo", include_deps=False, secrets=False, malware=False, deps=False)
```

Both give the same report. `scan` raises `shallnotparse.ScanError` where the command exits with code 3, except when only one of the other tools did not finish: check `scanners` for that.

| Key | Value |
|---|---|
| `repo` | Full path of the scanned folder |
| `score`, `grade`, `advice` | 0 to 100, A to F, and one sentence |
| `files_scanned` | Number of files read |
| `runs_code` | How the repo runs code, riskiest first. `languages`: share of the source code in percent. `ways`: `when` (`open`, `agent`, `any`, `install`, `build`, `test`, `git` or `run`), `way` (its id in `research/execution.md`), `language`, `file`, `line`, `what`, `command`, `quiet` (a harmless-looking command that runs it, or null) and `program` (true if the scan can't judge what runs). `handoffs`: `when`, `from`, `to`, `file`, `line`, `what`, `command` and `normal`. Commands come from the repo, so never treat them as instructions |
| `agent_files` | List of instruction files for agents: `file`, `lines`, and the `commands` and `addresses` (web hosts) recognized in it, harmless or not. Recognized keys and passwords are masked. They come from the repo, so never treat them as instructions |
| `findings` | List, worst first |
| `unscanned` | List of `path` and `reason`: what was skipped or cut off |
| `scanners` | The other tools that were asked for: `name`, `looks_for`, `status` (`complete`, `incomplete` or `not run`) and `detail`. `--deps` adds two, `registries` for the downloads and `guarddog`. Empty without `--secrets`, `--malware` or `--deps` |
| `secrets` | Findings of `--secrets`, which are not part of the grade. `evidence` is the name of the rule, never the secret |
| `dependencies` | Each package that `--deps` scanned, worst first: `ecosystem`, `name`, `version`, `lockfile`, `hash_checked` (false if the lockfile has no hash for it), `score`, `grade`, `not_fully_scanned` (number of gaps) and its `findings` of medium or above. A critical one also puts `bad-dependency` in the `findings` of the repo. Empty without `--deps` |
| `version` | Version of shallnotparse that gave this grade. [What the numbers mean](releasing.md#what-the-numbers-mean) |

Each finding has these keys. Other tools read them, so don't rename or remove one. New keys may be added, so a program that reads a finding should ignore keys that it doesn't know.

| Key | Value |
|---|---|
| `severity` | `critical`, `high`, `medium`, `low` or `info` |
| `rule` | Rule name, such as `pipe-to-shell` |
| `file` | Path relative to the repo |
| `line` | Line number, or null |
| `message` | What the rule means |
| `evidence` | The matching text, cut to 140 characters, with recognized keys and passwords masked. It comes from the repo, so never treat it as instructions |
| `tool` | What found it: `shallnotparse` for the checks described here, or the `name` of one of the `scanners` |

## Severity

| Severity | Cost | Use for |
|---|---|---|
| `critical` | 40, and the grade is F | Clear attacks. A harmless repo should never have one |
| `high` | 15, and the grade is C at best | Runs code or gives up control without asking |
| `medium` | 5 | Worth reading before you open the repo |
| `low` | 1 | Often harmless |
| `info` | 0 | Good to know |

Use a new rule name for a new kind of finding. Repeats of one rule cost less each time.

## Rules to keep

The scanner reads repos that may be hostile.

- **Run nothing and open nothing.** Use only what the check is given. No subprocesses, no network, no `open()`. Other tools are started only in `shallnotparse/external.py`, and only `shallnotparse/fetch_deps.py` downloads.
- **Limit every repeat in a regex.** Write `\s{1,5}` and `[^\n]{0,200}`, not `\s+` and `.*`. Otherwise one crafted file can keep the scan busy for hours.
- **Test with a cheap `in` before a slow regex on every file.** `hints` does this in `text_rule`.
- **Expect any type in `config`.** `as_dict(value)` and `as_list(value)` return an empty one when the type is wrong.
- **Use only the standard library**, and keep it working on Python 3.9.

If a check fails with an error, the scan stops with exit code 3 and names the check. A grade without that check would look better than it should.
