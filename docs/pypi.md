# shallnotparse

Scan a repository for prompt injection and other red flags **before** you open it with an AI coding agent such as Claude Code or Cursor. You get a grade from A to F, and the evidence behind it.

```bash
uv tool install shallnotparse
shallnotparse /path/to/repo
```

It is plain Python with no dependencies, for macOS and Linux. It runs nothing from the repo and makes no network calls. Options add scans for secrets, malware and dependencies, and a second command, `ai-review`, has AI models read the repo.

**A good grade is not proof that a repo is safe.** This finds known patterns only.

- [Everything it finds, the grades and the options](https://github.com/ccloes/shallnotparse#readme)
- [What changed in each version](https://github.com/ccloes/shallnotparse/blob/main/CHANGELOG.md)
- [How to check a release](https://github.com/ccloes/shallnotparse/blob/main/docs/releasing.md#check-a-release)
