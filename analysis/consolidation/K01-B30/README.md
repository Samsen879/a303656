# K01-B30 台账第一遍

按冻结 seed `0edeb6280e93a646435948b27e6ac60c786fc49a` 的 B30 顺序逐条核读 63 个历史 PR。`rows.jsonl` 保留全部 seed 字段，收录 168 条逐字证据。其中 58 条需要从 27 个冻结 PR head 读取，复验步骤见 [REPLAY.md](REPLAY.md)。

| 字段 | 精确计数 |
| --- | --- |
| `status` | `SUPPORTING` 57、`SPINE_CANDIDATE` 1、`SUPERSEDED` 1、`INFRA` 4、`DUPLICATE` 0、`DRIFT` 0、`ABANDONED` 0 |
| `claim_type` | `PROVED` 49、`CONDITIONAL` 4、`FINITE` 6、`NONE` 4、`OBSERVATIONAL` 0、`HEURISTIC` 0、`UNKNOWN` 0 |
| `polarity` | `POSITIVE` 46、`NEGATIVE` 11、`NEUTRAL` 6 |
| `route` | `CLASS8_Q4` 59、`META` 4、`OTHER` 0 |
| `verification` | `SELF_CHECK` 52、`INDEPENDENT_REPLAY` 4、`NONE` 7、`REFEREED` 0 |

## SPINE_CANDIDATE

- #2981 同一个 marked collision fibre 的双侧 capacities 把两条原始整数 cuts 的 joint onset 提前到 `X ≥ 2^4096`，并保留 class 8 内严格超过 86.89629375% 的 support floor。#2976 提供已证的 signed comparator，#2972 提供较后区间的 bridge 与更高 floor，#2985 独立复跑。

## Supersession 与 route proposals

- 批内 #2475 将 #2472 的 `5/8` character identity 完整推广到任意 rational angle，且独立给出同一 identity 的推导。`SUPERSEDED` 针对该 identity，#2472 的大 shared-factor finite stress controls 仍有记录价值。
- #2967 may supersede #2962，仅指作为 higher signed-prefix charge 的独立数值上界。#2967 仍使用 #2962 的输入，因此台账保留 dependency，K03 可结合原 PR 的其余结果判断。
- 本批无 `route_proposal`。#2886、#2978、#2983、#2985 是 audit 或 index，归入 `META`。

## 边界判定与证据问题

- #2414、#2434、#2595、#2603 分别给出 grouped negative variation、逐项 Weil 预算、endpoint Fourier norm、unsigned RMS 的下界。它们限制相应估计方法，均记 `NEGATIVE`。#2629 的量级限定在单独 cells。#2636 的大 Gram 来自实际 endpoint weights，未纳入 arithmetic traces。#2652 的绝对尾部反例是主结果，窄 signed stripe 作为次结果保留。
- #2422 的共同微移需对共同高度平移取均值，末端三角值示例是数值演示。#2423 的 turning 和 bulk 预算使用不同 divisor costs。#2430 修正了 radius 与 depth 的混用，已证带宽也只达到较弱的节省。
- #2448 的 fixed-divisor RMS 与 long-lag 子估计范围独立。#2450 在 physical matrices 上重新合成 Brun 权重，证明使用壳层计数，保留两条为 `SUPPORTING`。#2461 的两类节省适用于互斥频带。#2467 扩展 reciprocal completion，仍要求 `(a,L)=1`。#2483 的 dense ratio complement 尚待估计。
- #2495、#2500 的 digest 选中了旧 README。新结果分别在 `annex/BOUNDS.md` 和 `zero-mode/SEALED.md`，一个去掉 off-`Lℤ` 的 auxiliary zero mode，另一个精确扣除 `h'=Lk` 的 near/complement zero term。#2495 的 coherent packet 只作为次要反控。#2510 的平方可加性使用四层可变角标签，不能直接套用到固定斜率整条进程。
- #2523、#2534 的 exact local zeros 减少要估的物理项，记 `POSITIVE`。#2523 要求 complete difference-frequency fibre，#2534 的独立 projection subtractions 仍在。#2531 首段记录全模目标待证，后段证明了中心 gcd-29 项的原预算。#2546 使用该中心估计补齐余频段，保留依赖关系。
- #2536 的 abstract projector 需要 compatible inertia matrices 与 geometric semisimplicity。原始共同 fibre 的 rank 未给出。#2551、#2557、#2568 的有限证据分别否定 two-source truncation、逐标签 quadratic Frobenius triviality、只按 radial degree 做排除，均记 `NEGATIVE`。#2551 的全局 rank test 没有执行。#2576 的 torsion-free group 已有算术证明，native nearby-cycle identification 仍缺。
- #2561 的高 tag frequency gluing 依赖先固定的 leg rectangles。#2567、#2570、#2574 分别覆盖 smooth × smooth、hard × smooth、较窄的 hard × hard 内带。#2581 的 bounded-cofactor period 与 #2587 的 coprime long period 是不同子族。#2592 保留 #2587 的 Fourier completion 输入并覆盖所有 translated gcd，natural width 仍未付清。
- #2592、#2595、#2603、#2618、#2629、#2636、#2652 的 digest 选中了复用的旧文档。分别在对应冻结 head 的 `SHARED-COMPLETION.md`、`NATURAL-TAG.md`、`LOCAL-TRACE.md`、`RESONANT-CELL.md`、`ORDER-ZERO.md`、`TRANSPORT.md`、`HIGH-MASK.md` 核对新结论。#2615 和 #2618 的 exact subtractions 与 far-interior bound 是主结果，存活的单个 packet 或 cell 不控制总体。#2622 处理一阶与二阶，保留零阶独立预算。
- #2589 的 first-trace valuations 和 #2708 的 finite-excised coefficient residues 是无方向的有限算术结果，记 `NEUTRAL`。#2708 的 Frobenius trace 解释需要 origin 与 double-collision 输入，infinity correction 仍待计算。#2604 在明确的 symmetric-six origin factor 排除两个 signed roots，记 `POSITIVE`，原始 compact fibre 的 injection 未建立。#2648 的 native precision obstruction 依赖有限 excision 与 weight hypotheses，rank-six control 无法决定 native signed roots。#2739 的 invariant-trace normalization 依赖 parabolic direct image，characteristic-two 的广义 eigenspace 反例单列在原文。
- #2654、#2659、#2662、#2667 的 native checker 在各自冻结 head 缺少名为 `q4-high-mask-increment` 的 sibling fixture。#2652 的 packet 在 `q4-native-high-mask-stripe`，台账记录原命令、所需 sibling 和各 theorem 的适用范围。#2696、#2703、#2712 的公开 local-only 命令与 full native replay 的依赖范围各异。#2703 的 profile 假设和 #2696 的算术输入继续有效。#2712 只覆盖指定 fixed-shift stripe 与 stated conductor regime，positive gcd majorant 的反例是次结果。
- #2886 对 #2880 只做 metadata readback，记录 #2878/#2881 的 `PROOF.md` 表述差异及回放回执一致。#2967、#2972、#2976、#2981 的新数值来自定向有限 ledger，结合各自的 block 论证与 pinned bridge 得到对所有注明范围的实数 `X` 的定理，记 `PROVED`。#2972 的 87.63765077% 适用于每个 cut 自己的 bit-length block，tail-only 反例针对旧 prefix。#2976 比较式从 `2^4096` 起成立，joint support 从 `2^6144` 起成立。#2981 在更早 floor 补上 direct support，继续使用旧 signed comparator。#2978、#2983、#2985 的原文记录独立复跑，均记 `NEUTRAL`。

~~~text
=== TASK CARD ===
Task: K01-B30
Result (one sentence): 完成 B30 的 63 行逐证据分类，#2981 为本批唯一的 SPINE_CANDIDATE。
Exact scope (which PRs or files, how many): 冻结 batches.json 的 B30 全部 63 个 PR，仅 analysis/consolidation/K01-B30/ 下四件产物。
Validator result (errors / warnings): 0 / 0
Mismatches / failures / UNKNOWN items: 无缺行或 UNKNOWN，冻结 head 的旧摘要、sibling fixture 缺失及定理范围差异见上文。
How to verify (one command): bash <(sed -n '/^`bash$/,/^```$/p' analysis/consolidation/K01-B30/REPLAY.md | sed '1d;$d')
Out-of-scope leads (at most 3 lines): #2967 may supersede #2962 的独立 higher signed-prefix charge，保留原依赖供 K03 核对。
=== END CARD ===
~~~
