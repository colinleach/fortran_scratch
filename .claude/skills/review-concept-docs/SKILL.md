---
name: review-concept-docs
description: Review a Fortran track concept's introduction.md and about.md as a learner who has finished only the prerequisite concepts would read them. Read-only; reports confusing sections, ideas the prerequisites have not taught, hard-to-read sentences and overload, each with a suggested rewrite. Use when asked to review, critique, proofread or audit a concept's docs, or after add-concept has drafted them.
---

# Review Concept Docs

Review `concepts/<slug>/introduction.md` and `concepts/<slug>/about.md` from the point of view of a learner.

**This skill is read-only.**
Do not create, edit or delete files.
Report findings; apply them only if the user then asks.

## The learner

Keep the Exercism learner's path in mind:

1. The learner has completed every prerequisite concept, directly or up the prerequisite chain.
2. They read `introduction.md` before and during the concept exercise.
3. They solve the concept exercise.
4. They may read `about.md` afterwards, as a fuller reference.

Read as this learner:

- They are comfortable programming in a mainstream language such as Python, JavaScript or Java, but new to Fortran, and perhaps to compiled or statically typed languages.
- Modules, declarations before executable statements, `implicit none`, `intent`, functions versus subroutines, kinds, 1-based column-major arrays and fixed-length strings are all new to them until a concept teaches them.
- They know only the Fortran taught in the prerequisite concepts.
  They don't know concepts that come later or sit on other branches of the syllabus.

## Workflow

### 1. Find the concept and what the learner already knows

1. Take `<slug>` from the user.
   If they say something like "review this", use the concept most recently created or discussed.
   Ask only if neither gives a slug.
2. Read the concept's entry in `docs/learning-path-development/LEARNING_PATH_ROADMAP.md`: its **Prerequisites** and **Teaches** list.
3. Follow the prerequisite chain, reading each prerequisite's `concepts/<prereq>/introduction.md`, to establish exactly what the learner knows.

### 2. Read the documents

1. Read `introduction.md` from start to finish as a first-time learner.
2. Read `about.md` as a learner who has just finished the exercise and wants a reference.
3. If `exercises.concept[]` in `config.json` has an exercise for this concept, skim its `.docs/instructions.md`.
   Check that `introduction.md` prepares the learner for every task without giving away the solution.

### 3. Collect findings

Look for four kinds of problem:

1. **Hard to understand**:
   - explanations, examples or transitions that are abrupt, ambiguous or too brief for this learner;
   - code examples whose result is not obvious, or that lack a `! =>` result;
   - in `introduction.md`, anything the exercise needs that is missing, or detail that belongs in `about.md` instead.
2. **Not yet taught**:
   - procedures, statements, attributes, syntax, terms or error behaviour used without explanation and not taught by a prerequisite;
   - unstated assumptions about how Fortran works, such as integer division, default kinds, arguments passed by reference, blank padding of strings, or a variable initialized in its declaration keeping its value between calls;
   - a style convention presented as a rule of the language, such as "code must be indented by two spaces", or a feature of GFortran, or of a standard after Fortran 2008, presented as part of Fortran 2008.
3. **Hard to read**:
   - long sentences with several clauses;
   - unclear pronouns, or jargon without context;
   - breaks of the Markdown rules in `CLAUDE.md`, such as several sentences on one line;
   - contractions, such as "can't" or "isn't" (see **Wording** in `CLAUDE.md`);
   - a mention of another concept of this syllabus, such as "the Arrays concept", without a `concept-` link, or with a link in `introduction.md` to a concept that is not up the prerequisite chain (see **Links between concepts** in `CLAUDE.md`).
4. **Too much at once**:
   - too many procedures, statements or ideas for one concept and one exercise;
   - say whether part of it should be a separate concept, or move from `introduction.md` to `about.md`.

#### Common slips

Earlier reviews found these again and again; look for each one on purpose:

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

Also check that the content is true of Fortran as the track runs it.
Compile and run every example in the scratchpad, following **Checking examples** in the `add-concept` skill, and report any error, warning or wrong result.

### 4. Report

Organize the report by document (`introduction.md` first, then `about.md`), then by kind of problem:

- **Summary**: overall impression from the learner's point of view, and whether each document fits its role.
- **Hard to understand**, **Not yet taught**, **Hard to read**, **Too much at once**: for each finding, quote the text with its line number, say what is wrong, and give a concrete rewrite.
- **Correctness**: any snippet or claim that is wrong, with the actual output.

If a category has no findings, say so explicitly.
