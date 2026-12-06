# 复验 K01-B30

在带有本批四件产物的仓库根目录运行。命令只读取冻结 seed、本批台账和本批证据，按需获取冻结 PR commit。校验器应输出 63 行、0 errors、0 warnings。末尾校验三件载荷文件的 SHA-256。

```bash
set -euo pipefail

S=analysis/consolidation/_seed
D=analysis/consolidation/K01-B30
git diff --exit-code 0edeb6280e93a646435948b27e6ac60c786fc49a -- "$S"

python3 -B - "$D/rows.jsonl" <<'PY'
import json
import subprocess
import sys

prs = {
    2495, 2500, 2567, 2570, 2574, 2581, 2587, 2592, 2595, 2603,
    2615, 2618, 2629, 2636, 2652, 2662, 2696, 2703, 2712, 2886,
    2967, 2972, 2976, 2978, 2981, 2983, 2985,
}
with open(sys.argv[1], encoding="utf-8") as source:
    rows = [json.loads(line) for line in source]
missing = []
for row in rows:
    if row["pr"] not in prs:
        continue
    sha = row["head_sha"]
    present = subprocess.run(
        ["git", "cat-file", "-e", f"{sha}^{{commit}}"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if present.returncode != 0:
        missing.append(sha)
if missing:
    subprocess.run(["git", "fetch", "--no-tags", "origin", *missing], check=True)
PY

python3 -B "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" --batch B30 --repo . --strict "$D/rows.jsonl"
(cd "$D" && sha256sum -c SHA256SUMS)
```
