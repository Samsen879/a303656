#!/usr/bin/env python3
"""Render targets.json into 02_TARGETS.md (run after every status change).

Usage: python3 -I tools/render_targets.py [path/to/targets.json] [out.md]
"""
import json
import os
import sys

here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "targets.json")
dst = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, "02_TARGETS.md")
d = json.load(open(src, encoding="utf-8"))

PREFACE = """# Wave 4 · Target registry

This file is generated from `targets.json` by `tools/render_targets.py`. Edit the
JSON, then re-render. A session result counts only if it advances one of
these IDs; anything else is recorded as DRIFT. Statements change only through
an owner-approved gate decision (`05_GATES_AND_KILL.md`).

Tiers: **S** decisive · **A** major theorem or method · **B** supporting ·
**C** exploratory. Lanes: A distortion · B descent · C structure and
construction · L literature · E pointwise scouting · X Codex computation ·
OWNER the project owner.
"""

rows = ["| ID | Tier | Lane | Priority | Status | Title |", "|---|---|---|---|---|---|"]
for t in d["targets"]:
    rows.append(f"| `{t['id']}` | {t['tier']} | {t['lane']} | {t['priority']} | {t['status']} | {t['title']} |")

parts = [PREFACE, f"Registry version {d['version']}.\n", "\n".join(rows), ""]
for t in d["targets"]:
    parts.append(f"## `{t['id']}` · {t['title']}\n")
    parts.append(f"- **Tier / lane / priority / status:** {t['tier']} / {t['lane']} / {t['priority']} / {t['status']}")
    parts.append(f"- **Statement:** {t['statement']}")
    parts.append(f"- **Why it matters:** {t['why']}")
    parts.append(f"- **Acceptance:** {t['acceptance']}")
    if t["not_counted"]:
        parts.append("- **Does not count:** " + "; ".join(t["not_counted"]) + ".")
    if t["depends_on"]:
        parts.append("- **Depends on:** " + ", ".join(f"`{x}`" for x in t["depends_on"]))
    parts.append("")
open(dst, "w", encoding="utf-8").write("\n".join(parts))
print(f"wrote {dst} ({len(d['targets'])} targets)")
