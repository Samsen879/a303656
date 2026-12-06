# K01-B11 校验复跑

在包含本批提交的干净检出中，从仓库根目录运行以下命令。列出的 20 个 head refs 用于校验超出 digest 摘录的原文证据。Validator 以 seed 中的固定 `head_sha` 定位内容。

```bash
(
  set -e
  set --
  for pr in 2643 2650 2658 2664 2672 2676 2690 2704 2713 2716 \
            2725 2741 2748 2779 2788 2790 2792 2819 2863 2885; do
    set -- "$@" "+refs/pull/$pr/head:refs/pr/$pr"
  done
  git fetch --no-tags --depth=1 origin "$@"
  S=analysis/consolidation/_seed
  python3 "$S/tools/validate_ledger.py" \
    --seed "$S/seed/ledger_seed.jsonl.xz" \
    --digests "$S/seed/digests.jsonl.xz" \
    --batches "$S/seed/batches.json" --batch B11 --repo . --strict \
    analysis/consolidation/K01-B11/rows.jsonl
  cd analysis/consolidation/K01-B11
  sha256sum -c SHA256SUMS
)
```

预期 59 行、0 errors、0 warnings，三个交付文件的 SHA-256 均为 `OK`。
