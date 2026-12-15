---
name: review-syllabus
description: Review the whole Fortran concept syllabus, or a named part of it, with several fresh agents that play students - each solves the exercises from the docs alone before seeing the answers - plus one that reviews the syllabus's structure and launch readiness, merged into one report. Read-only except for the report. Starts about eight agents, so use only when the user explicitly asks for a review of the whole syllabus, a multi-agent review or a student review; for one concept or exercise, use review-concept-docs or review-concept-exercise.
---

# Review the syllabus

A final review of the syllabus from a student's point of view, by reviewers who have not seen how it was written.
It finds what reviews of one concept at a time miss: things used before they are taught, patterns that an exercise needs but no introduction shows, and problems that run across the syllabus.

**Apart from the report, this skill changes nothing in the repository.**
Fix findings only if the user then asks.

It is adapted from a review of the Scheme syllabus on 2026-12-14, which ran six student reviewers and one structure reviewer.

## What keeps it unbiased

- **Fresh context**: each reviewer is a new agent, never a fork, which would inherit this conversation.
- **No design notes**: reviewers read a snapshot without any `design.md`, and may not read the roadmap, the skills or the git history.
- **Solve first**: a reviewer attempts each exercise before opening the exemplar or the tests.
- **Only the chain**: for each concept, the reviewer knows only what its prerequisites teach.

Keep your own opinions, and findings from earlier reviews, out of the prompts.

## Workflow

### 1. Prepare

From the repository root, where `OUT` is a new directory in the scratchpad:

```sh
tool=.claude/skills/review-syllabus/review_tool.py
$tool prepare OUT        # --batch-size N to change the size from 5
$tool verify OUT
```

`prepare` reads `config.json`, and writes the snapshot, `brief.md` (with every concept's prerequisite chain) and `batches.md`.
`verify` runs every exemplar and stub; keep its output for the report.
A compiler warning from an exemplar is a finding unless the instructions explain it, as those of `wizards-and-warriors` do.
Both include uncommitted changes, so note in the report the commit and whether the working tree was clean.

Then read `batches.md` and adjust the split where it helps:

- keep a concept in the same batch as its prerequisites where possible, as each reviewer learns in order;
- give hard exercises to a smaller batch;
- if the user asked for part of the syllabus, keep only those concepts, and leave out the structure reviewer unless they want it.

### 2. Start the reviewers

Tell the user in one line how many reviewers will run, then start them all in one message, with the Agent tool and `subagent_type: "general-purpose"`.
They can run in parallel, since each writes only to its own directory.

Each **student reviewer** gets this prompt, filled in from `batches.md`:

> Read OUT/brief.md and follow it exactly.
> Your batch name is "batch-N".
> Your concepts, in order: `<concept>` (`<exercise>`), ...
> Before starting, read the introduction.md of: `<concepts known before the batch>`.
> These are on different branches, so flag anything in one that relies on another: `<concepts>`.

The **structure reviewer** gets this prompt:

> Read OUT/brief.md for context and its strict rules.
> Your batch name is "structure".
> Other reviewers are covering each concept and exercise in detail, so do not review them one by one.
> Review the syllabus as a whole, reading the snapshot, and the repository at REPO for the checks and track files named below:
>
> 1. **Order**: is it sensible for a newcomer from Python, JavaScript or Java? Is anything taught too early or too late, or missing? Search the introductions for features that are not up the concept's chain.
> 2. **Concepts with no exercise**: how would a student reach them, and which docs link to them?
> 3. **Track files**: `concepts[]` in config.json; each concept's blurb and links.json; each exercise's .meta/config.json; and ABOUT, LEARNING, RESOURCES, TESTS and INSTALLATION in docs/. Is anything inconsistent with the syllabus?
> 4. **Consistency**: terms, code style in the exemplars, the form of instructions and hints, and how results are shown.
> 5. **Difficulty**: does it rise steadily? Name the exercises that are too easy or too hard for their place.
> 6. **Checks**, from the repository root, all of which only report: `bin/configlet lint`, `bin/configlet generate`, `bin/configlet fmt`, `bin/check-cmake-files-up-to-date` and `bin/check-prerequisites`. Never pass `-u`.
> 7. **Readiness**: what must happen before students see the syllabus, such as `status` fields, icons or missing files?
>
> Report under these headings, with findings tagged and located as the brief says, and end with a recommendation on readiness.

Leave practice exercises out, unless the user asks for them: on the Scheme track they were kept separate from the syllabus.

### 3. Collect the reports

Save each report to `OUT/reports/<batch name>.md` as it arrives, unedited.
Give the user a short note on progress, not the whole report.
If a reviewer fails, or skips a concept, start a fresh one for what is missing; never fill the gap yourself.

### 4. Check the findings

Reviewers make mistakes.
Before a finding goes in the report as **Must Fix**:

- if it says that code or a claim about Fortran is wrong, reproduce it with the options in `CLAUDE.md`;
- if it says that something is missing or not taught, look for it in the docs of the concept and its chain.

Drop what does not hold, and say in the report how many findings you dropped.
A finding may go against a decision the maintainer has already made: check the exercise's `design.md` and the roadmap, which the reviewers could not read.
Keep such a finding if it shows a real difficulty for students, and mention the decision beside it.

### 5. Write the combined report

Write `syllabus-review.md` in the repository root, and leave it uncommitted.
If it already exists, ask before replacing it.

1. **Method**: date, commit, scope, batches and checks.
2. **Summary**: the state of the syllabus, how many exercises the reviewers solved on the first run, and what blocks a launch.
3. **Must Fix**: a table of file, problem and fix, with how each was confirmed.
4. **Themes**: problems that several concepts share, which are often the most useful part.
5. **Findings by concept**, in syllabus order: the verdict, the student's experience in brief, then Suggestions and Nits.
6. **Structure and readiness**.
7. **Checks**: each command and its result, including any that could not run.

Merge findings that two reviewers both made.

Finish by giving the user the main conclusions and the path of the report.
Ask which findings to apply; record their decisions in the report.
