# K01-B01 · 复核

在含本任务文件的 `Samsen879/a303656` clean checkout 根目录运行。下列 4 个固定 PR heads 补充 digest 中缺少的 6 条 evidence quotes。

```sh
set -eu
S=analysis/consolidation/_seed
T=analysis/consolidation/K01-B01
SEED_SHA=0edeb6280e93a646435948b27e6ac60c786fc49a

git merge-base --is-ancestor "$SEED_SHA" HEAD
git diff --exit-code "$SEED_SHA" HEAD -- "$S"

git fetch --no-tags origin \
  4812922ceaaca845b59d21f87cdb61acac6e1da2 \
  d7100501ad1a6bce88999055966fcb2d01354c4d \
  d9f9a98f2657283e822c50981129b37e4ebd5d88 \
  b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa

(cd "$T" && sha256sum -c SHA256SUMS)
PYTHONDONTWRITEBYTECODE=1 python3 "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" \
  --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" \
  --batch B01 --repo . --strict "$T/rows.jsonl"
```

validator 的原始输出为

```json
{"claim_type": {"CONDITIONAL": 1, "FINITE": 5, "NONE": 8, "PROVED": 4}, "errors": 0, "rows": 18, "status": {"INFRA": 8, "SPINE_CANDIDATE": 1, "SUPPORTING": 9}, "warnings": 0}
```

可从同一 checkout 重新导出冻结的 B01 digest 和 seed skeleton。

```sh
WORK=$(mktemp -d)
PYTHONDONTWRITEBYTECODE=1 python3 analysis/consolidation/_seed/tools/extract_batch.py --batch B01 --out "$WORK"
```
