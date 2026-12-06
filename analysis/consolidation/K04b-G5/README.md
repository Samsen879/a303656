# K04b-G5 · Route summaries

| 路线 | 状态 | 结论 |
| --- | --- | --- |
| [NATIVE_MISC](ROUTE_SUMMARY_NATIVE_MISC.md) | `ACTIVE` | 294 个 PR 给出固定标签、相位及 ordinary-height 的局部结论，unrestricted `D=1` seventh 和原 marked floor 尚开放。 |
| [OTHER](ROUTE_SUMMARY_OTHER.md) | `UNCLEAR` | 18 个 PR 分布于 5 个独立专题，给出 query optima、信息障碍及 synthetic 结果。 |
| [LEAN](ROUTE_SUMMARY_LEAN.md) | `ACTIVE` | 194 个 PR，3 个 Pell `SPINE_CANDIDATE`，另有逐目标的 original menu 和 scoped L4 formalization。 |
| [META](ROUTE_SUMMARY_META.md) | `ACTIVE` | 124 个 `INFRA` PR 保存 source、审稿与研究稿；Wave 3 的 STOP 有明确范围。 |
| [TOOLING](ROUTE_SUMMARY_TOOLING.md) | `ACTIVE` | 8 个 `INFRA` PR 提供 authority、exact payment、phase receipts 和 single-target certificate checkers。 |

授权 integration source 为 `0d2986aa7aeba37d9f40a87f31aae860998838cc`。K03c ledger SHA-256 为 `33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c`。据冻结 ledger 计数 638 行，包括 506 个 frontier members。固定 source 当时无 `K04/route_frontier.json`，所以使用 spec 的 `SPINE_CANDIDATE` / `SUPPORTING`、`PROVED` / `CONDITIONAL` / `FINITE`、空 `superseded_by` 谓词。[冻结 ledger][ledger] [路线规范][spec]

正文引用的 78 个 PR 均读其 ledger `head_sha` 的文本文件。48 段逐字引文均在所链接的行，且各至多 25 words。剩余 560 个 PR 的统计和 frontier membership 来自 ledger；其历史文件、未引用的附件和数学程序不在本次核对范围内。各摘要的 verification 字段记载历史核验层级。

仓库 `validate_ledger.py --strict --repo` 对 78 个引用行报 0 errors / 0 warnings。冻结全账本的 digest-only 检查报 0 errors / 687 warnings，其中 quote lookup 599 条、spine dependency 88 条。G5 有 70 条 quote lookup warnings（NATIVE_MISC 24、OTHER 6、LEAN 11、META 28、TOOLING 1）和 9 条 LEAN spine dependency warnings，后者均由候选项依赖 `SUPPORTING` rows 触发。完整 ledger 的历史 Git sources 未逐项复核。#2120 的 `notes` 与其 `verification_refs` 有一处不一致，后者指向的 #2140 文档确实记录原范围的 separate replay。[PR #2120][p2120] [PR #2140][p2140]

[ledger]: https://github.com/Samsen879/a303656/blob/0d2986aa7aeba37d9f40a87f31aae860998838cc/analysis/consolidation/K03c/ledger.jsonl
[spec]: https://github.com/Samsen879/a303656/blob/0d2986aa7aeba37d9f40a87f31aae860998838cc/analysis/consolidation/_seed/codex/K04b_route_summaries.md
[p2120]: https://github.com/Samsen879/a303656/blob/a4ac76e8bccdf226b78c83d22e106c501456e6ea/analysis/native-d1-exact-phase-address-join/README.md#L1
[p2140]: https://github.com/Samsen879/a303656/blob/2206accb921cc9d2c5837d41067647b67ab94ecf/analysis/native-D1-exchange-release-plus29-UNSAT/README.md#L13

## TASK CARD

```text
=== TASK CARD ===
Task: K04b-G5
Result (one sentence): 五份路线摘要完成，记录截至授权 source 的结果、约束、frontier 与处置建议。
Exact scope (which PRs or files, how many): 638 ledger rows across NATIVE_MISC 294, OTHER 18, LEAN 194, META 124, TOOLING 8; 506 frontier members, 78 cited historical heads, 48 verbatim quotes, 8 task files.
Validator result (errors / warnings): Cited rows, strict with Git fallback 0 / 0; frozen full ledger, digest-only full check 0 / 687 (599 quote lookups, 88 dependencies; G5 70 and 9 respectively); 48/48 delivered quotes match exact blob lines.
Mismatches / failures / UNKNOWN items: #2120 notes omit the separate #2140 replay identified by verification_refs; 560 uncited heads, unquoted attachments, and mathematical replays were outside the source check. Each summary identifies open claims in its scope.
How to verify (one command): sed -n '/^```bash$/,/^```$/{ /^```/d; p; }' analysis/consolidation/K04b-G5/REPLAY.md | bash
Out-of-scope leads (at most 3 lines): none
=== END CARD ===
```
