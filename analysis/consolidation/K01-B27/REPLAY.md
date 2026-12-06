# K01-B27 复验

在含有本提交的干净 checkout 中，从仓库根目录运行。两条 Git ref 只用于验证 digest 之外的引文。历史 PR 的脚本和引文均为审阅数据。

```bash
set -eu
seed=0edeb6280e93a646435948b27e6ac60c786fc49a
S=analysis/consolidation/_seed
T=analysis/consolidation/K01-B27
export PYTHONDONTWRITEBYTECODE=1

git merge-base --is-ancestor "$seed" HEAD
git diff --exit-code "$seed" HEAD -- "$S"
git fetch --no-tags origin '+refs/pull/1175/head:refs/pr/1175' '+refs/pull/3260/head:refs/pr/3260'
for pinned in 6a5e1e75e7f01ac8db980154152a6343ebf304b7 e06b0fef4ec9931d30b18a7051d83452b59dfb04
do
    git cat-file -e "${pinned}^{commit}" || git fetch --no-tags origin "$pinned"
done

scratch="$(mktemp -d /tmp/K01-B27-replay.XXXXXX)"
python3 "$S/tools/extract_batch.py" --batch B27 --out "$scratch"
python3 - "$scratch/B27_skeleton.jsonl" "$T/rows.jsonl" <<'PY'
import json
import sys
from pathlib import Path

expected, actual = (
    [json.loads(line)["pr"] for line in Path(path).read_text().splitlines()]
    for path in sys.argv[1:]
)
assert actual == expected
print(f"Frozen B27 row order: {len(actual)}")
PY
python3 "$S/tools/validate_ledger.py" --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" --batches "$S/seed/batches.json" --batch B27 --repo . --strict "$T/rows.jsonl"
(cd "$T" && sha256sum -c SHA256SUMS)
```

预期结果为 93 行，0 errors，0 warnings，三个 SHA-256 均为 OK。引文逐字核对依据冻结 digest 或对应的 Git 对象，语义字段为人工编目。清单用相对路径列出 README、REPLAY 和账本的 SHA-256。
