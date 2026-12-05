# K01-B03 验证重放

从包含 B03 变更的干净 checkout 的仓库根目录执行。冻结标签为 `consolidation-seed`。#2389 的一处原文证据位于冻结 digest 之外，因而需读取该 PR 的 pin。

```sh
set -eu
export PYTHONDONTWRITEBYTECODE=1
seed=analysis/consolidation/_seed
out=analysis/consolidation/K01-B03
frozen=0edeb6280e93a646435948b27e6ac60c786fc49a
pr2389=fad437fd0b94095b02cb0108ccb96f82f627edbb
test "$(git rev-parse consolidation-seed^{commit})" = "$frozen"
git diff --exit-code "$frozen" -- "$seed"
if ! git cat-file -e "$pr2389^{commit}" 2>/dev/null; then
    git fetch --no-tags origin "$pr2389"
fi
git cat-file -e "$pr2389:analysis/r6_d13_lean_joint_ratio_height_marker_veto/JOINT.md"
(cd "$out" && sha256sum -c SHA256SUMS)
python3 "$seed/tools/validate_ledger.py" \
  --seed "$seed/seed/ledger_seed.jsonl.xz" \
  --digests "$seed/seed/digests.jsonl.xz" \
  --batches "$seed/seed/batches.json" \
  --batch B03 --repo . --strict "$out/rows.jsonl"
```

成功时显示 93 行、0 errors、0 warnings。每行的 `verify_cmd` 是原 PR 提供的命令，供查阅。上面的重放只运行冻结版账本 validator。
