# K02-P1 盲测复分类

在 `consolidation-seed` 的精确提交 `0edeb6280e93a646435948b27e6ac60c786fc49a` 上确认 HEAD 和工作树，核实没有 K01 或 K03 输出，再建立 `consolidation/K02-P1`。按指定顺序独立审阅 6 组，每组 18 个 PR。108 条记录的 seed 字段全部保留，统一写入 `pass: 2` 和 `K02-P1/codex-blind-2`。

使用冻结的 LEDGER_SPEC 和 route taxonomy。以实际数学结论和 native scope 判断 route、claim type 与 polarity。35 条的 route 与 seed 预分组不同。324 条证据逐条与冻结 head 的原始行比对。历史脚本和复验报告用于判断证据等级，这次验收运行的是 ledger validator。PR 内的双实现复验、root 回执或无对应 PR 编号的审计通常记为 `SELF_CHECK`。#197 的 `REFEREED` 使用 LEDGER_SPEC 明列的 #3737。

## 计数

| 字段 | 枚举值 | 数量 |
| --- | --- | ---: |
| status | SPINE_CANDIDATE | 2 |
| status | SUPPORTING | 100 |
| status | SUPERSEDED | 1 |
| status | INFRA | 5 |
| status | DUPLICATE / DRIFT / ABANDONED | 0 / 0 / 0 |
| claim_type | PROVED | 81 |
| claim_type | CONDITIONAL | 1 |
| claim_type | FINITE | 21 |
| claim_type | NONE | 5 |
| claim_type | UNKNOWN / OBSERVATIONAL / HEURISTIC | 0 / 0 / 0 |
| polarity | POSITIVE | 58 |
| polarity | NEGATIVE | 39 |
| polarity | NEUTRAL | 11 |

Verification 为 104 `SELF_CHECK`、1 `REFEREED`、3 `NONE`。Confidence 为 104 `HIGH`、4 `MEDIUM`、0 `LOW`。严格 validator 为 **108 行、0 errors、0 warnings**。数学原目标仍开放的情形记录在各行，`UNKNOWN` 计数按各 PR 本身的主结论统计。

## Spine candidates

- **#197 TRANSFER_DENSITY**。两个 native 底数组的实际 Gaussian correlation、复合阶尾部和对角项控制，支撑 #208 到 #212 的 transfer chain。
- **#3569 PELL_JR**。在 cofinal actual modulus tower 上，所有 hard shifts 的 odd inert witnesses 都必须由越来越大的阶与素数提供。固定 JR6 Hall panel 在整条尾链失效，三条 split shifts 在同一返回上仍可同步。

## 难例与裁决

| PR | 判定依据 |
| --- | --- |
| #24、#47、#56 | #24 的主结果是 C=1 七根 normal form 及有限原行模型中的必要条件，后续构造另有假设。#47 是 full-product rational norm 恒等式的 algebraic no-go。#56 排除完整 NO_BRIDGE palette 作为阻碍，记为 POSITIVE。 |
| #85、#187、#204 | #85 的双自由坐标 (2p) slice reduction 位于摘要截断之后。#187 的高斯下降像属于 RANK7，字面 cofactor 是否可表示仍开放。#204 证明指定 prime prefix 与 widened wing 的同一指数对回避，归 LOCAL_POSITIVITY。 |
| #238、#275、#319 | #238 与 #319 是真实整数的渐近结论，有限证书是定理输入。#319 沿用 #238 的选择器和其余预算。#275 排除 Pell function-field 恒等式，保留孤立实际整数点的问题。 |
| #353、#393、#466、#586 | #353 与 #466 主结果是明定父点集合的完整 census，记 NEUTRAL。#393 的数值结论限于两个模数和一个实际窗口。#586 主结果是单个字面父点的统一 cubic veto。 |
| #494、#514、#516、#649 | #494 限制 endpoint CRT certificate 的最小模数，归 NATIVE_MISC 与 NEGATIVE。#514 已证明 Boolean 尾部可求和，signed centered term 仍开放。#516 是两道门的有理族。#649 是 frozen Pell track 的扇区约化，奇偶反控处于更宽的 ambient 范围。 |
| #661、#708、#772、#820 | #661 的绝对值障碍限于两个实际符号相反的 blocks。#708 新复验 77 个 rank-zero 父点，依赖另有 213 个 rank-one 父点的账本。#772 为 direct Pell 参数恒等式障碍。#820 已证明 coprime quotient reduction，剩余 signed dispersion 开放。 |
| #903、#934、#977、#1022 | #903 的比较分母族和 #934 的四张 j9 charts 都有限且完整。#977 的 119 和 6000 各有明确 native scope。#1022 排除候选零权因子，记 POSITIVE，字面 (C) 未定。 |
| #1055、#1139、#1158、#1221 | #1055 的首极点排除保留原生系数盒与公共分母。#1139 只估删掉的真命中数。#1158 的 short-window covariance comparison 已证明，Boolean 数值推论仍需全窗输入。#1221 的主结果是 coprime CRT axes 的碰撞和匹配定理，另附三读反控。 |
| #1225、#1252、#1326、#1368 | #1225 的最小共同空层限于 11 个原角球。#1252 在同一 Pell 曲线上给出七项正构造与九项 fixed-formula 排除。#1326 的主归约有未普遍建立的 remainder depth 与 degree 假设，记 CONDITIONAL。#1368 的 factoring-to-lattice 判定以已知完整分解为输入。 |
| #1383、#1415、#1422、#1454 | #1383 给出一般 p-adic Smith law，归 PADIC_LIFTS。#1415 的 squarefree 运算只服务于五个 native cubic ratio 的平方门排除。#1422 的正下界为放宽后的 prime-plus-P3 计数。#1454 交付可复验 overlay 和断言，沿用已报数值，记 INFRA。 |
| #1492、#1497、#1520、#1561 | #1492 的因子等价涉及证书存在性，并给出从已供证书提取因子的算法。#1497 逐个余量排除指定 clock pairs 中的因子，记 POSITIVE。#1520 是与旧队列不交的新 cohort 的全切片渐近上界。#1561 压缩 HNF 证书并给出 (q=17) 局部数据，字面 HNF 仍缺。 |
| #1582、#1607、#1626、#1665 | #1582 的绝对数量下界适用于被否决的 normalized D 参数。#1607 的较小 onset 来自同证书算术，压缩 proxy 另有 (1/567) floor。#1626 的新一般降维与分母限制仍成立，PR body 报告 #1628 已否决修复商。#1665 的两种第六行排除均冻结减侧因子。 |
| #1674、#1749、#1762、#1794 | #1674 是固定 zero-bit 序列的 local-profile positivity 判据。#1749 只否决正 dyadic conductor 上的第四幂。#1762 的全深度 summable tail 限于两素数 conductor。#1794 的字面配对只是完整有限 census，真实因子来自独立对照。 |
| #1819、#1830、#1891、#1905 | #1819 自称无条件，独立审计仍待完成，取 MEDIUM。#1830 的 Siegel 障碍限于 fixed finite covers。#1891 的非本原停止界针对原 benchmark，解析审计待完成，取 MEDIUM。#1905 的 gcd 公式含全部 prime powers，二点对照不足以代替三点。 |
| #1941、#1944、#1981、#2011 | #1941 的 all-inert projection 比较先固定 panel 再取极限。#1944 的主结论是 genus-16 Kummer descent，附带 PARI count 的独立复验尚缺，取 MEDIUM。#1981 完整覆盖单锚点的有限高度。#2011 的 septic 原 signed word 是 algebraic 支持条件，有限局部筛只排除四个 outer roots 的模式。 |
| #2074、#2087、#2091、#2152 | #2074 的 balanced certificate 从 norm-(W) ideal 出发。#2087 的正 covariance floor 使未调整 pair benchmark 失败，主结论记 NEGATIVE。#2091 是带物理分母和固定参考模数的确切有效起点。#2152 的有限 exponent grid 由严格周期覆盖所有正指数。 |
| #2192、#2219、#2294、#2339 | #2192 是既有 persistence count 的 checker，发现 #2172 两个打印根错误并以 CRT 重建。#2219 记载旧 enclosure 精度问题与修正，(s=67) 没有过门。#2294 的 16/25 是固定 Frobenius class 内的比例。#2339 的两组实际整数坐标直接证明存在。 |
| #2341、#2354、#2410、#2472 | #2341 主结果是 GAP24 每窗卷积 minorant 反例。#2354 的同 (M) 对照反驳局部数据充分性，归 RANK7。#2410 的 safe caps 已证明，literal 列另用独立认证的 Q1 moment。#2472 取消 character 的公共因子并保留完整物理 gate。 |
| #2519、#2569、#2608、#2632 | #2519 固定 onset 和 full base，只改 prefix refund，root 独立审计尚待完成，取 MEDIUM。#2569 的 coverage 和 height 界只属 formal stock。#2608 的主证明在 PROOF.md，精确关闭两条命名分支。#2632 的 Lean iff 涉及 rational offset，integer upgrade 另属原题变体。 |
| #2646、#2693、#2732、#2742 | #2646 是较早 onset 和较宽 caps 的并存 tradeoff。#2693 的 literal controller 覆盖两块指定 ordinate class，whole-stock rank 开放。#2732 去掉 loglog 损失并给出正支持比例，其定理独立于已有更强上界。#2742 对 74 个 j=14 窗口作双路径全复验，有 69 个新排除。 |
| #2773、#2790、#2872、#2886 | #2773 的角体积分数不能作逐点 sign-orbit 比例。#2790 的完整 mod-60 结果在 PROOF.md，seed 的 ODD_INPUT.md 只是输入。#2872 是 class-8 内的两切口结果。#2886 是 q=22/23 的独立 audit，保持与全局例外率不同的分母。 |
| #3038、#3064、#3099、#3131 | #3038 排除 (j=9) 两个 signed keys，覆盖范围和深层结果分开。#3064 的 Lean gate 证明 valuation-two 的模平方等价，原 stock 仍属外部输入。#3099 是 macroscopic start average。#3131 最优化的是个别 row-event 数，记 NEUTRAL。 |
| #3190、#3248、#3271、#3285 | #3190 对一个公共 AP 作一次筛并保留 21 个 phase-specific omission records。#3248 精确压缩 native candidate catalog，记 POSITIVE。#3285 明言覆盖 #3271 的 owner-33 结论，以更强 prime floor 取代该专项排除。 |
| #3309、#3319、#3341、#3376 | #3309 形式化通用有序 partner 狭区间。#3319 的全尺度障碍是对逐 cell 居中后取绝对值。#3341 只处理给定 quartic map 的 function field。#3376 独立核查已有 dyadic selector handoff 和 adverse lift，记 INFRA。 |
| #3395、#3398、#3509、#3514 | #3395 交付完整 conductor 的 raw transport。#3398 证明实际正 Boolean witnesses 的原 Brun 权严格为负，记 NEGATIVE。#3509 在 ramified 3-adic place 否决指定 pullback 的函数域范数。#3514 虽有 index 命名，主结果为新 entry-clock 界。 |
| #3520、#3521、#3536、#3537 | #3520 为任意固定 (K) 的 eventual periodicity。#3521 对 (K=2) 得全高度排除，记 POSITIVE。#3536 保持同一个 full return 与旧 valuations 后把 JR4 归约到 JR3。#3537 排除指定 coefficient lattice，保留 wider SourceCoverage 问题。 |
| #3569、#3599、#3633、#3661、#3714、#3728 | #3569 同步 split rows 并证明 fixed-panel 的 hard-row barrier。#3599 组合已 formalize 的 slices，完成 split-label 判定。#3633 的额外几何命中与唯一 fixed-U 回返分开。#3661 主结论限 endpoint-paired absolute Gram。#3714 的无穷族为 genuine ambient primes 的指定 order-53 类。#3728 是 LOCAL_POSITIVITY 的 referee card，记录旧 ACP packet L4 的系数省略与 N1a 的独立证明。 |

## Route proposals 与替代关系

本组 `OTHER` 为 0，无 route proposal。

- **已记录 #3285 supersedes #3271**。#3285 的原文列出 #3255、#3268、#3271、#3275、#3280 的特定 owner-33 pair exclusions。其余四个 PR 仅记录可能的子结论替代，#3255 同时提供精确 reduced stock。
- **#1383 may supersede #1379 的中间次数结论**。正文称 extension，body 说明同域 consolidation。核对两者完整范围后再判断整条替代。
- **#2410 may supersede #2091 的数值 cap**。#2410 的 (s=64) safe cap 在更早 onset 严格更小。#2410 同时改进 #2219 的 (s=68) 数值点，#2219 的 (s=69) cap 仍较紧。各证明链保留各自的 inputs。#3521 只强化 #3520 的 (K=2) 子结论。

```text
=== TASK CARD ===
Task: K02-P1 blind second classification
Result (one sentence): Classified all 108 assigned PRs from consolidation-seed with 324 verbatim historical citations.
Exact scope (which PRs or files, how many): P1 only, 108 PRs and four files under analysis/consolidation/K02-P1/.
Validator result (errors / warnings): 0 / 0, strict, 108 rows.
Mismatches / failures / UNKNOWN items: 0 missing rows, 0 UNKNOWN claim types, and 35 route changes relative to the heuristic seed.
How to verify (one command): awk '/^```/{n++;next} n==1' analysis/consolidation/K02-P1/REPLAY.md | bash
Out-of-scope leads (at most 3 lines): Check the possible scoped supersessions listed above when consolidating.
=== END CARD ===
```
