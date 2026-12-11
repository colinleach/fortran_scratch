---
name: add-concept
description: Write the files for a new concept in the Exercism Fortran track (about.md, introduction.md, links.json, .meta/config.json) and add it to the concepts list in config.json. Use when asked to add, draft or write up a concept, or to port a concept from another track.
---

# Add Concept

Full documentation is at <https://exercism.org/docs/building/tracks/concepts>.
Follow the Markdown, wording and link style in `CLAUDE.md`: in particular, no contractions.

A concept has no executable code, only snippets for illustration, so its files have the same layout in every track.

## Scope

Read the concept's entry in the roadmap, `docs/learning-path-development/LEARNING_PATH_ROADMAP.md`.
Its **Teaches** list sets the scope of `about.md`, and its **Prerequisites** say what the reader already knows.
If the concept has no entry, propose one (see `syllabus-design`) and confirm it with the user before writing any files.

Each concept is practised by a single concept exercise, which should be easy for an experienced Fortran programmer and challenging, but not too hard, for a learner.
If the **Teaches** list covers too many distinct procedures, statements or ideas for one exercise, stop and suggest splitting the concept into smaller ones before writing anything.

## Files to create

Under `concepts/<slug>/`:

- `about.md`: the full documentation of the concept, with plenty of links to further reading.
  The learner reads it after the exercise, as a lasting reference, so it covers the whole **Teaches** list, with nuances, edge cases and common pitfalls.
  This is the most important file.
- `introduction.md`: the learner reads it before and during the exercise, so keep it short: only what the exercise needs, without giving away the solution.
  It can start as a stub with only a `# Introduction` heading.
  Fill it in when the concept exercise is written, since the exercise's `.docs/introduction.md` is generated from it.
- `links.json`: an array of `{"url": ..., "description": ...}` objects.
- `.meta/config.json`: `blurb` (at most 350 characters), `authors` (GitHub usernames) and `contributors` (may be empty).

Then add an entry to `concepts[]` in the top-level `config.json`:

```json
{
  "uuid": "<from bin/configlet uuid>",
  "slug": "<slug>",
  "name": "<Title Case Name>"
}
```

Where `about.md` or `introduction.md` mentions another concept of this syllabus, as in "the Arrays concept", link it with a `concept-` label, following **Links between concepts** in `CLAUDE.md`.
In `introduction.md`, link only concepts up the prerequisite chain.
These links are the one exception to checking that every link loads: they stay broken until the track is published.

Never guess a documentation URL.
Check that every link in `about.md`, `introduction.md` and `links.json` loads (for example with `curl -sIL -o /dev/null -w '%{http_code}' <url>`), and that each anchor exists on its page.

Compile and run every example, as described under **Checking examples** below, and fix any wrong result.
Finish with `bin/configlet lint`, then `git status` and `git diff` to check that only the concept's files and its `config.json` entry changed.
Report which checks ran and their results; if one could not run, say so.

## Next step

Offer to review the docs with the `review-concept-docs` skill.
Each concept is taught by exactly one concept exercise, so then offer to write its exercise with the `add-concept-exercise` skill.

## Sources

Never start from a blank sheet.
Find the same concept on other tracks with the `find-concept-exercises` skill, or with `grep -i '^<slug>' ../../exclones/concept_exercises.md`.
The source files are at `../../exclones/<track>/concepts/<slug>/`.

Look at Julia and R first: the user wrote most of those, so they show the house style.
The finished Scheme syllabus, in `../scheme_scratch/concepts/<slug>/`, is in the same house style.

## Translating from another language

Adapted text will contain claims that are not true of Fortran.

- Rewrite every snippet in modern, free-form Fortran, and check it as below.
- Keep to Fortran 2008, the standard the track compiles with.
  Where something is newer, or is a GFortran extension, say so explicitly rather than describing it as "Fortran".
- Drop sections about features Fortran does not have, such as exceptions, dictionaries or closures, rather than forcing an analogy.

### Checking examples

There is no script for this, so do it by hand, for every example in `about.md` and `introduction.md`:

1. Copy the example into a file in the scratchpad.
   Wrap fragments in a `program` with `implicit none` and any declarations they need, and print each value that the docs show.
2. Compile and run it with the track's options:

   ```sh
   gfortran -g -std=f2008 -W -Wall -Wextra -pedantic -fbacktrace example.f90 -o example && ./example
   ```

3. Compare the output with the `! =>` comments.
   Investigate every compiler warning too: students see them.

## Common slips

Reviews of the first concepts found these again and again, so avoid them while writing:

1. **A kind of value used before it is taught.**
   Strings and arrays are the usual cases: they look familiar, but may not be up the concept's prerequisite chain.
   Check every example, and the exercise's data, against the chain; where a value can't be avoided, say in one sentence what it is.
2. **Comparisons with other languages.**
   Name the languages, such as "C, Java and JavaScript", rather than "C-like languages", and check each claim for each language named.
   Check each language separately: for integers, Fortran's `/` truncates towards zero, as in C and Java, so `-7 / 2` is `-3`, but Python's `//` rounds down, to `-4`, and JavaScript's `/` gives `-3.5`.
3. **"Later", "comes later" or "a later concept".**
   Name the concept and link it, and check that its docs really cover the thing promised.
   If no concept covers it, say so (for example, "which this syllabus doesn't cover").
4. **A mention of another concept without a link**, such as "as in the Arrays concept", in concept docs or in an exercise's `hints.md`.

