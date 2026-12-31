# To do

Planned features that aren't built yet.

## A final reviewer for `ai-review`

After the other AI reviews finish, one more AI reviews their results. It:

- critiques and scrutinizes what each reviewer reported
- recommends how to improve it
- gives the final grade and a summary

### Notes, to settle when it's built

These are suggestions and open questions, not decisions.

- **What "improve" covers:** the reviews (what a reviewer missed, got wrong or explained badly), the scanned repo (what its owner should fix), or both. Suggestion: start with the reviews.
- **The other reviews are untrusted text.** They can quote hostile text from the repo, or come from a model that the repo steered. The final reviewer should get them marked as data, with no tools and a fixed answer format, like the reviewers today.
- **What it may change.** Today [reviewers are never outvoted](docs/ai-review.md#read-the-result). If the final reviewer could lower a finding, one steered model could clear a hostile repo. A safe default: it can raise or explain a result, but not clear a flag on its own, and its view is shown beside the original findings.
- **What "final grade" means.** `ai-review` answers FLAGGED, INCOMPLETE or NO FLAGS. The static scan gives A to F. The final grade could be one of these, or something new. It also has to fit the exit codes.
- **Which model does it:** a fixed default or a setting, and whether it may be one of the models that already reviewed the repo.
- **Cost:** it has to fit inside `--max-usd` and show in `--plan`. The other reviews could use up the limit first, so part of it may need to be set aside.
- **When it fails** or the limit is reached: suggestion, keep the combined result as it is today and say that the final review is missing.
