# K01-B34 复验

在含本批 4 个文件的干净 Git checkout 的仓库根目录执行。冻结 seed 为 `0edeb6280e93a646435948b27e6ac60c786fc49a`。引用均在冻结 digest 的 verbatim 行中。

```sh
set -e
git diff --exit-code 0edeb6280e93a646435948b27e6ac60c786fc49a HEAD -- analysis/consolidation/_seed
PYTHONDONTWRITEBYTECODE=1 python3 analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B34 --repo . --strict analysis/consolidation/K01-B34/rows.jsonl
(cd analysis/consolidation/K01-B34 && sha256sum -c SHA256SUMS)
```

预期为 111 行、0 errors、0 warnings，且 `README.md`、`REPLAY.md` 和 `rows.jsonl` 的 SHA-256 均通过。
