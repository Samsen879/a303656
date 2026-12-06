# K01-B16 复验

在包含本任务文件和冻结种子的干净 checkout 中，从仓库根目录运行。冻结种子提交为 `0edeb6280e93a646435948b27e6ac60c786fc49a`。所有引文均可用冻结 digest 核验。

```sh
S=analysis/consolidation/_seed
D=analysis/consolidation/K01-B16
python3 -B "$S/tools/validate_ledger.py" --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" --batches "$S/seed/batches.json" --batch B16 --repo . --strict "$D/rows.jsonl"
(cd "$D" && sha256sum --check SHA256SUMS)
```

预期结果为 131 条记录、0 个错误、0 个警告，三项文件校验均通过。若需重新提取同一审阅输入，可从仓库根目录运行以下命令。

```sh
workdir=$(mktemp -d)
python3 -B analysis/consolidation/_seed/tools/extract_batch.py --batch B16 --out "$workdir"
```
