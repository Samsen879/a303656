# K04b-G2 · 路线摘要

| 路线 | 状态与结论 | 账本条数 | 前沿条数 |
|---|---|---:|---:|
| [PELL_JR](ROUTE_SUMMARY_PELL_JR.md) | `ACTIVE`。Pell-250 九正项、split-label 完整分类和 cofinal tower 已有证书，逐模 JR3 仍开放。 | 178 | 177 |
| [H91](ROUTE_SUMMARY_H91.md) | `ACTIVE`。$35/13$ 界覆盖长度 33–90，长度 91 的完整 gate 有 Dickson 条件性实现，原 $+25$ 继续受指定局部障碍限制。 | 561 | 558 |
| [N_SERIES](ROUTE_SUMMARY_N_SERIES.md) | `ACTIVE`。投影预算、signed bridge、physical box 和 exact-row 见证均有范围明确的进展，literal $C$ 与 unrestricted seventh 仍开放。 | 40 | 39 |

授权 integration 源为 `0d2986aa7aeba37d9f40a87f31aae860998838cc`。统计只使用该提交下的冻结 K03c 账本。前沿按 spec 重算，因为该提交没有 `K04/route_frontier.json`。按 `created_at` 排序，同一时间戳按 PR 编号排序。

[来源回执](SOURCE_RECEIPTS.tsv)记录三份摘要所引用的 72 个 PR 的固定 head、正文路径和 Git blob，其中 66 个属于 G2，6 个是跨路线来源。29 条逐字引文均在指定文件和原行匹配，且每条至多 25 词。核验覆盖冻结输入、统计与前沿、所引正文及其引文。证明程序与未引用 PR 的正文未作重放核验。等级来自冻结账本。

问题与未决项见三份摘要。另核对两处容易混淆的证据。#702 正文记录了其对 #213 九条恒等式与 47 个负门的复验。#2172 的两处打印根沿用 #2192 的 CRT 更正及 child counts，缺陷已见冻结账本。

````text
=== TASK CARD ===
Task: K04b-G2 · PELL_JR / H91 / N_SERIES
Result (one sentence): 三份中文路线摘要交付了冻结分类计数、最强结果、方法障碍、前沿和处置建议。
Exact scope (which PRs or files, how many): analysis/consolidation/K04b-G2/ 下 7 个文件，G2 账本 779 条，72 个固定 head 正文，29 条逐字引文。
Validator result (errors / warnings): 输出复核 0 / 0。任务不提交账本行，账本 validator 不适用。
Mismatches / failures / UNKNOWN items: #2172 的两处打印根有已记录更正。JR3 全模数、#375 的两项 residual、H91 无条件 gate 与原 +25、N1 s=75 缺口、N3 literal C、N4 原 signed correlation、N6 unrestricted seventh 均未决。
How to verify (one command): sed -n '/^```bash$/,/^```$/p' analysis/consolidation/K04b-G2/REPLAY.md | sed '1d;$d' | bash
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
````
