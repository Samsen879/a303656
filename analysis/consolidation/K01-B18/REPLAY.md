# K01-B18 复验

从包含本任务文件的干净 checkout 根目录运行下面的命令。第一段固定 seed，并仅获取本批需要核对摘要外引文的十个历史 PR head。每个 head 的 SHA 来自冻结种子。第二段核对文件哈希、严格校验 ledger，并比较行顺序和三个分类字段的计数。历史 PR 中的回放命令在 ledger 内仅作为记录。

```bash
set -eu
export PYTHONDONTWRITEBYTECODE=1
S=analysis/consolidation/_seed
T=analysis/consolidation/K01-B18

git fetch --no-tags origin tag consolidation-seed
test "$(git rev-parse consolidation-seed^{commit})" = 0edeb6280e93a646435948b27e6ac60c786fc49a
git diff --exit-code consolidation-seed HEAD -- "$S"

while read -r pr sha; do
  if ! git cat-file -e "$sha^{commit}" 2>/dev/null; then
    git fetch --no-tags origin "$sha:refs/pr/$pr"
  fi
  git cat-file -e "$sha^{commit}"
done <<'PINS'
3112 8c72ad05899cbf2bf8432063c6ac3b13558e6fb0
3115 fb7416cf3c908ef407e4048e4053c7d3a6055eb2
3128 9a2fc8695cc2f46963b090a2219dd9b681d7e2d9
3137 150bb8a1e7d90864b512385abd6c75867d4082c3
3205 415d6ceed010e5618515f0c52597d6f111b4ee73
3208 4cc514239eb6b380e43dfa6002b7a944dd4e380d
3212 54096122a36e232acbe688f8cc6f0a439bed3dc2
3215 4b911b203e6ce2f51141f500e41d252ad2db068b
3218 bc2d9b0627c3e0deff15031d232b9833edc58c5c
3538 55e3e3cc500edd7ac2386ce7993df203b491d323
PINS

(cd "$T" && sha256sum -c SHA256SUMS)
python3 "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" \
  --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" --batch B18 --repo . --strict "$T/rows.jsonl"
python3 - "$S/seed/batches.json" "$T/rows.jsonl" <<'PY'
from collections import Counter
import json
import sys

with open(sys.argv[1], encoding="utf-8") as source:
    expected = next(batch["prs"] for batch in json.load(source)["batches"] if batch["id"] == "B18")
with open(sys.argv[2], encoding="utf-8") as source:
    rows = [json.loads(line) for line in source]
assert [row["pr"] for row in rows] == expected
counts = {
    "status": {"SUPPORTING": 123, "SPINE_CANDIDATE": 3, "INFRA": 5},
    "claim_type": {"PROVED": 87, "FINITE": 37, "CONDITIONAL": 2, "NONE": 5},
    "polarity": {"POSITIVE": 76, "NEGATIVE": 30, "NEUTRAL": 25},
}
for field, expected_counts in counts.items():
    actual = Counter(row[field] for row in rows)
    assert actual == expected_counts, (field, actual)
    print(field, dict(sorted(actual.items())))
PY
```

如需从冻结输入重新抽取供人工比较的摘要和 skeleton，在同一 checkout 根目录运行以下命令。

```bash
b18_review_dir=$(mktemp -d /tmp/k01-b18-review.XXXXXX)
python3 -B analysis/consolidation/_seed/tools/extract_batch.py --batch B18 --out "$b18_review_dir"
```
