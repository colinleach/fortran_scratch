---
name: translation-batches
description: Release an Exercism track's `wip` exercises (concept or practice) in batches that fit the auto-translation word cap - count the words each exercise sends to translation, plan batches that respect configlet's prerequisite rules, prepare the next batch's branch and PR, and read the translation issue afterwards. Use when asked to make exercises beta or active, take a syllabus live, plan or prepare the next batch of exercises to release, or when a PR is stuck above the translation word cap.
---

# Translation batches

Exercism translates a track's student-facing text automatically, in `exercism/i18n`.
A track PR labelled `ready-to-translate` gets a translation issue there, and the PR's `i18n / completeness` check fails until every locale has its translations; it is re-run when the issue closes.
The translation bot (`exercism/translator`) has a **word cap per issue**: `issue_word_cap` in its `config.json`, 3000 words at the time of writing.
Above the cap, the bot posts "Above the word cap: this one waits for iHiD" and does nothing until he approves it by hand, which can take days.
So releasing a whole syllabus in one PR stalls; release it in batches, each under the cap.

## What counts toward the cap

The bot counts, for the locale with the most left to do, the words of every required file and catalog entry that has no translation yet.
What is required depends on the exercise's `status` in the track's `config.json`:

| Text | Required |
| ---- | -------- |
| `exercises/{concept,practice}/<slug>/.docs/introduction.md`, `introduction.append.md`, `instructions.md`, `instructions.append.md`, `hints.md` | only when the exercise is not `wip` |
| the exercise's `name` (track `config.json`) and `blurb`/`source` (its `.meta/config.json`) | only when the exercise is not `wip` |
| `concepts/<slug>/about.md` and `introduction.md`, and the concept's name and blurb | always, from the PR that adds them |
| `exercises/shared/.docs/*.md`, served track docs under `docs/` | always |

So changing `status` from `wip` to `beta` (or `active`) sends that exercise's `.docs/` files, name and blurb to translation, with nothing else in the diff to show it.
A PR that adds or edits a concept's docs is counted too, whatever its exercise's status.

Translations are keyed by the git blob id of the English file, shared across all tracks.
A file byte-identical to one already translated anywhere costs nothing: practice exercises' `instructions.md`, synced unchanged from problem-specifications, are usually free.
The script's `--i18n-locale` option checks this.

Words are counted by `wordCount` in `exercism/translator`'s `scripts/lib/checks.mjs`: fenced code blocks are removed (`exercism/` admonitions are prose and stay), then each match of `/\p{L}[\p{L}\p{N}'’-]*/u` is a word.
Inline code counts, and `snake_case` is two words.
`translation_batches.py` in this skill's directory copies that rule.
On a real PR it counted 3208 words where the bot reported 3194, so it runs about 0.5% high; `wc -w` overestimates by about a quarter.

## configlet's rules, which decide the order

`configlet lint` runs in each track's CI.
For every exercise that is not `wip` or `deprecated`:

- **Concept exercise, error:** each of its `prerequisites` must be in the `concepts` of some other visible concept exercise.
  So an exercise can go live only with, or after, the exercises that teach its prerequisites.
  The configlet check fails on a PR whose batch depends on a batch not yet merged; re-run it after that one merges.
- **Concept exercise, error:** `concepts` must not be empty, and at most one visible concept exercise may have empty `prerequisites` (the first one, such as `lasagna`).
- **Practice exercise, warning only:** its `prerequisites` should be taught by visible concept exercises.

PRs that change different exercises' `status` lines never conflict in git, so batches whose prerequisites are already live can be open at the same time.
Each opens its own translation issue with its own cap, so parallel PRs are fine for the cap too.

## Steps

Run every command from the root of the track repo, with `<skill>` standing for this skill's directory.

1. **Check the state.**
   Fetch the upstream repo (`git fetch upstream`, or `origin` for a direct clone of `exercism/<track>`).
   List open PRs that change exercise status: `gh pr list -R exercism/<track> --state open`.
   An open batch PR whose exercises the next batch needs means the next batch must wait for it, or open with a failing configlet check.

2. **See the words.**

   ```sh
   python3 <skill>/translation_batches.py words                  # wip concept exercises
   python3 <skill>/translation_batches.py words --type practice --i18n-locale de
   python3 <skill>/translation_batches.py count concepts/foo/*.md # any Markdown files, e.g. a new concept
   ```

   `--i18n-locale` makes one `gh api` call per file; use it for practice exercises, whose synced docs may already be translated.

3. **Plan the batches.**

   ```sh
   python3 <skill>/translation_batches.py plan [--type concept|practice|all] [--live SLUG...] [--max-size N] [--margin 0.95]
   ```

   It reads the live cap from `exercism/translator` (falling back to 3000), plans to 95% of it, and groups `wip` exercises so that each batch's concept prerequisites are taught by exercises already visible or earlier in the plan.
   Within a batch it prefers exercises that unlock the most others, then `config.json` order.
   Each line says which earlier batches it waits for; "can open now" means it depends only on what is already live.
   It flags any single exercise that is over the cap by itself: that one needs approval, or shorter docs.
   The plan is a proposal: show it to the maintainer, who may prefer smaller batches (`--max-size 2`) or another grouping.
   Pass the exercises of open batch PRs with `--live`, so the plan counts them as released and does not plan them again.
   Re-run `plan` after each merge, since the counts and the live set change.

4. **Prepare the batch's branch.**
   Branch from the upstream default branch, not from a local one that may be behind.
   Set the statuses with `python3 <skill>/translation_batches.py apply SLUG...` (default `beta`; `--status active` for the next step), which changes only those exercises' `status` values and keeps the file's formatting.
   Run `bin/configlet lint` (fetch it with `bin/fetch-configlet` if missing) and check `git diff` touches only those lines.
   Commit, with the exercises and the batch's word count in the message.

5. **Write the PR.**
   A short title ("Set lasagna-master and bird-watcher to beta"), and a body that names the exercises, their concepts, which earlier PR their prerequisites come from, the estimated word count against the cap, and the checks that ran.
   The PR needs the `ready-to-translate` label to be translated; add the track's usual labels too.
   Pushing and opening the PR is outward-facing: do it only if the maintainer has asked for that, and otherwise hand over the branch name and the PR text.

6. **Follow the translation.**
   Find the issue: `gh issue list -R exercism/i18n --state all --search "<track>#<PR number>"`, then `gh issue view <n> -R exercism/i18n --comments`.
   - A table of locales with Translated / Copied / Failed counts, and the issue closed: done; the PR's completeness check re-runs and passes.
   - "Above the word cap: this one waits for iHiD", with the count: either wait for approval, or close the PR and open smaller batches; the count in the message is the exact figure to plan against.
   - While it runs, the PR's `i18n / completeness` check fails, listing each missing file per locale. That is expected, not an error to fix.
   - "The translations are written but could not be pushed", with a `git rebase` conflict: another translation reached `exercism/i18n` `main` first and touched the same file, usually the track's metadata catalog (`locales/<locale>/metadata/<track>.json`), which every batch of the same track changes.
     The bot's own runs are queued one at a time, but an over-cap issue approved by hand is pushed outside that queue, so it can collide with a run in progress.
     Nothing needs fixing: the hourly sweep (`retry-stale-issues.yml` in `exercism/translator`) runs the issue again once it has been quiet for two hours, and the rerun translates only what is still missing.
     Ask for help only if an issue gets the `needs-attention` label, which the sweep skips.

## Notes

- `wip` -> `beta` is what triggers translation; `beta` -> `active` changes no text and costs nothing.
- Editing the docs of an exercise that is already live creates new blob ids, so an edit PR is counted as well (only the changed files).
- The track-level `status.concept_exercises` flag in `config.json` (learning mode) is a separate decision; this skill does not change it.
