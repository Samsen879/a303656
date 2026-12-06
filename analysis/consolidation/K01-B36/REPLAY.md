# Recheck B36

在包含这四个文件的干净 checkout 中，从仓库根目录运行。先取得三个超出 digest 的原始引文所在的冻结 commit。完整 SHA 来自 `rows.jsonl` 对应的种子字段。其余引文可从冻结 digest 核验。

```sh
git fetch --no-tags origin \
  30d41dffaf2a2a5cd11d35bb094e2e05bfdeae09 \
  1139fabe31e1e172b92fd4a6ad20c92a6bea19ce \
  6c2eaed4dc4047e321e4ec389f6b2c3b4f4a6d3d
```

在同一 checkout 运行以下一条复验命令。应得到 111 条、0 errors、0 warnings，且三个文件均通过 SHA-256 校验。

```sh
S=analysis/consolidation/_seed B=analysis/consolidation/K01-B36; \
python3 "$S/tools/validate_ledger.py" --seed "$S/seed/ledger_seed.jsonl.xz" \
  --digests "$S/seed/digests.jsonl.xz" --batches "$S/seed/batches.json" \
  --batch B36 --repo . --strict "$B/rows.jsonl" && \
(cd "$B" && sha256sum -c SHA256SUMS)
```
