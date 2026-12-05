# K01-B25 校验重放

在已含本次提交的干净 checkout 中，从仓库根目录执行。下面两个 PR ref 仅用于复核冻结 digest 主文档之外的逐字引文。

```bash
set -euo pipefail
S=analysis/consolidation/_seed
B=analysis/consolidation/K01-B25

git fetch --no-tags origin refs/tags/consolidation-seed:refs/tags/consolidation-seed
test "$(git rev-parse 'consolidation-seed^{commit}')" = 0edeb6280e93a646435948b27e6ac60c786fc49a
test "$(git rev-parse "HEAD:$S")" = "$(git rev-parse "consolidation-seed:$S")"

git fetch --no-tags origin \
  '+refs/pull/2212/head:refs/pr/2212' \
  '+refs/pull/2275/head:refs/pr/2275'
python3 - "$B/rows.jsonl" <<'PY'
import json
import subprocess
import sys

with open(sys.argv[1], encoding="utf-8") as source:
    rows = {row["pr"]: row for line in source if (row := json.loads(line))}
for pr in (2212, 2275):
    ref = f"refs/pr/{pr}"
    expected = rows[pr]["head_sha"]
    actual = subprocess.check_output(["git", "rev-parse", ref], text=True).strip()
    if actual != expected:
        subprocess.run(["git", "fetch", "--no-tags", "origin", expected], check=True)
    subprocess.run(["git", "cat-file", "-e", f"{expected}^{{commit}}"], check=True)
PY

python3 -B "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" \
  --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" \
  --batch B25 --repo . --strict "$B/rows.jsonl"

(cd "$B" && sha256sum --strict -c SHA256SUMS)
```

预期结果为 119 行、0 errors、0 warnings，三个载荷文件的 SHA-256 均为 OK。`SHA256SUMS` 使用任务目录内的相对路径。账本语义字段按冻结原文人工判定。
