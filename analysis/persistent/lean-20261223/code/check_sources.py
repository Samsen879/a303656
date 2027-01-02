"""Run at the Lake root with python3 -I -B code/check_sources.py [--core].

Read-only cross-check of the committed sources, report and two generated
documents. Requires the original Git commit. Lean and PDF regeneration are
performed separately by audit.py --check.
"""
import argparse
from collections import Counter
from functools import cache
import json
from pathlib import Path
import re
import subprocess

BASE = "746e4ff051208df29c8ecaf2069cc1875ced14c8"
HERE = Path(__file__).resolve().parent.parent
REPO = HERE.parents[2]
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def require(cond, message):
    if not cond:
        raise SystemExit(message)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=HERE, text=True)


@cache
def original(path):
    require(path.startswith("analysis/") and ".." not in Path(path).parts, path)
    return git("show", f"{BASE}:{path}").splitlines()


@cache
def content(file):
    return file.read_text(encoding="utf-8").splitlines()


def check_quotes(doc):
    # The three F8 goal quotations precede the sections for proved theorems.
    pattern = (r"\[`(analysis/[^`]+)` L(\d+)–(\d+)\]\(\.\./\.\./\.\./\1#L\2-L\3\)"
               r"\n\n~~~~text\n(.*?)\n~~~~")
    refs = Counter()
    for path, first, last, text in re.findall(pattern, doc, re.S):
        lines = original(path)
        require(0 < int(first) <= int(last) <= len(lines), f"Range in {path}")
        expect = "\n".join(lines[int(first) - 1:int(last)])
        require(expect == text, f"Quotation differs at {path}:{first}–{last}")
        refs[path] += 1
    require(sum(refs.values()) == sum(len(r["refs"]) for r in rows) + 3,
            "Missing or extra source quotation")
    pdfs = re.findall(r"<details><summary>(analysis/[^\n]+?\.pdf) ", doc)
    require(len(pdfs) == doc.count("</details>") and len(set(pdfs)) == 2,
            "Check PDF citations")
    for path in set(pdfs):
        file = (REPO / path).resolve()
        require(file.parent == REPO / "analysis/triage_wave_2026_11_14/source/full_reports", path)
        require(git("rev-parse", f"{BASE}:{path}") == git("hash-object", "--no-filters", str(file)),
                f"PDF has changed since {BASE}: {file}")
    print(f"Matched {sum(refs.values())} text quotations across {len(refs)} sources. "
          f"Both PDFs for the {len(pdfs)} page excerpts match the base commit.")


def sections(doc):
    headings = list(re.finditer(r"^## (F\d) · `(AC\.[\w.']+)`$", doc, re.M))
    expected = [(r["goal"], "AC." + r["name"]) for r in rows]
    require([m.groups() for m in headings] == expected, "Heading or order mismatch")
    ends = [m.start() for m in headings[1:]] + [len(doc)]
    return {m[2]: doc[m.end():end] for m, end in zip(headings, ends, strict=True)}


def check_sections(doc, audit):
    statements, checks = sections(doc), sections(audit)
    require(len(statements) == len(rows), "Duplicate theorem names")
    ax = re.findall(r"^#print axioms (AC\.[^\n]+)\n'\1' (?:does not depend on any axioms"
                    r"|depends on axioms:\s*\[([^\]]*)\])", audit, re.M)
    examples = {"AC." + x for r in rows for x in r["examples"]}
    names = set(statements) | examples
    require({n for n, _ in ax} == names, "Unexpected or missing axiom output")
    for name, deps in ax:
        require(not deps or set(re.split(r",\s*", deps)) <= ALLOWED, f"{name}: {deps}")
    for row in rows:
        n = "AC." + row["name"]
        block = statements[n]
        src = re.search(r"^\[`(A303656lean/\w+\.lean)` L(\d+)\].*?\n\n"
                        r"```lean\n(.*?)\n```\n\n```text\n(.*?)\n```", block, re.M | re.S)
        require(src, f"No Lean statement for {n}")
        file, line, signature, typ = src.groups()
        actual = "\n".join(content(HERE / file)[int(line) - 1:])
        require(actual.startswith(signature + " :="), f"Source differs for {n}")
        require(re.match(r"@?" + re.escape(n) + r"(?:\s|\.)", typ), f"Check type for {n}")
        require(row["comparison"] and row["comparison"] in block, f"No comparison for {n}")
        require(row["test"] and row["test"] in checks[n], f"No example description for {n}")
        require(row["examples"] and row["name"] not in row["examples"], f"Check examples for {n}")
        for ex in row["examples"]:
            require(all(f"`AC.{ex}`" in section for section in (block, checks[n])),
                    f"Missing example AC.{ex} for {n}")
    print(f"Checked {len(rows)} theorem sections, {len(examples)} distinct examples "
          f"and {len(names)} distinct declarations.")


def check_links():
    # Skip verbatim quotations, including Markdown code fences inside those quotations.
    count = 0
    for doc in sorted([*HERE.glob("*.md"), *(HERE / "code").glob("*.md")]):
        fence = None
        for line_no, line in enumerate(content(doc), 1):
            if line.startswith(("~~~~", "```")):
                if fence is None:
                    fence = line[:3]
                elif line.startswith(fence):
                    fence = None
                continue
            if fence:
                continue
            for title, link in re.findall(r"\[([^\]]+)\]\(([^\s)]+)\)", line):
                if link.startswith(("http://", "https://")):
                    continue
                filename, _, frag = link.partition("#")
                path = (doc.parent / filename).resolve()
                err = f"{doc.name}:{line_no}: {link}"
                require(path.is_relative_to(REPO) and path.is_file(), err)
                loc = re.fullmatch(r"L(\d+)(?:-L(\d+))?", frag)
                if loc:
                    first, last = int(loc[1]), int(loc[2] or loc[1])
                    lines = content(path)
                    require(0 < first <= last <= len(lines), err)
                    if filename.endswith(".lean") and title.startswith("`AC."):
                        require(title.strip("`").split(".")[-1] in lines[first - 1], err)
                count += 1
        require(not fence, f"Unterminated code fence: {doc.name}")
    print(f"Checked {count} relative Markdown links.")


def check_core():
    # Load only the maximal F1–F7 modules of the project import graph.
    roots = """BucketExample CoinInflation CutExample LiftExample ModelExample OddExample
               PanelQ R4Replay RemainderExample Rounding SameExample ThreeExample
               TrimExample TwoExample""".split()
    imports = [f"import A303656lean.{m}" for m in roots]
    core = sorted({"AC." + n for row in rows if row["goal"] != "F8"
                   for n in [row["name"], *row["examples"]]})
    excluded = ["AC.Limit.A2", "AC.Limit.V", "AC.Tail.PrimeTail",
                "AC.Limit.First", "AC.Limit.Second",
                "AC.Tail.PSBound", "AC.Tail.PS02", "AC.Tail.WeakBound", "AC.Tail.H_PS",
                "AC.Corr.Chamizo2022", "AC.Corr.uniform"]
    excluded += ["AC." + row["name"] for row in rows if row["goal"] == "F8"]
    require(all(re.fullmatch(r"AC\.[\w.']+", n) for n in [*core, *excluded]),
            "Invalid declaration name")
    commands = ["import Lean", *imports, "run_cmd do",
                "  let env ← Lean.getEnv",
                f'  for n in "{" ".join(excluded)}".splitOn " " do',
                '    if env.contains n.toName then throwError "unexpected F8 import {n}"']
    commands.extend(f"#check @{n}" for n in core)
    proc = subprocess.run(["lake", "env", "lean", "--stdin"], cwd=HERE,
                          input="\n".join(commands) + "\n", text=True,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    require(proc.returncode == 0, proc.stdout)
    print(f"Lean checked all {len(core)} F1–F7 declarations without importing F8.")


parser = argparse.ArgumentParser()
parser.add_argument("--core", action="store_true", help="also check F1–F7 separately after lake build")
options = parser.parse_args()
rows = json.loads((HERE / "code/theorems.json").read_text(encoding="utf-8"))
body = (HERE / "STATEMENTS.md").read_text(encoding="utf-8")
check_quotes(body)
check_sections(body, (HERE / "AUDIT.md").read_text(encoding="utf-8"))
check_links()
if options.core:
    check_core()
