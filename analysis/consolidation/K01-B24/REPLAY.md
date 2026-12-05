# K01-B24 · Replay

在含本批四个文件的干净 checkout 中，从仓库根目录运行。引文超出冻结 digest 的只有 #1299。先检查冻结标签和 seed 内容，再确保该 PR 的冻结对象可读。

```bash
set -eu

if ! git show-ref --verify --quiet refs/tags/consolidation-seed; then
  git fetch --no-tags origin refs/tags/consolidation-seed:refs/tags/consolidation-seed
fi
test "$(git rev-parse 'refs/tags/consolidation-seed^{commit}')" =   0edeb6280e93a646435948b27e6ac60c786fc49a

S=analysis/consolidation/_seed
D=analysis/consolidation/K01-B24
git diff --exit-code 0edeb6280e93a646435948b27e6ac60c786fc49a -- "$S"

pr1299=368b25ef134b97ed638ac0f2789be93a9868d791
if ! git cat-file -e "${pr1299}^{commit}" 2>/dev/null; then
  git fetch --no-tags origin '+refs/pull/1299/head:refs/pr/1299'
  if ! git cat-file -e "${pr1299}^{commit}" 2>/dev/null; then
    git fetch --no-tags origin "$pr1299"
  fi
fi

python3 -B "$S/tools/validate_ledger.py"   --seed "$S/seed/ledger_seed.jsonl.xz"   --digests "$S/seed/digests.jsonl.xz"   --batches "$S/seed/batches.json" --batch B24   --repo . --strict "$D/rows.jsonl"

(cd "$D" && sha256sum -c SHA256SUMS)
```

预期 validator 摘要报告 `rows=120`、`errors=0`、`warnings=0`。`SHA256SUMS` 校验其余三个交付文件。
