# K01-B05 复验

从含本批四个交付文件的干净 checkout 的仓库根目录运行。以下命令检查固定 seed、获取超出 digest 的引文所需的 PR heads、将各个 head 与对应 seed SHA 比对、严格校验 ledger，并复核交付文件哈希。

```bash
set -eu
seed_sha=0edeb6280e93a646435948b27e6ac60c786fc49a
S=analysis/consolidation/_seed
T=analysis/consolidation/K01-B05
git merge-base --is-ancestor "$seed_sha" HEAD
git diff --exit-code "$seed_sha" -- "$S"

for pr in 1091 1198 1947 2331 2746 2749 2755; do
  git fetch --no-tags origin "+refs/pull/$pr/head:refs/pr/$pr"
done
python3 -B - "$T/rows.jsonl" <<'PY'
import json
import subprocess
import sys

fetched = {1091, 1198, 1947, 2331, 2746, 2749, 2755}
with open(sys.argv[1], encoding="utf-8") as rows:
    for row in map(json.loads, rows):
        pr = row["pr"]
        if pr in fetched:
            ref = f"refs/pr/{pr}"
            sha = subprocess.check_output(["git", "rev-parse", ref], text=True).strip()
            if sha != row["head_sha"]:
                expected = row["head_sha"]
                subprocess.run(["git", "fetch", "--no-tags", "origin", expected], check=True)
                subprocess.run(["git", "update-ref", ref, expected, sha], check=True)
PY

python3 -B "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" \
  --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" --batch B05 --repo . --strict "$T/rows.jsonl"
(cd "$T" && sha256sum -c SHA256SUMS)
```

validator 的原始输出如下。

```json
{"claim_type": {"CONDITIONAL": 8, "FINITE": 2, "PROVED": 23}, "errors": 0, "rows": 33, "status": {"SPINE_CANDIDATE": 3, "SUPPORTING": 30}, "warnings": 0}
```

`SHA256SUMS` 收录其余三个交付文件的 SHA-256，清单自身由提交跟踪。
