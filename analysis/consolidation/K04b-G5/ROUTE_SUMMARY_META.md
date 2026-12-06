# META · 索引、审稿、状态与研究稿

## 1. 路线

META 主要保存研究产物的固定来源、有限复核范围、稿件和审稿裁决。早期由 Phase I–K2 pointwise 资产和缺失 lemma 的整理开始，后续扩展成按 waves 区分 source、dependencies 和 replay 的索引。[PR #42][p42] [PR #787][p787]

Wave 3 的裁决覆盖 A2、transfer、C21、R(146) 与 ACP 局部 reductions，并分别标出假设、有限复核和仍开放的问题。[PR #3729][p3729] [PR #3730][p3730] [PR #3731][p3731] [PR #3732][p3732]

Triage 记录 Wave 3 的 STOP，W manuscript 汇总 density theorem 的条件链。之后的独立 AI referee 复查部分证明和预算。[PR #3733][p3733] [PR #3734][p3734] [PR #3737][p3737]

## 2. 时间线与计数

共 **124** 个 PR。首号 [PR #42][p42]（`2026-09-14T03:12:52Z`），末号 [PR #3737][p3737]（`2026-12-05T10:09:07Z`）。时间按 ledger 的 UTC `created_at`。

| Ledger 字段 | 枚举与计数 |
| --- | --- |
| `status` | `INFRA` 124 |
| `claim_type` | `NONE` 124 |
| `polarity` | `NEUTRAL` 124 |
| `verification` | `NONE` 23，`SELF_CHECK` 101 |

表中未列出的枚举计数为 0。[冻结 ledger][ledger]

## 3. 代表性记录

本路线的 `claim_type` 均为 `NONE`。以下记录的是稿件、审稿或索引所保存的结果及其证据边界。[冻结 ledger][ledger]

- **NONE · `SELF_CHECK`**。Pointwise 的 Phase I–K2 集成整理 canonical proofs 与有限 gate `3920`，明确 `ML-K2` 尚缺。原文 `UNPROVED ML-K2, no successor authorization.` [PR #42][p42]
- **NONE · `SELF_CHECK`**。按固定 citation graph 的 textual / Git ancestry 规则，三个 closure 的大小为 `6 / 3,713 / 3,713`。共享祖先足以产生引用边，两个巨大 closure 的最小证明依赖集仍未知。原文 `B 和 C 的最小证明依赖集仍为 **UNKNOWN**` [PR #3721][p3721]
- **NONE · `SELF_CHECK`**。Same-coset N1a 审稿针对固定 theorem 和归属，在 `M` 分别整除两个原始 periods 的共同 first-level plane 审查 transport；记录零目标与更广 glue 的限制。原文 `The line budget in §5.3 applies to a single common plane only.` [PR #3728][p3728]
- **NONE · `SELF_CHECK`**。A2 referee 在修正 smooth-order 引用后接受 `POS ⇔ LP`，并追踪固定 odd-prime outputs 的 sibling-compatibility gap。原文 `Whether LP holds for the native bases` [PR #3729][p3729]
- **NONE · `SELF_CHECK`**。Transfer referee 接受 V 和 `#197 → #208 → #212`，记录两处修复；`664964/10^9` 是每个固定 mod-216 cell 及总体上的 real `(X,2X]` limsup cap，数值输入来自 #166。V 的 integer closed window 另列。原文 `ACCEPT WITH TWO WRITTEN REPAIRS.` [PR #3730][p3730]
- **NONE · `SELF_CHECK`**。C21 / R(146) referee 接受 H1/H2 与 typed restoration，报告重建的 含 5,709 个不同 prime factors 的 catalogue 及 9,204 条 budget checks；genuine zero 需至少 147 个不同的 joint-nonregular inert squared primes。原文 `PR 原标 **CONDITIONAL on (H1)/(H2) + FINITE COMPUTATION**` [PR #3731][p3731]
- **NONE · `SELF_CHECK`**。ACP referee 接受 L1–L4、P1 正向及 pretend model 中 same-alpha 两 class 共享 targets 的充分条件。原底数的一 class converse 仍未证。原文 `原底数 \(3,5\) 的普通单 class converse 为 UNJUSTIFIED` [PR #3732][p3732]
- **NONE · `NONE`**。Wave 3 triage 的 STOP 范围为零额外轮次，global ACP 保持 undecided。原文 `A303656: UNRESOLVED. Global ACP: UNDECIDED. Triage: STOP, zero extra rounds.` [PR #3733][p3733]
- **NONE · `SELF_CHECK`**。W manuscript 在原底数 3、5 的 `p>3` joint-nonregular inert primes 至多 146 的假设下，经 typed R(146)、A2、V 与 dyadic halving 得到 exceptional natural density zero。原文 `If $\#\W\le146$, the natural density of $\E$ is zero.` [PR #3734][p3734]
- **NONE · `SELF_CHECK`**。外部 AI referee 报告逐行检查 A2 和 transfer，独立复算 `4×2301` 条 pure-model budgets 与 catalogue，一般 R(146) 的 H1/H2 保留为上游输入。原文 `全部 4×2301 个 budgets 用独立代码复现` [PR #3737][p3737]

## 4. 否定结果与障碍

- Citation reachability 会被共同 Git ancestors 放大；closure 大小无法当作最小 proof dependency set。[PR #3721][p3721]
- 原生单 class covering 的逆向仍缺共同 sibling lifts 和共享 3-primary phase。接受的是 P1 正向与有明示条件的逆向。[PR #3729][p3729] [PR #3732][p3732]
- A2 的等价、有限预算乃至 unconditional upper limsup 皆保留各自量词。原生 LP、(N) 和 reverse transfer 仍开放；Wave 3 STOP 也保留未证的素数总数假设。[PR #3729][p3729] [PR #3732][p3732] [PR #3733][p3733] [PR #3737][p3737]

## 5. Frontier

数学 frontier 为空。最近的实际交接材料是有限范围的独立审稿、Wave 3 STOP、条件性 density 研究稿和外部 AI referee record。[PR #3732][p3732] [PR #3733][p3733] [PR #3734][p3734] [PR #3737][p3737]

Ledger frontier 共 **0** 项。下列编号仅用于复核集合成员，逐项证据核对限于本页链接的 PR。[冻结 ledger][ledger]

```text
```

## 6. 与核心障碍的关系

- **LP / joint-nonregular primes**。A2 给 `POS ⇔ LP`。Pure `R(146)` 的 covering 阈值 147 计 fibres，可选 regular primes；genuine finite zero 的 147 计不同的 joint-nonregular inert primes `p>3` 且 `p²∣q`。W 稿把 `#W≤146` 用作假设；该上界仍未证。[PR #3729][p3729] [PR #3731][p3731] [PR #3734][p3734] [PR #3737][p3737]
- **(N) / Proposition H**。审稿确认 `(N)⇒LP`，原生 converse 仍待解决。W 稿 Proposition H 说明 inert primes `7` 至 `473899` 的 19,789-prime pool 上，逐 prime 最大 fibre 质量求和证书失效，uniform residue weights 给出 fractional covering。Integral ACP 仍需每个 prime 一个固定 target。[PR #3732][p3732] [PR #3734，Proposition H][h3734]
- **Pointwise every-n**。Phase I–K2 整理留下 `ML-K2`；W 稿的条件性结论只管 natural density，triage 仍标记 conjecture unresolved。[PR #42][p42] [PR #3733][p3733] [PR #3734][p3734]

## 7. 路线状态

**`ACTIVE`**。索引与 referee evidence 有后续记录，包括 STOP 后提交的 manuscript 与外部 AI referee。`CLOSED-BY-DECISION` 对应 #3733 所记录的 Wave 3 triage 范围。[PR #787][p787] [PR #3733][p3733] [PR #3734][p3734] [PR #3737][p3737]

## 8. 建议处置

- **Spine**。本路线的 rows 均为 `INFRA`。建议把数学主张的权威指回 producer proofs，引用 META 保存复核、修正和适用范围。[PR #3730][p3730] [PR #3731][p3731] [PR #3732][p3732]
- **保留**。保留 Wave 3 审稿、STOP、W 稿与外部 AI referee，各自带上引用的固定 source 和实际 replay scope。[PR #3728][p3728] [PR #3729][p3729] [PR #3730][p3730] [PR #3731][p3731] [PR #3732][p3732] [PR #3733][p3733] [PR #3734][p3734] [PR #3737][p3737]
- **归档候选**。把历史索引和 ancestry closure 记录留作 provenance，尤其保留 closure 与 proof dependencies 的差别。[PR #787][p787] [PR #3721][p3721]

## Ledger disagreements

此次引用的行未发现需另列的分类分歧。#3734 的 `INFRA/NONE` 归类描述 manuscript 的整合作用，其文本明写的 density theorem 受 `#W≤146` 约束。#3737 的 `SELF_CHECK` 是针对 referee 包的字段；其中所述独立复算是上游 budgets 的历史证据。[PR #3734][p3734] [PR #3737][p3737]

[ledger]: https://github.com/Samsen879/a303656/blob/0d2986aa7aeba37d9f40a87f31aae860998838cc/analysis/consolidation/K03c/ledger.jsonl
[p42]: https://github.com/Samsen879/a303656/blob/d01498ecef9fa9641280cdd287e4c1d19714c70e/analysis/direct_original_problem_phase_i_k2/README.md#L13
[p787]: https://github.com/Samsen879/a303656/blob/92cbc829fb5eb88adaf74e267c6c582bba410749/analysis/research-index/README.md#L3
[p3721]: https://github.com/Samsen879/a303656/blob/8835dc0185a89bf8a785bf35e87a4b73c2b27ce7/analysis/wave3/X1/README.md#L3
[p3728]: https://github.com/Samsen879/a303656/blob/2e06e5c57bebe50bf911c9de83e01bdb0294f0bb/analysis/wave3/REF-N1a/report.md#L4
[p3729]: https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/card.md#L3
[p3730]: https://github.com/Samsen879/a303656/blob/fa27c5442f05935568fc614fd261ce3909920646/analysis/wave3/R1/card.md#L3
[p3731]: https://github.com/Samsen879/a303656/blob/d7100501ad1a6bce88999055966fcb2d01354c4d/analysis/wave3/R3/card.md#L14
[p3732]: https://github.com/Samsen879/a303656/blob/4641caa8b62bd9abf8da5a14e8c7c31fcf3c8520/analysis/wave3/R4/card.md#L5
[p3733]: https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md#L3
[p3734]: https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-Wave3.tex#L119
[p3737]: https://github.com/Samsen879/a303656/blob/7170b250758533c927ee6398175cf64c4c626361/analysis/claude_referee_2026_12_05/README.md#L12
[h3734]: https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-Wave3.tex#L431
