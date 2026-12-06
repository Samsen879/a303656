# 复验 K01-B04

在含本任务提交和冻结 seed 的干净仓库 checkout 根目录运行以下命令。全部 ledger 证据都在随 seed 分发的 digest 中，复验无需下载历史 PR head。

```bash
S=analysis/consolidation/_seed
D=analysis/consolidation/K01-B04
python3 -B "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" \
  --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" \
  --batch B04 --repo . --strict "$D/rows.jsonl"
(cd "$D" && sha256sum --check SHA256SUMS)
```

预期 validator 输出 92 rows、0 errors、0 warnings。校验和覆盖产出的三个内容文件。

若要单独重建审核输入，在仓库根目录运行

```bash
mkdir -p /tmp/work
python3 -B analysis/consolidation/_seed/tools/extract_batch.py --batch B04 --out /tmp/work
```

该命令输出冻结的 digest 和 skeleton。语义字段来自逐条阅读后的判断，可以用上面的 validator 复核。
