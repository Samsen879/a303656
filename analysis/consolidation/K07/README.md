# K07 标签计划

按 `K07_labels_plan.md` 在 `consolidation/K07` 运行了 `labels_plan.py` dry run。输入来自授权 integration commit `0d2986aa7aeba37d9f40a87f31aae860998838cc`，并通过 ledger SHA256 校验。[K07 规范](https://github.com/Samsen879/a303656/blob/0d2986aa7aeba37d9f40a87f31aae860998838cc/analysis/consolidation/_seed/codex/K07_labels_plan.md) · [K03c ledger](https://github.com/Samsen879/a303656/blob/0d2986aa7aeba37d9f40a87f31aae860998838cc/analysis/consolidation/K03c/ledger.jsonl)

- [labels_plan.json](labels_plan.json) 保留脚本输出。27 个标签定义覆盖 3,734 个 PR，共 8,709 次分配，其中 1,241 次为 `polarity/negative`。
- [LABELS_PLAN.md](LABELS_PLAN.md) 记录全部标签的计数、82 个 status 示例的冻结 head SHA 和 root 在 G3 后获准使用的 apply 命令。
- [REPLAY.md](REPLAY.md) 提供输入校验、dry run、逐 PR 核对与文件哈希校验步骤。

`DRIFT` 有 0 条，`ABANDONED` 和 `DUPLICATE` 各有 1 条，示例已列出所有可用项。Ledger 中 PR #375 的 `claim_type` 为 `UNKNOWN`，其 status 仍按该行的 `ABANDONED` 生成计划。历史 head SHA 仅核对冻结 ledger 字段。历史内容、evidence 和 GitHub 标签状态均未经本次检查。

```text
=== TASK CARD ===
Task: K07 — Label plan (plan only)
Result (one sentence): dry run 为 3,734 个 PR 生成 27 个标签定义和 8,709 次分配，GitHub 标签写入为 0。
Exact scope (which PRs or files, how many): 仅 K03c 冻结 ledger 的 #1–#3737（除 #1、#2、#4，共 3,734 条），输出 5 个 K07 文件。
Validator result (errors / warnings): K07 计划核对 0 个差异。Ledger validator 和证据引文检查不适用，因为 K07 未添加或修改 ledger 行。
Mismatches / failures / UNKNOWN items: DRIFT 0 条，ABANDONED 和 DUPLICATE 各 1 条，故这三组不足 20 个示例。#375 的 claim_type 为 UNKNOWN。
How to verify (one command): bash -euo pipefail -c 'ledger=analysis/consolidation/K03c/ledger.jsonl; task=analysis/consolidation/K07; printf "%s  %s\n" 33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c "$ledger" | sha256sum -c -; tmp=$(mktemp); trap "rm -f -- \"$tmp\"" EXIT; PYTHONDONTWRITEBYTECODE=1 python3 analysis/consolidation/_seed/tools/labels_plan.py "$ledger" --out "$tmp"; cmp "$tmp" "$task/labels_plan.json"; (cd "$task" && sha256sum -c SHA256SUMS)'
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
```
