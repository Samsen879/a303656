# K02-P2 盲审第二遍

从 `consolidation-seed` 的 `0edeb6280e93a646435948b27e6ac60c786fc49a` 建立分支。启动核对确认 checkout 没有 K01 或 K03 产物。按指定次序以每组 18 个 PR 完成六组分类，保留全部 seed 字段，逐字核对 353 条证据与 frozen `head_sha` 的原文件。分类记录为 `pass=2`、`classified_by=K02-P2/codex`。

## 计数

| 字段 | 值 | 行数 |
|---|---|---:|
| status | SUPPORTING | 102 |
| status | SPINE_CANDIDATE | 3 |
| status | INFRA | 3 |
| status | SUPERSEDED / DUPLICATE / DRIFT / ABANDONED | 各 0 |
| claim_type | PROVED | 83 |
| claim_type | FINITE | 21 |
| claim_type | CONDITIONAL | 1 |
| claim_type | NONE | 3 |
| claim_type | OBSERVATIONAL / HEURISTIC / UNKNOWN | 各 0 |
| polarity | POSITIVE | 57 |
| polarity | NEGATIVE | 40 |
| polarity | NEUTRAL | 11 |

## Spine candidates

- #1529 完成 216 格全部物理地址的精确三行 aggregate。#2056 的 mod-43 refund 直接需要这份 baseline。
- #2056 给出严格的实际整数渐近 ceiling，整体低于 224.201827084073 ppm。误差转移和冻结 baseline 是 load-bearing 输入。
- #2213 给出两条原 Gap-24 phase 上逐窗的正阶下界，覆盖每个固定 `5/6 < θ ≤ 1`。#3355 的 critical-width favorable start 定理可同时保留。

## 边界判定

| PR | 判定依据 |
|---|---|
| #9、#38、#45 | #9 的 archive 含 abstract inverse 定理的完整证明，arithmetic realization 仍开放。#38 的 admitted exactly-seven theorem 和 formal countermodel 各有自己的 domain，主结果限制 replacement route。#45 的 audit 同时交付并核验 restricted recursion 的完整 no-go proof。 |
| #108、#143 | #108 的两支有 full formal lift 和 polynomial jet，单项分支有独立排除，完整 cubic 尚开放。#143 的 Chebotarev density 以所有 rational primes 为分母，zero test 固定 3/5 phase。 |
| #206、#241 | #206 证明 native band law，并给出尚待兑现的 signed-indicator criterion。#241 的 lower floor 限于兼容 square-sum 的 CRT main term。 |
| #246、#290、#326 | #246 的 51-row 限制只属于 additive menu。#290 排除整数或倒整数比例的构造，一般有理比例仍开放。#326 的精确尾改进用已有 actual-integer transfer，结论是 limsup。 |
| #373、#406、#488 | #373 的完整有限范围是 22 个字面 parents。#406 的 veto 覆盖指定距离 squareclasses 的任意尺度，2117 通过的只是有限 panel。#488 的两个 moving cutoffs 比较的是完整 normalized inert profiles。 |
| #503、#515、#522、#539、#545 | #503 的下界针对 deterministic certificate modulus。#515 的 opposite section 需要换号。#522 的全高度否决限于非零 rational doubles。#539 证明 charts 和 exact disk test，literal C 仍为 UNKNOWN。#545 的负项只来自指定两轴异值对，全方差待定。 |
| #623、#662、#665 | #623 的系数恒等式证明整个 X8,s9 head 从第十层起灭绝，复验支撑恒等式。#662 的 physical depth 和 effective depth 给出不同指数。#665 的 signed refund 属于选定块，完整 Boolean 上界仍待支付。 |
| #795、#812、#822、#969 | #795 用有限 period sieve 覆盖整个 numerator class 的全部 indices。#812 的 Smith replay 需要 explicit-modulus dots，只涉及三个球。#822 的两边估计逐 box 成立。#969 覆盖一个固定 K9(1) key 的第十四层。 |
| #983、#1064、#1069 | #983 的 mod-23 veto 作用于两个原始差式共享的方向。#1064 证明 exact lattice test，两个有限截面依赖额外 3-adic 和 7-adic 条件。#1069 排除三重实极点，其他 cubic strata 仍开放。 |
| #1168、#1192、#1246 | #1168 改进 terminal Gaussian 的正阈值。#1192 处理任意稀疏 coupled exponent set，但只限固定 rational formula。#1246 的 positive survival 属于选出的无限 Haar panel。 |
| #1273、#1330、#1339、#1345、#1391 | #1273 的 Lucas veto 属于 +4 子进程，+8 得到 split factor。#1330 的 dihedral root law 针对 standalone gate。#1339 的 square-sign obstruction 只覆盖声明的两类 cubic。#1345 只控制实际低侧指定 remainder 与正检验函数的 cross。#1391 的 p-adic optimal design 是数学结果。 |
| #1400、#1475、#1500、#1526 | #1400 得到 literal +25 的等价平方问题，整数结果待定。#1475 压缩局部 kernel，修正最长边的旧命中数 80→84。#1500 排除 anchored power charts，literal C 仍为 UNKNOWN。#1526 的最小秩公式无附加猜想，两个 native 行的定值使用其可表示性。 |
| #1529、#1573、#1584、#1629、#1630 | #1529 的 replacement aggregate 与旧 queue deduction 不叠加。#1573 的 Frobenius parity 成立，signed-root class 无法决定 Gaussian prime character。#1584 两侧只计 Gaussian-supported local passes。#1629 改善 finite onset。#1630 的 Gauss gate 读取整段多项式纤维。 |
| #1684、#1686、#1745、#1765 | #1684 证明 a.e. zero 等价于有限灭绝，真实灭绝历史是否存在仍开放。#1686 排除八次代表，保留 Q2 原像和高次问题，paired norm 使用正确的奇数负号。#1745 给出精确单 gate 算法。#1765 控制 fixed CRT spectrum 的全部导子，moving first moment 仍待证明。 |
| #1776、#1802、#1838、#1858、#1897 | #1776 的 bit count 位于整除之前。#1802 的 graph cycles 对字面 C 只产生平凡 gcd，C/T 仍开放。#1838 给出存在性的严格 decrement，independent analytic review 待完成。#1858 纠正私下收到的抄录，公开 #1854 checker 可复验。#1897 的 restriction theorem 针对 congruence-avoiding majorants，proof review 待完成。 |
| #1919、#2003、#2028、#2056、#2078 | #1919 的单位轨道双射已有证明，independent audit 待完成。#2003 的 checker 复验四个字面见证，六 shelf 搜索范围另列。#2028 的 spacing theorem 是已证明的上游输入。#2056 的独立检查支持 asymptotic cap。#2078 的缩减是最坏情形搜索范围。 |
| #2097、#2098、#2156、#2166、#2200 | #2097 的选择定理已证明，s=107 结论仍需要 20.3 tail coefficient。#2098 穷尽声明的 30 个 charts。#2156 的 periodic energy 包括所有深度，physical bound 仍采用原 cutoff。#2166 否决 growing screen 的主项保真。#2200 是接受 analytic inputs 的 checker。 |
| #2212、#2213、#2269、#2284、#2286 | #2212 的更新最高 cap 在 PRIMITIVE_BATCH，literal C 仍开放。#2213 的 published theorems 是 load-bearing，数值 controls 支持端点与算术。#2269 的七行 rational witness 不能实现真实整数 divisor。#2284 交付独立 s=69 proof。#2286 的 formal scope 是一个字面 anchor。 |
| #2305、#2358、#2419、#2451、#2529 | #2305 的三角 lift veto 作用于指定进程。#2358 的三项 valuation law 是 exact reduction，literal C 仍开放。#2419 的 uniqueness lemma 与两项有限 controls 都有交付。#2451 取用既有 physical K42 证书。#2529 的 coefficient-one 定理由有限 Bernstein certificate 支撑，应用沿用原起点和其余费用。 |
| #2600、#2603、#2633、#2670、#2676 | #2600 穷尽指定有限 order 区间。#2603 的关键 unsigned barrier 位于 LOCAL-TRACE，保留独立的 signed sublayer 估计。#2633 只排除 projected addresses，17 pairs 仍须测试整除。#2670 是 general formal identity。#2676 保留更早起点和较弱 ceiling 的 tradeoff。 |
| #2709、#2748、#2753、#2783、#2792、#2885 | #2709 的四字 panel 限于 assigned trace 的一个 stock fibre。#2748 的 MOMENT 是主结果，DETERMINANT 是辅助情形。#2753 完整重算的是 mask metadata，terminal scan 只有三个前缀。#2783 的相关式保持 actual endpoints。#2792 是该 moment route 的渐近支持改进。#2885 的相邻失败仅判定 frozen ledger。 |
| #2954、#3000、#3077、#3110、#3118 | #2954 是 receipt-only audit。#3000 控制两个 reduced numerator ranges。#3077 的 full periods 和 clipped tails 在 Lean 中通过。#3110 只收掉原 74 个 keys 中的两项。#3118 的 signed saving 限于 small-top sector。 |
| #3149、#3195、#3255、#3275、#3350 | #3149 精确计数实际窗口中的必要父地址。#3195 的真实 owner 包含两种方向。#3255 的 shared-label 条件与 #3275 的 distinct-label 高 cofactor 条件不同。#3350 给出 locked-clock 统计及 finite-panel 约束，实际全 cover 未建立。 |
| #3355、#3360、#3402、#3431、#3432、#3434 | #3355 的量词在有利起点比例。#3360 formalizes modular flags 与可解性，inverse divisibility 和符号仍需核对。#3402 组合 frozen endpoint 与 mixed-tail 输入。#3431 同时有 index 和新的 exact finite control。#3432 的 near-lag savings 依赖原 cell energy。#3434 的 singleton 低层仍开放。 |
| #3523、#3544、#3550、#3588、#3622、#3694、#3737 | #3523 的 A-sharp 和 B 属于不同 onset。#3544 的 order coprimality 是证明适用域。#3550 的 all-depth gate 限于一个物理 chart。#3588 的共同 inert depth-one 需要两项显式假设。#3622 一条 refinement 同时满足三条 split exclusions。#3694 每个 scale 固定选出一份 coloring。#3737 是 external referee report。 |

## Supersession 线索

- #1529 明确替换 #1520 的数值 aggregate。`supersedes` 已记录该关系，#1529 保留原转移与旧方法输入。
- #1475 可能替换 #1474 的本地 kernel 表示。原始 score 和证书仍由 #1474 提供。
- #1629 可能替换 #1592 的旧 onset 数值。#1592 继续提供冻结输入。
- #2284 可能替换 #2214 的 s=70 数值点。更早 s=68 与不同 proof route 均有独立角色，#2214 的 AP 输入仍被后续证明引用。
- #2451 可能替换 #2418 的原 s=62 数值点。#2451 保留该 full modulus，并额外列出不同起点的严格 caps。
- #2529 可能替换 #2526 的 9/8 前缀付款。完整整窗证明仍复用 antecedent。
- #3402 支配 #3291 的 s=76 及 #3286 的 s=77 数值点，#3286 的 endpoint transport 仍为依赖。#3523 的 pinned #3457 B 点相对 #3402 同时具有更早 onset 和更小 cap，是可能的后续替换。仅有数值支配证据。
- #3523 的 A-sharp 明确支配旧 R8 A 数值点。所读来源给出 snapshot provenance，旧 A 的 PR 编号未确认。
- #2056 继续使用 #1529 的 baseline。#3523 和 #3457 的有限起点结论属于另一个比较维度。

## Route proposals

0 项。所有样本均有适用的 frozen taxonomy route。

=== TASK CARD ===
Task: K02-P2
Result (one sentence): 从指定 seed 独立完成 P2 的 108 条 pass 2 分类。
Exact scope (which PRs or files, how many): P2 指定 108 个 PR，`analysis/consolidation/K02-P2/` 内 4 个文件。
Validator result (errors / warnings): 0 / 0
Mismatches / failures / UNKNOWN items: 无 seed mismatch、缺失行或 UNKNOWN 主结果。行内各局部范围和开放问题见上。
How to verify (one command): `PYTHONDONTWRITEBYTECODE=1 python3 analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --prs-file /tmp/work/part.json --part P2 --repo . --strict analysis/consolidation/K02-P2/rows_pass2.jsonl`
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
