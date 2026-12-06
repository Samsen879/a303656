# PADIC_LIFTS

## 1. 路线内容

这条路线从冻结的 Gram 系数方程出发，追踪模 $p^r$ 的父点能否提升，并在原坐标计算子点数。 [#176] [#205]

低层用 Jacobian 的左右核和 translation quotient 压缩枚举，高层用 Smith frame、Hasse jets 与原方程的 carry 决定相容性和重数。 [#176] [#196] [#243]

原生计算给指定的 index 1、7、22、76 seed 列出首次无根层，也对 index 14 的物理键和角球给出精确计数。 [#439] [#561] [#663] [#693] [#1189] [#1225]

近期工作把 index 76 的约化带符号表转回原坐标的根和下一位，区分低位配对、逐根恢复与整张 chart 的 lift。 [#3408] [#3411] [#3421] [#3426] [#3482]

## 2. 时间线与计数

按 `created_at`（UTC），首条为 [#176]（`2026-11-29T06:41:29Z`），末条为 [#3482]（`2026-12-03T10:24:53Z`）。共 **240** 条 PR 记录。

| 字段 | 有记录的取值及计数 |
| --- | --- |
| `status` | SUPERSEDED 2，SUPPORTING 238 |
| `claim_type` | CONDITIONAL 1，FINITE 194，PROVED 45 |
| `polarity` | NEGATIVE 80，NEUTRAL 93，POSITIVE 67 |
| `verification` | INDEPENDENT_REPLAY 24，SELF_CHECK 216 |

Ledger 中带 `defects` 的记录有 **8** 条。

## 3. 最强结果

下列 verification 值沿用 ledger。引文取自相应 PR 的固定 head 文件。

- **PROVED · SELF_CHECK**。奇素数的第三层旧 Jacobian 左核给二次 gate，其全平移对称由每个分量的 $Hd=0, ld=0$ 刻画，商计数保留父点和子点重数。在所列 $19$ 个 sextic cases 中将 $161051$ 个位置压为 $121$ 个。$26$ 个代表 strata 合计 $35147568282046$ 个模 $1331$ lifts。原文 「`a direction d preserves all its values if and only if Hd=0 and ld=0:`」 [#176]
- **PROVED · SELF_CHECK**。奇素数、固定模 $p^r$ 父点且 $r\ge2$ 的第三个新增 digit 有精确四次 gate。四次 feedback 来自 valuation $r-1$ 的 Smith pivots，文中给 $p=5$ 的 sharpness control 和有限深度上界 $2+\lfloor(k-1)/b\rfloor$（文中 $b$ 是逐步精度增益）。原文 「`The third fixed-parent digit has an exact gate of degree at most four.`」 [#243]
- **CONDITIONAL · SELF_CHECK**。在固定 mixed-precision box，逐点整除后的 pivot map 须 box-compatible 且严格收缩，残余方程须对保留的 top digits 为 affine。augmented Smith lattice 计出原坐标重数，文中 $p=3,5$ controls 的正例各有 $p$ 个 lifts。原文 「`a second Smith calculation gives the exact number of original points.`」 [#448]
- **FINITE · SELF_CHECK**。固定 index 7、twist 1、$x_1=1$ 的 seed。原坐标分割覆盖 $231$ 个第四层父点，最后的 rank-zero 分支由原 row 28 的 cubic carry 截断，模 $11^{11}$ 无根。原文 「`The earlier parent partition is exhaustive, and both remaining branches are now excluded.`」 [#439]
- **FINITE · SELF_CHECK**。冻结 index 22 seed 与 gauge 下，原 row 28 排除全部 $22$ 个 rank-two 父点的 $264$ 个 conic branches，合并 rank-three veto 得 $N_{10}=264\cdot11^{30}+14\cdot11^{23}$、$N_{11}=0$。原文 「`original row 28 has a nonzero constant carry`」 [#561]
- **FINITE · SELF_CHECK**。固定 index 1、twist 1、$x_2=1$ 时，$161051$ 个实际模 $121$ 父点均有首次失败层。最后 $16$ 个父点在模 $11^{10}$ 有根，模 $11^{11}$ 全部消失。原文 「`未覆盖父点为零。`」 [#663]
- **FINITE · SELF_CHECK**。固定 index 76、原四标签 $(1740,1722,1688,1362)$、twist 1、$x_0=1$ 时，首次失败清单覆盖 $19487171$ 个模 $121$ 父点。最后 $11$ 个 $q=4$ 父点的首次失败层为 $11^{11}$。原文 「`最后 11 个父点是 #345 的 \(q=4\) 线，它们在 \(11^{10}\) 仍有原坐标根。`」 [#693]
- **FINITE · SELF_CHECK**。固定 index 14、$j=9$、twist 1、$x_0=1$ 的 $K_5$ 家族，最后补齐的 $3$ 键共 $633$ charts。模 $11^{15}$ 的每键计数为 $21\cdot11^{38}$，$11$ 个不交物理键合计 $231\cdot11^{38}$。原文 「`This release supplies the final keys 7, 9, 10 and the common-family aggregate.`」 [#1189]
- **FINITE · SELF_CHECK**。同一 index 14 gauge 下，$K_5(7)$ 的指定 $11$ 个物理角球在模 $11^{18}$ 合有 $5\cdot11^{41}$ 个根，模 $11^{19}$ 首次全部无根。结论限于这 $11$ 个球。原文 「`All eleven mutually disjoint physical balls are empty at p19`」 [#1225]
- **PROVED · SELF_CHECK**。对 index 76 固定 $q=4$ 链的 $121$ 张 charts，中心反射和可逆 digit encoding 在每张 chart 的模 $11^{10}$ 原坐标根上给无不动点 involution。原 row-28 的下一位取负，每个符号半区有 $6\cdot11^{34}$ 个根。原文 「`The original row-28 digit is negated modulo 11.`」 [#3482]

## 4. 负结果与障碍

- 同一第三层 translation coset 可以在第四层分裂。第五层把 coefficientwise syzygy 换成旧零集上的逐点关系会丢 carry，并可改变 lift 计数。 [#176] [#196]
- 变秩示例在固定输出 quotient 和保权重的重排下仍可要求四次 carry，点依赖输出 frame 会改变该结论。另一个 $p=11$ 例仅改变一个混合系数，Smith factors 相同而实际 fiber 从 $58564$ 个解降为零。 [#245] [#1361]
- 约化表的平移在指定 chart 9→10 的控制中遇到原 row 14 的 normal coefficient 为零、差值非零的点。局部 tangent-normal 恢复仅覆盖两套指定低位根平面，后续 chart-wide 结论采用 digit-coordinate bijection。 [#3411] [#3416] [#3421] [#3426]

## 5. Frontier

按 ledger 规则共有 **238** 条。SUPPORTING 238。CONDITIONAL 1，FINITE 192，PROVED 45。以下按创建时间列最近五条。完整 PR 清单可由 [REPLAY.md](REPLAY.md) 重查。

- 的两套指定根平面可沿 tangent-normal correction 恢复 active rows，同时各自保留原 row-28 carry。 [#3416]
- 给同一父点下两张 alpha-one charts 的全根配对，每张有 $12\cdot11^{34}$ 个模 $11^{10}$ 原坐标根，row 28 排除模 $11^{11}$ 的根。 [#3421]
- 将 $q=4$ 的配对扩到指定 $121$ 张 charts，保留原 row-28 下一位，并在恢复 $25$ 个 unit rows 的代表元上可匹配全部 $33$ 个下一位。 [#3426]
- 对 index 12 的那一个模 $11^{14}$ 正控制，原 row 14 给不变的非零下一位，从而排除所有模 $11^{15}$ 子点。 [#3466]
- 在固定 charts 内配对等量的相反 row-28 carries，保留原 seed、parent、chart、twist、gauge 和物理标签。 [#3482]

## 6. 与核心障碍的关系

- **LP 与 joint-nonregular prime 数量**：none。这里量化的是给定方程、素数或 seed 的 lifts 和重数。 [#176] [#448] [#693]
- **覆盖问题 (N) 与 Proposition H**：none。这里的覆盖审计是指定 seed 的父点分割。 [#663] [#693]
- **pointwise every-n**：none。PR 给指定 gauges 和 seed 的相容性或无根证书。 [#439] [#561] [#1225] [#3482]

## 7. 路线状态

**ACTIVE**。固定 seed 的闭合与局部方法仍在推进。十二月的 PR 在具体原坐标上新增了 chart 间 transport、单个后继 veto 和 chart 内 involution。 [#3426] [#3466] [#3482]

## 8. 建议处置

- **Spine**：保留 ledger 当前选择，本路线 $0$ 条。
- **作为记录保留**：保留固定 seed 的终点，另保留可复用的 Smith gate、收缩条件和原坐标 transport。 [#243] [#439] [#448] [#561] [#663] [#693] [#3426] [#3482]
- **建议归档**：按 ledger，将被取代的局部证书 [#552] 与 [#586] 分别随 [#561] 与 [#590] 保存前史。归档判断由 owner 在 G2/G3 作出。

## Ledger disagreements

- **原文计数冲突，待核算**。同一冻结 index 1、twist 1、$x_2=1$ 的 rank-zero plane 两条可达线，早期表的每父点第五层根数为 $p^{13}$ 和 $p^{14}$，后期分类两条都写 $p^{14}$。这里保留 ledger 的 defect 与两份报告的数值。 [#346] [#598]
- **已定位的链接错误**。index-7 总结中题为 “rank-one seventh transition” 的链接落到第六层稿，真正的第七层条件见后续 PR。 [#439] [#410] [#415]

[#176]: https://github.com/Samsen879/a303656/blob/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient/README.md#L13
[#196]: https://github.com/Samsen879/a303656/blob/35b195ede0412a7266cd9c9e9cd8fa14aa6bfe46/analysis/r9_fifth_lift_coefficient_relations/README.md#L5
[#205]: https://github.com/Samsen879/a303656/blob/532e78ebfe69eb8cc8380ba815dd1624a3e21106/analysis/r10_three_native_fifth_lift_censuses/README.md#L7
[#243]: https://github.com/Samsen879/a303656/blob/69a102464264835c95c35d11d9fd3e5b373a4805/analysis/r12_third_digit_smith_quartic/README.md#L3
[#245]: https://github.com/Samsen879/a303656/blob/cf399f25a605364c4912ac54bd1859019b90f5ff/analysis/r12_carry_degree_nonconstant_rank/README.md#L3
[#346]: https://github.com/Samsen879/a303656/blob/99a75c9034a6718441283f786083592faec0d165/analysis/r12_index1_rankzero_plane_sixth/README.md#L8
[#410]: https://github.com/Samsen879/a303656/blob/7bf8b5862b61250c085b739775b56e480f12d309/analysis/.r12_native_index7_rankone6/README.md#L71
[#415]: https://github.com/Samsen879/a303656/blob/53f11d6e16c5bf24f6d56107f89d120f2cb4346c/analysis/.r12_native_index7_rankone7/README.md#L3
[#439]: https://github.com/Samsen879/a303656/blob/26c05f3a53d0671e1f62a639762d2c4968f71d4d/analysis/index7_cubic_jet_closure/README.md#L1
[#448]: https://github.com/Samsen879/a303656/blob/2197f6e8594156b01ce1f4d357db27ef27b6844b/analysis/smith_nonunit_fibre_count/README.md#L1
[#552]: https://github.com/Samsen879/a303656/blob/5e71acd8feba4d2c0a3199dd602b187dd5b8bc02/analysis/index22-one-rank-two-eleventh-veto/README.md#L1
[#561]: https://github.com/Samsen879/a303656/blob/dadd51ecf7bbaa378ea6747823db028ec649cf7d/analysis/index22-complete-eleventh-closure/README.md#L1
[#586]: https://github.com/Samsen879/a303656/blob/cf423621a0d9a4672587ecddb1f107296cb2c65c/analysis/index1-single-parent-eleventh-closure/README.md#L3
[#590]: https://github.com/Samsen879/a303656/blob/67665c762d295fafb3c3108da6962919dbe9012f/analysis/index1-eleventh-line-weighted-closure/README.md#L3
[#598]: https://github.com/Samsen879/a303656/blob/cf0b37b53a13c7f554930a5a4a560799471bd1f4/analysis/index1-full-seed-lower-layers/README.md#L55
[#663]: https://github.com/Samsen879/a303656/blob/30c1f1d7e2b7d58408bd812c86c54a49454731ae/analysis/r12-index1-complete-161051-parent-audit/proof.md#L1
[#693]: https://github.com/Samsen879/a303656/blob/f563e903d1c083157a5ff3f94d906ce220a12cdf/analysis/r12-index76-complete-19487171-parent-audit/proof.md#L1
[#1189]: https://github.com/Samsen879/a303656/blob/d409a1703d4ac3ad132f74802f4856b8a1b6ed1b/analysis/k5-complete-p15-keys-7-9-10/README.md#L3
[#1225]: https://github.com/Samsen879/a303656/blob/29be08f99524e4f43fc3e2174c75f49852911df7/analysis/k57-p19-complete-corner-ball-extinction/README.md#L3
[#1361]: https://github.com/Samsen879/a303656/blob/de70bb8a9699b8e49bb9a75f418e71213596e449/analysis/padic-smith-carry-law-nonidentifiability/README.md#L3
[#3408]: https://github.com/Samsen879/a303656/blob/09c87f5e264e4c2196a28f172b654a3457799e3c/analysis/research-index-693-priority-signed-pair-transfer/README.md#L7
[#3411]: https://github.com/Samsen879/a303656/blob/1ea34d04ed8247b2bdab39a704e6b3024b0168e9/analysis/research-index-693-chart-lift-obstruction/PROOF.md#L3
[#3416]: https://github.com/Samsen879/a303656/blob/1ed472ad0459040cba509f8d55154361a7506094/analysis/research-index-693-local-joint-normal-restoration/PROOF.md#L3
[#3421]: https://github.com/Samsen879/a303656/blob/44429999186220fc7b837db4bc716f5b082fb73c/analysis/research-index-693-alpha1-all-original-root-pairing/PROOF.md#L9
[#3426]: https://github.com/Samsen879/a303656/blob/ec98405e849928ed43a7550ae9ee4decf4b9f7d7/analysis/research-index-693-uniform-chart-transport/PROOF.md#L5
[#3466]: https://github.com/Samsen879/a303656/blob/9fee1be9989d4a8e268925c820579cfa3fb6c0e7/analysis/index-771-positive-depth15-obstruction/AUDIT.md#L3
[#3482]: https://github.com/Samsen879/a303656/blob/ab38540573ea1daefa6f659695d2483e3780c170/analysis/index-693-native-carry-involution/PROOF.md#L57
