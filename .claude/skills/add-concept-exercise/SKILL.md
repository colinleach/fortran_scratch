---
name: add-concept-exercise
description: Write a complete concept exercise for the Exercism Fortran track, given a concept slug. Creates exercises/concept/<slug>/ with the stub, exemplar, task-by-task tests and all docs, adds the entry to config.json, then verifies it with gfortran. Use when asked to add, write, scaffold or port a concept exercise for a concept, or after add-concept has drafted a concept.
---

# Add Concept Exercise

Full documentation is at <https://exercism.org/docs/building/tracks/concept-exercises>.
Follow the Markdown, wording and link style in `CLAUDE.md`: in particular, no contractions.

Once `exercises/concept/lasagna/` (concept `basics`) exists, it is the model for every concept exercise: read it before starting, and copy its structure.
Until then, see `../scheme_scratch/exercises/concept/lasagna/` for the docs and metadata, and any practice exercise for the Fortran files.

## Inputs

Collect these, and ask the user for any that are missing:

- **Concept slug**: a concept in `concepts/` and in `concepts[]` of `config.json`.
- **Exercise slug**: kebab-case, named after the story, not the concept (`lasagna` or `bird-count`, not `basics`).
- **Exercise name**: the display name, such as `Lasagna`.
- **Story**: the short narrative that frames the tasks.
- **Author**: the GitHub username for `.meta/config.json`, `colinleach` unless the user says otherwise.

## Before starting

- The concept must already exist in `concepts/<concept>/` and in `concepts[]` of `config.json`.
  If it doesn't, run the `add-concept` skill first.
- Each concept is taught by exactly one exercise, so check that no entry in `exercises.concept[]` already lists this concept.
- Read the concept's entry in the roadmap, `docs/learning-path-development/LEARNING_PATH_ROADMAP.md`: its **Prerequisites**, **Teaches** list and **Concept Exercise** idea.
  If the concept has no entry, propose one (see `syllabus-design`) and confirm it with the user before continuing.
  The exercise may use only its own concept plus those up its prerequisite chain.
- Find a source exercise to adapt with the `find-concept-exercises` skill.
  Prefer an existing story (Julia and R first) over inventing one: it comes with an icon and is familiar from other tracks.
  Exercism's list of stories is at <https://exercism.org/docs/building/tracks/stories>.
- Read **The test harness** in `CLAUDE.md`, and check that every task's result can be tested with it.
- Treat the concept's files in `concepts/<concept>/` as fixed unless the user asks for changes.
  If the exercise needs something the concept's introduction doesn't teach, stop and say so.
- Decide which items of the concept's **Teaches** list the tasks will practise, and which are out of scope.
  An exercise need not practise everything in `about.md`.
  If in doubt about an item, ask the user.

## Files to create

In `exercises/concept/<slug>/`, where `<snake>` is the slug with `-` replaced by `_`:

- `Makefile` and `CMakeLists.txt`, copied unchanged from `exercises/shared/`, and `TesterMain.f90`, copied unchanged from `testlib/`.
  They are identical in every exercise.
- `<snake>.f90`: the stub, a `module <snake>` with `implicit none`.
  Declare every procedure the tests call, with its full signature: argument names from the instructions, types, `intent` and result type.
  Give each body a placeholder that compiles, has the right type and fails the tests, such as `time = -1 ! Replace this line with your implementation`.
  Every procedure must be there, in `lasagna` too: a missing one is a compile error, which fails every task at once.
  Never use `error stop` as the placeholder: it ends the run, so no later test is reported, and the runner's results file is left incomplete.
  Unused-argument warnings from the stub are expected, and harmless.
- `.meta/exemplar.f90`: the reference solution.
  It should be idiomatic, compile without warnings, and use only the concept and its prerequisites.
- `<snake>_test.f90`: the tests, written by hand, in task order.

  ```fortran
  program <snake>_test_main
    use TesterMain
    use <snake>
    implicit none

    ! Task 1: <task title>
    call set_task(1)
    call assert_equal(40, expected_minutes(), "expected minutes in the oven")

    ! Task 2: <task title>
    call set_task(2)
    ...

    call test_report()

  end program
  ```

  The expected value comes first.
  Call `set_task(n)` before the tests of task `n`, so the website shows each test under its task.
  Leave the task number out of the descriptions, and keep each under about 70 characters.
  Aim for 3 or more tests per task, including edge cases from the instructions.
  Code in the test program, outside the `assert_equal` calls, must not crash on the stub's placeholders.
  Declare nothing in the test program that a student's module might also declare: `use <snake>` brings in every public name of the student's module, and a name in both is a compile error, which fails every test.
  Write values inline instead, such as `achar(9)` for a tab; where a declaration cannot be avoided, give it a name no student would choose, such as `test_tab`.
- `.docs/introduction.md.tpl`: exactly these lines, which pull in the concept's `introduction.md`:

  ```markdown
  # Introduction

  %{concept:<concept>}
  ```

  If the concept's `introduction.md` is still a stub, write it first.
  Then generate `.docs/introduction.md` with `bin/configlet generate -e <slug> -u -y`; never edit the generated file by hand.
  Whenever the concept's `introduction.md` changes, run the same command again.
- `.docs/instructions.md`: a short story, then a `## N. Title` section per task.
  Each section names the procedure, says whether it is a function or a subroutine, gives its arguments and result with their types, and shows an example as a `fortran` code block with `! =>` before the result.
- `.docs/hints.md`: a `## General` section, then a section per task with the same `## N. Title` headings as the instructions.
  Hints point towards the right idea or procedure and link to documentation.
  Where a hint mentions another concept, as in "as in the Numbers concept", link it with a `concept-` label (see **Links between concepts** in `CLAUDE.md`).
  They never give a line, or part of a line, that can be copied into the solution.
- `.meta/design.md`: the sections Goal, Learning objectives, Out of scope, Concepts, Prerequisites.
  Each learning objective must be taught (in the introduction, instructions or hints) and, where practical, practised (in a task and its tests).
  Reword or drop an objective that is neither.
- `.meta/config.json`: `authors`, `contributors`, `files` (solution `<snake>.f90`; test `<snake>_test.f90`; exemplar `.meta/exemplar.f90`), `blurb`, and `forked_from` (for example `["julia/lasagna"]`) if adapted from another track.

Then add an entry to `exercises.concept[]` in `config.json` (add the `concept` list if there isn't one yet), in syllabus order:

```json
{
  "slug": "<slug>",
  "name": "<Title Case Name>",
  "uuid": "<from bin/configlet uuid>",
  "concepts": ["<concept>"],
  "prerequisites": ["<concept>", ...],
  "status": "wip"
}
```

## Verify

Run each of these from the repository root unless noted, and fix anything that fails.
Report which checks ran and their results; if one could not run, say so, and never report it as passed.

1. For each learning objective in `.meta/design.md`, name the files that teach it and the task that practises it.
   Check that no task needs anything listed under Out of scope.

2. The exemplar passes, and compiles without warnings.
   Run it in a temporary directory, as `bin/verify-exercises` does for practice exercises:

   ```sh
   slug=<slug>; snake=${slug//-/_}; dir=exercises/concept/$slug; tmp=$(mktemp -d)
   cp "$dir"/{Makefile,TesterMain.f90,"${snake}_test.f90"} "$tmp"
   cp "$dir/.meta/exemplar.f90" "$tmp/$snake.f90"
   make -C "$tmp"
   ```

   Where Docker is available, also run `bin/verify-exercises-in-docker <slug>`, which uses the real test runner.
   Until `set_task` is merged into `TesterMain.f90` upstream, this fails to compile the tests; say so in the summary rather than treating it as a fault in the exercise.

3. The stub compiles, runs to the end, and fails cleanly.
   Copy `$dir/$snake.f90` over `$tmp/$snake.f90`, and run `make -C "$tmp"` again: the output should end with `Test summary: N of M tests failed`, with no backtrace.
   Note any tests that pass on the stub; a few are unavoidable for logical results.

4. The exercise is accretive: for each task K, a solution with tasks 1..K done and the rest still stubs passes every test for tasks 1..K.
   Write each partial solution to `$tmp/$snake.f90`, never over the stub.
   All tests run even when some fail, so check that every listed failure is for a task after K: failures are listed under `Task N:` headings.

5. Each example in the instructions gives the result shown, with the exemplar.

6. `bin/configlet fmt -u -y` formats `config.json` and the exercise's `.meta/config.json`; then `bin/configlet lint` passes, `bin/configlet generate` reports nothing outdated, and `bin/check-cmake-files-up-to-date` reports no differences.

7. `git status` and `git diff` show changes only in `exercises/concept/<slug>/`, the exercise's entry in `config.json`, and the roadmap.
   Nothing under `concepts/` should have changed unless the user asked for it.

## Finish

Update the concept's entry in `docs/learning-path-development/LEARNING_PATH_ROADMAP.md`: mark it ✅, and correct its **Teaches** list or **Concept Exercise** line if the exercise turned out different from the plan.

Summarize the exercise for the user: the tasks, the prerequisites, the source it was adapted from, anything that didn't fit Fortran, and the checks that ran.
Leave the changes uncommitted for the user to review, and offer a review with the `review-concept-exercise` skill.

Mention these follow-ups, but do them only if asked:

- If the story is new rather than forked from another track, the exercise needs an icon: open an issue in the `exercism/website-icons` repository.
- When the exercise is ready for students, change its `status` from `wip` to `beta`.
  When the first concept exercise reaches `beta`, also set `status.concept_exercises` to `true` at the top of `config.json`.
