# K01-B35 复验

在含四件产物的干净检出中，从仓库根目录运行以下代码块。引文超出冻结摘要的 PR 会在对象缺失时从 `origin` 取回。复验以冻结 `head_sha` 定位证据。

```sh
set -eu
S=analysis/consolidation/_seed
D=analysis/consolidation/K01-B35
git merge-base --is-ancestor 0edeb6280e93a646435948b27e6ac60c786fc49a HEAD
git diff --exit-code 0edeb6280e93a646435948b27e6ac60c786fc49a HEAD -- "$S"
(
    cd "$D"
    sha256sum --check SHA256SUMS
)
python3 - "$D/rows.jsonl" <<'PY'
import json
import subprocess
import sys

needs_head = {
    1230, 1276, 1279, 1307, 1318, 1321, 1327, 1330, 1332, 1333,
    1337, 1339, 1341, 1346, 1349, 1350, 1351, 1356, 1362, 1363,
    1365, 1366, 1369, 1370, 1372, 1373, 1377, 1380, 1461, 1467,
    1607, 1640,
}
with open(sys.argv[1], encoding="utf-8") as ledger:
    rows = {row["pr"]: row for row in map(json.loads, ledger)}

def have_commit(sha):
    return subprocess.run(
        ["git", "cat-file", "-e", f"{sha}^{{commit}}"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    ).returncode == 0

missing = [(pr, rows[pr]["head_sha"]) for pr in sorted(needs_head)
           if not have_commit(rows[pr]["head_sha"])]
if missing:
    refspecs = [f"+refs/pull/{pr}/head:refs/pr/{pr}" for pr, _ in missing]
    subprocess.run(["git", "fetch", "--no-tags", "origin", *refspecs], check=False)
    for _, sha in missing:
        if not have_commit(sha):
            subprocess.run(["git", "fetch", "--no-tags", "origin", sha], check=True)
PY
python3 "$S/tools/validate_ledger.py" \
    --seed "$S/seed/ledger_seed.jsonl.xz" \
    --digests "$S/seed/digests.jsonl.xz" \
    --batches "$S/seed/batches.json" \
    --batch B35 --repo . --strict "$D/rows.jsonl"
```

预期结果为三项 `sha256sum` 校验通过，111 条 rows，0 errors，0 warnings。`verify_cmd` 摘自历史 PR，作为证据索引保存。
