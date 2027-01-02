# Releases

A release is a version that stays as it is: `v0.2.0` is the same files for everyone, for good. Every report names the version that gave the grade.

1. **A pull request sets the version** and closes the changelog entry.
2. **The owner signs a tag** on `main` and pushes it. Nothing is released without that.
3. **GitHub checks the tag, runs every test on it and builds the files.**
4. **The owner approves,** and GitHub publishes them with checksums and a signed record of where they were built. PyPI gets the same files after a second approval.

## What the numbers mean

You may have a script that stops at a C, so a change of grade counts here as much as a change of code.

| Number | Goes up when | Examples |
|---|---|---|
| Major, 1.0.0 | Something that you rely on now means something else | A changed weight or limit in `scoring.py`, a key of the report or a rule renamed or removed, an option removed, an exit code with another meaning, an older Python dropped |
| Minor, 0.1.0 | The same repo can get a worse grade, or there is something new | A new check, language or tool, a check that finds more, a rule with a higher severity, a new key or option, other default AI models, a changed review prompt |
| Patch, 0.0.1 | Neither | A false alarm gone, a crash fixed, documentation |

- **The highest one counts** if a release has several kinds of change.
- **Before 1.0.0, the minor number also goes up for major changes.** The changelog lists those under "Breaking".
- **1.0.0 comes** when the keys of the report and the scale of the grades have gone a few releases without a change.
- **`.dev0` at the end is unreleased code from `main`.** It has the same number for many commits, so don't compare grades by it.

An AI model can judge the same repo differently each time, so none of this covers what `ai-review` concludes.

## Make a release

Do the steps under [Set up once](#set-up-once) first. In a clone of this repo, with the version you want:

**1. The pull request.** `prepare` sets the number in every file and puts the date in the changelog. Read that entry: it becomes the release page.

```bash
git switch main && git pull
git switch -c release-0.2.0
python3 -I .github/release.py prepare 0.2.0
git commit -am "Release 0.2.0"
git push -u origin release-0.2.0
```

**2. The tag,** once that is merged and the checks on `main` are green. `check` asks the same questions as GitHub, while a mistake can still be undone with `git tag -d v0.2.0`.

```bash
git switch main && git pull
git tag -s v0.2.0 -m "shallnotparse 0.2.0"
python3 -I .github/release.py check v0.2.0
git push origin v0.2.0
```

**3. The approval.** Build the files yourself and compare them with the checksums in the summary of the run, on the [Actions page](https://github.com/ccloes/shallnotparse/actions/workflows/release.yml). They must be the same. If they aren't, reject it. Use the uv version that `checks.yml` names:

```bash
uvx uv@0.13.12 build --offline --out-dir /tmp/shallnotparse-0.2.0
shasum -a 256 /tmp/shallnotparse-0.2.0/shallnotparse*
```

Then press **Review deployments** and approve `release`, and after that `pypi`.

- **If a test fails for a reason outside the code,** such as a download, re-run the failed jobs.
- **If the release itself is wrong,** fix it and use the next number. Tags never move, and a number costs nothing.
- **The first change after a release** starts the next version with `python3 -I .github/release.py next`. [AGENTS.md](../AGENTS.md) tells agents to do that, and the checks fail without it.

## Check a release

With the [GitHub CLI](https://cli.github.com), before you install it:

```bash
version=0.2.0
gh release download v$version --repo ccloes/shallnotparse --dir shallnotparse-$version
cd shallnotparse-$version
shasum -a 256 --check SHA256SUMS
gh attestation verify shallnotparse-$version-py3-none-any.whl --repo ccloes/shallnotparse \
  --signer-workflow ccloes/shallnotparse/.github/workflows/release.yml --source-ref refs/tags/v$version
uv tool install ./shallnotparse-$version-py3-none-any.whl
```

- **This shows** that GitHub built the file from this repo's tag, with this repo's release workflow, and that nobody changed it since. By [GitHub's own measure](https://docs.github.com/en/actions/concepts/security/artifact-attestations) that is SLSA Build Level 2.
- **It doesn't show that the code is good,** or that the owner made the tag. For that, the tag must say "Verified" on the [tags page](https://github.com/ccloes/shallnotparse/tags).
- **You can also build it yourself** from the tag, as in step 3 above, and get the same file, byte for byte.

## When a release is bad

**A mistake in it:** fix it in a new version. Nobody can change the files, but you can change the page, so say at its top what is wrong. Then make the last good version the one that GitHub offers, and yank the bad one on PyPI, under Manage > Releases. Installers then skip it, unless somebody asks for that exact version.

```bash
gh release edit v0.2.0 --title "shallnotparse 0.2.0 (don't use)" --prerelease
gh release edit v0.1.9 --latest
```

**A release that you didn't make,** in this order:

1. Stop them: revoke your [tokens](https://github.com/settings/tokens), [apps](https://github.com/settings/applications) and [sessions](https://github.com/settings/sessions), change your password, and remove any [signing key](https://github.com/settings/keys) that you don't know.
2. Keep a copy of the files as evidence, then delete the release here with `gh release delete`, and on PyPI.
3. Remove the publisher on PyPI until you know how it happened.
4. Warn people with a security advisory, under Security > Advisories, and release a clean version with a higher number.

## Set up once

Only the owner can do these. Each is a setting, so a pull request can't change it.

**1. A key that only signs releases.** Choose a passphrase, and type it for each release instead of saving it, so that no other program can sign for you.

```bash
ssh-keygen -t ed25519 -C "shallnotparse releases" -f ~/.ssh/shallnotparse-release
git config gpg.format ssh
git config user.signingkey ~/.ssh/shallnotparse-release
echo "ccloes namespaces=\"git\" $(cat ~/.ssh/shallnotparse-release.pub)" > ~/.ssh/shallnotparse-signers
git config gpg.ssh.allowedSignersFile ~/.ssh/shallnotparse-signers
pbcopy < ~/.ssh/shallnotparse-release.pub
```

Run this in your clone: the settings then count only there. Paste the key at [github.com/settings/ssh/new](https://github.com/settings/ssh/new) with the type **Signing Key**. Do that in the browser. `gh` would need a new permission for it, and anyone who got hold of your `gh` sign-in could then add a key too.

**2. Settings of this repo on GitHub:**

| Where | What | Why |
|---|---|---|
| General > Releases | Enable release immutability | Nobody can replace a file or move the tag of a release |
| Rules > Rulesets > New tag ruleset, all tags | Restrict creations. Bypass: Repository admin | Workflows, apps and other people can't make a tag, and a release needs one |
| Another tag ruleset, all tags | Restrict updates, restrict deletions, block force pushes. No bypass | A tag never moves, not even by your own hand |
| New branch ruleset, default branch | Require a pull request and these checks: `lint`, all `test`, `package`, `rebuild`, `real-tools` and `sandbox`. Restrict deletions, block force pushes. No bypass | Only tested changes reach `main` |
| Environments > New, `release` | Required reviewer: you. Don't let administrators bypass it. Deployment tags: `v*` | Your second look before anything is public. Without it, the workflow refuses to release |
| Actions > General | Read-only workflow permissions, and require actions to be pinned to a full-length commit SHA | A hijacked action or a careless workflow gets less |

Set each ruleset to **Active**. You can click all of this, or run the same with `gh`, which is how this repo was set up on January 2, 2027. In one Terminal window:

```bash
repo=repos/ccloes/shallnotparse
gh api -X PUT $repo/immutable-releases --silent
gh api -X PUT $repo/actions/permissions -F enabled=true -f allowed_actions=all -F sha_pinning_required=true --silent
gh api -X PUT $repo/actions/permissions/workflow -f default_workflow_permissions=read -F can_approve_pull_request_reviews=false --silent
```

The environment `release`, and `pypi` for step 3, with you as the reviewer:

```bash
me=$(gh api users/ccloes --jq .id)
for name in release pypi; do
gh api -X PUT $repo/environments/$name --silent --input - <<EOF
{"reviewers": [{"type": "User", "id": $me}],
 "deployment_branch_policy": {"protected_branches": false, "custom_branch_policies": true}}
EOF
gh api -X POST $repo/environments/$name/deployment-branch-policies -f 'name=v*' -f type=tag --silent
done
```

**One setting has no command:** in Settings > Environments, open `release` and then `pypi`, turn off the option that lets administrators bypass the rules, and save.

The three rulesets. The last one applies to you too:

```bash
gh api -X POST $repo/rulesets --silent --input - <<'EOF'
{"name": "Only the owner makes tags", "target": "tag", "enforcement": "active",
 "bypass_actors": [{"actor_type": "RepositoryRole", "actor_id": 5, "bypass_mode": "always"}],
 "conditions": {"ref_name": {"include": ["~ALL"], "exclude": []}},
 "rules": [{"type": "creation"}]}
EOF
gh api -X POST $repo/rulesets --silent --input - <<'EOF'
{"name": "Tags never move", "target": "tag", "enforcement": "active",
 "conditions": {"ref_name": {"include": ["~ALL"], "exclude": []}},
 "rules": [{"type": "update"}, {"type": "deletion"}, {"type": "non_fast_forward"}]}
EOF
gh api -X POST $repo/rulesets --silent --input - <<'EOF'
{"name": "Tested pull requests only", "target": "branch", "enforcement": "active",
 "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
 "rules": [{"type": "deletion"}, {"type": "non_fast_forward"},
  {"type": "pull_request", "parameters": {"required_approving_review_count": 0,
   "dismiss_stale_reviews_on_push": false, "require_code_owner_review": false,
   "require_last_push_approval": false, "required_review_thread_resolution": false}},
  {"type": "required_status_checks", "parameters": {"strict_required_status_checks_policy": false,
   "required_status_checks": [
    {"context": "lint"}, {"context": "package"}, {"context": "rebuild"},
    {"context": "test (ubuntu-latest, 3.9)"}, {"context": "test (ubuntu-latest, 3.15)"},
    {"context": "test (macos-latest, 3.9)"}, {"context": "test (macos-latest, 3.15)"},
    {"context": "real-tools (ubuntu-latest)"}, {"context": "real-tools (macos-latest)"},
    {"context": "sandbox (ubuntu-latest)"}, {"context": "sandbox (ubuntu-24.04-arm)"}]}}]}
EOF
```

The names of the checks come from the jobs in `.github/workflows`. If a pull request renames one, change the ruleset too, or nothing can be merged.

**To see what is on,** run this. If something is missing later, run only the commands above for that part:

```bash
repo=repos/ccloes/shallnotparse
gh api $repo/rulesets --jq '.[] | "\(.target) ruleset \(.name): \(.enforcement)"'
gh api $repo/immutable-releases --jq '"immutable releases: \(.enabled)"'
gh api $repo/environments --jq '.environments[] | "environment \(.name): \([.protection_rules[].type] | join(", ")), admins can bypass: \(.can_admins_bypass)"'
for name in release pypi; do
gh api $repo/environments/$name/deployment-branch-policies --jq '.branch_policies[] | "'$name' allows \(.type) \(.name)"'
done
gh api $repo/actions/permissions --jq '"pinned actions required: \(.sha_pinning_required)"'
gh api $repo/actions/permissions/workflow --jq '"workflow permissions: \(.default_workflow_permissions)"'
gh api users/ccloes/ssh_signing_keys --jq '"signing keys: \(length)"'
```

It should say this, or more signing keys if you have others:

```text
tag ruleset Only the owner makes tags: active
tag ruleset Tags never move: active
branch ruleset Tested pull requests only: active
immutable releases: true
environment pypi: required_reviewers, branch_policy, admins can bypass: false
environment release: required_reviewers, branch_policy, admins can bypass: false
release allows tag v*
pypi allows tag v*
pinned actions required: true
workflow permissions: read
signing keys: 1
```

**3. PyPI.** Until the environment `pypi` asks you, the PyPI step is skipped and the release on GitHub comes out as usual.

1. Make the environment `pypi` as above, with the same settings as `release`.
2. On PyPI, open [Publishing](https://pypi.org/manage/account/publishing/) in your account and add a pending publisher for GitHub: project `shallnotparse`, owner `ccloes`, repository `shallnotparse`, workflow `release.yml`, environment `pypi`. There is no token to store.
3. Approve `pypi` at the next release. For a new project, PyPI creates it only then.

## What this protects against

| If someone gets | They can | They can't |
|---|---|---|
| The token of a workflow job | Read a public repo | Write, except in the two publishing jobs. Those run no code of this repo or its tools, and only after your approval |
| A package or tool that the tests use | Run in the test jobs | Change what is published. The checksums come from the job that builds, which runs only Git, Python and a pinned uv |
| A token that can push here, but isn't yours | Open a pull request | Make a tag, so no release either, or push to `main` |
| The key for signing | Nothing by itself | Push the tag |
| **Your own GitHub sign-in**, such as the one that `gh` keeps | Nearly everything: push a tag, approve the run, change these settings, or publish files without the workflow | Sign a tag, or change a version that is already out |

**The last row is the real gap.** GitHub can't tell that person from you, and no setting here stops them. It does leave traces: no "Verified" on the tag, or no record from `release.yml` for the files. So check releases, turn on two-factor sign-in with a passkey or security key, and give other programs a [token of their own](https://github.com/settings/personal-access-tokens) for one repo, without Administration and Deployments, instead of your `gh` sign-in.

Sources, read on January 2, 2027: GitHub on [immutable releases](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases), [rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets), [environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) and [who can approve through the API](https://docs.github.com/en/rest/actions/workflow-runs); PyPI on [trusted publishing](https://docs.pypi.org/trusted-publishers/security-model/); SLSA on [build levels](https://slsa.dev/spec/v1.1/levels) and on [an attack that got a valid record](https://slsa.dev/blog/2026/05/mini-shai-hulud-what-slsa-can-and-cannot-do), which is why no job here restores a cache and the building job can't sign.
