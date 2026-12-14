# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A private hard fork of the Exercism Fortran track, used for experimentation, mainly to develop a concept syllabus: the track has 45 practice exercises, and upstream has no concepts or concept exercises.
Work goes directly on `master`; there is no PR workflow here, and no `.github/` (so no CI runs on push).
The user reviews and commits: leave changes uncommitted unless asked, and never push.

Related directories:

| Path | What it is |
| ---- | ---------- |
| `../fortran/` | fork of `exercism/fortran`, the live track, where upstream PRs are prepared |
| `../fortran-test-runner/` | fork of `exercism/fortran-test-runner`, the Docker image that runs students' solutions on the website |
| `../scheme_scratch/` | the same kind of fork for Scheme, with a finished syllabus; the skills here are adapted from it |
| `../../exclones/` | read-only clones of every Exercism track, with indexes of their concept exercises |

Edit only this repository unless asked to work on another.

## Commands

```sh
# Verify that the example solutions pass, using each exercise's Makefile as a student would.
# Practice exercises only: for a concept exercise, see the add-concept-exercise skill.
bin/verify-exercises [<slug>]

# Verify with the real test-runner Docker image, concept exercises included (-L: local image, don't pull)
bin/verify-exercises-in-docker [-L] [<slug>]

# Run one exercise's tests on the stub, which is expected to fail; then remove the build output
make -C exercises/practice/<slug>
make -C exercises/practice/<slug> clean

# Regenerate <snake>_test.f90 from .meta/template.j2 (runs `git pull` on problem-specifications unless --no-pull)
bin/generate_tests.py [--no-pull] [<slug>...]   # no slugs = every exercise that has a template.j2

# Copy the shared files to every exercise, or check that the copies are current
bin/update-cmake-files
bin/check-cmake-files-up-to-date

# Scaffold a new practice exercise, then follow its printed instructions
bin/add-exercise -a <author> [-d difficulty] <slug>   # without -a, it prompts

# Exercism configlet (fetch with bin/fetch-configlet if missing; it is gitignored)
bin/configlet lint
bin/configlet sync
bin/configlet uuid
bin/reorder-exercises           # sort config.json practice exercises by difficulty, then name

# After changing prerequisites: check config.json against the roadmap, the concept- link rules,
# and (heuristically) that each exemplar uses only concepts up its chain; also prints the tree's depth and width
bin/check-prerequisites [--strict] [--quiet]

# Regenerate the Mermaid concept tree from the syllabus roadmap, once there is one (the `flowchart` skill)
python3 .claude/skills/flowchart/generate_flowchart.py [--check] [--verbose]
```

The root `CMakeLists.txt` also builds every practice exercise (`mkdir build && cd build && cmake .. && make && ctest`), but is slower.
Never run `cmake .` inside an exercise: it overwrites the exercise's `Makefile`.

## Fortran

The test runner, the Makefile and CMake all compile with `gfortran -g -std=f2008 -W -Wall -Wextra -pedantic -fbacktrace`.
So solutions, tests and examples must be standard **Fortran 2008**: no later features, and no GNU extensions, including GNU-only intrinsics.
The `CMakeLists.txt` files also support Intel Fortran, but nothing tests it.

Write modern free-form Fortran with 2-space indentation (the online editor's setting) and `implicit none`.
Older exercises are not all consistent about this.

## Exercise layout

`exercises/practice/<slug>/`, where `<snake>` is the slug with `-` replaced by `_`, contains:

- `<snake>.f90`: student stub, a `module <snake>`. `.meta/example.f90`: reference solution.
- `<snake>_test.f90`: a `program` that uses `TesterMain` and the module, calls `assert_equal(expected, actual, description)` for each test, then `test_report()`.
- `Makefile`, `CMakeLists.txt` and `TesterMain.f90`: identical copies in every exercise.
  Edit only the master copies, in `exercises/shared/` (the first two) and `testlib/`, then run `bin/update-cmake-files`.
- `.meta/config.json` (files/authors), `.meta/tests.toml` (which canonical case UUIDs are included; `include = false` excludes, `reimplements` supersedes), `.meta/template.j2`, and `.docs/` (instructions synced from problem-specifications).

`.gitignore` ignores everything else in a practice exercise's directory.

### The test harness

`testlib/TesterMain.f90` is the whole test framework.
Its limits shape what an exercise can ask for:

- `assert_equal` accepts strings, default integers and `int64`, each as a scalar, 1-D array or matrix, and scalar default `real`, `double precision` and `logical`.
  For anything else, compare in the test and pass a logical.
- Reals are compared with an absolute tolerance of 1e-8.
  That makes default `real` comparisons nearly exact, so use `double precision`, or compare in the test with a suitable tolerance.
- Strings are compared with `==`, which ignores trailing blanks; test `len` separately where it matters.
- All tests run, even after failures. But a compile error, such as a procedure missing from the stub, fails everything; and a crash or `error stop` ends the run and leaves the website's `results.json` incomplete.
  Tests therefore cannot check that a solution stops with an error.
- In the JSON for the website, a failure message is cut to 80 characters.
  Names are not cut, and quotes and backslashes are escaped.
- A concept exercise's tests call `set_task(n)` before the tests of task `n`.
  Each test's JSON entry then gets a `task_id`, so the website shows it under its task; its name is the description alone, without `Test N: `; and `results.json` uses version 3 of the interface.
  Locally, the first failure in a task prints a `Task N:` heading.
  Practice exercises do not call it, and get version 2 with `Test N: ` names.
- A test's `test_code` in the JSON is only a copy of its name, though concept exercises need the code that ran, since students cannot see their tests.
  The plan is for the test runner to fill it in from the test file.

The test runner's Docker image downloads `TesterMain.f90` from `exercism/fortran` `main` when it is built, and ignores the copy in the exercise.
So a change to it here works locally, but not in `bin/verify-exercises-in-docker` or on the website until it is merged upstream and the image is rebuilt.
Until `set_task` is merged upstream, concept exercises fail to compile in `bin/verify-exercises-in-docker`.

### Concept exercises and concepts

The plan for the syllabus is in `docs/learning-path-development/LEARNING_PATH_ROADMAP.md`, where a ✅ marks the concepts already written; keep it in step with `concepts/` and `config.json`.
The syllabus is strictly one concept per concept exercise.
`lasagna` (concept `basics`) is the first, and the model for the rest.

- `concepts/<slug>/` holds `about.md`, `introduction.md`, `links.json` and `.meta/config.json`; each concept also needs an entry in the top-level `concepts[]`.
- `exercises/concept/<slug>/` has the same files as a practice exercise, without `tests.toml` and `template.j2`, but with `.meta/exemplar.f90` as the reference solution, plus `.docs/` (`introduction.md`, `instructions.md`, `hints.md`) and `.meta/design.md`.
- The exercise's `.docs/introduction.md` is generated from `.docs/introduction.md.tpl` by `bin/configlet generate -e <slug> -u -y`, which pulls in the concept's `introduction.md`.
  Never edit it by hand; rerun the command after changing the concept's introduction.

The tooling is not fully ready for them:

- `bin/verify-exercises` and the root `CMakeLists.txt` cover only `exercises/practice/`.
- `.gitignore` covers build output (`*.o`, `run_tests`) only in `exercises/practice/`.
- `set_task` in `TesterMain.f90` is only in this repository, and the test runner does not yet fill in `test_code` (see above).

### Test generation

`bin/generate_tests.py` reads `canonical-data.json` from problem-specifications, which it finds only in configlet's cache, `$XDG_CACHE_HOME/exercism/configlet/problem-specifications` (default `~/.cache/...`).
It flattens nested case groups, filters by `tests.toml`, and renders the template with `cases`, `header`, `name` (the snake-case slug) and `solution`.
Each case also gets `descriptions` (group path) and `expect_error` / `expect_error_msg`.

Booleans in `expected` become `.true.`/`.false.`; those in `input` don't, and the template must convert them.
Other values are inserted as Python reprs.
Useful filters: `fortran_matrix` (nested lists to a `reshape` expression) and `escape_quote_whitespace` (Fortran strings have no `\n` or `\t`; the template must declare the constants `NEWLINE`, `TAB` and `CARRIAGE_RETURN`, as `bob` does).

## Writing Markdown docs

These rules apply to concept docs, exercise docs and other Markdown in the track. Exercism's guide is at <https://exercism.org/docs/building/markdown>.

- Use "ventilated prose": one sentence per line, so diffs show only the sentences that changed.
- No trailing spaces.
- Put a blank line before and after every heading and every list.
- Give every document a level-1 heading (`# ...`), and go down only one heading level at a time (`#` to `##`, not `#` to `###`).
- Mark code blocks as `fortran`, and show results in comments, as in `! => 42`.
- Use reference-style links (`[text][label]`, with `[label]: url` at the bottom of the file), not inline links. Give each label a prefix that says what kind of link it is:
  - `ref-fortran-` and `ref-gfortran-` for reference documentation: <https://fortran-lang.org> and the GNU Fortran manual;
  - `wiki-` for Wikipedia pages;
  - `concept-` for links to other concepts in this syllabus;
  - `web-` for any other web page.

```markdown
The [Fortran][wiki-fortran] programming language...

[wiki-fortran]: https://en.wikipedia.org/wiki/Fortran
```

### Wording

Everything students read (concept docs, and exercise instructions and hints) avoids contractions: write "cannot", "is not" and "you will", not "can't", "isn't" and "you'll".
They are natural to native English speakers, but confuse students with weaker English.
Possessives, such as "the array's length", are fine.

### Links between concepts

When a concept's docs mention another concept of this syllabus by name, link the mention with a `concept-` label and the concept's URL on the Exercism website:

```markdown
An array, from the [Arrays concept][concept-arrays], holds many values of one type.

[concept-arrays]: https://exercism.org/tracks/fortran/concepts/arrays
```

These links stay broken until the track is published, which is fine.
Link every mention, not only the first; define each label once per file.

- In `introduction.md`, link only concepts the student has already met: those up the concept's prerequisite chain.
  Introductions otherwise avoid links, but these are an exception.
- In `about.md`, which is a lasting reference, forward links to later concepts and links to docs-only concepts are also fine.
- In an exercise's `.docs/hints.md`, link mentions of concepts too, but only those up the exercise's prerequisite chain.

## Finishing a task

Before finishing, look at `git status` and `git diff`, and run the checks that fit the change (see Commands). Report which checks ran and their results, and which could not run; never claim that a check passed if it did not run.

## Stale material: don't trust

- `prompt.md` and `test-runner-changes.md` are notes for a finished task (simplifying local testing, upstream PRs #361 to #365).
- `docs/MAINTAINERS.md` says the test generator also looks for problem-specifications in a parent directory; it no longer does.
- `README.md` describes the upstream PR workflow, which does not apply here, and still has unfilled template text.
