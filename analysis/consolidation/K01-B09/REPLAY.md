# 重放 K01-B09 校验

在包含本批交付文件的干净 checkout 中运行。分类依据是冻结的 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`）。引文均可由冻结 digest 校验。

```sh
cd "$(git rev-parse --show-toplevel)"
S=analysis/consolidation/_seed
B=analysis/consolidation/K01-B09
python3 "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" \
  --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" --batch B09 --repo . --strict \
  "$B/rows.jsonl"
(cd "$B" && sha256sum -c SHA256SUMS)
```

预期结果为 59 行、0 errors、0 warnings，三项 checksum 均为 `OK`。`SHA256SUMS` 列出其余三个交付文件。

可从同一 checkout 提取供人工复核的原始 B09 digest 与 skeleton。

```sh
cd "$(git rev-parse --show-toplevel)"
work_dir=$(mktemp -d)
python3 analysis/consolidation/_seed/tools/extract_batch.py --batch B09 --out "$work_dir"
```
