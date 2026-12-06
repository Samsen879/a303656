# K04b-G1 路线综述

整合来源为 `0d2986aa7aeba37d9f40a87f31aae860998838cc`。冻结 ledger 的 SHA-256 为 `33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c`。四条路线共 **608** 行，按 spec 的未取代候选条件得到 **597** 条 frontier。以下状态为本综述对冻结证据的判定。 [冻结 ledger](https://github.com/Samsen879/a303656/blob/0d2986aa7aeba37d9f40a87f31aae860998838cc/analysis/consolidation/K03c/ledger.jsonl)

| 路线 | 行数 | Frontier | 状态与裁决 |
| --- | ---: | ---: | --- |
| [TRANSFER_DENSITY](ROUTE_SUMMARY_TRANSFER_DENSITY.md) | 402 | 392 | ACTIVE。#2091 是 W3a reviewed benchmark，#2219 两个 onset 更早且 $s=69$ 帽更紧，Wave 3 密度一仍依赖 ≤146 的计数假设。 |
| [LOCAL_POSITIVITY](ROUTE_SUMMARY_LOCAL_POSITIVITY.md) | 93 | 92 | ACTIVE。Pure/genuine R(146) 及 native 151-gate 门槛各有范围，global (N) 和一般 LP 仍 OPEN。 |
| [EARLY_PHASES](ROUTE_SUMMARY_EARLY_PHASES.md) | 46 | 46 | UNCLEAR。七根门槛和 frozen I7 closure 有明确范围，actual terminal realization 与 unrestricted AJT5 尚缺。 |
| [POINTWISE](ROUTE_SUMMARY_POINTWISE.md) | 67 | 67 | ACTIVE。有限 coverage 和所有 heights 的 two-prime exclusion 已有记录，原 every-n 命题仍 OPEN。 |

## 来源核对与 ledger disagreements

- 固定 ledger 的形状和行级链接由 seed validator 检查，结果为 0 errors、687 warnings。599 个是 digest quote warnings，88 个是 SPINE_CANDIDATE 对 SUPPORTING 的依赖 warnings。这是冻结基线。四份综述的 98 个引用 PR、100 个固定来源文件及 36 条实际使用的逐字引用另行核对，0 mismatches。范围和命令见 [REPLAY.md](REPLAY.md)。
- #2091 的 W3a `ACCEPT WITH CORRECTIONS` 来自 G1-owner 的 ledger notes，`verification` 字段为 `SELF_CHECK`。#2219 的 Wave 262 audit 来自其固定 head，ledger 同样记 `SELF_CHECK`。#2056、#2059 的 status 仍为 `SPINE_CANDIDATE`，其非空 `superseded_by` 决定在 frontier 之外。 [TRANSFER_DENSITY](ROUTE_SUMMARY_TRANSFER_DENSITY.md)
- #50 的旧单 parity class iff 受 #3729/#3732 的 scope correction 约束。#3735 的 `PROVED` 只用于来源所标的 $t=M$ 条件分类，独立复核待定。#165 的 raw G1 cap 894 与 #175 的 strict norm-gcd G1 cap 7858 各属自己的条件。保留 ledger 分类和源文的各自范围。 [LOCAL_POSITIVITY](ROUTE_SUMMARY_LOCAL_POSITIVITY.md) · [POINTWISE](ROUTE_SUMMARY_POINTWISE.md)
- **未核验与 UNKNOWN**。原始报告的个别附件、未采用的 ledger evidence、历史数学证明及数值 verifier 的完整重跑在此次核对范围之外。#3723 三个 CP-SAT controls 仍 UNKNOWN。#51 固定域 replay 的 2 与参考 47 差异沿用来源记录。 [TRANSFER_DENSITY](ROUTE_SUMMARY_TRANSFER_DENSITY.md) · [EARLY_PHASES](ROUTE_SUMMARY_EARLY_PHASES.md)

```text
=== TASK CARD ===
Task: K04b-G1
Result (one sentence): 交付四份固定来源的路线综述，列明精确分类、36 条原文引句、路线 frontier、当前缺口及 #2091/#2219 的不同地位。
Exact scope (which PRs or files, how many): 仅 analysis/consolidation/K04b-G1；4 份综述，608 条冻结 ledger 行，597 条 frontier；98 个引用 PR，100 个固定来源文件；README.md、REPLAY.md、SHA256SUMS。
Validator result (errors / warnings): 冻结 ledger 基线 0 / 687（599 digest quotes，88 SUPPORTING dependencies）；综述 36 条实际引用 0 mismatches。
Mismatches / failures / UNKNOWN items: #51 的 2/47 差异与 #3723 三个未决 CP-SAT controls 保留；#50 的 P1 逆向和 #3735 的全局推广仍有 GAP；未重跑历史 proofs/verifiers 或核验省略证据。
How to verify (one command): sed -n '/^```bash$/,/^```$/p' analysis/consolidation/K04b-G1/REPLAY.md | sed '1d;$d' | bash
Out-of-scope leads (at most 3 lines): none
=== END CARD ===
```
