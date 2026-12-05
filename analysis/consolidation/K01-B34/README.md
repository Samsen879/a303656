# K01-B34 ledger pass 1

从冻结种子 `0edeb6280e93a646435948b27e6ac60c786fc49a` 读取 B34 的 111 条 digest 和 seed row，按原 PR 顺序补齐 semantic fields。分支基线为 `consolidation/integration` 的 `839799a8dcf2aa4d4e8ff4c91a2aec90cc40d875`，其 `_seed` 与冻结种子一致。摘要不足时查阅对应的冻结 `head_sha`。所有 evidence quote 均可直接用冻结 digest 验证。

按 §3.3，原生候选范围的严格缩小记为 `POSITIVE`，包括 #946 的实际高度 strip 和 #1202 的 finite extinction 排除。构造 ansatz 或估计方法的反例记为 `NEGATIVE`，例如 #952 的符号反射和 #1099 的 bounded formula barrier。#972 的完整固定层 census 记为 `NEUTRAL`。同一 PR 内的独立实现归入 `SELF_CHECK`。原 PR 的 replay 命令是来源记录，本批复验使用冻结 ledger validator。

| 字段 | 取值 | 行数 |
| --- | --- | ---: |
| Status | `SPINE_CANDIDATE` | 1 |
| Status | `SUPPORTING` | 110 |
| Status | `SUPERSEDED` | 0 |
| Status | `DUPLICATE` | 0 |
| Status | `DRIFT` | 0 |
| Status | `ABANDONED` | 0 |
| Status | `INFRA` | 0 |
| Claim type | `PROVED` | 103 |
| Claim type | `CONDITIONAL` | 2 |
| Claim type | `FINITE` | 6 |
| Claim type | `OBSERVATIONAL` | 0 |
| Claim type | `HEURISTIC` | 0 |
| Claim type | `UNKNOWN` | 0 |
| Claim type | `NONE` | 0 |
| Polarity | `POSITIVE` | 78 |
| Polarity | `NEGATIVE` | 32 |
| Polarity | `NEUTRAL` | 1 |

## §3.3 方向复核

以 #3771 原 head `738372c0cc2b82e5f5d93ec96a281853267e3ff5` 为基线，按 PR 顺序逐条对照 111 条冻结原文和 ledger 引文。实际候选的必要条件、严格界及保留原窗口和原权的精确归约记为 `POSITIVE`。证明某个构造模型行不通或用反控否定某个估计步骤，记为 `NEGATIVE`。#972 的主产物是固定 gauge 的 `11^13` 完整 census，保留 `NEUTRAL`。#1051、#1059、#1070 在各自的完整根类中排除实际坐标候选，保留 `POSITIVE`，原 literal `C` 仍未决。

| PR | 字段 | 旧值 | 新值 | 原文依据 |
| --- | --- | --- | --- | --- |
| #955 | `polarity` | `NEGATIVE` | `POSITIVE` | 正文 7–20 行从字面 `R1` 的同余推出任一真实表示的坐标估值及 Gaussian 因子分配，并排除任一坐标的素因子全部来自 `2,3,5,13` 的可能。这给 `μ=32045` 的任意表示加上必要约束，是否存在这种表示仍未决。 |
| #961 | `polarity` | `NEGATIVE` | `POSITIVE` | 正文 16–35 行保留两个模数，将原整除式等价变为一条复合同余，恢复原窗口端点及两侧权，并消去原权和的周期密度项。第 48、62 行的 Weil 预算缺口和删掉整数性条件后的假命中是附带的方法限制，真实占用误差仍待估计。 |
| #1000 | `polarity` | `NEGATIVE` | `POSITIVE` | 正文 11–22 行给出有界高位分母模型中实际整数解的必要结构：三组未消去极点深度同步，且每组首个未消去分子层须有至少二次的高位 `3` 幂项。排除低层线性只是该约束的一项推论，其余高位分支仍开放。 |

重点复核后保留的 `NEGATIVE`：

- #929 正文 40–50 行的 `0.505625` 是在有利系数分离及指定 completion factor 下的上界预算缺额。实际联合门的分离待证，真实 signed core 没有得到新上界。
- #1004 正文 3、7–29 行借原生单项式间距，把字面范数差提升为形式恒等式，再以估值和 rank/inertia 矛盾封闭二次分子、共分母 `cY0` 的有界构造。三次分子与其他分母形状仍开放。
- #1099 正文 1、3–10、48–73 行覆盖 `cY0²` 模型的低次与约去层，并和先前的三次首项排除合成完整的模型障碍。结论限于总次数至多 3、实虚系数绝对值至多 `2^18981` 的 Gaussian 分子。
- #975 正文 3、29 行的两个硬窗单侧边际相同，真实加权符号相反。#999 正文 13–17、34–41 行由真实 companion product 固定等权项的符号，完整有限 fibre 也给出非零加权和。两者分别否定仅用边际的退耦与等权反号配对。

字段级比较检出上述 3 条各有且仅有 1 个 `polarity` 差异。其余 108 条逐字节相同，232 条引文和每条的其余字段均相同。#955 的原 `notes` 仍沿用初稿的 method obstruction 表述。#1000 的精确分母范围以原正文 11–20 行的 `Y0^k Q_low(Y1,Y2)` 及其 degree、系数界为准。

## SPINE_CANDIDATE

- #1099 完整关闭原三标签的 bounded cubic common-`cY0²` denominator model。#1090 提供 exact lattice，#1093 提供 exact cubic leading-pole exclusion。该闭合适用于这个公式模型。

## Cross-batch replacement 与 route proposal

没有可从本批证据确认的跨批替换候选。#900 延用 #897 的 cubic determinant，#1167 延用 #1151 的 native arithmetic 与 negative-sign argument，后续取更强界时仍保留这些依赖。无 `OTHER` 或 `route_proposal`。

## 边界判断与证据问题

- #865 本项构造在 unrestricted height 成立，并附同一六标记的失败 lift。主结论是构造，普通高度内另有局部排除。
- #877 主结果是精确的 block 与边界判据，同时证明几何截断的 spacing-only 方法失效。实际两块均未读取。
- #883 通过与失败的 control 都在可变 common phase 上，反例针对 veto 方法。原生幂比仍未求值。
- #905 归约保留真实签名，绝对频率预算仅在 residue model 中超支。真正的 signed Type II cancellation 仍开放。
- #924 首门归约与 numerator-only 反例都成立。反例作用于 unrestricted translates，未覆盖实际幂表达式的专用算法。
- #926 精确 determinant 归约可用。Bettin–Chandee 代入的缺额是上界预算比较，未证明真实有符号和的下界。
- #929 缺额只在有利系数分离与保留 completion factor 的条件预算下成立，故标 CONDITIONAL。
- #935 主结果排除固定递推中的短周期捷径。191-bit 六标记接口的输入必须另经认证。
- #948 窗内根估计已证，肩部的 (*) 尚未证。只按主结果标 PROVED。
- #955 六个同余给出真实 shell 任意表示的坐标必要条件，norm status 仍是 UNKNOWN。
- #958 先记已证的背景消去和占用归约，同时记录逐 prime 绝对误差的范围限制。真实占用的有符号平均未证。
- #959 已证关系排除是对实际表示的普遍约束。密度只针对 formal marked parameters，边界两个 early norms 仍 UNKNOWN。
- #961 精确换元和周期密度消去适用于原权和。删掉 integrality modulus 的实证假命中和 Weil 方法预算限制见方向复核。
- #972 新补 20 键后得到固定 gauge 的完整 census。PR 内两种算法仍记 SELF_CHECK，方向为 NEUTRAL。
- #977 119 是 general 必要下界。6000 的排除仅适用于 short-tangent family。
- #981 较弱的旧门假设扩大后出现真实小正控。原生 t=113 仍被精确 content gate 否决。
- #995 短关系区已证省幂。同址反号控制带真实不等权，长关系区仍需有符号估计。
- #1000 同步极点与首层次数是指定高位分母模型的必要条件，真正高位分母的剩余分支仍开放。
- #1004 否定 cY0 的 bounded quadratic 公式模型，范围不包含任意实际整数坐标。
- #1007 #1011 更正本项对照说明的目标变量 D′ 为 D。统计估计仍属近轴支撑。
- #1009 两个排除 strata 的首极点均为三次。#1057 澄清不可约实二次因子后还有非实线性因子。
- #1013 可扣少导子项。近频碰撞下界只针对 bare hard-window kernel。
- #1034 零频消去依赖 fixed modulus 与 companion classes 平衡，固定单个伴侣的偏差对照不否定条件结论。
- #1051 两条完整根类有限排除，原 C 仍 UNKNOWN。分组实现的相对耗时在发布端复跑反转。
- #1059 完整有限窗口的两个根类均无解，原 C 与较浅层仍 UNKNOWN。
- #1060 低秩排除与高秩有理反控是两项。原生反控有真实 norm differences，但目标的 5-adic valuation 为负。
- #1067 完整 local cover 的审计附深方向捷径反例。该候选仍是 local-only，原 C 未决。
- #1070 两 Hensel 类完整分片且零解。原 C 仍 UNKNOWN，分片 checker 在本 PR 内。
- #1082 QR 分类缩到 common-vQ。原尺度有理对照落在普通实高度，其估值排除把它当整数正控。
- #1093 矩阵是 pinned generator 的输入。排除的是 exact-degree-three 首项，低次首项交由 #1099。
- #1099 完整关闭共同 cY0² 的 bounded cubic model，依赖 #1090 与 #1093 的不同证书。其他 denominator shapes 仍开放。
- #1105 字面高度排除只覆盖 6|c|<5^348075。任意 c 的四次商是必要表示。
- #1110 两段高度缺口已证。取 POSITIVE 是因主要产物为低层 quotient 归约，模型仍留 |c|=Y1。
- #1119 小字面整数控制不满足完整 T=0 形式门，不能当成原生端点证明。
- #1151 #1167 扩大同一模型的区间，并沿用本项数值证明与 negative-sign argument，保留本项 SUPPORTING。
- #1161 无条件 Gaussian projection tail 与 Boolean residual variance 是不同对象。没有新例外率。
- #1164 量化匹配已证，正阈值终端质量仍是 Boolean consequence 的输入。原先 #367 上界只作背景。
- #1173 40D lattice 未形成证书；完整 PROVED 结果依赖精确系数压缩与 #1167。
- #1182 Q0=0 是限定 stratum。冻结早变量的实反例针对弱化方法；原生整性并未通过。
- #1186 逐分支最优化与单种子证书改进为主结果；共同 marginal sorting 是反例针对的方法。
- #1188 全变量形式恒等式与普通实高度通过仍不足以达成整数。两个模门独立否决此包。
- #1202 完整 order box 中排除 finite extinction，故 POSITIVE。冻结共享位的反例只限制该简化方法。

#929 的同步系数分离仍待证明。#948 的 signed shoulder condition `(*)` 尚未证明。#1007 的说明里将目标写成 `4D′e_i+t`，#1011 更正为 `4De_i+t`，`D′` 用于整除读数。#1173 的 40-dimensional search 停在证书前，排除区间由已有 split certificate 和精确 coefficient bound 支持。其他未覆盖范围逐条记录在 `notes`。

=== TASK CARD ===
Task: K01-B34
Result (one sentence): 按冻结证据完成 B34 的 111 条 ledger pass 1，并复核全部方向标签。
Exact scope (which PRs or files, how many): 冻结 `batches.json` 中 B34 的全部 111 个 PR，首项 #852、末项 #1202，产物仅 4 件。
Validator result (errors / warnings): 0 errors / 0 warnings
Mismatches / failures / UNKNOWN items: 无缺行、seed mismatch 或 UNKNOWN 主结论。#955、#959 的边界 early norm 与 #1051、#1059、#1067、#1070 的 literal C 仍未决，#1007 的复验说明更正在 #1011。
How to verify (one command): `PYTHONDONTWRITEBYTECODE=1 python3 analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B34 --repo . --strict analysis/consolidation/K01-B34/rows.jsonl && (cd analysis/consolidation/K01-B34 && sha256sum -c SHA256SUMS)`
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
