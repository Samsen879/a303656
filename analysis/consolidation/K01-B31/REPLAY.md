# 复验 K01-B31

在含本批四件文件的干净 checkout 中，从仓库根目录执行。唯一需要 Git 回查的引文在 #2004 的 frozen head；若本地已有对象，复验可离线执行。

```bash
set -euo pipefail
S=analysis/consolidation/_seed
B=analysis/consolidation/K01-B31
frozen_seed=0edeb6280e93a646435948b27e6ac60c786fc49a
quote_head=9cb8396082a99926a2a78fbdbff5a7f60e3f99d3
git cat-file -e "$frozen_seed^{commit}" 2>/dev/null ||
  git fetch --no-tags origin refs/tags/consolidation-seed:refs/tags/consolidation-seed
git diff --exit-code "$frozen_seed" -- "$S"
if ! git cat-file -e "$quote_head^{commit}" 2>/dev/null; then
  git fetch --no-tags origin '+refs/pull/2004/head:refs/pr/2004'
fi
git cat-file -e "$quote_head^{commit}" 2>/dev/null ||
  git fetch --no-tags origin "$quote_head"
PYTHONDONTWRITEBYTECODE=1 python3 "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" --batch B31 --repo . --strict "$B/rows.jsonl"
(cd "$B" && sha256sum -c SHA256SUMS)
# end replay
```

结果应为 105 行、0 errors、0 warnings，三个内容文件的 SHA-256 均通过。校验器检查 schema、seed 字段、批次覆盖及逐字引文。
