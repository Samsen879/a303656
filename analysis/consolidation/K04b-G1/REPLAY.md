# K04b-G1 replay

从含任务提交的干净 checkout 的根目录运行下面整段。需要 Git、Python 3、`sha256sum` 和对 GitHub raw contents 的只读访问。所有临时文件位于独立临时目录。脚本从固定 Git 对象读取输入，重算 route 计数和 frontier，核对 citation 的 ledger head 和 seed digest，并逐行检查最强结果的原文引句。报告基线 validator 结果是为记录输入状态。

```bash
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
base=0d2986aa7aeba37d9f40a87f31aae860998838cc
ledger_hash=33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c
task=analysis/consolidation/K04b-G1
seed=analysis/consolidation/_seed
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT

if ! git cat-file -e "$base^{commit}" 2>/dev/null; then
  git fetch --no-tags https://github.com/Samsen879/a303656.git "$base"
fi
git show "$base:analysis/consolidation/K03c/ledger.jsonl" > "$scratch/ledger.jsonl"
printf '%s  %s\n' "$ledger_hash" "$scratch/ledger.jsonl" | sha256sum -c -
if git cat-file -e "$base:analysis/consolidation/K04/route_frontier.json" 2>/dev/null; then
  printf '%s\n' 'Unexpected route_frontier.json at the pinned source' >&2
  exit 1
fi

mkdir -p "$scratch/seed" "$scratch/schema" "$scratch/tools"
for path in manifest.json seed/digests.jsonl.xz seed/ledger_seed.jsonl.xz \
  schema/route_taxonomy.json tools/ledger_lib.py tools/validate_ledger.py; do
  git show "$base:$seed/$path" > "$scratch/$path"
done
(cd "$task" && sha256sum -c SHA256SUMS)

python3 -I -B "$scratch/tools/validate_ledger.py" \
  --seed "$scratch/seed/ledger_seed.jsonl.xz" \
  --digests "$scratch/seed/digests.jsonl.xz" \
  --full --json "$scratch/validator.json" "$scratch/ledger.jsonl" \
  > "$scratch/validator.log"

python3 -I -B - "$task" "$scratch" <<'PY'
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
import json
import lzma
from pathlib import Path
import re
import sys
from urllib.parse import unquote
from urllib.request import urlopen

task, scratch = map(Path, sys.argv[1:])
manifest = json.loads((scratch / "manifest.json").read_text())
routes = manifest["route_groups"]["G1"]
rows = [json.loads(line) for line in (scratch / "ledger.jsonl").read_text().splitlines()]
by_pr = {row["pr"]: row for row in rows}
with lzma.open(scratch / "seed/digests.jsonl.xz", "rt", encoding="utf-8") as source:
    digests = {row["pr"]: row for row in map(json.loads, source)}

audit = json.loads((scratch / "validator.json").read_text())
quote_warnings = sum("quote not found in digest" in warning for warning in audit["warnings"])
dependency_warnings = sum(warning.startswith("spine #") for warning in audit["warnings"])
assert audit["summary"]["rows"] == len(rows) == len(by_pr) == 3734
assert audit["summary"]["errors"] == 0
assert (quote_warnings, dependency_warnings) == (599, 88)
assert len(audit["warnings"]) == quote_warnings + dependency_warnings
print(f"Frozen ledger validator: 0 errors, {quote_warnings} digest quote warnings, "
      f"{dependency_warnings} SUPPORTING dependency warnings")

allowed_status = {"SPINE_CANDIDATE", "SUPPORTING"}
allowed_claim_types = {"PROVED", "CONDITIONAL", "FINITE"}
link = (r"\[#(\d+)\]\(https://github\.com/Samsen879/a303656/blob/"
        r"([a-f0-9]{40})/([^#)]+)(?:#L(\d+))?\)")
citation = re.compile(link)
quote_block = re.compile(r"^ +> (.+)\n\n +" + link + "$", re.MULTILINE)
extra_paths = {
    (3, by_pr[3]["evidence"][2]["path"]),
    (3298, by_pr[3298]["primary_dir"] + "/A303656_Wave464_joint_head_block.txt"),
    (3734, by_pr[3734]["evidence"][0]["path"]),
}
sources = set()
quotes = []
frontier_total = 0
scope_total = 0

def render_counts(group, key):
    counts = Counter(row[key] for row in group)
    return " · ".join(f"{label} {count}" for label, count in sorted(counts.items()))

for route in routes:
    members = sorted(
        (row for row in rows if row["route"] == route),
        key=lambda row: (row["created_at"], row["pr"]),
    )
    frontier = [
        row for row in members
        if not row["superseded_by"] and row["status"] in allowed_status
        and row["claim_type"] in allowed_claim_types
    ]
    scope_total += len(members)
    frontier_total += len(frontier)
    report = (task / f"ROUTE_SUMMARY_{route}.md").read_text(encoding="utf-8")
    categories = [render_counts(members, key) for key in ("status", "claim_type", "polarity")]
    counts_row = "| " + " | ".join([str(len(members)), *categories]) + " |"
    assert counts_row in report, (route, counts_row)
    assert f"有 **{len(frontier)}** 条" in report
    assert len(re.findall(r"^## [1-8]\.", report, re.MULTILINE)) == 8
    for label, row in zip(("首条", "末条"), (members[0], members[-1])):
        assert re.search(
            rf"{label} \[#{row['pr']}\]\([^)]+\)（{row['created_at']}）", report
        ), (route, label)

    for number, head, path, _ in citation.findall(report):
        n = int(number)
        row = by_pr[n]
        path = unquote(path)
        assert head == row["head_sha"] == digests[n]["head_sha"], (n, head)
        assert path == row["main_doc"] or (n, path) in extra_paths, (n, path)
        sources.add((n, head, path))

    found_quotes = quote_block.findall(report)
    count_headings = re.findall(r"^\d+\. \*\*#(\d+) · ", report, re.MULTILINE)
    assert [n for _, n, _, _, _ in found_quotes] == count_headings, route
    assert 1 <= len(found_quotes) <= 10
    for literal, number, head, path, line in found_quotes:
        assert line and len(literal.split()) <= 25, (number, literal)
        quotes.append(((int(number), head, unquote(path)), int(line), literal))

    first, last = members[0], members[-1]
    print(f"{route}: {len(members)} rows, #{first['pr']} to #{last['pr']}, "
          f"{len(frontier)} frontier, {len(found_quotes)} quotes")
    print("  status:", categories[0])
    print("  claim_type:", categories[1])
    print("  polarity:", categories[2])
    print("  frontier status:", render_counts(frontier, "status"))
    print("  frontier claim_type:", render_counts(frontier, "claim_type"))
    print("  frontier PRs:", " ".join(f"#{row['pr']}" for row in frontier))

assert (scope_total, frontier_total, len(quotes)) == (608, 597, 36)
assert len(sources) == 100
assert len({n for n, _, _ in sources}) == 98

def read_source(source):
    from urllib.parse import quote

    _, head, path = source
    url = f"https://raw.githubusercontent.com/Samsen879/a303656/{head}/{quote(path)}"
    with urlopen(url, timeout=30) as response:
        content = response.read().decode("utf-8")
    assert content.strip(), url
    return source, content.splitlines()

with ThreadPoolExecutor(max_workers=8) as pool:
    source_lines = dict(pool.map(read_source, sorted(sources)))

for source, line, literal in quotes:
    lines = source_lines[source]
    assert line <= len(lines) and literal in lines[line - 1], (source, line, literal)

benchmark, clipping = (by_pr[n] for n in (2091, 2219))
assert "W3a-refereed" in benchmark["notes"] and "ACCEPT WITH CORRECTIONS" in benchmark["notes"]
assert benchmark["verification"] == clipping["verification"] == "SELF_CHECK"
benchmark_numbers = {number["name"]: number["value"] for number in benchmark["key_numbers"]}
clipping_numbers = {number["name"]: number["value"] for number in clipping["key_numbers"]}
assert benchmark_numbers["sufficient onset"] == "2^(2^117)"
assert clipping_numbers["earliest sufficient onset"] == "2^(2^68)"
assert clipping_numbers["second sufficient onset"] == "2^(2^69)"
w3a_cap = Fraction(benchmark_numbers["strict cap"].removeprefix("<"))
assert Fraction(clipping_numbers["strict s=69 cap"]) < w3a_cap
assert w3a_cap < Fraction(clipping_numbers["strict s=68 cap"])
print("Citation and quote checks: 98 PRs, 100 pinned files, 36 verbatim quotes, 0 mismatches")
PY

git diff --check "$base" -- "$task"
```

## 核对范围

- Frozen ledger 的 validator 使用 seed digest，已有 599 个 digest quote warnings 和 88 个 SUPPORTING dependency warnings。G1 四条路线贡献 127 个 digest quote warnings（87、12、20、8）和 39 个 dependency warnings（38、1、0、0）。此处保留原始基线。逐字引用检查使用上面独立的固定 head 文件检查。
- 98 个引用 PR 对应 100 个文件。最强结果的 36 条原文引句逐条在所引行上核对，引用路径由 frozen ledger 解析到固定 head。#3298 的数值来源是同一 head 下由 ledger primary dir 与主文档指向的 proof。#3 与 #3734 的补充路径来自 ledger evidence。
- 回放只核对来源、计数、引句和 #2091/#2219 的有理数比较。历史 verifier、proof chains、原始附件、未采用的 ledger evidence、完整历史 Pareto envelope、未完成的 CP-SAT controls 均未在本任务重跑或完整核验。历史验证等级沿用对应来源所记范围。
- `SHA256SUMS` 覆盖本目录其他全部交付文件。
