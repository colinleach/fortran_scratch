# Syllabus review

## Method

- **Date**: 2026-12-15.
- **Commit**: `5e2573c`, with a clean working tree.
- **Scope**: all 31 concepts (29 with an exercise, 2 docs only). Practice exercises were left out.
- **Reviewers**: seven "students" and one structure reviewer, each a fresh agent.
  They could not read the design notes, the roadmap or the git history.
  Each student attempted an exercise from the docs alone before opening its tests and exemplar.

| Batch | Concepts |
| ----- | -------- |
| 1 | basics, booleans, numbers, conditionals, strings |
| 2 | loops, characters, select-case, arrays, subroutines |
| 3 | optional-arguments, array-operations, allocatable-arrays, array-masks, multi-dimensional-arrays |
| 4 | linear-algebra, elemental-procedures, string-formatting, errors |
| 5 | derived-types, type-bound-procedures, type-extension, operator-overloading |
| 6 | bitwise-operations, complex-numbers, recursion, pointers |
| 7 | kinds, randomness, procedure-arguments, file-io |
| structure | order, track files, consistency, difficulty, readiness |

How far to trust the findings:

- **Must Fix**: each was checked again after the review, as its row says.
- **Suggestions and Nits**: these are the reviewers' own, often tested by them.
  Those marked *(confirmed)* were also reproduced afterwards; the rest were not checked a second time.
- **Run counts**: the reviewers already know Fortran, so solving an exercise quickly shows that its instructions are clear, not that it is easy.

No finding was dropped as false, but seven changed level:

- The wrong message in `select-case` was only half right, so it is now a Suggestion.
- Three references to facts found only in another concept's `about.md` are now Suggestions (theme 1), as the student reviewers rated them.
- Two launch tasks, the status fields and the practice exercises, moved to the readiness section, with the missing icons.
- The crash in the `election-day` tests was raised to Must Fix.

## Decisions

On 2026-12-15, the maintainer chose to apply the Must Fix items, the missing facts (theme 1) and the test gaps (theme 2).
All are applied, so the line numbers below describe the files before these changes.

- **Must Fix**: all 16.
- **Missing facts**: all 8 rows of theme 1.
  `complex-numbers` no longer mentions comparing with `==`, since Conditionals is not up its chain.
- **Test gaps**: new tests for `currency-exchange`, `robot-revolution`, `bandwagoner`, `hyperia-forex`, `squeaky-clean`, `captains-log`, `elyses-analytic-enchantments` and `hyperinflation-hits-hyperia`.
  Each wrong solution described below now fails.
  - The `bandwagoner` check is in task 5, since only `is_same_team` can see the stats.
  - The `captains-log` test takes 10,000,000 samples, and a run of all its tests takes about 1 second.
  - The longest amounts in `hyperinflation-hits-hyperia` are tested last, as a short buffer stops the run, and its instructions now give the number of digits.
  - `magician-in-training` has a sentence in the instructions instead of a test.

Afterwards, the maintainer also chose to replace the examples that give away solutions (theme 5).
All the examples in its table now use a different task, and so do three more that the reviewers had not listed there: `split_time` in the Optional Arguments introduction, `add_card` in `allocatable-arrays/about.md`, and `merge(a + 1, a, odd)` in `array-masks/about.md`.
`add_score` in the Allocatable Arrays introduction, a Nit, was replaced too.
The Pointers introduction now also shows `=>` on an `intent(inout)` pointer, and warns against returning a pointer to a local variable, which were two of its Suggestions.

The text left over from an older order (theme 4) is fixed too, with a few more cases found on the way: the Optional Arguments and Linear Algebra introductions no longer explain what Loops and Basics now teach.
In `elyses-analytic-enchantments`, the result of `odd_cards` is now allocatable, which replaces the earlier decision in its `design.md`.
Prerequisites that are there only for the order are unchanged.

The Numbers introduction now defines "intrinsic" (theme 6), and the wording elsewhere is unchanged.

Both high-priority items for `string-formatting` are done: its introduction shows how to split a long format string, and the failure messages of `party-robot` task 3 now show the part around the first difference, so both sides fit.
The descriptions of teams in `bandwagoner` use the same helper.

The remaining Suggestions and Nits were then applied, along with the items under "Track files and consistency" and "Concepts with no exercise".
These were left out on purpose:

- the items that this report itself calls acceptable: the rounded stardate that passes in `captains-log`, and the amount already in the Type Extension concept;
- moving `string-formatting` or `complex-numbers` in the tree.

Theme 3 is settled with one new last task in each of `coordinate-transformation`, `ellens-alien-game` and `hyperia-forex`.
The student writes the new syntax from scratch, and uses it in an ordinary procedure that the stub declares, which is all that the tests call.
The tests cannot check that the new syntax is used; the maintainer accepted this.
`/` was dropped from `hyperia-forex` to make room.

Still open: "Before launch" in the readiness section.
The maintainer decided to launch without `practices` and `prerequisites` for the practice exercises, and to add them over the following weeks.
So only the icons and the `status` fields remain before launch.

## Summary

The syllabus is in good shape: it needs corrections, not a redesign.

- All 29 exercises were solved from the docs, 27 of them on the first run.
  `currency-exchange` and `party-robot` took two, both because of a line longer than 132 characters.
- No introduction relies on a concept from another branch, apart from two small slips (a bare `character` in `blackjack`, and `==` in `complex-numbers`).
- There are 16 Must Fix items, nearly all one-line edits.
  Five affect an exercise directly, and nine are wrong statements in concept docs.
- The most widespread problem is that facts students need are only in an `about.md`, above all line continuation with `&`.

Apart from those edits, what blocks a launch is the metadata: status fields, five icons, and the empty `practices` and `prerequisites` of the practice exercises.

## Must Fix

| # | File | Problem | Fix | Confirmed by |
| - | ---- | ------- | --- | ------------ |
| 1 | `exercises/concept/hyperinflation-hits-hyperia/.meta/exemplar.f90:45`, `.docs/hints.md:30` | The 60-character buffer is too short for a `real64`, which can have 309 digits before the point. A valid salary of `1.0e100` stops the program with `End of record`. | Use `len=320`, and add a hint to task 4 about the size. | Running it |
| 2 | `exercises/concept/bandwagoner/.docs/hints.md:24-27` | `club = team(club%name, new_coach, club%season)` is correct, but GFortran 13 loses the team name, so all 3 tests of task 4 fail with no explanation. | Add a hint to assign only the component that changes. Mention the bug in `derived-types/about.md`, under Copying. | Running it |
| 3 | `exercises/concept/wizards-and-warriors/.docs/instructions.md:42` | "`warrior()` and `wizard()` compile only while `fighter` is still empty" is false with a deferred-length string. They still compile, and the tests show `Character is a` with no type. | "The placeholders do not set the component, so replace them when you add it." | Running it |
| 4 | `exercises/concept/cars-assemble/.docs/hints.md:17` | "Multiply the production without faults by the success rate" describes applying the rate twice, since the instructions use "produced without faults" for the answer. | "First work out how many cars the line produces in total, including the faulty ones, then multiply by the success rate from task 1." | Reading both files |
| 5 | `exercises/concept/election-day/election_day_test.f90:93-99` | Swapping values with `=`, the mistake that task 6 is meant to catch, crashes the run at the "empty counter" swap. The website's results are then incomplete, and the four useful failures may be lost. | Do the empty-counter swap only if the first swap moved the pointers; otherwise report those two tests as failed. | Running it |
| 6 | `concepts/characters/introduction.md:72` | "Check first that the character is a letter": a capital letter passes that check, and is then changed wrongly. | "...is a lowercase letter", as in `about.md:151`. | Reading |
| 7 | `concepts/strings/introduction.md:86`, `about.md:124` | "The compiler does not check" substring positions. It does when they and the length are constants: `Substring end index at (1) exceeds the string length`. | "The compiler usually cannot check them", and say when it can. | Compiling it |
| 8 | `concepts/arrays/about.md:187` | `total(a(2:3))  ! => 50, with a as above`, but the last `a` above is `[0, 7, 8, 0, 0]`, which gives 15. | Name the array: `with a = [10, 20, 30, 40, 50]`. | Reading |
| 9 | `concepts/subroutines/about.md:59-60` | Says that the caller sees changes to an array's elements in every language listed. A Go *array* is copied; only a *slice* shares its elements. | "an array or list (a slice, in Go)" | Go's language rules; Go is not installed |
| 10 | `concepts/allocatable-arrays/about.md:104` | "GFortran happens to treat `[cards, 8]` as `[8]` when `cards` is unallocated". After a `deallocate` in the same program, it crashes. | "GFortran sometimes gives `[8]`, and sometimes crashes." | Running it, also with `-fcheck=all` and `-O2` |
| 11 | `concepts/bitwise-operations/about.md:128` | "Shifting by the full size gives `0`", but `shifta(-1, 32)` gives `-1`. | Add the exception for `shifta` of a negative value. | Running it |
| 12 | `concepts/bitwise-operations/about.md:127` | "`shiftl` multiplies by `2**n`, as long as no `1` bit is pushed off the left", but `shiftl(1073741824, 1)` loses no bit and gives `-2147483648`. | "as long as no `1` bit reaches the leftmost position, or is pushed past it" | Running it |
| 13 | `concepts/derived-types/about.md:85` | "A component without a default value must be given": not if it is `allocatable`, including the deferred-length strings that this concept recommends. | Add the exception: such a component starts unallocated. | Running it |
| 14 | `concepts/operator-overloading/about.md:151` | GFortran's warning about comparing reals comes from `-Wextra`, not `-Wall`. | Change the option. | Compiling with each |
| 15 | `concepts/multi-dimensional-arrays/introduction.md`, `exercises/concept/exercism-matrix/.docs/hints.md:13` | Task 1 of `exercism-matrix` needs a list of 198 values, so in practice it needs `&`. The hint credits the Basics concept, but only its `about.md` explains it. | Teach `&` in an early introduction (theme 1). | Searching every introduction |
| 16 | `docs/INSTALLATION.md:12` | Asks for a compiler with Fortran 2003 support, but the syllabus uses Fortran 2008. | Say Fortran 2008. | Reading |

## Themes

### 1. Facts that students need are only in an `about.md`

Several introductions and hints say "as the X concept explains" when only X's `about.md` does.
This was the most common finding: every report has at least one case.

| Fact | Where it is now | Where it is needed | Suggested place |
| ---- | --------------- | ------------------ | --------------- |
| `&`, and the 132-character limit | `basics/about.md:212-218` | `currency-exchange`, `lasagna-master`, `exercism-matrix`, `party-robot`, `bandwagoner` | Basics or Numbers introduction |
| A starting value in a declaration is set only once, so the variable keeps its value between calls | `basics/about.md:103-123` | every function with a counter; `pointers/introduction.md:21` | Loops introduction, beside the first counter |
| `.and.` and `.or.` may evaluate both sides | `booleans/about.md:133-141` | `optional-arguments`, and guarding an array index | Optional Arguments introduction, and Arrays or Characters |
| Array strides, such as `3:1:-1` | `arrays/about.md:139` | `multi-dimensional-arrays/introduction.md:59`, `exercism-matrix` task 2 | Arrays introduction |
| The largest default `integer` | `numbers/about.md:21` | `recursion/introduction.md:93` | Numbers introduction |
| Comparing reals with a tolerance | `numbers/about.md:75-83` | `conditionals`, `complex-numbers/introduction.md:71`, `robot-revolution/.docs/hints.md:25` | Conditionals introduction |
| "Deferred length", `character` with no length, and string constants | `strings/about.md` | `characters`, `blackjack`, `derived-types` | Strings introduction |
| "Dummy argument" | `basics/about.md:227` | `arrays/introduction.md:82`, and the first compiler warning that students see | Basics introduction |

Teaching `&` early is the most useful single change: five exercises need it, it caused both second runs, and the compiler's messages do not help.

### 2. Tests that accept a wrong solution

- `currency-exchange`: `spread / 100.0`, without `d0`, passes 27 of 27 *(confirmed)*, though `d0` is the concept's main lesson.
  Add `exchangeable_value(10000000.0d0, 0.9d0, 10, 1)`, expecting `10101010`.
- `robot-revolution`: a tolerance of `0.1` instead of `1d-9` passes 18 of 18 *(confirmed)*, and so does exact `==`.
  Add a rotated orientation, and a direction that is off by a small angle.
- `bandwagoner`: a `replace_coach` that resets the stats passes 30 of 30 *(confirmed)*.
  Also check `win_percentage` after a replacement.
- `hyperia-forex`: `int(x + 0.5d0)` instead of `nint(x)` passes 46 of 46 *(confirmed)*.
  Add `currency_amount(-1001, "HD") * 0.5d0`, expecting `-501`.
- `magician-in-training`: leaving out the `allocated` check in task 1 passes 25 of 25 *(confirmed)*.
  This cannot be tested reliably, so say in the instructions that the check is needed.
- `squeaky-clean`, `captains-log` and `elyses-analytic-enchantments` have smaller gaps, listed below.

### 3. The stub supplies the concept's new syntax

In `coordinate-transformation`, `ellens-alien-game` and `hyperia-forex`, students never write an `elemental` prefix, a binding or an `interface` block.
Three reviewers found that one or more of these exercises hardly practise their concept.

This goes against recorded decisions: the roadmap (2026-12-13 and 2026-12-14) and the `design.md` files say that the stubs must declare these, or the tests do not compile.
That reason still holds, so the options are small:

- an untested "going further" step, such as writing one more binding, or adding `<=` with its own `interface` block;
- a hint that steers students to *call* a binding;
- for `coordinate-transformation`, a task that needs `if` on a single value, which shows why `elemental` helps.

`wizards-and-warriors` shows the better pattern: the student adds an override that the tests do not need in order to compile.

### 4. Text left over from an older order

The new tree put more concepts up each chain, and some material has not caught up:

- `randomness/introduction.md:10` explains subroutines and `call`, which are now known.
- `captains-log` (`.docs/hints.md:32`, exemplar lines 51-53) scales an array in a loop, though Array Operations is known.
- `elyses-analytic-enchantments` sizes its result with `count(mod(stack, 2) /= 0)` in the stub, which gives away the mask, though Allocatable Arrays is known.
  This is a recorded decision in its `design.md`, but the reviewer found it the most confusing line of the exercise.
- `factory-sensors`, `lillys-lasagna-leftovers` and `errors/introduction.md:73` use long `else if` chains where `select case` fits.
- `arrays/introduction.md:85` explains the `result` clause again, after Strings.

Some prerequisites are there only for the order, and nothing uses them: `select-case` for `subroutines`; `allocatable-arrays` for `array-masks`, `multi-dimensional-arrays`, `elemental-procedures` and `string-formatting`; `string-formatting` for `errors` and `derived-types`.
That follows from choosing a tall, narrow tree.

### 5. Examples that are the exercise's solution

| Example | Gives away |
| ------- | ---------- |
| `array-masks/about.md:63-72` (`odd_cards`) | `elyses-analytic-enchantments` task 3, word for word |
| `multi-dimensional-arrays/about.md:162-167` | `exercism-matrix` task 4 |
| `pointers/about.md:223-234` (`swap`) | `election-day` task 6 |
| `pointers/introduction.md:97-104` and `119-125` | `election-day` tasks 1 and 3, with the names changed |
| `optional-arguments/about.md:103-112` (`divide`) | `lillys-lasagna-leftovers` task 4 |
| `allocatable-arrays/about.md:115-132` (`evens`) | `magician-in-training` task 4, nearly |

The example in the pointers introduction matters most, since students read it before the exercise.

### 6. "Built-in" or "intrinsic"

Nine introductions say "built-in function" and five say "intrinsic function", and none says that they mean the same.
Define "intrinsic" once, in Numbers, or use one term.

## Findings by concept

Paths are relative to the concept's or the exercise's directory.
Items already covered by a theme are not repeated in full.

### basics / lasagna

**Verdict**: ready. Solved in 1 run.

**Student experience**: The introduction teaches everything needed, and its module has the same shape as the stub.

- **Suggestion** `introduction.md:107`: teach `&` and the 132-character limit (theme 1).
- **Suggestion** `about.md:41,50-54`: calling a function that prints from inside a `print` statement hangs the program. Warn about it, since this page recommends `print` for debugging.

### booleans / annalyns-infiltration

**Verdict**: ready. Solved in 1 run.

**Student experience**: Clear throughout. The one guess was that `.and. .not.` is legal.

- **Suggestion** `introduction.md:36-42`: show `.true. .and. .not. .false.`, which tasks 3 and 4 use.
- **Nit** `introduction.md:36`: the precedence list leaves out `.eqv.` and `.neqv.`.

### numbers / currency-exchange

**Verdict**: minor fixes. Solved in 2 runs.

**Student experience**: Tasks 1 to 5 were clear. In task 6, nesting the calls in one line passed 132 characters, and the compiler's messages did not explain it.

- **Suggestion** tests: catch a missing `d0` (theme 2).
- **Suggestion** `.docs/hints.md:31-35`: add "Work in steps, storing each result in a variable of its own."
- **Suggestion** `introduction.md:55-66`: say that assigning a real to an `integer` drops the fraction, but gives a warning.

### conditionals / cars-assemble

**Verdict**: minor fixes; Must Fix 4. Solved in 1 run.

**Student experience**: The speed bands are unambiguous, and each task builds on the last. The hint for task 2 would confuse a student who needed it.

- **Suggestion** `introduction.md:18`: warn about `==` on reals (theme 1).
- **Suggestion** `about.md:51`: quote the warning, `Equality comparison for REAL(8) [-Wcompare-reals]`.
- **Nit** `introduction.md:27`: quote the unhelpful error for `1 <= n <= 5`.
- **Nit** tests: `success_rate(3)` is not tested; line 35 says "working items" for "working cars"; line 54 has a bare `end program`.

### strings / log-levels

**Verdict**: minor fixes; Must Fix 7. Solved in 1 run.

**Student experience**: The densest of the early introductions, but its `greet` example matches the stub, so the new syntax caused no trouble.

- **Suggestion** `introduction.md:45-53`: `trim` is used before it is explained, at line 61.
- **Suggestion** `introduction.md`: a lot at once. `len_trim` could move to `about.md`.
- **Suggestion** `introduction.md`: define deferred length, bare `character` and string constants (theme 1).
- **Nit** `about.md:84`: `strip` and `trim` in other languages also remove tabs and newlines.
- **Nit** `log_levels_test.f90:55`: bare `end program`.

### loops / interest-is-interesting

**Verdict**: ready. Solved in 1 run.

**Student experience**: The tasks map directly onto the counted loop and `do while`.

- **Suggestion** `introduction.md`: warn about a starting value in a declaration (theme 1).
- **Suggestion** `introduction.md:16-23`: say that a function's own name can be read as well as assigned, as in `factorial = factorial * i`.
- **Nit** `introduction.md:40,84` and `about.md`: "time round" is an idiom; "repetition" is easier.
- **Nit**: the exercise never needs `exit`, `cycle` or a step. `elyses-enchantments` practises `exit`.

### characters / squeaky-clean

**Verdict**: minor fixes; Must Fix 6. Solved in 1 run.

**Student experience**: Building `transform` up over the tasks works well. Task 5 had the least support, since building a string in a loop is described but not shown.

- **Suggestion** `introduction.md:28`: show the `digits_only` example from `about.md:41-54`.
- **Suggestion** `.docs/hints.md:37`: suggests a string `parameter`, which no introduction shows.
- **Nit** `.docs/hints.md:15`, `about.md:80`: a tab *can* be typed into a string literal; it is only invisible there.
- **Nit** `squeaky_clean_test.f90:69-76`: add `is_clean("my_id ")`, expecting `.false.`.

### select-case / blackjack

**Verdict**: minor fixes. Solved in 1 run.

**Student experience**: The strategy is precise enough to write straight down as cases.

- **Suggestion** `about.md:74-78`: the quoted message is for a `real` *case value*. With a `real` selector and integer cases, the only message is `Argument of SELECT statement at (1) cannot be REAL(4)` *(confirmed)*. With `real` cases, both appear.
- **Suggestion** `blackjack.f90:14`, `.docs/instructions.md:58`: say that `character` without a length means length 1.

### arrays / elyses-enchantments

**Verdict**: minor fixes; Must Fix 8. Solved in 1 run.

**Student experience**: Eight short tasks, each with one idea. Saying that position 1 is the bottom of the stack removed any doubt.

- **Suggestion** `introduction.md`: add strides, and define or avoid "dummy argument" (theme 1).
- **Nit** `introduction.md:73-78`: the loop shows no result.
- **Nit** `elyses_enchantments.f90`: the argument `count` has the name of an intrinsic function.

### subroutines / lasagna-master

**Verdict**: minor fixes; Must Fix 9. Solved in 1 run.

**Student experience**: The intents are explained well, and the stub shows which to use. The calls in the instructions use `&`, which was new.

- **Suggestion** `.docs/instructions.md:43,66`: explain `&` (theme 1).
- **Suggestion** `introduction.md:85-102`: arrays of strings would fit better in the Arrays introduction. Two reviewers said so.
- **Suggestion** `.docs/hints.md:16`: mention `select case` for task 2.
- **Nit** `introduction.md:82`: define "procedure" (a function or a subroutine).
- **Nit** `introduction.md:59-75`: split the subroutine and its call into two code blocks.
- **Nit** `lasagna_master.f90:22,39`: `-1d0` and `0d0`, where Numbers writes `1.5d0`.
- **Nit** `about.md`, "Arguments without an intent": "nothing checks how the procedure is called" is too strong.

### optional-arguments / lillys-lasagna-leftovers

**Verdict**: minor fixes. Solved in 1 run.

**Student experience**: Three of the four tasks follow directly from the introduction. Task 2 invites an unsafe condition that only the hints warn about.

- **Suggestion** `introduction.md:25-26`: say that `present` needs an `if` of its own. `if (present(k) .and. k > 0)` crashes when `k` is absent *(confirmed)*.
- **Suggestion** `.docs/instructions.md`, task 3: say what happens with more containers than leftovers. The exemplar returns a negative number, and no test covers it.
- **Nit** `about.md:132`: uses `maxloc`, from another branch; it is linked, so acceptable.

### array-operations / bird-watcher

**Verdict**: ready. Solved in 1 run.

**Student experience**: Each task matches one idea, and the explanation of `dim=1` prevented the obvious mistake.

- **Suggestion** `introduction.md:7`: say that the compiler cannot always detect arrays of different sizes.
- **Nit** `bird_watcher_test.f90:9-10,49-50`: some test names hide the input.

### allocatable-arrays / magician-in-training

**Verdict**: minor fixes; Must Fix 10. Solved in 1 run.

**Student experience**: Tasks 1 to 3 come naturally. Task 4's "count, allocate, fill" pattern is only described in words.

- **Suggestion** `.docs/instructions.md`: say that the `allocated` check is needed even if the tests pass without it (theme 2).
- **Suggestion** `.docs/instructions.md:41,57-58`: say whether the stack can be unallocated in tasks 2 and 3.
- **Suggestion** `introduction.md:15-25`: say that elements have no value after `allocate`, and that size 0 is allowed.
- **Nit** `introduction.md:58-65`: `add_score` is task 1 without the `allocated` check.

### array-masks / elyses-analytic-enchantments

**Verdict**: minor fixes. Solved in 1 run.

**Student experience**: Each task uses one function from the introduction. The declared size of `odds` was the most confusing line.

- **Suggestion** stub, task 3: return an allocatable array (theme 4).
- **Suggestion** `about.md:63-72`: use another example (theme 5). `about.md:74` presents Allocatable Arrays as a later step, but it is a prerequisite.
- **Suggestion** `introduction.md:13`: show `mod(a, 3)` on an array, which four of the five tasks need, and write "Many built-in functions", not "Most".
- **Suggestion** tests, task 3: add a stack with no odd cards.
- **Nit** `about.md:104`: `b` is not declared.

### multi-dimensional-arrays / exercism-matrix

**Verdict**: needs work, in small ways; Must Fix 15. Solved in 1 run.

**Student experience**: The drawings make tasks 2, 3 and 5 enjoyable. Task 4, with `count`, `dim=1` and `spread` together, is the hardest step.

- **Suggestion** `introduction.md:59-64`: explain backward ranges here or in Arrays. Show the result of `m(2:1:-1, :)` before the line that sets row 2 to zero. `about.md:95-97` has the same problem.
- **Suggestion** `introduction.md:59-64`: show a matrix assigned to a section, as task 3 needs.
- **Suggestion** `introduction.md:69-74`: explain why `dim=1` gives one result for each column, as `about.md:126` does.
- **Suggestion** `about.md:162-167`: use another example (theme 5).
- **Nit** `introduction.md:104`: `size(m, 1)` is not explained.
- **Nit**: a lot for one concept; `spread` is the part to cut, if any.

### linear-algebra / robot-revolution

**Verdict**: minor fixes. Solved in 1 run.

**Student experience**: The introduction covers everything, and the rounded matrices in the instructions help. What the tolerance measures had to be guessed.

- **Suggestion** tests, task 3: check the tolerance (theme 2).
- **Suggestion** `.docs/instructions.md:52`: say what is compared: the dot product of the two directions, both of length 1, is within `1d-9` of 1.
- **Suggestion** `introduction.md:64-72`: say that `matmul(r, m)` rotates every column of `m`, which task 2 needs.
- **Suggestion** `.docs/hints.md:25`: point to this concept's "Comparing results", not to Numbers.
- **Nit** `.docs/hints.md:30`: `spread` needs `dim=2` here, and only `dim=1` has been shown.
- **Nit** `introduction.md:45-54`: `a` and `b` are not declared.

### elemental-procedures / coordinate-transformation

**Verdict**: minor fixes. Solved in 1 run.

**Student experience**: Four one-line bodies, with every prefix supplied. The exercise did not show why `elemental` is useful.

- **Suggestion** `.docs/instructions.md:9-35`: add a task that needs scalar logic (theme 3).
- **Suggestion** `introduction.md:43`: "must be *declared* as a scalar, even though the caller can pass an array".
- **Nit** `introduction.md:12-18`: `triangle` shows no result.

### string-formatting / party-robot

**Verdict**: minor fixes. Solved in 2 runs.

**Student experience**: Three tasks were easy. In task 3, the format string was too long for one line, and the errors were misleading.

- **Suggestion (high priority)** `introduction.md`, "Format strings": show a `write` continued with `&`, or advise several short ones (theme 1).
- **Suggestion (high priority)** `party_robot_test.f90:33-57`: failures in tests 11 to 15 cannot be diagnosed. The message is cut at 80 characters, before the "but got" part *(confirmed)*. Keep one or two tests of the whole message, and test the others one sentence at a time.
- **Suggestion** `introduction.md:54-67`: say that `read` stops the program if the text is not a number.
- **Suggestion** `introduction.md:48`: say that `f0.1` writes `0.5` as `.5`.
- **Nit** `introduction.md:20`: name the error `End of record`.

### errors / factory-sensors

**Verdict**: minor fixes. Solved in 1 run.

**Student experience**: The `withdraw` example leads straight into tasks 1 and 2. Task 4's `allocatable, intent(out)` string was new.

- **Suggestion** `introduction.md:63-81`: say that such an argument starts unallocated, so assign `""` before adding to it. Otherwise the program crashes.
- **Suggestion** `introduction.md:73-79` and exemplar lines 43-55: use `select case` (theme 4).
- **Suggestion** `introduction.md`: add `read(text, *, iostat=status) n`. It would use the prerequisite, and match the concept's blurb, which promises `iostat`.
- **Nit** `factory_sensors_test.f90:77-79`: the (90, -300) case does not check `status`.

### derived-types / bandwagoner

**Verdict**: minor fixes; Must Fix 2 and 13. Solved in 1 run.

**Student experience**: Clear and well paced. The long conditions in tasks 5 and 6 need `&`.

- **Suggestion** `.docs/hints.md:29-36`: add a hint about `&`, as `exercism-matrix` has (theme 1).
- **Suggestion** tests, task 4: check that the stats do not change (theme 2).
- **Suggestion** `introduction.md:61`: show default values in code, and say that a variable of the type starts with them. The next exercise relies on this.
- **Suggestion** `.docs/instructions.md:9`: leaving `coach()` in place gives two misleading errors before the useful one; say so.
- **Nit** `introduction.md:32`: explain "deferred-length" in passing.
- **Nit** `about.md:29`: allocatable arrays can be components too.
- **Nit** `about.md:175`: only Julia's *immutable* structs compare every field.

### type-bound-procedures / ellens-alien-game

**Verdict**: minor fixes. Solved in 1 run.

**Student experience**: Very smooth, but it felt like a second derived-types exercise, since the stub supplies every binding.

- **Suggestion**: steer students to call a binding, or add an untested step (theme 3).
- **Suggestion** `.docs/instructions.md:19`: say that the tests cannot check `private`.
- **Suggestion** `.meta/exemplar.f90:5`: uses a `private` statement; the introduction teaches only the attribute.
- **Nit** `introduction.md:107`: mentions `add`, which the type above does not bind.
- **Nit** `about.md:227`: add "unless it is `allocatable`" (see Must Fix 13).
- **Nit** `.docs/instructions.md:31`: the example alien has the name of the game's author.

### type-extension / wizards-and-warriors

**Verdict**: minor fixes; Must Fix 3. Solved in 1 run.

**Student experience**: The abstract type looks intimidating, but every line is explained. Adding the override in task 3 was satisfying, and clearly the point.

- **Suggestion** `introduction.md`: show how to build an extended value with keywords. `wizard("Wizard", .false.)` is natural, but GFortran rejects it.
- **Suggestion** test names, `.docs/hints.md:23`: "a wizard held as a fighter" means nothing to a student who has seen only `class` arguments.
- **Suggestion** `about.md:52,130,218`: `polly` changes from not flying to flying, and then walks; `rex` is never introduced.
- **Nit** `.docs/instructions.md:29-30`: the reason given does not explain the warning about `vulnerable`.
- **Nit**: already a lot for one concept; add nothing more.

### operator-overloading / hyperia-forex

**Verdict**: minor fixes; Must Fix 14. Solved in 1 run.

**Student experience**: The instructions left nothing to guess, and reusing one operator in another is satisfying. The `interface` blocks are all written already.

- **Suggestion**: add an untested step, or ask students to match each block to its function (theme 3).
- **Suggestion** tests, tasks 4 and 6: test rounding of negative amounts (theme 2).
- **Suggestion** `introduction.md:3`, `about.md:11`: Derived Types showed only that `==` does not work, not `+`.
- **Suggestion** `introduction.md:161-174`: cut generic interfaces, which the exercise does not use, to one sentence.
- **Nit** `introduction.md:164`: "a double precision real" should be "a `double precision`".
- **Nit** `.docs/instructions.md:113`: `cents * 2000` overflows above about 10,737 USD.

### kinds / hyperinflation-hits-hyperia

**Verdict**: minor fixes; Must Fix 1. Solved in 1 run.

**Student experience**: The introduction gives nearly everything, so the only real decision was the size of the buffer, and nothing warned that task 4 needs a much longer one.

- **Suggestion** tests: no result is longer than 19 characters, so the buffers are never tested. A short one stops the run, so put such a test last.
- **Suggestion** `introduction.md:97`, `about.md:122`: for reals, `a <= huge(a) / b` is not exact, because the division rounds.
- **Suggestion** `introduction.md:79-81`: "wraps around" is what GFortran does, not what Fortran requires.
- **Suggestion** `introduction.md:65-67`: explain the `e38` form.
- **Suggestion** `introduction.md:107-115`: say that an argument must have exactly the declared kind.
- **Nit** `introduction.md:82`: mentions `print`, which no introduction teaches.
- **Nit** `introduction.md:21-28`: the module has no `end module`.
- **Nit** `about.md:101`: `precision` gives 6, after "about 7 digits" elsewhere.

### randomness / captains-log

**Verdict**: ready. Solved in 1 run.

**Student experience**: "Equally likely" was enough to avoid rounding, and the shuffle's steps were clear. Five more runs showed no flaky tests.

- **Suggestion** `introduction.md:10`, `.docs/hints.md:32` and exemplar lines 51-53: update for the new order (theme 4).
- **Suggestion** `captains_log_test.f90:123-128`: a rounded stardate passes. Catching it needs about 4,000,000 samples, so accepting the gap is reasonable.
- **Nit** `about.md:21,43`: rounding can, very rarely, give `high` itself.
- **Nit** `about.md:71`: a full stop in the middle of a list that uses semicolons.

### pointers / election-day

**Verdict**: minor fixes; Must Fix 5. Solved in 1 run.

**Student experience**: The section on `=>` and `=` is excellent. Tasks 1 and 3 felt like copying; task 6 is the real pointer task, and the best one.

- **Suggestion** `introduction.md:97-104,119-125`, `about.md:223-234`: change examples that are the solution (theme 5).
- **Suggestion** `introduction.md:117`: show `=>` on an `intent(inout)` pointer, and a local pointer.
- **Suggestion** `introduction.md:21`: explain the starting value here (theme 1).
- **Suggestion** `introduction.md`, after line 78: warn against returning a pointer to a local variable.
- **Nit** `.meta/exemplar.f90:54-57`: a long name overflows the 100-character buffer. Write only the number to a buffer, and change hint line 30 to match.
- **Nit** `introduction.md:69`: link `allocate` to Allocatable Arrays.

### recursion / pipers-pie

**Verdict**: minor fixes. Solved in 1 run.

**Student experience**: The `sum_to` example carries over directly, and unfolding the calls is very helpful. Task 3 is a good step up.

- **Suggestion** `introduction.md:50-55`: the likeliest first mistake, leaving out both `recursive` and `result`, gives only `Unclassifiable statement`. Quote it.
- **Suggestion** `about.md:116`: the calls of `fib` grow about 1.6 times with each step; they do not double.
- **Suggestion** `introduction.md:93`: state the limit of an integer without crediting Numbers (theme 1).
- **Nit** `pipers_pie_test.f90:27-32`: "pi from 1 term" is for a `limit` of 0; give the limit.

### bitwise-operations / secrets

**Verdict**: minor fixes; Must Fix 11 and 12. Solved in 1 run.

**Student experience**: Every task is one function, and the instructions settle which shift to use. Only task 4 needs thought.

- **Suggestion** `about.md:9`: about half of the functions, including three that the exercise uses, are from Fortran 2008, not "most" from Fortran 90.
- **Nit** `introduction.md:8`: define "intrinsic" (theme 6).
- **Nit** `introduction.md:19`: "BOZ" is not explained.
- **Nit** `introduction.md:29`: "of two integers" does not fit `not`.
- **Nit** `about.md:47`: `iand(b'1', b'1')` is an error.
- **Nit** `about.md:156-157`: say that `leadz(0)` and `trailz(0)` are 32.

### complex-numbers / tracking-turntable

**Verdict**: minor fixes. Solved in 1 run.

**Student experience**: The instructions are precise. The obvious first try in task 2, `(cos(theta), sin(theta))`, does not compile.

- **Suggestion** `introduction.md:18-30`: say that `(a, b)` is only for constants. With variables, the error is only `Expected a right parenthesis in expression`.
- **Suggestion** `introduction.md:71`: cut the sentence about `==`, which belongs to a later concept.
- **Nit** `introduction.md:12,33`: "single precision" is not a known term.
- **Nit** `introduction.md:36`, `about.md:51`: the result shown is not what printing it gives.
- **Nit** `about.md:44`: `kind=` is an unexplained keyword argument.
- **Nit** `.docs/instructions.md:51`: say that the move never reaches the origin.

### procedure-arguments (docs only)

**Verdict**: minor fixes.

**Student experience**: The introduction reads smoothly, and the `apply_to_all` example is easy to follow. It would fit after `elemental-procedures`.

- **Suggestion** `about.md:57-107`: explain `import`, which is needed as soon as an interface uses a kind or a type from the module.
- **Suggestion** `introduction.md:67`: move the sentence about `elemental` to `about.md`.
- **Nit** `about.md:144`: `0d0, 1d0`, where the rest uses `0.0d0`.

### file-io (docs only)

**Verdict**: minor fixes.

**Student experience**: Building on `write` and `read` works very well. Two `read` examples in a row both show the first line, which is confusing.

- **Suggestion** `introduction.md:54-72`: open the file for reading first, and show the second line for the second `read`.
- **Suggestion** `introduction.md:65`: `read` with `*` goes on to the next line if a line has too few values.
- **Suggestion** `about.md:114,123`: a `/` ends a `read` with `*`, which matters for dates and paths.
- **Nit** `introduction.md:100-104`: `message` is not declared.

## Structure and readiness

### Order and difficulty

The order suits a newcomer from Python, JavaScript or Java, and the difficulty rises steadily to `magician-in-training`.
After that it depends on the branch:

| Exercise | Depth | Judgement |
| -------- | ----- | --------- |
| `tracking-turntable` | 4 | Hard for its place, as it needs kinds and polar form. The student reviewer found that it works there. |
| `coordinate-transformation` | 11 | Too easy (theme 3). |
| `party-robot` | 11 | Easy for its depth. Putting a number in a string is an early need, so `string-formatting` could come earlier. |
| `robot-revolution` | 12 | A jump, because of the mathematics. |
| `hyperia-forex` | 13 | The heaviest, though the stub makes it manageable. |

Moving `string-formatting` or `complex-numbers` would change the tall, narrow tree adopted on 2026-12-15, so it is a trade-off rather than a mistake.
Decide before filling in the practice exercises' prerequisites, which depend on the tree.

### Concepts with no exercise

`file-io` is linked only from `string-formatting/about.md`, and `procedure-arguments` only from `type-extension/about.md`, at the end of the tree.
Link them also from `errors/about.md:189`, and from the `about.md` of `subroutines` and `elemental-procedures`.

### Track files and consistency

- **Suggestion** `config.json` blurb: "latest revision is 2018" is out of date, since Fortran 2023 has been published.
- **Suggestion** `docs/LEARNING.md` does not mention the syllabus, and `docs/TESTS.md` does not mention tasks.
- **Suggestion**: five instructions lack the usual "The file `x.f90` already declares..." paragraph: `captains-log`, `hyperinflation-hits-hyperia`, `robot-revolution`, `secrets` and `tracking-turntable`.
- **Nit** `docs/RESOURCES.md:1-3`: two level-1 headings.
- **Nit** `docs/INSTALLATION.md:15`: "The following will describes".
- **Nit** `config.json`: "The Fortran values stability".
- **Nit**: "Complete the `x` function" in most exercises, "Complete the function `x`" in eight.
- **Nit**: spelling is American, apart from "centre", "behaviour", "modelling" and "anticlockwise".
- **Nit**: four exemplars have no `! Task N` comments: `lasagna`, `annalyns-infiltration`, `ellens-alien-game` and `wizards-and-warriors`.

### Before launch

1. Fix the Must Fix items, and teach `&` in an early introduction.
2. **Icons**: five exercises have no icon under their own name, and no `icon` field *(confirmed on Exercism's image server)*.
   Four can reuse one: `currency-exchange` (`hyperia-forex`), `ellens-alien-game` (`character-study`), `lillys-lasagna-leftovers` (`lasagna`) and `robot-revolution` (`party-robot`).
   `tracking-turntable` needs a request.
3. **Practice exercises**: all 45 have empty `practices` and `prerequisites` *(confirmed)*.
   The reviewer says that Exercism's written rules require both, though configlet does not check.
   This is the largest job left.
4. **Status**: `status.concept_exercises` is `false`, and all 29 concept exercises are `wip` *(confirmed, also in the local clone of `exercism/fortran`)*.
   Move the exercises to `beta`, then set the field to `true`.

Optional: add `exercises/shared/.docs/debug.md`, and extend `bin/verify-exercises`, the root `CMakeLists.txt` and `.gitignore` to the concept exercises.

**Recommendation**: not ready to switch on today, but close.

## Checks

| Check | Result |
| ----- | ------ |
| `review_tool.py verify` | 29 of 29 exemplars pass and 29 of 29 stubs fail, as expected. The only compiler warnings from exemplars are 3 from `wizards-and-warriors`, which its instructions explain. |
| `bin/configlet lint` | passed |
| `bin/configlet generate` | passed |
| `bin/configlet fmt` | passed |
| `bin/check-cmake-files-up-to-date` | passed |
| `bin/check-prerequisites` | 0 errors, 0 warnings |
| Code examples in the docs | nearly all compiled and run by the reviewers, with GFortran 13.3 |
| External links | those that answered returned 200. Not verified: the Intel links (403), and 6 Wikipedia pages (429, too many requests). |
| `bin/verify-exercises-in-docker` | not run |
