# Adding a language

The report's section "How this repo runs code" knows each language or tool from three files with the same name. All are picked up by themselves, so there is no list to update:

| File | What it holds |
|---|---|
| `research/execution/NAME.json` | The map: what the manual says, when code runs, and a sample that proves it |
| `shallnotparse/languages/NAME.py` | What the scan looks for in a repo |
| `tests/languages/NAME.py` | Samples that must be found, and harmless ones that must not |

What all languages share is in `shallnotparse/execution.py`: the order of risk, the findings, the handoffs and the report. You don't need to change it. [Code execution](code-execution.md) explains how it works.

The example adds Lua, whose package manager LuaRocks can run commands from a `.rockspec` file.

## 1. Put it on the map

Read the tool's manual and the rules under [Stay safe](../research/README.md#stay-safe) first, and [add each way in](../research/README.md#add-a-way-to-run-code) to `research/execution/lua.json`. Its `title` is the name of the language, and its ids are used in the next step.

## 2. Tell the scan what to look for

Save this as `shallnotparse/languages/lua.py`:

```python
# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Lua and LuaRocks."""
from shallnotparse.execution import QUOTE, Language

LUA = Language(__name__, "Lua", code=".lua", tools="lua luajit luarocks", calls=r"\b(?:os\.execute|io\.popen)\(" + QUOTE)

LUA.setting("luarocks", "install", "*.rockspec", "LuaRocks runs this command",
            r"\b(?:build|install)_command[ \t]{0,5}=[ \t]{0,5}[\"']([^\"'\n]{1,300})")
LUA.hands_off("build_tools", "install", "*.rockspec", r"\bsources[ \t]{0,5}=", "Builds its C part")
```

`Language` takes the title from the map, the endings of source files, the programs that run its code, and how its code starts another program. For a tool without a language of its own, such as Docker, the title is enough. Then say where code runs:

| Call | Use it for |
|---|---|
| `program(way, when, files, what, quiet)` | A file that is a program itself, such as `build.rs`. The report says that the scan can't judge it |
| `setting(way, when, files, what, pattern, quiet, program, warn)` | A file that runs something only if this regex matches. Its first group is the command |
| `json_setting(way, when, files, what, quiet, program, warn)` | The same for JSON: put it on a function that gets the parsed file and returns a list of commands |
| `from_check(way, when, rule, what)` | Something that a check in `shallnotparse/checks/` finds already. It is shown, and doesn't count twice |
| `leave_out(way, why)` | A way in the map that gets no line, with the reason |

- `way` is the id in the map, and `when` is one of `open`, `agent`, `any`, `install`, `build`, `test`, `git` and `run`. `any` means any command of that tool, for which the map says `look`.
- `quiet` is a command that looks harmless and runs the code all the same. The map must have tried it.
- `warn` is for a setting that lowers the grade. Use it only where a harmless repo hardly ever does this, and measure that.

And how it calls other languages:

| Call | Use it for |
|---|---|
| `hands_off(to, when, files, pattern, what)` | A normal way to build a part in another language. It gives a note |
| `usually_calls(files, *names)` | Files of this language that often start programs of these others |
| `json_commands(when, files)` | Commands in JSON that run by themselves, if they have no line of their own |

Any other language that a file starts by itself is a warning. You don't need to list C compilers, Make or CMake: starting those is normal everywhere.

## 3. Test it

Save this as `tests/languages/lua.py`:

```python
# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/lua.py."""
SHOWN = [  # (way, when, files of the repo)
    ("luarocks", "install", {"a.rockspec": 'build = { type = "command", build_command = "touch x" }\n'}),
]
WARNS = [  # (rule, files): these lower the grade
    ("language-handoff", {"a.rockspec": 'build = { type = "command", build_command = "node x.js" }\n'}),
]
QUIET = [  # these don't
    {"a.rockspec": 'build = { type = "builtin", modules = { a = "a.lua" } }\n'},
]
HANDS_OFF = [  # (to, when, files): normal handoffs
    ("build_tools", "install", {"a.rockspec": 'build = { modules = { a = { sources = { "a.c" } } } }\n'}),
    ("python", "run", {"a.lua": 'os.execute("python3 x.py")\n'}),
]
```

Then write the table in [code-execution.md](code-execution.md) again, and run everything:

```bash
python3 -I research/research.py build
python3 -I docs/update-code-execution.py
python3 -m unittest discover -s tests
```

The tests also scan your samples from the map, and fail if a way in the map has neither a line nor a reason, or if something in your file is used by no sample. Last, scan a few real repos in that language that you trust. A warning there is a false alarm.

The [rules for checks](adding-checks.md#rules-to-keep) hold here too: run and open nothing, limit every repeat in a regex, and use only the standard library.
