# PELL_JR

## 1. 研究范围

这条路线一方面在特定 Pell 整数族上同时构造若干已指定的两平方正项，并用 CRT 固定 H91 的 47 个负条件。Pell-250、Pell-75、Pell-29 与其他辅助 conic 各自给出可区分的整数族，同一族内的正项数才是联合见证。另一方面，JR 系列在原轨道 $n_j=70u_j^2+4=42v_j^2+32$ 上研究实际模数的 full return，以及指定残差 $n_j-s$ 在惰性素数处的精确奇赋值。反射方法处理通过 split-square test 的标签，硬位移 $2,6,10$ 仍要求在同一 return 上同步。 [#213] [#457] [#463] [#766] [#3536] [#3557] [#3563] [#3569]

## 2. 时间线与计数

按冻结账本最终 `route` 和 `created_at`（UTC）统计，共 **178** 条。首条为 [#213]（2026-11-29T12:01:54Z），末条为 [#3714]（2026-12-04T15:12:05Z）。GitHub 快照状态均为 open draft。

| 字段 | 分布 |
|---|---|
| `status` | `SUPPORTING` 174，`SPINE_CANDIDATE` 3，`ABANDONED` 1 |
| `claim_type` | `PROVED` 164，`FINITE` 7，`CONDITIONAL` 6，`UNKNOWN` 1 |
| `polarity` | `NEGATIVE` 128，`POSITIVE` 48，`NEUTRAL` 2 |

## 3. 最强结果

下列核验等级来自冻结账本。逐字引文取自固定 head，核验范围见 [REPLAY.md](REPLAY.md)。

- **[#213] · `PROVED`**。在 CRT 固定的 Pell-250 无限整数族上，同一 $t$ 的正偏移是 $0,1,5,13,16,17,18,26,29$，保留全部 47 个负条件及 $2t+73$ 的指定余数。账本 `INDEPENDENT_REPLAY`，所列 [#702] 的正文明确记录重建原 CRT 并复验九条恒等式及 47 个负门。 [源文][q213]

  > nine exhibited positive shifts, rather than six, and keeps all 47 negative shifts.

- **[#457] · `PROVED`**。在指定 Pell-75 指数 progression 上，偏移 8 与原六项同取，保留 47 个负条件。$v_{67}(t+1)=1$ 将此族与 Pell-250 九正族分开。账本 `INDEPENDENT_REPLAY`，扩展见 [#459]。 [源文][q457]

  > The positive shifts are \(0,5,8,17,18,26,29\).

- **[#469] · `PROVED`**。在 [#463] 的 offset-4 族原 CRT progression 上用 half-power 恒等式加 offset 16，得到同一整数上的八正项、47 个负条件和原 $e=73$ 余数。账本 `SELF_CHECK`。 [源文][q469]

  > The existing offset-4 Pell family has eight simultaneous positive shifts.

- **[#766] · `PROVED`**。在直连 conic 的 genus-one 参数条件取 $\lambda=29/9$，得到另一个 Pell-29 八正族，同一 $t$ 同时实现 $+9,+16$ 和旧六项并保留 47 个负条件。账本 `SELF_CHECK`。 [源文][q766]

  > This new family has two simultaneous explicit Gaussian norm identities on the same target and all original 47 exclusions.

- **[#3536] · `PROVED`**。原轨道的每条实际指标 progression 都能为 $n_j-34$ 添加避开预先指定有限素数集的奇赋值见证，因此逐模归约 JR4 到 JR3。它还证明固定有限全层菜单可删标签 $(2,2)$，并保留产生位移 28 的两个标签。账本 `SELF_CHECK`。 [源文][q3536]

  > 四行在同一个普通指标同时失败。

- **[#3563] · `PROVED`**。对所有非负 $a,b$ 且 $s=3^a+5^b>32$，$15(s-4)(s-32)$ 为平方恰发生于 $s=34,52,754$。四个高指数 charts 用同步 residue triples 排尽，低指数与奇偶切片见 [#3560] [#3561] [#3562]。账本 `SELF_CHECK`；反射用途见 [#3557]，Lean 条目见 [#3599]。 [源文][q3563]

  > giving shifts 34,52,754.

- **[#3566] · `PROVED`**。对原轨道所有至多 2049-bit 的实际模数，存在无限 full-return progression 同时使 $2,6,10,34,52,754$ 的正残差有惰性奇赋值。若每个素因子 $q<5{,}079{,}089{,}253$，界为 2137 bits。依赖固定 high/low panel [#3564] [#3565]，账本 `SELF_CHECK`。 [源文][q3566]

  > Hence all native M of at most 2049 bits are covered with no assumption on smoothness.

- **[#3569] · `PROVED`**。给出偶 $B$ 的实际 modulus tower，完整阶为 $2\operatorname{lcm}(1,\ldots,B)$。偶 $B\ge10$ 时，硬位移的奇赋值见证要求 $p>2B-1$，故任何固定有限素数面板在充分高层失效。三个 split 位移仍能在同一嵌套 progression 加入。账本 `SELF_CHECK`。 [源文][q3569]

  > \(2,6,10\) has \(p>2B-1\).

- **[#3714] · `PROVED`**。在原 211 arm 固定 primitive label 53 和相位 1593，joint index 的强整除给出真素数算术级数上出现的无限排除指数类 $E=460u$。实际对照 $p=24379$ 的 $I(460)=1$，未约化的 $I(24380)=24379$。使用 Dirichlet 定理，账本 `SELF_CHECK`。 [源文][q3714]

  > class for label 53; uniform coverage of the 211 arm remains open.

## 4. 负结果与障碍

- Pell-250 九正族尚缺七项的统一坐标。辅助 conic 的互不相交性禁止把各族的证书拼成同一 $t$；函数域统一公式的排除也只约束该公式类。[#213] [#457] [#463] [#469]
- 原保护 $+10$ 子轨道 $k=20487+27532j$ 的惰性面板搜索检查了 1,440,469 个候选，到 $10^8$ 为止不能全覆盖；该界外的素数不在证书范围。在另一项搜索，$k=14809874775616$ 的两 mandatory-square residuals 均仍 `UNKNOWN`。[#1215] [#375]
- 固定 panel 在 tower 上失效；此外，真实 53-phase 的相位冲突可先于奇深度检验出现。个别模数取得 depth one，不能替代原 JR3 全模数的同步要求。[#3569] [#3676] [#3714]

## 5. 前沿

按 spec 取 `superseded_by` 为空的 `SPINE_CANDIDATE` 或 `SUPPORTING`，且 `claim_type` 属于 `PROVED`、`CONDITIONAL`、`FINITE`，共 **177** 条。以下按创建顺序列最新四项。

| PR | 仍成立的范围 |
|---|---|
| [#3703] | 真 shift-6 素数 $8723387$ 可匹配 283 的指定相位；扩展面板在高 3-depth 的余支留下两个有 support 限制的配置。 |
| [#3708] | 两条余支上的 mixed-trace criterion 可检查指定 supported mark 的取向及终端深度，无需分解 exterior scalar order。 |
| [#3711] | rank-two ideal index 检查同一个 primitive root；所需相位 1593 在真实 reduced exponent 460 上给 index 1。 |
| [#3714] | 把 label 53 的 joint-index 排除扩展到指定无限指数类；211 arm 的统一覆盖仍开放。 |

原账本的三项 spine candidates 是 [#3536] [#3563] [#3569]。对 $\gcd(\operatorname{ord}_M(T),29\cdot53\cdot239)=1$ 的模数，另有三枚硬位移素数 $211,479,59$ 同步的无限 return 结果。 [#3544]

## 6. 与核心障碍的关系

- **LP 与 joint-nonregular 素数计数** — none。实际 Pell return 的局部证书与原问题对所有 residue classes 的 LP 或素数总数上界之间无已给出的归约。[#3536] [#3566] [#3569]
- **covering problem (N) 与 Proposition H** — none。cofinal tower 排除的是三硬位移在这条轨道上的固定有限 witness panel；split-label 分类约束的是 $s>32$ 的反射条件。[#3563] [#3569]
- **pointwise every-$n$** — 给出特定轨道上固定有限菜单可删标签及六指定残差的同时失败。全原标签菜单和任意整数的可表示性仍开放。[#3536] [#3566] [#3569]

## 7. 路线状态

**ACTIVE**。冻结记录保留了可沿用的 Pell family 和 split-label classification，且已有两个具体 JR3 余支和精确相位障碍；全模数 JR3 尚开放。 [#213] [#3563] [#3703] [#3714]

## 8. 处置建议

- **spine**：候选 [#3536] [#3563] [#3569]。为分类与 tower 保留其依赖证书及归约的原量词。 [#3560] [#3561] [#3562] [#3564] [#3565]
- **保留记录**：保留 Pell-250 及其复验、另几条严格分开的整数族、实际模数覆盖阈值和 JR3 余支的相位边界。 [#213] [#702] [#457] [#463] [#469] [#766] [#3566] [#3703] [#3708] [#3711] [#3714]
- **归档候选**：保留未决接口 [#375] 的检索记录与 `UNKNOWN` 标记，供回溯。

**Ledger disagreements** — 未发现需调整的分类。对 [#213]，[#702] 的主论题是有效界，正文另有九正及 47 负的复验说明；复验等级只归于该范围。

[#213]: https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/README.md
[#375]: https://github.com/Samsen879/a303656/blob/50e332e0cadcae204e5b429bf951744419217fd1/analysis/.r12_residual_interface/README.md
[#457]: https://github.com/Samsen879/a303656/blob/50875466a9dec390b98e73647e2fe471934e2c61/analysis/pell75_seven_positive/README.md
[#459]: https://github.com/Samsen879/a303656/blob/5e6102db07973740a14f1847a37bef94e7c828a0/analysis/pell75_projection_classification/README.md
[#463]: https://github.com/Samsen879/a303656/blob/1a4f8ff2caa2592182c7108855c38464877d7165/analysis/three_disjoint_pell_conics/README.md
[#469]: https://github.com/Samsen879/a303656/blob/d95075e04fe987fab864cbdc270496a0d677f941/analysis/pell_power_obstruction_eight/README.md
[#702]: https://github.com/Samsen879/a303656/blob/74f7ed6e465bd78c776cd9c3ab0eb5e6953faddc/analysis/pell-plus9-degenerate-form-effective-bound/README.md
[#766]: https://github.com/Samsen879/a303656/blob/f7270c4fe73f4cde7fa0902069ec9ec3fd63cdfb/analysis/r12-pell29-eight-positive-genus-one-selection/README.md
[#1215]: https://github.com/Samsen879/a303656/blob/8eb36d32ed988e4a38c834e01dda0c671d5a122c/analysis/pell250-no-cover-primes-through-100m/README.md
[#3536]: https://github.com/Samsen879/a303656/blob/836925fcd701228b11ccfadc9731c90cf5fc2ea4/analysis/r10-05-fresh-lr34-jr3-reduction/PROOF.md
[#3544]: https://github.com/Samsen879/a303656/blob/be1f46a91f2638798c0e97daebaa39e7cb7453cb/analysis/jr4-native-joint-235-smooth-returns/PROOF.md
[#3557]: https://github.com/Samsen879/a303656/blob/54b1bdd24365654e7fa53b13f489f51fc65e0533/analysis/pell-split-fresh-52-754/PROOF.md
[#3560]: https://github.com/Samsen879/a303656/blob/58e6718cf266d75118f9d5afcbb27f0774f75fa9/analysis/pell-split-label-small-slices/PROOF.md
[#3561]: https://github.com/Samsen879/a303656/blob/41e92f87753f128104eb7f2ca115d0dc9edd5a41/analysis/pell-split-label-b7154/PROOF.md
[#3562]: https://github.com/Samsen879/a303656/blob/695148696c7979194a4d412b77b62f7e244604c7/analysis/pell-split-label-odd-b-closure/PROOF.md
[#3563]: https://github.com/Samsen879/a303656/blob/4aa5f66b167ed03eefc2000f4f4ecaa66a6d4e60/analysis/pell-split-label-full-classification/PROOF.md
[#3564]: https://github.com/Samsen879/a303656/blob/67d831f09d15a83376a3026936f91f243d9afcba/analysis/jr6-high-order-hall-panel/PROOF.md
[#3565]: https://github.com/Samsen879/a303656/blob/738eaab32a0f9b1fd0c5a126ce45bed7855bacac/analysis/jr6-mixed-prime-order-panel/PROOF.md
[#3566]: https://github.com/Samsen879/a303656/blob/4d8f245afbd330944e7dad853af2d33b2a3a1d3c/analysis/jr6-native-factor-budget/PROOF.md
[#3569]: https://github.com/Samsen879/a303656/blob/d60451eee997c05a936afb636c46af5f9a0eefb5/analysis/jr6-native-lcm-return-tower/PROOF.md
[#3599]: https://github.com/Samsen879/a303656/blob/f11183a12389ff8662b000f7310f55f533f279a4/analysis/lean-complete-split-label-classification/README.md
[#3676]: https://github.com/Samsen879/a303656/blob/3daff210294b711feb5217154ee7e7039be6e991/analysis/jr3-even709-independent-53-phase-obstruction/PROOF.md
[#3703]: https://github.com/Samsen879/a303656/blob/9e3f6df404a2d331906696315aab001e2d4978e3/analysis/jr3-high3-47-phase-repair/PROOF.md
[#3708]: https://github.com/Samsen879/a303656/blob/9d2d2b8503aae3bf2c0356b8e1bd4f8783e2c9d1/analysis/jr3-supported-arms-mixed-trace/PROOF.md
[#3711]: https://github.com/Samsen879/a303656/blob/813ef2e0d9f12e5ce14ee7aa9a46aa861dd3e730/analysis/jr3-supported-arms-quadratic-intersection/PROOF.md
[#3714]: https://github.com/Samsen879/a303656/blob/b0f89911e89318fcfe427bf65e0b82e60a4a7684/analysis/jr3-order53-joint-index-strong-divisibility/PROOF.md
[q213]: https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/README.md#L3
[q457]: https://github.com/Samsen879/a303656/blob/50875466a9dec390b98e73647e2fe471934e2c61/analysis/pell75_seven_positive/README.md#L1
[q469]: https://github.com/Samsen879/a303656/blob/d95075e04fe987fab864cbdc270496a0d677f941/analysis/pell_power_obstruction_eight/README.md#L1
[q766]: https://github.com/Samsen879/a303656/blob/f7270c4fe73f4cde7fa0902069ec9ec3fd63cdfb/analysis/r12-pell29-eight-positive-genus-one-selection/README.md#L3
[q3536]: https://github.com/Samsen879/a303656/blob/836925fcd701228b11ccfadc9731c90cf5fc2ea4/analysis/r10-05-fresh-lr34-jr3-reduction/PROOF.md#L90
[q3563]: https://github.com/Samsen879/a303656/blob/4aa5f66b167ed03eefc2000f4f4ecaa66a6d4e60/analysis/pell-split-label-full-classification/PROOF.md#L3
[q3566]: https://github.com/Samsen879/a303656/blob/4d8f245afbd330944e7dad853af2d33b2a3a1d3c/analysis/jr6-native-factor-budget/PROOF.md#L7
[q3569]: https://github.com/Samsen879/a303656/blob/d60451eee997c05a936afb636c46af5f9a0eefb5/analysis/jr6-native-lcm-return-tower/PROOF.md#L84
[q3714]: https://github.com/Samsen879/a303656/blob/b0f89911e89318fcfe427bf65e0b82e60a4a7684/analysis/jr3-order53-joint-index-strong-divisibility/PROOF.md#L136
