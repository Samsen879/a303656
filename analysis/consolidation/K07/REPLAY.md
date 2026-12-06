# K07 复核

在包含 K07 交付文件的干净 checkout 中，从 repo 根目录运行下列命令。原始运行使用 Python 3.12.14 和 Git 2.56.1。

命令核对输入与授权 commit 一致、验证 ledger SHA256、重新生成 dry-run JSON 并逐字节比较，然后核对每个 PR 的分配、文档中的标签表和 82 个示例 head SHA，以及交付文件的 SHA256。示例 SHA 复核仅比对 ledger 字段。

```bash
set -euo pipefail
source_sha=0d2986aa7aeba37d9f40a87f31aae860998838cc
ledger=analysis/consolidation/K03c/ledger.jsonl
seed=analysis/consolidation/_seed
task=analysis/consolidation/K07

git diff --exit-code "$source_sha" -- "$ledger" "$seed/manifest.json" \
  "$seed/tools/labels_plan.py" "$seed/tools/ledger_lib.py"
sha256sum -c <<'SUM'
33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c  analysis/consolidation/K03c/ledger.jsonl
SUM

scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
PYTHONDONTWRITEBYTECODE=1 python3 "$seed/tools/labels_plan.py" "$ledger" \
  --out "$scratch/labels_plan.json"
cmp "$scratch/labels_plan.json" "$task/labels_plan.json"

python3 - "$ledger" "$seed/manifest.json" "$task" <<'PY'
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import sys

ledger, manifest, task = map(Path, sys.argv[1:])
with ledger.open(encoding="utf-8") as stream:
    rows = [json.loads(line) for line in stream]
manifest = json.loads(manifest.read_text(encoding="utf-8"))
plan = json.loads((task / "labels_plan.json").read_text(encoding="utf-8"))
report = (task / "LABELS_PLAN.md").read_text(encoding="utf-8")

snapshot = manifest["snapshot"]
numbers = {row["pr"] for row in rows}
assert len(rows) == len(numbers) == snapshot["n_prs"] == 3734
assert numbers == set(range(1, 3738)) - {1, 2, 4}
assert sum(row["state"] == "open" for row in rows) == snapshot["open"] == 3667
assert sum(row["state"] == "open" and row["draft"] for row in rows) == snapshot["open_draft"]
assert sum(row["merged"] for row in rows) == snapshot["merged"] == 66
assert all(re.fullmatch(r"[0-9a-f]{40}", row["head_sha"]) for row in rows)

statuses = {
    "ABANDONED": "ledger/abandoned",
    "DRIFT": "ledger/drift",
    "DUPLICATE": "ledger/duplicate",
    "INFRA": "ledger/infra",
    "SPINE_CANDIDATE": "ledger/spine",
    "SUPERSEDED": "ledger/superseded",
    "SUPPORTING": "ledger/supporting",
}
routes = {route for group in manifest["route_groups"].values() for route in group}
assert {row["route"] for row in rows} == routes
route_labels = {f"route/{route.lower()}" for route in routes}
negative = "polarity/negative"

expected = {}
samples = defaultdict(list)
for row in sorted(rows, key=lambda row: row["pr"]):
    status = statuses[row["status"]]
    labels = [status, f'route/{row["route"].lower()}']
    if row["polarity"] == "NEGATIVE":
        labels.insert(1, negative)
    expected[str(row["pr"])] = labels
    samples[status].append((row["pr"], row["head_sha"]))

assert plan["assignments"] == expected
names = [label["name"] for label in plan["labels"]]
assert len(names) == len(set(names)) == 27
assert set(names) == set(statuses.values()) | route_labels | {negative}
counts = Counter(label for labels in expected.values() for label in labels)
assert counts[negative] == 1241
assert sum(counts.values()) == 8709
expected_table = [
    (label["name"], label["color"], label["description"], counts[label["name"]])
    for label in plan["labels"]
]
table = re.findall(r"^\| `([^\n`]+)` \| `#([0-9a-f]{6})` \| `([^\n`]+)` \| ([0-9,]+) \|$", report, re.M)
assert [(name, color, description, int(count.replace(",", "")))
        for name, color, description, count in table] == expected_table

examples = dict(re.findall(r"^### `(ledger/[^\n`]+)` · `[^\n`]+`\n(.*?)(?=^### |^## |\Z)", report, re.M | re.S))
assert set(examples) == set(statuses.values())
for status, section in examples.items():
    listed = re.findall(
        r"^\| #(\d+) \| \[`([0-9a-f]{40})`\]\(https://github\.com/Samsen879/a303656/commit/\2\) \|$",
        section,
        re.M,
    )
    assert [(int(pr), sha) for pr, sha in listed] == samples[status][:20], status
assert sum(min(len(rows), 20) for rows in samples.values()) == 82
print("Verified 3,734 PRs, 27 labels, 8,709 assignments and 82 ledger head SHA examples.")
PY

(cd "$task" && sha256sum -c SHA256SUMS)
```
