#!/usr/bin/env python3
"""Generate docs/learning-path-development/flowchart.md from the roadmap.

The roadmap, docs/learning-path-development/LEARNING_PATH_ROADMAP.md, is the
source of truth.
Each concept with a concept exercise becomes a box, labelled with the
exercise's slug.
Each prerequisite becomes an arrow, labelled with the concept that the target
exercise teaches.

Arrows are pruned to the transitive reduction of the prerequisite graph: an
arrow from A to C is left out when C already depends on A through a longer
path, such as A to B to C.

Usage, from the repository root:

    python3 .claude/skills/flowchart/generate_flowchart.py            # write the file
    python3 .claude/skills/flowchart/generate_flowchart.py --check    # exit 1 if out of date
    python3 .claude/skills/flowchart/generate_flowchart.py --verbose  # also list pruned arrows

It also warns, on stderr, where the roadmap's prerequisites differ from those
in config.json, which configlet checks.
"""

import json
import re
import sys
from pathlib import Path

ROADMAP = Path("docs/learning-path-development/LEARNING_PATH_ROADMAP.md")
FLOWCHART = Path("docs/learning-path-development/flowchart.md")
CONFIG = Path("config.json")

ENTRY = re.compile(r"^### `([^`]+)`( ✅)?\s*$")
PREREQS = re.compile(r"^- \*\*Prerequisites\*\*: (.*)$")
EXERCISE = re.compile(r"^- \*\*Concept Exercise\*\*: (.*)$")
EXERCISE_SLUG = re.compile(r"^\*[^*]+\* \(`([^`]+)`")


def parse_roadmap(text):
    """Return a list of entries, in roadmap order.

    Each entry is a dict with the keys concept, done, prereqs and exercise
    (None for a docs-only concept).
    """
    entries = []
    current = None
    for line in text.splitlines():
        m = ENTRY.match(line)
        if m:
            current = {"concept": m.group(1), "done": bool(m.group(2)),
                       "prereqs": [], "exercise": None, "has_exercise_line": False}
            entries.append(current)
            continue
        if line.startswith("## "):
            current = None
            continue
        if current is None:
            continue
        m = PREREQS.match(line)
        if m:
            current["prereqs"] = re.findall(r"`([^`]+)`", m.group(1))
            continue
        m = EXERCISE.match(line)
        if m:
            current["has_exercise_line"] = True
            slug = EXERCISE_SLUG.match(m.group(1))
            current["exercise"] = slug.group(1) if slug else None
    for entry in entries:
        if not entry["has_exercise_line"]:
            sys.exit(f"error: roadmap entry `{entry['concept']}` has no **Concept Exercise** line")
    return entries


def reduce_edges(nodes, prereqs):
    """Return (kept, pruned), each a list of (prereq, concept) pairs.

    prereqs maps each node to its prerequisite nodes.
    An edge p -> c is pruned if p is an ancestor of another prerequisite of c.
    """
    ancestors = {}

    def find_ancestors(node, path=()):
        if node in ancestors:
            return ancestors[node]
        if node in path:
            sys.exit("error: the prerequisite graph has a cycle: " + " -> ".join(path + (node,)))
        result = set()
        for p in prereqs[node]:
            result.add(p)
            result |= find_ancestors(p, path + (node,))
        ancestors[node] = result
        return result

    kept, pruned = [], []
    for c in nodes:
        for p in prereqs[c]:
            others = [q for q in prereqs[c] if q != p]
            if any(p in find_ancestors(q) for q in others):
                pruned.append((p, c))
            else:
                kept.append((p, c))
    return kept, pruned


def check_config(entries, nodes):
    """Warn where the roadmap and config.json disagree about prerequisites."""
    try:
        config = json.loads(CONFIG.read_text())
    except (OSError, ValueError) as e:
        print(f"warning: can't read {CONFIG}: {e}", file=sys.stderr)
        return
    in_config = {}
    for ex in config.get("exercises", {}).get("concept", []):
        for concept in ex.get("concepts", []):
            in_config[concept] = (ex["slug"], set(ex.get("prerequisites", [])))
    for entry in entries:
        concept = entry["concept"]
        if concept not in nodes or concept not in in_config:
            continue
        slug, config_prereqs = in_config[concept]
        if slug != entry["exercise"]:
            print(f"warning: `{concept}` is taught by `{slug}` in config.json, "
                  f"but by `{entry['exercise']}` in the roadmap", file=sys.stderr)
        roadmap_prereqs = {p for p in entry["prereqs"] if p in nodes}
        if roadmap_prereqs != config_prereqs:
            print(f"warning: prerequisites of `{concept}` differ: roadmap "
                  f"{sorted(roadmap_prereqs)}, config.json {sorted(config_prereqs)}",
                  file=sys.stderr)


def render(entries, nodes, kept):
    docs_only = [e["concept"] for e in entries if e["exercise"] is None]
    lines = [
        "# Concept tree for the Fortran syllabus",
        "",
        "Each box is a concept exercise, and each arrow is labelled with the concept that the exercise it points to teaches.",
        "An arrow comes from a prerequisite concept's exercise.",
        "Arrows implied by a longer path are left out: if C needs A and B, and B already needs A, only the arrow from B is drawn.",
        "",
        "Green boxes have the concept and its exercise written; white boxes are still planned.",
        "",
        "The diagram is generated from `LEARNING_PATH_ROADMAP.md`, which is the source of truth, by the `flowchart` Claude Code skill.",
        "Don't edit it by hand.",
        "",
    ]
    if docs_only:
        lines += [
            "Docs-only concepts have no exercise, so they don't appear, and arrows from them are left out: "
            + ", ".join(f"`{c}`" for c in docs_only) + ".",
            "",
        ]
    lines += ["```mermaid", "graph TD", ""]
    incoming = {c: [p for p, c2 in kept if c2 == c] for c in nodes}
    for entry in entries:
        c = entry["concept"]
        if c not in nodes:
            continue
        box = f'{c}["{entry["exercise"]}"]'
        for p in incoming[c] or ["start"]:
            src = 'start(("Start"))' if p == "start" else p
            lines.append(f"{src} --{c}--> {box}")
        if entry["done"]:
            lines.append(f"style {c} fill:#0f0")
        lines.append("")
    lines[-1] = "```"
    return "\n".join(lines) + "\n"


def main(args):
    if not ROADMAP.exists():
        sys.exit(f"error: {ROADMAP} not found; run this from the repository root")
    entries = parse_roadmap(ROADMAP.read_text())
    nodes = [e["concept"] for e in entries if e["exercise"]]
    node_set = set(nodes)
    known = {e["concept"] for e in entries}
    for e in entries:
        for p in e["prereqs"]:
            if p not in known:
                sys.exit(f"error: `{e['concept']}` has an unknown prerequisite `{p}`")
    prereqs = {e["concept"]: [p for p in e["prereqs"] if p in node_set]
               for e in entries if e["concept"] in node_set}
    for c in nodes:
        if not prereqs[c] and c != "basics":
            print(f"warning: `{c}` has no prerequisite with an exercise, so it hangs from Start",
                  file=sys.stderr)
    kept, pruned = reduce_edges(nodes, prereqs)
    check_config(entries, node_set)
    output = render(entries, nodes, kept)

    if "--check" in args:
        current = FLOWCHART.read_text() if FLOWCHART.exists() else ""
        if current != output:
            print(f"{FLOWCHART} is out of date")
            return 1
        print(f"{FLOWCHART} is up to date")
        return 0

    FLOWCHART.write_text(output)
    print(f"Wrote {FLOWCHART}: {len(nodes)} exercises, {len(kept)} arrows, "
          f"{len(pruned)} arrows pruned")
    if "--verbose" in args:
        for p, c in pruned:
            print(f"  pruned {p} -> {c}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
