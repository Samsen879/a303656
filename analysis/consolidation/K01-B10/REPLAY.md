# K01-B10 replay

从含本批提交的干净 checkout 的仓库根目录运行。冻结 seed 在 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`）。所有引文都能由冻结 digests 校验。

```bash
S=analysis/consolidation/_seed
B=analysis/consolidation/K01-B10
mkdir -p /tmp/work
python3 "$S/tools/extract_batch.py" --batch B10 --out /tmp/work
python3 "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" --batch B10 --repo . --strict "$B/rows.jsonl"
(cd "$B" && sha256sum -c SHA256SUMS)
```

预期 59 rows、0 errors、0 warnings，三个 payload 文件的 SHA-256 都应通过。
