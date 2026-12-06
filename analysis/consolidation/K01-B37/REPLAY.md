# K01-B37 · 复验

在包含本批次四个文件的干净 checkout 根目录运行。冻结种子为 `0edeb6280e93a646435948b27e6ac60c786fc49a`。`rows.jsonl` 是人工判读的台账。下面的命令检查冻结 seed 字段、B37 覆盖范围、schema、逐字引文和 SHA-256。

```bash
set -e

S=analysis/consolidation/_seed
B=analysis/consolidation/K01-B37

# 两个 PR 含有超出 digest 的原文引文。
git fetch --no-tags origin \
  '+refs/pull/3496/head:refs/pr/3496' \
  '+refs/pull/3498/head:refs/pr/3498' || true

# 若公开 PR ref 已移动或缺失，按冻结 SHA 取回。
for sha in \
  0dd876b080e980a7a934cb82a9870466ef4623d5 \
  311f6fcdcf416d8edf29d5152803c36f87655b8e
do
  git cat-file -e "${sha}^{commit}" 2>/dev/null || git fetch --no-tags origin "$sha"
done

python3 -B "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" \
  --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" \
  --batch B37 --repo . --strict "$B/rows.jsonl"

(cd "$B" && sha256sum -c SHA256SUMS)
```

预期是 107 行、0 errors、0 warnings，三项文件校验均为 `OK`。如需重提取 B37 的 digest 和 seed skeleton，可在根目录运行 `python3 -B analysis/consolidation/_seed/tools/extract_batch.py --batch B37 --out "$(mktemp -d)"`。
