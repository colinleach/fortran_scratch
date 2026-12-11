---
name: concept-cycle
description: Run the whole cycle for the next concept in the Fortran syllabus without stopping between steps - write the concept, review its docs, apply every finding, write its concept exercise, review the exercise, apply every finding - then stop for the user to commit. Use when asked to do the next concept, run the cycle, or do a concept end to end.
---

# Concept cycle

This skill chains the existing skills, so that the user is out of the loop until the end.
It doesn't replace them: each step loads its own skill and follows it, and each skill can still be used on its own.

## Before starting

1. Run `git status`.
   If the working tree has uncommitted changes from an earlier cycle, stop: the user commits each cycle before the next one starts.
   Untracked files the user is working on, outside `concepts/`, `exercises/` and `config.json`, can be left alone.
2. Find the concept to do.
   If the roadmap does not exist yet, stop: run `syllabus-design` with the user first.
   If the user named one, use it.
   Otherwise take the first entry in `docs/learning-path-development/LEARNING_PATH_ROADMAP.md` that has no ✅, and check that every one of its prerequisites has a ✅.
3. Read the entry, and stop to ask the user if any of these is true:
   - it has no **Concept Exercise** line, or offers a choice of source exercises ("X, or Y");
   - its **Note** or **Open questions** leaves a decision to the user;
   - its **Teaches** list looks too big for one exercise (see `add-concept`).
4. Tell the user in one line which concept and exercise the cycle will do, or that the concept is docs only, then start without waiting.

## The steps

Run these in order, each with the Skill tool, and follow that skill's instructions in full, including its checks:

1. `add-concept <concept>`
2. `review-concept-docs <concept>`
3. Apply every finding from step 2.
4. `add-concept-exercise <concept> <exercise>`
5. `review-concept-exercise <exercise>`
6. Apply every finding from step 5.

A *docs-only* concept, whose **Concept Exercise** line says "None: docs only", has no exercise: run only steps 1 to 3, then mark its roadmap entry ✅.

The review skills are read-only and end by asking which findings to apply.
In this cycle the user has already answered: apply all of them.
So don't stop after a review; go straight on to applying its findings.

Where a review offers a choice, take the option the review recommends, and list it under **Decisions made for you** in the final report, so the user can reverse it.

After applying findings, rerun the checks they affect: the exemplar check, the stub check and the accretive check for exercise changes, and `bin/configlet lint` and `bin/configlet generate` for any change.

Between steps, write one short line saying which step is next.
Don't write a full report for each step: the user reads one report at the end.

## When to stop early

Stop, report what has been done so far, and ask the user, if:

- a step needs a decision the roadmap and the reviews don't settle;
- a check still fails after fixing, or a Must Fix finding can't be fixed;
- the work needs a change to a concept or exercise already marked ✅;
- the exercise needs something the concept's introduction doesn't teach, and changing the introduction would change what the concept covers.

## Finish

1. Run the `flowchart` skill, to regenerate `docs/learning-path-development/flowchart.md` from the roadmap.
2. Update the progress note in memory: the concept and exercise are written, reviewed and findings applied, uncommitted; and the next concept in the roadmap.
3. Write one report with these sections:
   - **Concept**: what `about.md` and `introduction.md` cover, and anything that depends on the Fortran standard or the compiler.
   - **Exercise**: the tasks, the source it was adapted from, and what changed from the source; leave this section out for a docs-only concept.
   - **Review findings applied**: for each review, the findings in one line each, with their severity.
   - **Decisions made for you**: every choice taken without asking, with how to reverse it.
   - **Checks**: each check that ran and its result, and any that could not run.
   - **Files changed**: all uncommitted, for the user to review.
4. Stop.
   Never commit or push: the user reviews and commits in GitKraken, then starts the next cycle.
