# K01-B33 复验

在包含本目录四件产物的干净 checkout 根目录运行。使用 Python 3 标准库和 `sha256sum`。引文均可从冻结 digest 校验，独立 checkout 无需预取历史 PR heads。

```bash
set -e
S=analysis/consolidation/_seed
D=analysis/consolidation/K01-B33
git diff --exit-code 0edeb6280e93a646435948b27e6ac60c786fc49a HEAD -- "$S"
python3 -B "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" \
  --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" --batch B33 --repo . --strict \
  "$D/rows.jsonl"
(cd "$D" && sha256sum -c SHA256SUMS)
```

预期结果为 111 rows、0 errors、0 warnings，三个文件的 digest 均为 `OK`。SHA256SUMS 记录其余三件产物的相对路径和 SHA-256。

若需重新生成冻结证据的可读文本和 seed skeleton，在 checkout 根目录运行下面的命令。语义分类保存在 `rows.jsonl`，复验以冻结输入和该台账为准。

```bash
S=analysis/consolidation/_seed
work=$(mktemp -d)
python3 -B "$S/tools/extract_batch.py" --batch B33 --out "$work"
```
