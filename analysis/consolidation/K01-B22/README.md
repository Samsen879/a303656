# K01-B22 · Gap-24 台账 pass 1

按冻结清单 `B22` 的 PR 顺序逐条录入，共 70 条，范围从 #2303 到 #3362。核对 PR body 和主文档，并在摘录不足时读取冻结 head 的原文。台账保留全部 seed 字段，收录 184 条逐字证据。引用来自 70 个已核对的冻结 PR head。seed commit 为 `0edeb6280e93a646435948b27e6ac60c786fc49a`。

| 字段 | 分类 | 条数 |
| --- | --- | ---: |
| status | SUPPORTING | 64 |
| status | SPINE_CANDIDATE | 3 |
| status | INFRA | 3 |
| status | SUPERSEDED / DUPLICATE / DRIFT / ABANDONED | 各 0 |
| claim_type | PROVED | 66 |
| claim_type | CONDITIONAL | 1 |
| claim_type | NONE | 3 |
| claim_type | FINITE / OBSERVATIONAL / HEURISTIC / UNKNOWN | 各 0 |
| polarity | POSITIVE | 56 |
| polarity | NEGATIVE | 11 |
| polarity | NEUTRAL | 3 |

`GAP24` 有 67 条，`META` 有 3 条。历史数学 PR 的有限 controls 记录为 `SELF_CHECK`，有独立 audit PR 的结果按 `INDEPENDENT_REPLAY` 记录。本批这两类分别有 67 条和 3 条。历史 checker 的命令用于追溯证据，本批实际运行的是冻结 ledger validator。

## SPINE_CANDIDATE

- #3066 通过完整周期的有符号消去，覆盖 balanced bulk split-semiprime block 的全部非零频率，且支持任意裁剪及分频率符号估计。后续 unequal-scale envelope 使用这一方法。
- #3251 对 macroscopic one-bottom complement 的绝对 residual covariance 给出 ((2-o(1))\mu^2) 下界，排除了用全项绝对值达到既定 signed residual budget 的做法。
- #3355 在原宽度 (H=CX^{2/3}) 下给出本批最短的 favorable-start gap。每个 admissible interval 内有固定正比例的起点同时满足 residue-zero 比较和实际 distinct Boolean 下界。

## 给 K03 的跨批替代线索

#3106 may supersede #3102 — 冻结 seed 的 #3106 元数据将同一 signed start-mean 的区间指数标为 (17/20)，小于 #3102 的 (229/256)。请结合 #3106 原文核对分母族和 proof reuse 后裁定。#3111 的 audit 只覆盖历史 #3102 范围。

#3006 的 fixed-base 扩展沿用 #3000 的 packet 框架，故保留依赖。批内 #3049、#3172、#3339 和 #3355 也保留其沿用的证明或估计。其中 #3355 明确使用 #3352 的 distinct-value moment。

## route_proposal

无。三份独立 audit 为 `META`，其余条目均归 `GAP24`。

## 边界判断与证据问题

- #2303 的中心化恒等式是精确的。归一化 far-prime 估计依赖第一矩下界，故标 `CONDITIONAL`。单侧 centered first-power insertion 仍未解决。#2308 的 sharp diagonal 结论只覆盖所述 abstract contraction，实际 radial pairing 仍待估计。
- #2468 的历史路径带有 Q4，主定理直接处理原始 gap-24 Boolean pair correction，故归 `GAP24`。growing panel 的统一下界是另一项开放输入。
- #2986 与 #2989 的整数模式有交集。前者的负向结论针对分行、分除数的 adverse-part charge，后者控制实际有符号和。
- #3015 与 #3029 给出的特定 power-smoothing 频带，在 (B=H/\log\log X) 时会落在截断范围之外。#3023 同时包含 turning 和 bulk。#3026 的更大分母族只覆盖 turning。#3032、#3034 和 #3039 是同一 band 的三种 survivor projection，后续频带结论仍使用它们。
- #3071 的 reciprocal-mass 条件用于推出 little-o corollary，其 envelope 定理覆盖所述全部分母集合。#3076 的 joint two-sided bound 和 #3071 的分符号、裁剪区间结论适用范围不同。
- #3099、#3102 分别记录 macroscopic 均值与均方、较短区间 signed mean。#3103、#3111、#3123 在 seed 中无 `main_doc`，已从对应冻结 head 查阅 `AUDIT.txt`。三者归 `INFRA`，分别给 #3099、#3102、#3118 提供独立 replay。
- #3118 的 absolute comparison 保留 denominator labels。#3121 的 (5/11) 是特定 native 子包的剩余比例，#3127 则把 capped base 和全部 hit/miss 标签纳入 regrouping。#3132 的第一矩比值是 native 定理，flat/pulsed 构造只用于说明现有计数无法决定完整 overlap correction 的符号。
- #3138 的 (9/112) 归一化方差界只在其较宽窗口成立。#3145、#3150 与 #3155 逐步处理 critical sector 的若干子块。#3155 冻结主文档将 covariance 的 (b) 范围明确收紧为 `beta/2 < b < beta`。部分后续 PR 指向澄清前的 ancestor。#3172 引用的 #3166 ancestor 与冻结 head 的主证明文件一致。
- #3162 同时给出 rounding 子项界和 native near-resonance。#3193 的结论适用于单一短 offset slice，#3198 的历史 scratch 链接对应 #3185 的 separated dyadic construction。#3198 和 #3225 的失败结论分别针对指定子包及 exact-gcd coherent runs。
- #3207 的正主项要求 common atom。#3213 的 little-o cancellation 属于 cuts 分离且 quotient holes inactive 的 no-hit 子族。#3219 研究 crossed active holes 并给出 adverse 主项。#3232 的混合 period 误差是聚合误差。#3237 在另一个 alternating family 获得 exact-class saving，完整 covariance 仍开放。
- #3246 原文部分依赖使用历史相对路径，按冻结证据中的 first-mass 结果等识别。该 PR 只移除 fixed-center bands 与特定 double-hit rows。#3251 的 (215/112) 是 sharp overlap 的目标阈值，(103/112) 是对应 signed residual 阈值。
- #3256 的角度属于真实 represented vectors。#3263 的短尺度属于 primitive direction。#3267 的 Gaussian content 修正有独立的有限反例，三个计数结果均侧重各自的 overlap 子区间。
- #3273 的完整 CRT cell 有 exact signed cancellation。#3278 证明几何 snapping 后仍有 interior total variation 障碍。#3282 的 rank-one 例子是有限算子诊断，native 结论针对 bounded-cost additive tests。
- #3288 估计 independent-start 项所需的 signed mean。#3290 的 second-prime 例外集合可能包含指定 Legendre character。#3306 兼有 growing panel 的正向结论和 singleton-ray 的负向障碍。#3312 通过跨越旧 rays 扩大受控子区间。
- #3332 的下界针对 packet-origin 平均后的 positive square。#3339 标题虽为 audit，正文给出 full private pivot pool 的新增定理，故标 `PROVED`。#3346 将这一估计延伸到有低成本 separated decomposition 的 dense score masks。
- #3352 和 #3355 的正向结论均量化各原相位内的有利起点。两者的 distinct Boolean bound 和原始 every-start 目标有不同量词。#3362 处理 (H)-long start average 的两座移动 tents，其 Parseval 下界作用于 absolute horizontal-max completion budget。全体起点的 Boolean 下界仍开放。

````text
=== TASK CARD ===
Task: K01-B22 — ledger pass 1
Result (one sentence): 完成 B22 全部 70 条 evidence-backed 分类，标出 3 条 SPINE_CANDIDATE。
Exact scope (which PRs or files, how many): 冻结 B22 清单 #2303–#3362 中的 70 个 PR，共四个批次文件。
Validator result (errors / warnings): 0 / 0
Mismatches / failures / UNKNOWN items: 无缺行或 UNKNOWN。#3155 的历史范围差异和 #3198 的历史链接见正文。
How to verify (one command): bash -e -o pipefail <(sed -n '/^```sh$/,/^```$/p' analysis/consolidation/K01-B22/REPLAY.md | sed '1d;$d')
Out-of-scope leads (at most 3 lines): #3106 / #3102 替代关系留给 K03。
=== END CARD ===
````
