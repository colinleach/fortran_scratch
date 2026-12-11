---
name: syllabus-design
description: Propose an ordered syllabus of concepts and concept exercises for the Exercism Fortran track, based on the syllabi of other tracks. Use when asked to plan, outline, extend or reorder the Fortran syllabus, or to decide which concept comes next.
---

# Syllabus design

This never starts from a blank sheet.
Many other tracks have a syllabus, and they are not all equally successful.

## Tracks to copy from, best first

Clones are under `../../exclones/<track>/`; read `config.json` (`concepts[]` and `exercises.concept[]`) and `concepts/`.

1. **Julia** and **R**: the user wrote most of these, so they show the user's style.
   They also suit Fortran: numerical, with 1-based, column-major arrays and whole-array operations.
2. **Scheme**, in `../scheme_scratch/`: the syllabus the user finished most recently.
   Its content is less relevant, but its `docs/learning-path-development/` shows the planning documents this track should end up with: the roadmap, `DECISIONS.md`, `REVIEW_GUIDE.md` and `REVIEW_TRACKER.md`.

To see which tracks teach a concept, use the `find-concept-exercises` skill or `../../exclones/concept_exercises.md`.

## Rules

These are enforced by `bin/configlet lint` or are track policy:

- The first concept is `basics`, taught by an exercise named `lasagna` (not a longer name such as `lucians-luscious-lasagna`).
- Concepts and concept exercises are strictly 1:1, as in Julia, R and Scheme: each exercise teaches exactly one concept, and each concept is taught by at most one exercise (none, if it is docs only).
- Every exercise except `lasagna` has one or more `prerequisites`, and each prerequisite must be a concept taught by some other exercise.
- The prerequisite graph has no cycles.
- Each exercise must be solvable with its own concept plus those up its prerequisite chain.

The 1:1 rule makes the start of the syllabus harder to design: `conditionals` and `numbers` tend to compete for which comes first.
On Scheme the user chose `booleans`, then `conditionals` and `numbers`, both depending only on `booleans`.
That choice has not been made for Fortran: put it to the user.

## Fortran-specific constraints

- Everything must compile with `gfortran -std=f2008`, and use no libraries beyond the language's own.
- `basics` already needs a lot: every solution is a `module` with procedures, so it must cover enough of modules, functions, declarations and `implicit none` to read a stub.
- The test harness, `testlib/TesterMain.f90`, limits what exercises can return: see **The test harness** in `CLAUDE.md`.
  Check that a planned exercise's results can be compared with an existing `assert_equal`.
  Fortran has no exceptions, and a test cannot check for `error stop`, so errors must be reported through a return value or a status argument.
- Fortran has no dictionaries, sets or built-in sort, and its strings have a fixed length unless declared `allocatable`.
  Stories built on these need adapting, or leaving out.
- Topics with no counterpart in Julia or R need their own concepts: for example kinds, subroutines and `intent`, array sections, `allocatable`, derived types and formatted I/O.

## What to produce

The plan lives in `docs/learning-path-development/LEARNING_PATH_ROADMAP.md`, which the other skills read.
If it exists, read it first, and propose changes to it rather than starting again.
If not, this is the first run: create it once the user agrees to a proposal, modelled on `../scheme_scratch/docs/learning-path-development/LEARNING_PATH_ROADMAP.md`, with its sections **Design principles**, **Open questions** and **Concepts**.

1. Show the proposal as an ordered table with the columns: concept slug, exercise slug, prerequisites, source track/exercise to adapt.
2. Once the user agrees, write it into the roadmap: one entry per concept, in syllabus order, in exactly this format, which the `flowchart` skill parses:

   ```markdown
   ### `basics`

   - **Prerequisites**: None
   - **Teaches**: ...
   - **Concept Exercise**: *Lasagna* (`lasagna`, existing story, from `julia/lasagna`): ...
   - **Note**: (only where needed)
   ```

   A concept without an exercise has `- **Concept Exercise**: None: docs only`.
   A finished concept has ` ✅` at the end of its heading.
   Don't change entries marked ✅ without asking, since their docs and exercise already exist.
   Record undecided choices under **Open questions**.
3. After changing the roadmap, run the `flowchart` skill to regenerate `docs/learning-path-development/flowchart.md`.
4. On request, a draft of `concepts[]` and `exercises.concept[]` for `config.json`, with `status: "wip"` and placeholder UUIDs that `bin/configlet uuid` will replace.
