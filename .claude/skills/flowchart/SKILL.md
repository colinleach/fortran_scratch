---
name: flowchart
description: Regenerate the Mermaid concept tree, docs/learning-path-development/flowchart.md, from the syllabus roadmap, with redundant arrows pruned. Use when asked to draw, update or regenerate the flowchart or concept diagram, and after any change to the roadmap's entries (a new concept or exercise, a ✅, or changed prerequisites).
---

# Flowchart

`docs/learning-path-development/flowchart.md` is a Mermaid diagram of the concept syllabus.
It is generated from `docs/learning-path-development/LEARNING_PATH_ROADMAP.md` by a script in this skill's directory.
Never edit the flowchart by hand: change the roadmap, then regenerate.

## What the diagram shows

- Each concept with a concept exercise is a box, labelled with the exercise's slug.
  `basics` hangs from a `Start` circle.
- Each arrow comes from a prerequisite concept's box, and is labelled with the concept that the box it points to teaches.
- A box is green when its roadmap entry has a ✅, and white while it is still planned.
- Docs-only concepts ("Concept Exercise: None: docs only") have no box.
  Arrows from them are left out, since no exercise can list them as a prerequisite; the file's header names them.

### Pruning

Arrows are reduced to the [transitive reduction][wiki-transitive-reduction] of the prerequisite graph.
If C needs A and B, and B already needs A, directly or further up its chain, the arrow from A to C is left out: the path through B shows the same dependency.
For example, if `loops` lists `conditionals` and `booleans`, but `conditionals` already depends on `booleans`, only the arrow from `conditionals` is drawn.

Pruning changes only the diagram.
The roadmap and `config.json` keep every prerequisite they list.

## Steps

Run from the repository root:

1. Regenerate the file, listing the arrows that were pruned:

   ```sh
   python3 .claude/skills/flowchart/generate_flowchart.py --verbose
   ```

   It prints the number of boxes, arrows and pruned arrows.
2. Read any warnings on stderr, and report them to the user:
   - the roadmap and `config.json` disagree about an exercise's prerequisites, or about which exercise teaches a concept;
   - a concept other than `basics` has no prerequisite with an exercise, so it hangs from `Start`.

   A difference that only involves a docs-only concept is expected, and the script ignores it.
   Fix any other difference in the roadmap or `config.json`, whichever is wrong, and ask the user if it isn't clear which.
3. Check that the file is up to date; the script exits with 1 if it isn't:

   ```sh
   python3 .claude/skills/flowchart/generate_flowchart.py --check
   ```

4. Look at `git diff docs/learning-path-development/flowchart.md`, and check that the changes match the roadmap change: a new box, a box turning green, or arrows that moved.

The script stops with an error if a roadmap entry has no **Concept Exercise** line, names an unknown prerequisite, or the prerequisites form a cycle.
Fix the roadmap, and run it again.

## Roadmap format the script relies on

The script parses each ``### `<concept>` `` heading (with ` ✅` when done) up to the next heading, and reads two lines from it:

- `- **Prerequisites**: ` followed by concept slugs in backticks;
- `- **Concept Exercise**: *Name* (`slug`, ...)`, or `None: docs only`.

Keep `syllabus-design` and the roadmap in this format; if the format changes, update the script.

## Report

Say how many boxes and arrows the diagram has, which arrows were pruned, any warnings, and that the change is uncommitted.

[wiki-transitive-reduction]: https://en.wikipedia.org/wiki/Transitive_reduction
