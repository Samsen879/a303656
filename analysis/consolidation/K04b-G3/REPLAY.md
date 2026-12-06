# K04b-G3 复查

从包含本任务提交的干净 checkout 的仓库根目录运行下列命令。需要 Git、GNU sha256sum、Python 3 和只读 GitHub 网络。命令从固定 integration commit 读取唯一输入 ledger，并以同一 commit 的 seed digest 核对被引用 PR 的 head。每个文件的网络地址均取自该 ledger 的完整 `head_sha`。脚本检查本任务的计数、frontier、引用行和字节 SHA-256，验证范围限于本任务的产物和引用。历史 PR 内的脚本和命令作为文本处理。

要输出四路线的全部 frontier PR 编号，在执行代码块时给 `bash` 加 `FULL_FRONTIER=1` 环境变量。常规检查仅输出数量和最新四条。

```bash
set -euo pipefail
base=0d2986aa7aeba37d9f40a87f31aae860998838cc
task=analysis/consolidation/K04b-G3
if ! git cat-file -e "$base^{commit}"; then
    git fetch --no-tags origin "$base"
fi
(
    cd "$task"
    sha256sum -c SHA256SUMS
)
git diff --check "$base" -- "$task"
python3 - "$base" "$task" <<'PY'
import collections
import concurrent.futures
import csv
import hashlib
import json
import lzma
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote
from urllib.request import urlopen

base, task_arg = sys.argv[1:]
task = Path(task_arg)

def frozen_file(path):
    return subprocess.check_output(["git", "show", f"{base}:{path}"])

ledger = frozen_file("analysis/consolidation/K03c/ledger.jsonl")
assert hashlib.sha256(ledger).hexdigest() == (
    "33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c"
)
rows = [json.loads(line) for line in ledger.splitlines()]
by_pr = {row["pr"]: row for row in rows}
assert len(rows) == len(by_pr) == 3734
frontier_path = "analysis/consolidation/K04/route_frontier.json"
assert not subprocess.check_output(
    ["git", "ls-tree", "-r", "--name-only", base, frontier_path]
)

seed = "analysis/consolidation/_seed"
digest_bytes = lzma.decompress(frozen_file(f"{seed}/seed/digests.jsonl.xz"))
digests = {item["pr"]: item for item in map(json.loads, digest_bytes.splitlines())}
with (task / "SOURCE_CHECKS.tsv").open(newline="", encoding="utf-8") as receipt:
    anchors = list(csv.DictReader(receipt, delimiter="\t"))
assert len(anchors) == 76
assert len({entry["pr"] for entry in anchors}) == 74
assert len({(entry["pr"], entry["path"]) for entry in anchors}) == 76

def source_anchor(entry):
    pr = int(entry["pr"])
    sha = entry["head_sha"]
    path = entry["path"]
    line = int(entry["line"])
    assert re.fullmatch("[0-9a-f]{40}", sha), pr
    assert sha == by_pr[pr]["head_sha"] == digests[pr]["head_sha"], pr
    assert path.startswith("analysis/") and ".." not in Path(path).parts, pr
    raw = f"https://raw.githubusercontent.com/Samsen879/a303656/{sha}/{quote(path)}"
    with urlopen(raw, timeout=30) as response:
        data = response.read()
    assert hashlib.sha256(data).hexdigest() == entry["sha256"], (pr, path)
    lines = data.decode("utf-8").splitlines()
    assert 1 <= line <= len(lines), (pr, path, line)
    fragment = entry["quote"]
    assert fragment in lines[line - 1] and len(fragment.split()) <= 25, (pr, path, line)
    link = f"https://github.com/Samsen879/a303656/blob/{sha}/{quote(path)}#L{line}"
    return (pr, link), fragment

with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
    verified = dict(pool.map(source_anchor, anchors))
assert len(verified) == 76
assert sum(bool(fragment) for fragment in verified.values()) == 30

manifest = json.loads(frozen_file(f"{seed}/manifest.json"))
routes = manifest["route_groups"]["G3"]
assert routes == ["D13", "GAP24", "CLASS8_Q4", "RANK7"]
totals = [0, 0, 0]
seen = set()
quote_seen = set()

def pr_links(markdown):
    return [(int(pr), url) for pr, url in re.findall(
        r"\[#(\d+)(?: [^\]]+)?\]\((https://github\.com/Samsen879/a303656/blob/[^)]+)\)",
        markdown,
    )]

for route in routes:
    text = (task / f"ROUTE_SUMMARY_{route}.md").read_text(encoding="utf-8")
    assert sorted(map(int, re.findall(r"^## ([1-8])\. ", text, re.M))) == list(range(1, 9)), route
    assert "## Ledger disagreements" in text
    selected = sorted(
        (row for row in rows if row["route"] == route),
        key=lambda row: (row["created_at"], row["pr"]),
    )
    frontier = [
        row for row in selected
        if not row["superseded_by"]
        and row["status"] in {"SPINE_CANDIDATE", "SUPPORTING"}
        and row["claim_type"] in {"PROVED", "CONDITIONAL", "FINITE"}
    ]
    timeline = text.split("## 2. ", 1)[1].split("## 3. ", 1)[0]
    assert f"共 **{len(selected)}** 条" in timeline, route
    assert [pr for pr, _ in pr_links(timeline)] == [selected[0]["pr"], selected[-1]["pr"]], route
    assert all(row["created_at"] in timeline for row in (selected[0], selected[-1])), route
    for field in ("status", "claim_type", "polarity"):
        table_line = next(line for line in timeline.splitlines() if line.startswith(f"| \x60{field}\x60 |"))
        displayed = {key: int(value) for key, value in re.findall(r"\x60([A-Z_]+)\x60 (\d+)", table_line)}
        assert displayed == collections.Counter(row[field] for row in selected), (route, field)
    latest = [row["pr"] for row in reversed(frontier[-4:])]
    frontier_text = text.split("## 5. ", 1)[1].split("## 6. ", 1)[0]
    assert f"共有 **{len(frontier)}** 条" in frontier_text, route
    assert [pr for pr, _ in pr_links(frontier_text)] == latest, route
    links = set(pr_links(text))
    assert links <= verified.keys(), route
    strongest = text.split("## 3. ", 1)[1].split("## 4. ", 1)[0]
    entries = [line for line in strongest.splitlines() if line.startswith("- ")]
    assert 1 <= len(entries) <= 10, route
    for entry in entries:
        key = pr_links(entry)[0]
        row = by_pr[key[0]]
        fragment = verified[key]
        assert row["route"] == route, key
        assert f"\x60{row['claim_type']}\x60 · \x60{row['verification']}\x60" in entry, key
        assert fragment and f"引文 \x60{fragment}\x60" in entry, key
        quote_seen.add(key)
    seen.update(links)
    totals[0] += len(selected)
    totals[1] += len(frontier)
    totals[2] += len(entries)
    print(f"{route}: rows={len(selected)} frontier={len(frontier)} latest={latest}")
    if os.environ.get("FULL_FRONTIER") == "1":
        print(" ".join(f"#{row['pr']}" for row in frontier))

assert totals == [923, 910, 30], totals
assert seen == verified.keys()
assert quote_seen == {key for key, fragment in verified.items() if fragment}
print("PASS: 4 summaries, 923 ledger rows, 910 frontier rows, 74 PRs, 76 immutable sources, 30 verbatim quotes")
PY
```

`SHA256SUMS` 包含任务目录内其余七个文件的 SHA-256。它自身随提交固定。
