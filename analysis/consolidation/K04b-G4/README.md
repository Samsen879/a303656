# K04b-G4 路线摘要

- [PADIC_LIFTS](ROUTE_SUMMARY_PADIC_LIFTS.md) · **ACTIVE** · 240 条 PR 记录，238 条 frontier。指定 seeds 有首次失败层证书，后续工作仍在核对原坐标 lift 与 carry transport。 [#693](https://github.com/Samsen879/a303656/blob/f563e903d1c083157a5ff3f94d906ce220a12cdf/analysis/r12-index76-complete-19487171-parent-audit/proof.md#L1) · [#3426](https://github.com/Samsen879/a303656/blob/ec98405e849928ed43a7550ae9ee4decf4b9f7d7/analysis/research-index-693-uniform-chart-transport/PROOF.md#L5) · [#3482](https://github.com/Samsen879/a303656/blob/ab38540573ea1daefa6f659695d2483e3780c170/analysis/index-693-native-carry-involution/PROOF.md#L57)
- [BOOLEAN_SIEVE](ROUTE_SUMMARY_BOOLEAN_SIEVE.md) · **ACTIVE** · 295 条 PR 记录，295 条 frontier。在实际切片中已有下界和筛法障碍，近均衡 signed discrepancy 与 excess covariance 仍待估计。 [#2063](https://github.com/Samsen879/a303656/blob/ade80b3df00823b1f638c37b96dda91706498397/analysis/native-boolean-split-smooth-moving-shift/README.md#L3) · [#2087](https://github.com/Samsen879/a303656/blob/3559721b48d45cc15be4dd66556ded05fb052cd0/analysis/native-full-boolean-covariance-floor-exact-conditional-projection/README.md#L3) · [#2279](https://github.com/Samsen879/a303656/blob/cb65d4e52960e9fce33488225738ba4c9545b9ce/analysis/boolean-native-total-removed-divisor-cancel/README.md#L1)
- [ALGEBRAIC](ROUTE_SUMMARY_ALGEBRAIC.md) · **ACTIVE** · 251 条 PR 记录，249 条 frontier。原 Kummer 等价和固定整数见证已记录，原 Kummer realization 与两套固定 floor 读数待决。 [#1944](https://github.com/Samsen879/a303656/blob/6a56d019fded8439dfdb6e48a10f8e3856c00417/analysis/analysis/original_genus16_kummer_trace_wave201/theorem.md#L1) · [#2208](https://github.com/Samsen879/a303656/blob/fa6b291ebb65291bbbb120656569456d04495863/analysis/native-d1-literal-seven-rows-ordinary-height/README.md#L7) · [#3451](https://github.com/Samsen879/a303656/blob/5df95b9b503defbeb3612309d5855d672fdc2943/analysis/research-index-fixed-residual-precision/AUDIT.md#L26)

计数只用授权 integration commit `0d2986aa7aeba37d9f40a87f31aae860998838cc` 的 `analysis/consolidation/K03c/ledger.jsonl`，SHA-256 为 `33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c`。该 commit 没有 `K04/route_frontier.json`，因此按 spec 选取没有 `superseded_by` 的 `SPINE_CANDIDATE` 或 `SUPPORTING`，且 claim type 为 `PROVED`、`CONDITIONAL` 或 `FINITE`。按 `created_at` 排序，同秒按 PR 号排序。

共核对 66 份引用的 PR 主文档原始字节、ledger 和 digest 的 head/path，以及 29 条逐字引文。Ledger 的 verification 字段按原值显示。该次核对限于所引文件及引文，历史算术、程序和引用文件中的后续依赖未作独立 replay。每条路线各有 8 条带 `defects` 的 ledger 记录，完整编号可由 replay 列出。 [SOURCES.json](SOURCES.json) · [REPLAY.md](REPLAY.md)

PADIC_LIFTS 的 #346 和 #598 在同一 rank-zero plane 的第五层重数上有原文冲突。#439 的第七层链接指向第六层的 #410，所需第七层陈述见 #415。BOOLEAN_SIEVE 的 #2063 使用已修正的平方根 cutoff。ALGEBRAIC 的 #1944 附带 Frobenius counts 仅有原执行环境的运行记录，原文另记 root 用供应的 counts 核对 character arithmetic。 [PADIC_LIFTS](ROUTE_SUMMARY_PADIC_LIFTS.md#ledger-disagreements) · [BOOLEAN_SIEVE](ROUTE_SUMMARY_BOOLEAN_SIEVE.md#ledger-disagreements) · [ALGEBRAIC](ROUTE_SUMMARY_ALGEBRAIC.md#ledger-disagreements)

```text
=== TASK CARD ===
Task: K04b-G4
Result (one sentence): 三条路线摘要已完成，附可重查的 frontier、固定文件清单和引文。
Exact scope (which PRs or files, how many): 786 条 G4 ledger 记录，782 条 frontier（238 / 295 / 249），66 份固定 PR 主文档，29 条引文，八个交付文件。
Validator result (errors / warnings): K04b-G4 重查 0 错误 / 0 警告。本任务无 ledger row 输出，未运行全账本 validator。
Mismatches / failures / UNKNOWN items: #346/#598 第五层重数冲突未裁定，#439 链接错误已注明。Boolean signed discrepancy 与 excess covariance、原 genus-16 `T`/`C` 及两套固定 floor 读数仍待决。
How to verify (one command): `python3 analysis/consolidation/K04b-G4/recheck.py --sources`
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
```
