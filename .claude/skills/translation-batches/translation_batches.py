#!/usr/bin/env python3
"""Plan the release of `wip` exercises in an Exercism track, in batches that fit
the auto-translation word cap.

Run from the root of a track repo (the directory holding config.json).

  translation_batches.py words  [--type T] [--all] [--i18n-locale L]
  translation_batches.py plan   [--type T] [--live SLUG...] [--cap N] [--margin F] [--max-size K] [--i18n-locale L]
  translation_batches.py count  FILE...
  translation_batches.py apply  [--status S] SLUG...

Words are counted as exercism/translator counts them (scripts/lib/checks.mjs
`wordCount`): fenced code blocks are blanked out (`exercism/` admonitions are
prose and kept), then every match of /\\p{L}[\\p{L}\\p{N}'’-]*/ is a word.
Inline code still counts.

Standard library only; `--i18n-locale` and the live cap need the `gh` CLI.
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

DEFAULT_CAP = 3000
DOC_FILES = ["introduction.md", "introduction.append.md", "instructions.md",
             "instructions.append.md", "hints.md"]

# \p{L} is [^\W\d_]; \p{L}\p{N} is close to [^\W_] (Python's \d covers Nd only).
WORD = re.compile(r"[^\W\d_](?:[^\W_]|['’-])*")
FENCE = re.compile(r"^(\s*)(`{3,}|~{3,})(.*)$")


def fence_line(line):
    m = FENCE.match(line.rstrip("\r"))
    if not m or (m.group(2)[0] == "`" and "`" in m.group(3)):
        return None
    return m.group(2), m.group(3).strip()


def without_code(text):
    """Blank out fenced code, keeping `exercism/` admonitions (and walking into them)."""
    lines = text.split("\n")
    out = []
    stack = []  # open fences: (marker, admonition)
    for line in lines:
        fence = fence_line(line)
        in_code = any(not adm for _, adm in stack)
        if stack and fence and fence[0][0] == stack[-1][0][0] \
                and len(fence[0]) >= len(stack[-1][0]) and fence[1] == "":
            stack.pop()
            out.append("")
            continue
        if not in_code and fence:
            stack.append((fence[0], fence[1].startswith("exercism/")))
            out.append("")
            continue
        out.append("" if in_code else line)
    return "\n".join(out)


def word_count(text):
    return len(WORD.findall(without_code(text or "")))


def git_blob_id(path):
    return subprocess.run(["git", "hash-object", str(path)], capture_output=True,
                          text=True, check=True).stdout.strip()


def translated_in_i18n(path, locale, cache={}):
    """True if exercism/i18n already holds a translation of this exact file for the locale."""
    blob = git_blob_id(path)
    if blob not in cache:
        url = f"repos/exercism/i18n/contents/locales/{locale}/content/{blob[:2]}/{blob[2:4]}/{blob[4:]}{path.suffix}"
        r = subprocess.run(["gh", "api", "--silent", url], capture_output=True, text=True)
        cache[blob] = r.returncode == 0
    return cache[blob]


def live_cap():
    r = subprocess.run(["gh", "api", "repos/exercism/translator/contents/config.json",
                        "-H", "Accept: application/vnd.github.raw"], capture_output=True, text=True)
    try:
        return int(json.loads(r.stdout)["issue_word_cap"]), "exercism/translator config.json"
    except Exception:
        return DEFAULT_CAP, "default (could not read exercism/translator config.json)"


def load_config():
    path = Path("config.json")
    if not path.exists():
        sys.exit("No config.json here: run this from the root of a track repo.")
    return json.loads(path.read_text())


def exercises(config, kind):
    kinds = ["concept", "practice"] if kind == "all" else [kind]
    for k in kinds:
        for e in config.get("exercises", {}).get(k, []):
            yield k, e


def visible(e):
    return e.get("status", "active") not in ("wip", "deprecated")


def exercise_words(kind, e, locale=None):
    """Words that go to translation when this exercise leaves `wip`, by part."""
    base = Path("exercises") / kind / e["slug"]
    parts = {}
    for name in DOC_FILES:
        f = base / ".docs" / name
        if f.exists():
            if locale and translated_in_i18n(f, locale):
                parts[name] = 0
            else:
                parts[name] = word_count(f.read_text())
    meta = word_count(e.get("name", ""))
    mf = base / ".meta" / "config.json"
    if mf.exists():
        m = json.loads(mf.read_text())
        meta += word_count(m.get("blurb", "")) + word_count(m.get("source", ""))
    parts["name/blurb/source"] = meta
    return parts


def taught(config):
    return {c for _, e in exercises(config, "concept") if visible(e) for c in e.get("concepts", [])}


def cmd_words(args):
    config = load_config()
    total = 0
    print(f"{'type':8} {'slug':34} {'status':10} {'words':>6}  parts")
    for kind, e in exercises(config, args.type):
        if not args.all and e.get("status", "active") != "wip":
            continue
        parts = exercise_words(kind, e, args.i18n_locale)
        n = sum(parts.values())
        total += n
        detail = ", ".join(f"{k.replace('.md', '')} {v}" for k, v in parts.items())
        print(f"{kind:8} {e['slug']:34} {e.get('status', 'active'):10} {n:6}  {detail}")
    print(f"{'':8} {'total':34} {'':10} {total:6}")


def cmd_plan(args):
    config = load_config()
    cap, source = (args.cap, "--cap") if args.cap else live_cap()
    limit = int(cap * args.margin)
    assumed = set(args.live or [])
    known = {e["slug"] for _, e in exercises(config, "all")}
    if assumed - known:
        sys.exit(f"--live: not in config.json: {', '.join(sorted(assumed - known))}")
    live = taught(config) | {c for _, e in exercises(config, "concept")
                             if e["slug"] in assumed for c in e.get("concepts", [])}
    pending = [(k, e) for k, e in exercises(config, args.type)
               if e.get("status", "active") == "wip" and e["slug"] not in assumed]
    words = {e["slug"]: sum(exercise_words(k, e, args.i18n_locale).values()) for k, e in pending}
    print(f"Cap {cap} words ({source}); planning to {limit} ({args.margin:.0%}).")
    if assumed:
        print(f"Treated as live (--live): {', '.join(sorted(assumed))}")
    print(f"Already taught by visible concept exercises: {', '.join(sorted(live)) or 'nothing'}\n")

    def needs(k, e):
        # configlet lint fails a visible concept exercise whose prerequisite no visible
        # concept exercise teaches; for a practice exercise it only warns.
        return set(e.get("prerequisites", [])) if (k == "concept" or args.strict_practice) else set()

    def unlocks(e, remaining):
        cs = set(e.get("concepts", []))
        return sum(1 for _, o in remaining if cs & set(o.get("prerequisites", [])))

    taught_by_batch = {}  # concept -> batch number
    batches = []
    remaining = list(pending)
    while remaining:
        batch, batch_concepts, size = [], set(), 0
        while len(batch) < args.max_size:
            ready = [(k, e) for k, e in remaining
                     if needs(k, e) <= live | batch_concepts
                     and (size + words[e["slug"]] <= limit or not batch)]
            if not ready:
                break
            # Prefer what unlocks the most other exercises, then config.json order.
            k, e = max(ready, key=lambda ke: (unlocks(ke[1], remaining), -remaining.index(ke)))
            batch.append((k, e))
            batch_concepts |= set(e.get("concepts", [])) if k == "concept" else set()
            size += words[e["slug"]]
            remaining.remove((k, e))
            if size > limit:
                break
        if not batch:
            print("Cannot place (prerequisites never taught by a concept exercise):")
            for k, e in remaining:
                print(f"  {k} {e['slug']}: needs {sorted(needs(k, e) - live)}")
            break
        n = len(batches) + 1
        after = sorted({taught_by_batch[c] for k, e in batch for c in needs(k, e)
                        if c in taught_by_batch and taught_by_batch[c] != n})
        for c in batch_concepts:
            taught_by_batch.setdefault(c, n)
        live |= batch_concepts
        batches.append((batch, size, after))

    for n, (batch, size, after) in enumerate(batches, 1):
        flag = "  OVER CAP: needs approval, or split the exercise's docs" if size > cap else ""
        dep = f"after batch {', '.join(map(str, after))} merges" if after else "can open now"
        slugs = " + ".join(e["slug"] for _, e in batch)
        print(f"{n:2}. {slugs}  ({size} words; {dep}){flag}")
    if args.type != "concept":
        print("\nPractice exercises' prerequisites were not enforced (configlet only warns); use --strict-practice to enforce them.")


def cmd_count(args):
    total = 0
    for f in args.files:
        n = word_count(Path(f).read_text())
        total += n
        print(f"{n:6}  {f}")
    if len(args.files) > 1:
        print(f"{total:6}  total")


def cmd_apply(args):
    path = Path("config.json")
    text = path.read_text()
    for slug in args.slugs:
        m = re.search(r'"slug":\s*"%s"' % re.escape(slug), text)
        if not m:
            sys.exit(f"{slug}: not in config.json")
        # The exercise's object ends at the first "}" at its own depth.
        depth, i = 0, m.start()
        while i < len(text):
            if text[i] in "{[":
                depth += 1
            elif text[i] in "}]":
                if depth == 0:
                    break
                depth -= 1
            i += 1
        obj = text[m.start():i]
        new, n = re.subn(r'("status":\s*)"[^"]*"', r'\1"%s"' % args.status, obj, count=1)
        if n == 0:
            sys.exit(f"{slug}: no status field to change")
        text = text[:m.start()] + new + text[i:]
        print(f"{slug}: status -> {args.status}")
    path.write_text(text)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("words", "plan"):
        s = sub.add_parser(name)
        s.add_argument("--type", choices=["concept", "practice", "all"], default="concept")
        s.add_argument("--i18n-locale", metavar="L",
                       help="count a file as free if exercism/i18n already has it for locale L (e.g. de); needs gh")
    w = sub.choices["words"]
    w.add_argument("--all", action="store_true", help="also list exercises that are not wip")
    pl = sub.choices["plan"]
    pl.add_argument("--cap", type=int, help="word cap (default: read it from exercism/translator, else 3000)")
    pl.add_argument("--margin", type=float, default=0.95, help="plan to this fraction of the cap (default 0.95)")
    pl.add_argument("--max-size", type=int, default=99, help="most exercises in one batch")
    pl.add_argument("--live", nargs="+", metavar="SLUG",
                    help="treat these wip exercises as released, e.g. those in open batch PRs")
    pl.add_argument("--strict-practice", action="store_true", help="enforce practice exercises' prerequisites too")
    c = sub.add_parser("count")
    c.add_argument("files", nargs="+")
    a = sub.add_parser("apply")
    a.add_argument("--status", default="beta")
    a.add_argument("slugs", nargs="+")
    args = p.parse_args()
    {"words": cmd_words, "plan": cmd_plan, "count": cmd_count, "apply": cmd_apply}[args.cmd](args)


if __name__ == "__main__":
    main()
