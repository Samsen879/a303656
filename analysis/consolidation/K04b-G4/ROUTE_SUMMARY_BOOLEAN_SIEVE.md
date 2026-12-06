# BOOLEAN_SIEVE

## 1. 路线内容

这条路线直接以两平方 Boolean indicator 读取实际余量 $n-s$，标签来自 $s=3^c+5^d$，在固定 congruence slices 和物理区间中保留指数标签重数。 [#256] [#553] [#1664]

一支用 Selberg squares 和 CRT projection 研究实际一、二阶矩，追踪奇赋值深度、共享根与条件均值能量。 [#553] [#769] [#1664]

一支用 Gaussian orientation 或半维下筛给有真 norm hits 的正比例标签对，适用范围包括指定短窗、固定 admissible progressions 和受控移动 shifts。 [#1819] [#2063]

另一支追踪真实区间中的 signed CRT error，区分可证明的内部区域、resonance 的精确抵消和仍需估计的总余项。 [#661] [#2164] [#2190] [#2279]

## 2. 时间线与计数

按 `created_at`（UTC），首条为 [#256]（`2026-11-29T14:53:57Z`），末条为 [#3382]（`2026-12-03T07:10:39Z`）。共 **295** 条 PR 记录。

| 字段 | 有记录的取值及计数 |
| --- | --- |
| `status` | SPINE_CANDIDATE 8，SUPPORTING 287 |
| `claim_type` | CONDITIONAL 5，FINITE 3，PROVED 287 |
| `polarity` | NEGATIVE 89，POSITIVE 206 |
| `verification` | NONE 8，SELF_CHECK 287 |

Ledger 中带 `defects` 的记录有 **8** 条。

## 3. 最强结果

下列 verification 值沿用 ledger。引文取自相应 PR 的固定 head 文件。

- **PROVED · SELF_CHECK**。切片 $4\bmod216$、同模 $16$ 支撑的有序指数对，固定局部 projection 给 $\mathcal H/16$ 下界，实际 Selberg 上界是 $\pi\mathcal H/32$。两界的乘法缺口为 $\pi/2$。原文 「`乘法缺口为 \(\pi/2\)。`」 [#553]
- **PROVED · SELF_CHECK**。在指定实际窗口和原 Selberg 截止下，$pq$ 与 $11pq$ 模数块的余项在正比例标签对上给相反符号，各有 $1/\log X$ 量级。原生 $3/5$ 与 $7/13$ 对照均成立。原文 「`按模数块取绝对值会损失布尔二阶矩的主阶。`」 [#661]
- **PROVED · SELF_CHECK**。沿用同一切片、支撑和归一化，奇赋值读数可随 $X$ 增长，同时保住 $\pi\mathcal H/32$ 和低阶的实际端点误差。同一 prime support 上，局部振幅变号或使用多项平方也不能降低 CRT 主项。原文 「`This yields the same main constant, now with a growing valuation depth and a small proved actual endpoint error.`」 [#769]
- **PROVED · NONE**。在实际 $71,179\bmod216$ 切片，固定模数条件均值形成 profinite $L^2$ 极限。省略全部 $p>Y$ 的惰性素数造成的平方能量损失为 $O_\rho(Y^{-\rho})$，$0<\rho<1/5$，任意固定模数外仍有正的条件均值能量。原文 「`每个固定模数之外仍有严格正的条件均值能量。`」 [#1664]
- **PROVED · SELF_CHECK**。在指定四指数矩形、$71,179\bmod216$ 及 $Y\ge X/(\log X)^A$ 的物理窗，逐小 split prime 限制两轴各一个 Gaussian 方向，固定正比例有序标签对各有 $\asymp Y/\log X$ 个真低 $K$ 的不同目标。原文 「`故得到 \(\gg Y/L\) 个不同真目标。`」 [#1819]
- **PROVED · SELF_CHECK**。近平方根的 frequency space 内，CRT restriction norm 为 $G(B)$。对避开同余禁区的所有地址逐点 majorize 的 sums of squares，即使分别读两根及 prime powers，仍须付 $\pi/2$ 的主项尺度。原文 「`Any sum-of-squares majorant of congruence-avoiding addresses still pays the π/2 main scale.`」 [#1897]
- **PROVED · SELF_CHECK**。固定 $M$ 的 admissible progressions，$0<\rho<1/2$ 的移动 shift 范围内，使用级别 $x^{0.505}$ 与 cutoff $\sqrt{x}+1$ 得 $\gg H/\log x$ 个不同真目标，适用于两个指定原生奇切片。原文 「`Use \(z=\sqrt{x}+1\).`」 [#2063]
- **PROVED · SELF_CHECK**。原生完整 fiber 上，给定 $p\le Z$ 的 projection，并以 $d\le X^\theta$ 的 separate pairwise Selberg squares 代入局部密度并绝对计费，$\theta=1/2$ 时最优密度主项仍为 projected pair benchmark 的 $\pi/2$ 倍。原文 「`it is asymptotically \(\pi/2\) times the projected pair benchmark.`」 [#2111]
- **PROVED · SELF_CHECK**。固定八行 cell 的全标签 fiber，遗漏惰性素数 $43,59,127$ 的投影方差给正的 covariance floor。只读这三枚素数的第一位已有 $4970311894/103812195601$ 的下界，prime-square reads 捕获更多条件均值变化。原文 「`The floor persists when all admissible labels are retained.`」 [#2087]
- **PROVED · SELF_CHECK**。固定 $W=695533608, a=644012603$ 与指定 shifts 的整个 signed CRT triangle 有显式主项。已发表输入所覆盖区域的极限质量比例为 $\sqrt2+1/4-\sqrt{39}/5$（原文约 $41.521396\%$），其余仍有主阶正质量。物理估计适用于严格区域内的固定紧 polygons。原文 「`the **whole signed CRT triangle has an explicit leading term**.`」 [#2164]

## 4. 负结果与障碍

- 固定 switch 因子数或所述动态 prime cutoff 会漏掉第二轴的 smooth mass。指定 smooth 家族上的真 pair upper sieve 另给小量估计，两个结论各有自己的计数对象。 [#301] [#304] [#305]
- 按模数块绝对计费、同支撑局部振幅优化、近平方根 restriction majorant 和 level-$X$ pairwise squares 各有独立障碍。可用的新抵消要保留真实区间里的 signed contributions。 [#661] [#769] [#1897] [#2111]
- 固定 live subband 即使有指定 factorial moments，仍可因惰性素数 $43$ 留下至少 $42/1849$ 的零比例。完整 fiber 上，三枚遗漏 prime squares 的 projection 给出应扣除的首阶 covariance；扣除后所需方差上界仍待证。 [#2067] [#2087]
- Colored Gram change of basis 依赖 support 对删除 prime 封闭。删除一个 singleton 的精确反例中，合法最小平方和为 $60197000313$，错误中心化给 $60144394352$。 [#3382]

## 5. Frontier

按 ledger 规则共有 **295** 条。SPINE_CANDIDATE 8，SUPPORTING 287。CONDITIONAL 5，FINITE 3，PROVED 287。以下按创建时间列最近五条。完整 PR 清单可由 [REPLAY.md](REPLAY.md) 重查。

- 在指定近均衡 divisor boxes 中可删去非 squarefree moduli 和含小 split prime 的 moduli；余下的 Möbius signs 在不同频段分别节省和精确消掉。 [#2253]
- 在同一 cell 的 divisor projections 合并后消去 $d=1$ CRT slope，独立估算其中一个物理项仍留下主阶。 [#2262]
- 将固定 boxes 中 $X^{.093}\le er\le H$ 的 switched residue 压至 $O_{C,W}(X^{.9995})$，在两个方向都成立。 [#2270]
- 对较小的总移除 divisor $m=dr>1$，full resonances 在每个频率与端点由 partial partners 精确消去。孤立的 $m\ge(\log X)^4$ full-resonance 尾为 $o(Y/\log X)$，$m=1$ 项仍待估计。 [#2279]
- 给出精确有限的 deletion-closure 反例，界定 Gram denominator 可使用的支撑。 [#3382]

更早的结果在固定长短指数矩形 $eta_0>2alpha_1, eta_1<1$ 内保留 exact inert-squarefree support 的 signed asymptotic。 [#2190]

## 6. 与核心障碍的关系

- **LP 与 joint-nonregular prime 数量**：none。局部条件均值与遗漏惰性素数的能量可见，所给结论是这些切片的 projection 和 covariance。 [#1664] [#2087]
- **覆盖问题 (N) 与 Proposition H**：none。固定地址的零比例及其局部替代类别限于 Boolean subband。 [#2067]
- **pointwise every-n**：有实际 targets 的局部下界与方法障碍。正比例标签对、固定 progressions 与零比例结论均未给逐 $n$ 覆盖。 [#1819] [#2063] [#2067] [#2087]

## 7. 路线状态

**ACTIVE**。近期研究缩小了原生 signed error 的待处理区间，近均衡物理 discrepancy 的 $m=1$ 项及扣除 projection 后的 excess covariance 仍待证。 [#2087] [#2253] [#2279]

## 8. 建议处置

- **Spine**：建议由 owner 审阅 ledger 的八条候选，保留每项各自的 slice、majorant class 与 verification 限定。 [#553] [#661] [#769] [#1664] [#1819] [#1897] [#2063] [#2111]
- **作为记录保留**：保留 covariance 校正、覆盖比例、精确 signed 支撑范围、剩余 resonance 项和 Gram deletion-closure 反例。 [#2087] [#2164] [#2190] [#2279] [#3382]
- **建议归档**：本路线 ledger 中没有 `SUPERSEDED`、`DUPLICATE` 或 `DRIFT` 记录，无特定 PR 归档建议。

## Ledger disagreements

引用范围内未发现需改判的 ledger row。moving-shift theorem 的 cutoff 修正已经记入 ledger，NONE 的 verification 也随相应结果保留。 [#2063] [#1664]

[#256]: https://github.com/Samsen879/a303656/blob/c79dbb5a3682cff00e49d2335f7df89e4fc2c3ab/analysis/r12_complete_actual_quotient_mean/README.md#L3
[#301]: https://github.com/Samsen879/a303656/blob/dfa42c4c091c42a8a2b243cf6f16ac1e2aed2c68/analysis/research/r12_switch_coverage_envelope/README.md#L3
[#304]: https://github.com/Samsen879/a303656/blob/b21b686476509f20e0e0f76c27b358c28117b391/analysis/research/r12_smooth_pair_scale_capture_barrier/README.md#L5
[#305]: https://github.com/Samsen879/a303656/blob/5f3fb72486e23815c47975bd1282cfb08d2bbecf/analysis/research/r12_frozen_product_pair_sieve/README.md#L3
[#553]: https://github.com/Samsen879/a303656/blob/d0fe6d7d58254808cf6b1e792a6a8f70dfb93614/analysis/native-boolean-pair-sieve-pi-gap/README.md#L10
[#661]: https://github.com/Samsen879/a303656/blob/f307bfd85f6d8f97173e1b71c0a49a83a0c9c834/analysis/r12-cross-label-absolute-boolean-barrier/proof.md#L1
[#769]: https://github.com/Samsen879/a303656/blob/92c2a50c4eb015331ab439a556666e93cc0238c9/analysis/r12-boolean-sieve-growing-precision-mean-saturation/README.md#L3
[#1664]: https://github.com/Samsen879/a303656/blob/ac355b91da74bad52030bc287cc7196a08e19565/analysis/analysis/native-complete-local-l2-projection/README.md#L1
[#1819]: https://github.com/Samsen879/a303656/blob/8c3b4a873d7412de90402928f78a08020724ebb0/analysis/analysis/native_kappa_one_direction_natural_order/README.md#L108
[#1897]: https://github.com/Samsen879/a303656/blob/fa852fcda120256ec473d1c5f6ace7622f155da1/analysis/analysis/native-sieve-sos-restriction-optimality/README.md#L3
[#2063]: https://github.com/Samsen879/a303656/blob/ade80b3df00823b1f638c37b96dda91706498397/analysis/native-boolean-split-smooth-moving-shift/README.md#L3
[#2067]: https://github.com/Samsen879/a303656/blob/4568d8cbe2eed0d5c761f2b5e83a5a837041c740/analysis/native-boolean-literal-zero-floor-and-cover/README.md#L3
[#2087]: https://github.com/Samsen879/a303656/blob/3559721b48d45cc15be4dd66556ded05fb052cd0/analysis/native-full-boolean-covariance-floor-exact-conditional-projection/README.md#L3
[#2111]: https://github.com/Samsen879/a303656/blob/aeeab7e11c4711ee9c19a75d4ed8ed5ef94f727a/analysis/native-pair-selberg-square-level-obstruction/README.md#L13
[#2164]: https://github.com/Samsen879/a303656/blob/db5a8fcd603f70b669735731e155993613978600/analysis/n4-signed-long-product-triangle-coverage/README.md#L1
[#2190]: https://github.com/Samsen879/a303656/blob/c5b1bdd2e022df377cc4345cf5b1a5e23a5097b0/analysis/n4-exact-inert-support-switch-half-level/README.md#L1
[#2253]: https://github.com/Samsen879/a303656/blob/a76acba63bb66337308311f43d78393f1a3de10b/analysis/boolean-native-arithmetic-support/README.md#L1
[#2262]: https://github.com/Samsen879/a303656/blob/55fb1d35b62eba2239b39e6b576a9f89d937dde7/analysis/boolean-native-fused-endpoint-slope/README.md#L1
[#2270]: https://github.com/Samsen879/a303656/blob/ffa5debb650fb8ce4bcd655d7f586bd98089785a/analysis/boolean-native-er-resonance-switch/README.md#L1
[#2279]: https://github.com/Samsen879/a303656/blob/cb65d4e52960e9fce33488225738ba4c9545b9ce/analysis/boolean-native-total-removed-divisor-cancel/README.md#L1
[#3382]: https://github.com/Samsen879/a303656/blob/ac345a08895c9f014b8970fa04e647c4c2e58ec9/analysis/a303656-audit-767-764-deletion-closure/PROOF.md#L7
