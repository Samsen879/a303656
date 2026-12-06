# 复核 K01-B12

在包含本任务文件和冻结 `_seed/` 的干净 Git checkout 根目录运行。全部证据都来自冻结 digest，validator 可以直接检查每条引用。

```sh
git rev-parse 'consolidation-seed^{commit}'
(cd analysis/consolidation/K01-B12 && sha256sum -c SHA256SUMS)
S=analysis/consolidation/_seed
PYTHONDONTWRITEBYTECODE=1 python3 "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" \
  --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" --batch B12 --repo . --strict \
  analysis/consolidation/K01-B12/rows.jsonl
```

预期 seed commit 为 `0edeb6280e93a646435948b27e6ac60c786fc49a`。清单核对 README、REPLAY 和 ledger 三个文件，validator 输出 55 rows、0 errors、0 warnings。
