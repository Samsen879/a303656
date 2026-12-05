# K01-B28 · 复验

从包含本批四件文件的 clean checkout 的仓库根目录执行。逐行证据可由冻结 digest 核对。

```bash
set -eu
seed=0edeb6280e93a646435948b27e6ac60c786fc49a
S=analysis/consolidation/_seed
B=analysis/consolidation/K01-B28

git diff --exit-code "$seed" HEAD -- "$S"
python3 -B "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" \
  --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" \
  --batch B28 --repo . --strict "$B/rows.jsonl"
(cd "$B" && sha256sum -c SHA256SUMS)
```

预期 80 行，0 errors，0 warnings，三条内容校验均显示 `OK`。
`SHA256SUMS` 是其余三件文件的校验清单。
