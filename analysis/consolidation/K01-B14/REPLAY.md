# K01-B14 复验

在包含本任务提交的仓库根目录运行。以下命令仅在缺失时取得 digest 未完整收录的引文对象，并按冻结 SHA 校验。

```sh
set -eu
S=analysis/consolidation/_seed
B=analysis/consolidation/K01-B14

while read -r pr sha; do
    if ! git cat-file -e "${sha}^{commit}" 2>/dev/null; then
        git fetch --no-tags origin "+refs/pull/${pr}/head:refs/pr/${pr}"
    fi
    if ! git cat-file -e "${sha}^{commit}" 2>/dev/null; then
        git fetch --no-tags origin "${sha}"
    fi
    git cat-file -e "${sha}^{commit}"
done <<'FROZEN_HEADS'
903 c26935a4e08e1b4277bad361adec26fea5420cb6
1446 4378f3c99f10a37c1b0092312fd6432d5bc995a8
1459 bb2fe00e11f4352751465431c34c8db27b23381a
1481 6f5ca8e0b072dba0c17950f2b78fde849a332bfe
1489 8079ea7c083f7506d8f6650507113b793284e3fe
1525 484dd73aff20bd4b96d315e5ced9595833ec8f67
1611 8da912004e3ccc7a095fe7be173df08cc91a3ff4
1614 c4643d3dee2453de0fe7bd9a25b34739b4c1b0a0
1636 3a78759a7b9a47a940bca3bae03c91238c4ce7a5
FROZEN_HEADS

python3 -B "$S/tools/validate_ledger.py" \
    --seed "$S/seed/ledger_seed.jsonl.xz" \
    --digests "$S/seed/digests.jsonl.xz" \
    --batches "$S/seed/batches.json" --batch B14 --repo . --strict \
    "$B/rows.jsonl"
(cd "$B" && sha256sum -c SHA256SUMS)
```

预期为 101 行、0 errors、0 warnings，随后三份文件通过 SHA-256 校验。需要重新查看审核输入时，在仓库根目录执行 `python3 -B analysis/consolidation/_seed/tools/extract_batch.py --batch B14 --out /tmp/consolidation-B14`。
