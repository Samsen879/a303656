# 复验 K01-B08

在包含交付分支的干净 checkout 中，从仓库根目录运行。两条超出 digest 的引文在 #1570 与 #2005 的固定 PR head 上。

```bash
set -e
S=analysis/consolidation/_seed
O=analysis/consolidation/K01-B08
seed=0edeb6280e93a646435948b27e6ac60c786fc49a
git merge-base --is-ancestor "$seed" HEAD
git diff --exit-code "$seed" HEAD -- "$S"
git fetch --no-tags origin '+refs/pull/1570/head:refs/pr/1570' '+refs/pull/2005/head:refs/pr/2005'
python3 -B - "$O/rows.jsonl" <<'PY'
import json
import subprocess
import sys

with open(sys.argv[1], encoding="utf-8") as f:
    for row in map(json.loads, f):
        if row["pr"] in (1570, 2005):
            subprocess.run(
                ["git", "cat-file", "-e", row["head_sha"] + "^{commit}"],
                check=True,
            )
PY
PYTHONDONTWRITEBYTECODE=1 python3 "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" --batch B08 --repo . --strict "$O/rows.jsonl"
(cd "$O" && sha256sum -c SHA256SUMS)
```

使用冻结 seed 单独重取 B08 的原始工作输入。

```bash
workdir=$(mktemp -d /tmp/a303656-B08.XXXXXX)
PYTHONDONTWRITEBYTECODE=1 python3 analysis/consolidation/_seed/tools/extract_batch.py \
  --batch B08 --out "$workdir"
```
