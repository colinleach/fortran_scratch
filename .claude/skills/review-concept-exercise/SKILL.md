---
name: review-concept-exercise
description: Review a Fortran track concept exercise (exercises/concept/<slug>/) in four areas - instructions, hints and metadata; the stub; test coverage; and the exemplar. Read-only; compiles and runs the exercise and configlet lint, and reports findings tagged Must Fix, Suggestion or Nit, each with a suggested edit. Use when asked to review, audit or critique a concept exercise, given an exercise or concept slug, or after add-concept-exercise has written one.
---

# Review Concept Exercise

Review a concept exercise in `exercises/concept/<slug>/` for documentation, stub, tests and exemplar.

**This skill is read-only.**
Do not create, edit or delete repository files.
You may run the read-only checks listed below, and build in the scratchpad or a temporary directory (never in the repository).
Report findings; apply them only if the user then asks.

## Workflow

### 1. Find the exercise and its context

1. Take the exercise slug from the user.
   If they give a concept slug instead, find the exercise in `exercises.concept[]` of `config.json` whose `concepts` lists it.
   If they say something like "review this", use the exercise most recently created or discussed.
   Ask only if none of these gives a slug.
2. Read its entry in `config.json`: `concepts`, `prerequisites` and `status`.
3. Read the concept's entry in `docs/learning-path-development/LEARNING_PATH_ROADMAP.md`.
4. Read the concept's `introduction.md` and its prerequisites' introductions, to establish what the learner knows.
5. Read the Markdown rules and **The test harness** in `CLAUDE.md`, and **The learner** section of the `review-concept-docs` skill: review the docs as that learner.

### 2. Read every file

In `exercises/concept/<slug>/`, where `<snake>` is the slug with `-` replaced by `_`:

1. `.docs/instructions.md`
2. `.docs/hints.md`
3. `.docs/introduction.md.tpl`, which should contain only `# Introduction` and `%{concept:<concept>}`, and the generated `.docs/introduction.md`
4. `.meta/config.json` and `.meta/design.md`
5. `<snake>.f90` (the stub)
6. `<snake>_test.f90`
7. `.meta/exemplar.f90`
8. `Makefile`, `CMakeLists.txt` and `TesterMain.f90`, which must be identical to the master copies (`bin/check-cmake-files-up-to-date` checks this)

### 3. Run the checks

Record the exact result of each:

- Follow the **Verify** section of the `add-concept-exercise` skill for the exemplar (passes, without warnings), the stub (compiles, and fails cleanly), the accretive check (for one or two values of K) and the examples in the instructions.
- From the repository root, run the commands below.
  Without `-u`, `generate` and `fmt` only report; they should find nothing outdated or unformatted.

  ```sh
  bin/configlet lint
  bin/configlet generate
  bin/configlet fmt
  bin/check-cmake-files-up-to-date
  ```

If a check cannot run, say so; never report it as passed.

### 4. Review four areas

#### A. Instructions, hints and metadata

- **Readable for the learner**: no abrupt jumps, dense sentences, jargon without context, or overload.
- **Complete tasks**: a short story, then numbered `## N. Title` tasks.
  Each names the procedure, says whether it is a function or a subroutine, gives its arguments in order with their types, what it returns, and any edge cases or errors, with a Fortran example using `! =>`.
- **Prerequisites only**: nothing in the instructions needs Fortran the learner hasn't been taught.
- **Hints**: a `## General` section, then one section per task with the same headings as the instructions.
  Hints point towards the right idea or procedure and link to documentation; they never give a line that can be copied into the solution.
- **Common slips**: check the instructions and hints for the slips listed under **Common slips** in the `review-concept-docs` skill.
  In particular, a mention of another concept in `hints.md`, such as "as in the Numbers concept", needs a `concept-` link, and the exercise's data may use only kinds of value up its prerequisite chain.
- **Markdown and wording**: follow `CLAUDE.md` (ventilated prose, blank lines around headings and lists, heading levels, reference-style links with the right label prefixes, no contractions).
- **`.meta/config.json`**: `authors`, `files` (solution `<snake>.f90`; test `<snake>_test.f90`; exemplar `.meta/exemplar.f90`) and a one-sentence `blurb`, consistent with `config.json`.
- **`.meta/design.md`**: each learning objective is taught (in the introduction, instructions or hints) and practised (in a task and its tests).
  Nothing listed under Out of scope is needed by any task.

#### B. Stub

- It is a `module <snake>` with `implicit none`, and declares every procedure the instructions describe and the tests call, with the same argument names, order, types and `intent`.
- Each body is a placeholder of the right type that fails the tests, not `error stop`, and the stub contains no part of the solution.
- It gives nothing away that the tasks are meant to teach; where a declaration has to, so that the tests compile, the instructions do not ask for it.

#### C. Tests

- The test program uses `TesterMain` and the exercise's module, tests the tasks in order, and ends with `call test_report()`.
- Each task's tests follow a `call set_task(n)` with the task's number, and every test belongs to a task.
- No description starts with its task number, and each is under about 70 characters.
- The expected value comes first in every `assert_equal`.
- The test program declares no name that a student's module might also declare, such as `tab` or `rate`: `use <snake>` would bring in both, and the clash is a compile error that fails every test.
  Check that the exemplar's module names do not clash, and think of names a student might choose.
- Every task, and every example in the instructions, is covered.
- Edge cases (zero, negative numbers, empty strings or arrays, and so on) and any documented error results are tested.
- The comparison really tests the value: `assert_equal` ignores trailing blanks in strings, and its tolerance for default `real` is so small that the comparison is nearly exact (see **The test harness** in `CLAUDE.md`).

#### D. Exemplar

- Idiomatic, modern Fortran 2008 (free form, `intent` on every dummy argument, whole-array operations where taught), using only the concept and its prerequisites.
- Clear names in lower-case snake_case, 2-space indentation, no compiler warnings, no dead code or debugging output.
- Models the style the learner should copy.

### 5. Report

Organize the report as:

1. **Summary**: whether the exercise is ready, and the number of findings at each severity.
2. **Checks**: each command run and its result.
3. **Instructions, hints and metadata**
4. **Stub**
5. **Tests**
6. **Exemplar**

Tag each finding with a severity:

- **Must Fix**: a failing check, a wrong or missing test, a mismatch between instructions, stub and tests, solution code in the stub, or something the learner hasn't been taught that blocks them.
- **Suggestion**: clearer wording, better hints, more idiomatic code, or stronger edge-case tests.
- **Nit**: minor style or Markdown issues.

Give each finding its file and line number, what is wrong, and a concrete suggested edit.
If an area has no findings, write `No issues found.`
