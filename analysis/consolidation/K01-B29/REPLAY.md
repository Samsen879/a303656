# B29 复验

在包含本批产物和冻结种子目录的干净 checkout 中，从仓库根目录运行。台账引用均可由冻结 digest 校验。

```sh
set -eu
seed=analysis/consolidation/_seed
batch=analysis/consolidation/K01-B29
python3 "$seed/tools/validate_ledger.py" \
  --seed "$seed/seed/ledger_seed.jsonl.xz" \
  --digests "$seed/seed/digests.jsonl.xz" \
  --batches "$seed/seed/batches.json" --batch B29 --repo . --strict \
  "$batch/rows.jsonl"
(cd "$batch" && sha256sum -c SHA256SUMS)
```

预期输出为 79 行、0 errors、0 warnings，三个文件的 SHA-256 检查均为 `OK`。
