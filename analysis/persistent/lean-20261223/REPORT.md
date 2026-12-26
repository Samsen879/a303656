F1–F7 已完成，F8 已将 A2 归约到引理 8 的底数 5 版本，并证明 W 的两个矩估计足以推出 V。

## 已形式化的定理

|Lean 名称|原文出处|
|---|---|
|`AC.adapted_iff`、`AC.adapted_slice`|D-CRIT §3，L50–53|
|`AC.normalize`、`AC.badFactor_mass`、`AC.charge_le`、`AC.r_le`|D-CRIT §§3–4，L54–68、90|
|`AC.P_step`、`AC.P_marginal`、`AC.prefix_atom`、`AC.final_mass`|D-CRIT §3，L54–61|
|`AC.lemma32`、`AC.exists_uncovered`|D-CRIT §3 式 (2)–(3)，L63–75|
|`AC.inflate`、`AC.density_inflation`|D-CRIT §4 式 (4)，L83–90|
|`AC.Grid.Fits.trace_count`、`AC.Grid.Fits.trace_le`|D-CRIT §2 (1)，L30–46|
|`AC.Grid.pair_identity`、`AC.Grid.pair_le`|D-CRIT §5 (7)–(8)，L111–131|
|`AC.second_le_psi`、`AC.subfamily_second`|D-CRIT §§4–5 (5)、(9)，L92–137 与 TARGET §2 L36–49|
|`AC.IP.periods`、`AC.IP.support_nonempty`、`AC.value_exp`|dossier §2.1 L73–81，D-CRIT §2 L15–28|
|`AC.IP.fibre_nat`、`AC.IP.partition`、`AC.IP.row_formula`、`AC.IP.row_class`、`AC.IP.fibre_matching`|dossier §2.1 L77–86|
|`AC.IP.weight_eq`、`AC.IP.weight_bound`、`AC.IP.lifted_density`|D-CRIT §2 L24–28，TARGET §2 L23|
|`AC.Grid.sliceCard_eq`、`AC.IP.count_bound`、`AC.IP.trace_one`|D-CRIT §2 式 (1)，L30–46|
|`AC.avoids_iff`、`AC.bill_eq`|dossier §2.2 L90–108，TARGET §2 L46–54|
|`AC.second_le_Phi`、`AC.Phi_le_Psi`、`AC.dcrit_phi`|D-CRIT §§4–5 式 (5)、(6)、(9)|
|`AC.dcrit`、`AC.dcrit_period`、`AC.finite_certificate`|D-CRIT §§2–6，尤其 L103–107、131–137、153–161|
|`AC.subpanel_bound`|D-CRIT §10 L395，TARGET §2 L46–54|
|`AC.extension12`、`AC.extension14`、`AC.extension44`|D-CRIT §10 L395–418、458–460|
|`AC.from_tail`、`AC.tail_implies_N`|TARGET §2 L50–54、§3 L60–61，D-CRIT §10 L460|
|`AC.Small.fractions`、`AC.Small.adaptive_values`|D-CRIT §10 L448|
|`AC.Grid.C_eq_star`、`AC.tailBill_pairs`、`AC.group_cells`|ENERGY §2 L59–67 (E4)|
|`AC.strict_iff_weak`、`AC.jointCut_bill`、`AC.tail_iff_joint`|ENERGY §§1–2 L14–20、L82|
|`AC.E1_exact`、`AC.E1_cyclo`|ENERGY §1 L5–12 (E1)|
|`AC.stair_square`、`AC.Energy.collapse`、`AC.Energy.signed_pair`|ENERGY §1 L22–38、§2 L63–80|
|`AC.Energy.E2_finite`、`AC.Energy.T_iff_equal`|ENERGY (E2) L22–38、L55–82，TARGET L41–54|
|`AC.Positive.b_pos`、`AC.Positive.cap_bound`、`AC.Positive.cap_exact`|ENERGY §3 L84–106|
|`AC.Positive.E3_panel`、`AC.Positive.E3_equal_panel`、`AC.Positive.plus_implies_T`|ENERGY (E3) L40–55、L94–106|
|`AC.Energy.E5`、`AC.Energy.E7`|ENERGY §4 L110–126|
|`AC.Positive.E8_finite`、`AC.Positive.E8_panels`、`AC.Positive.E8`|ENERGY §4 L128–130|
|`AC.Shape.Y1_mem`、`AC.Shape.Y1`、`AC.Grid.shape_unique`|SHAPES (Y1) L7–11、L42|
|`AC.Grid.shape_axes`、`AC.Ratio.Y2`、`AC.Ratio.Y2_native`|SHAPES (Y2) L12–18、L42–46|
|`AC.Ratio.numerator_shape`、`AC.Ratio.cellBill_shapes`|SHAPES §§1 L18–24、L47|
|`AC.Ratio.E6_finite`、`AC.Ratio.E6_panel`、`AC.Ratio.E6`|ENERGY §4 (E6) L117–124|
|`AC.Ratio.Gamma_split`、`AC.Ratio.J_pos`、`AC.Ratio.X_expansion`|SHAPES L18–32、L47|
|`AC.Ratio.Y3_finite`、`AC.Ratio.Y3_native`、`AC.Ratio.T_iff_ratio`|SHAPES (Y3) L34–47，TARGET L41–54|
|`AC.Ratio.Y4_finite`、`AC.Ratio.Y4_native`、`AC.Ratio.E6_square`|SHAPES (Y4) L49–58|
|`AC.Ratio.bucket_gcd`、`AC.Ratio.Y5_panel`、`AC.Ratio.Y5_native`|SHAPES (Y5) L62–77|
|`AC.Sieve.compute_eq`、`AC.Sieve.intermediate_nonneg`、`AC.Sieve.round_bounds`|SHAPES L62–66|
|`AC.Ratio.array_panel`、`AC.Ratio.directions`、`AC.Ratio.via_array`|SHAPES L72–79|
|`AC.stair_lebesgue`、`AC.Energy.U_integral`、`AC.Energy.E2_lebesgue`、`AC.Energy.T_iff_integral`|ENERGY L22–38、55–82，阶梯和与 [0,∞) 上实积分的等价性|
|`AC.Positive.E3_limit`、`AC.Positive.E3_limit_panel`|ENERGY L40–55、84–106，极限形式与有限截断界|
|`AC.E2_Y3`、`AC.E2_Y3_panel`、`AC.T_iff_limits`|ENERGY L22–38、SHAPES L34–47，同一 M 下 (E2)=(Y3) 以及两极限的等价改写|
|`AC.Local.beta_pos_iff`、`AC.Local.coset_beta`|ACP model.py L4–7、L22–33，R4 L10–11|
|`AC.Local.period9`、`AC.Local.period25_two`、`AC.Local.two_uniform`、`AC.Local.mass2_fixed`|ACP REPORT L49，R4 L11|
|`AC.Local.L2_two`、`AC.Local.L2_two_low`、`AC.Local.two_pattern`、`AC.Local.choose_two`、`AC.Local.support2_cylinder`|R4 L11、L13，ACP REPORT L49|
|`AC.Local.beta_unit`、`AC.Local.beta_split`、`AC.Local.beta_inert`、`AC.Local.bad_fibre`|R4 L9、L13，ACP model.py L36–48|
|`AC.Local.period25_three`、`AC.Local.mass3_eq`、`AC.Local.L2_three_safe`、`AC.Local.three_point`、`AC.Local.L2_three`|R4 L11，ACP REPORT L50|
|`AC.Local.f_congr`、`AC.Local.summand_mul`、`AC.Local.f_pos_iff`、`AC.Local.LP_iff`|ACP model.py L4–7、L59–99，DOSSIER L46–48|
|`AC.Small.minimum120`、`AC.Small.moments120`|ACP REPORT L70，核验最小值 7/15、四个取等余数、均值 1 和二阶矩 107/96|
|`AC.Local.InertMod.period_odd`、`AC.Local.f_resample`、`AC.Local.L2_truncate`、`AC.Local.L2_truncate_pos`|R4 L12，固定同一整数目标，含 m=1、49、19 的实例|
|`AC.Local.mem_active`、`AC.Local.glue`、`AC.Local.synchronize`、`AC.Local.P1_positive`|R4 L13，ACP REPORT L49、L52|
|`AC.Local.P1_alternative`、`AC.Local.P1`、`AC.Local.P1_panel`、`AC.Local.N_implies_LP`|R4 L13，ACP REPORT L52、L56–57，DOSSIER L46–54|
|`AC.Local.tail_implies_LP`|D-CRIT §10、TARGET L41–54、R4 L13 的条件合成|
|`AC.IntCRT.unique_class`、`AC.IntCRT.obstruction_iff`、`AC.IntCRT.integer_point`、`AC.IntCRT.integer_CRT_for`|R4 L16，整数 CRT 的单点及选定指数集合版本|
|`AC.IntCRT.integer_CRT`、`AC.IntCRT.genuine_integer_CRT`|R4 L16，DOSSIER L26–30、L56|
|`AC.Small.F120` 与 `AC.Small.raw120` 的独立重放|ACP model.py L22–48、L59–99，数值见 AUDIT.md|
|`AC.IntCRT.lift_counts`、`AC.IntCRT.spare`、`AC.IntCRT.tame_lift`、`AC.IntCRT.L1_lift`|R4 L9、ACP REPORT L42–43，p² 上选出同一 lift|
|`AC.IntCRT.all_parities`、`AC.IntCRT.cover_iff`、`AC.IntCRT.CRT_from_all_classes`、`AC.IntCRT.no_obstructions`|R4 L9、L16，固定所有 targets 后合并四个 parity，及避点对全称障碍的限制|
|`AC.Local.depth_three`、`AC.Local.depth_four`、`AC.Small.shared_phase`|R4 L20–30 的精度限定和三个真实相位的复验|
|`AC.Limit.cylinder_mass`、`AC.Limit.proj_integral`、`AC.Small.profinite120`|R2 L9 及 dossier L46–48，有限投影与 q=120 检验|
|`AC.Limit.LP_iff_null`、`AC.Limit.POS_iff_LP`|R2 L9，后者显式以 ZeroLaw 为假设|
|`AC.Limit.density_of_windows`、`AC.Limit.V_density`、`AC.Limit.chain`|R1 L17–21、dossier L46–54，V 和合成均为条件式|
|`AC.Limit.finite_pos_project`、`AC.Limit.finite_zero_lift`、`AC.Limit.finite_zero_limit`、`AC.Limit.POS_implies_LP`、`AC.Limit.zeroLaw_iff`|R2 L9，有限零见证蕴含极限零，且 POS 蕴含 LP|
|`AC.Limit.mem_pairs`、`AC.Limit.r2_pos`、`AC.Limit.mem_domain`、`AC.Limit.W_pos`、`AC.Limit.W_zero`|Lane V PDF 第 5、29 页，完整指数域与式 (I.1)|
|`AC.Limit.full_period`、`AC.Limit.window_error`、`AC.Limit.periodic`|Lane V PDF 第 30 页 §7.2，R1 L17–21|
|`AC.Limit.small_frequency`、`AC.Limit.I4a_fixed`、`AC.Limit.I4a`|Lane V PDF 第 30 页 (I.4a)，保留积分误差|
|`AC.Limit.integral_sq`、`AC.Limit.energy_zero`、`AC.Limit.tail_mass`、`AC.Limit.V_of_I3`|Lane V PDF 第 29–30 页 (I.3)–(I.4) 的条件推导|
|`AC.Limit.chain_I3`、`AC.Small.mask_test`|R1 L17–21、R2 L9，条件合成和定模检验|
|`AC.Limit.beta_crt`、`AC.Limit.powerAt_project`、`AC.Limit.continuous_eventualPower`、`AC.Limit.proj_power_large`|A2 PDF 第 4 页 §2，真实平方对和 eventual powers|
|`AC.Limit.output_integral`、`AC.Limit.summand_beta`、`AC.Limit.finite_count`、`AC.Limit.rho_cylinder`、`AC.Limit.finite_eq_mass`|R2 L9，F_q=qρ(柱集)，f_q=πF_q|
|`AC.Limit.K_eq_range`、`AC.Limit.support_finite`、`AC.Limit.LP_iff_full`、`AC.Limit.off_support_zero`、`AC.Limit.zeroLaw_on_K`|A2 PDF 第 13 页 L40–42，R2 L9，支集与点态零集|
|`AC.Limit.test_dvd`、`AC.Limit.mixed`、`AC.Limit.difference`、`AC.Limit.cond_finite`|V PDF 第 18 页 (18)，任意正模数的投影和正交恒等式|
|`AC.Limit.along_martingale`、`AC.Limit.along_ae`、`AC.Limit.convergence_iff`、`AC.Limit.A2_iff_bound_zero`|A2 PDF 第 3、8 页，V §4.2，鞅与一致二阶矩条件|
|`AC.Limit.cond_limit`、`AC.Limit.rho_withDensity`、`AC.Limit.support_ac_iff`|A2 PDF 第 3、8 页、V PDF 第 20 页，条件密度公式与支集上的绝对连续性|
|`AC.Limit.energy_eq`、`AC.Limit.I4a_difference`、`AC.Limit.V_of_bound`|V 式 (I.3) 第二等式及式 (I.4a) 的条件证明|
|`AC.Romanoff.weight_bound`、`AC.Romanoff.prime_weight_bound`、`AC.Romanoff.horizon`|A2 引理 6，V 的 T1，收敛证明采用较宽的对数平方界|
|`AC.Romanoff.period_iff`、`AC.Romanoff.axis_order`、`AC.Romanoff.T1_summable`、`AC.Romanoff.T2_summable`|A2 PDF 第 4、7 页，V PDF 第 11–12 页 T1–T2，定性收敛|
|`AC.Quad.linear_atom`、`AC.Quad.entry_price`、`AC.Quad.pair_bound`、`AC.Quad.kernel_le`|V 第 14、18 页，用包含偶数的除数和上界控制二次型之差|
|`AC.Quad.kernel_identity`、`AC.Quad.V16`、`AC.Quad.power_atom`、`AC.Quad.collision`、`AC.Quad.mean_divSum`|V 式 (16) 与 A2 第 8 页的指数平均|
|`AC.Quad.second_upper`、`AC.Quad.bounded`、`AC.Limit.convergence`|A2 第 8 页，有限二阶矩一致有界、阶乘层 L² 和几乎处处收敛|
|`AC.Limit.A2_density`、`AC.Limit.A2_projection`、`AC.Limit.A2_iff_support`、`AC.Limit.A2_iff_zero_on_support`|A2 主定理 A 的第 1、2 项和第 3 项的等价改写|
|`AC.Limit.Aloc`、`AC.Limit.C_eq`、`AC.Limit.I3_iff`、`AC.Limit.V_from_I3`|V 第 18、20、29 页，绝对连续、能量差及条件推论|
|`AC.Limit.checked_chain`、`AC.Limit.tail_density`|条件推论，将支集内零集零测、(I.3) 第一等式与 (N) 或旧证书和尾条件合并|
|`AC.Precision.axis_stride`、`AC.Precision.local_period`、`AC.Precision.cutoff_primes`、`AC.Precision.cutoff_depth`|A2 命题 13，公共步长与显式截断模数|
|`AC.Precision.spin_inj`、`AC.Precision.spin_red`、`AC.Precision.single_reduce`、`AC.Precision.two_reduce`|A2 命题 13，完整剩余类和共同指数的降层平均|
|`AC.Precision.stabilize`、`AC.Precision.finite_stable`、`AC.Precision.f_stable`|A2 命题 13，幂和与两平方卷积在全部更高精度稳定|
|`AC.Precision.two_mass`、`AC.Precision.law_trim`、`AC.Precision.Prop13`、`AC.Precision.cond_complete`|A2 第 13 页，完整素数坐标的边缘律和条件期望|
|`AC.Precision.past_full`、`AC.Precision.low_cond`、`AC.Precision.low_zeros`|A2 第 12–13 页，完整素数坐标的滤过与有限零柱集|
|`AC.Precision.tangent`、`AC.Precision.relative_algebra`、`AC.Precision.inherit_bound`、`AC.Precision.A2_17`|A2 定理 11，式 (16) ⇒ (17)|
|`AC.Precision.mark_limit`、`AC.Precision.detect`、`AC.Precision.A2_19`|A2 定理 12，给定 (17) 的条件证明|
|`AC.Precision.A2_from_relative`、`AC.Precision.positive_iff`、`AC.Precision.density_from_relative`|A2 主定理 A 与式 (2) 的条件推论，合成 (N) 和 (I.3)|
| `AC.Tail.large_eq`、`AC.Tail.orderTail_eq`、`AC.Tail.frozen_atom`、`AC.Tail.weighted_kernel` | A2 第 8–11 页，删除小素数幂，固定过去后的带权碰撞界 |
| `AC.Tail.finite_local`、`AC.Tail.finite_relative`、`AC.Tail.relative_tail`、`AC.Tail.A2_16` | A2 第 11–12 页，定理 9 的一致界推出式 (16) |
| `AC.Tail.weight_drop`、`AC.Tail.tail_horizon`、`AC.Tail.tail_band`、`AC.Tail.T9` | A2 第 8–9 页，引理 8 ⇒ 定理 9 的底数 5 版本 |
| `AC.Tail.A2_of_L8`、`AC.Tail.POS_iff_LP_of_L8`、`AC.Tail.density_of_L8`、`AC.Tail.from_tail` | R2 L9、R1 L17–21、D-CRIT §10 的条件合成 |
| `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147` | A2 式 (11)、(16) 的有限实例 |
|`AC.Limit.empirical_mixed`、`AC.Limit.first_mixed`、`AC.Limit.second_periodic`、`AC.Limit.expand_error`|V 第 19 页 §4.3，闭区间上逐类求和与混合矩|
|`AC.Limit.first_profile`、`AC.Limit.profile_error`、`AC.Small.window120`|V 第 18–19 页，实际周期函数和约数投影的无条件实例|
|`AC.Limit.error_iff_second`、`AC.Limit.I3_iff_second`、`AC.Limit.V_by_moments`|V 第 19、29 页，在一阶矩条件下 (I.3) 与二阶矩的等价性及条件推论|
|`AC.Limit.from_inputs`|R1 L17–21、R2 L9、TARGET L41–54 的条件合成|

## FINDINGS

未发现新的数学错误。已在 Lean 中重放 R4 指出的两处限定，详见 [FINDINGS.md](FINDINGS.md)。

取 p=7、A=345、α=β=0，残差 343 在模 49 和模 343 有正支撑，模 2401 密度为零。另取 α=19，β∈{1,19,37}，在模 81 唯一有正支撑的相位恰好命中 271 的目标 195。这些例子限定了原文推理的范围，没有推翻 P1 正向。

逐条对照见 [STATEMENTS.md](STATEMENTS.md)，公理和非空实例见 [AUDIT.md](AUDIT.md)。F1–F7 共 217 条主定理、309 个不同声明。含 F8 在内共 393 条主定理、511 个不同声明。公理依赖均在许可范围内。

与 fibrekit 对照 400 个纤维和 11816 个切片，与 ACP model.py 对照 353 个局部解数及零判定、1904 个幂项、960 个乘积项和模 120 的全部 120 个输出，均一致。

## 剩余的 sorry 和难点

当前 0 处 sorry，尚未写出的结论见 STATUS.md。当前账户没有预装 Lean。工具链与依赖均已安装。官方缓存 CONNECT 403，已从锁定的源码分批编译完整 Mathlib，并通过合并导入测试。

条件推论 `tail_implies_N` 未证明大截断的 OldCertificate 或全称 TailCondition。可验证的非空实例取参数化定理 `from_tail` 的 L=7 与面板 {7,19}，所有 c、z 都适用。

P1 的真实零值前提与 (N) 的全称前提均未声称有独立证明。非空验证取 q=2⁵·3³·5²·7²·19²·11，活跃面板恰为 {7,19}，对所有输出由 F5 推出 f_q>0。没有证明单 class 逆向。

整数 CRT 假设每个非负指数对都被某个赋值 1 的素数排除。未证明该全称假设，也未构造 genuine joint-nonregular 素数。实例取 7、19 和 lifts 9、23，得到 7604 mod 17689，排除 (0,0)、(1,0)，并证明 (0,1) 未被这组 lifts 排除。因此实例没有给出整数反例。

F8 的 SecondBound、L² 与几乎处处收敛、ρ 的密度和条件期望均已证明。若给出引理 8 的底数 5 版本 PrimeTail，已证支集内零集为零测集。尚未证明 PrimeTail 和 V 的算术估计。A2、V 是可展开的命题定义，未加入任何公理。

`I3` 是原文 (I.3) 第一等式，即每个固定 q 上实际 W 与 f_q 之差的窗口均方趋于 ‖f∞−f_q‖²。保留了完整指数域和零余数。模 120 的定模实例只把真实 f₁₂₀ 在四个最小值类上置零，证明对应频率 1/30 与上界 2/15。该实例没有代替 W 的算术估计。

在原始 W 上，`First` 要求每个固定 q、a 的 [X,2X] 剩余类和除以 X 趋于 f_q(a)/q。`Second` 要求 W² 的同窗平均趋于 C=∫f∞²dH。给定 First，(I.3) 与 Second 等价。尚缺格点一阶矩、平移相关的二阶矩和带权区域转移。由真实周期函数 f₁₂₀ 检验模 24 全部类，模 120 的 50 类极限为 7π/1800，和模 1 的均方差极限为 11π²/96。

`AC.Limit.from_inputs` 的五项前提是 PrimeTail、First、Second、OldCertificate 与 TailCondition。没有无条件推出 (N)、LP、POS 或 density(E)=0。

四个独立 Haar 输入的连续像给出实际输出律 ρ。核验模 120 余类 50 的 ρ 质量为 7/1800，四个零输入的输出模 120 为 106。50 类的极限函数积分为 π·7/1800，存在支集内极限严格为正的点。已知支集外逐点为零，在 PrimeTail 下亦有 H({f∞=0} ∩ supp ρ)=0。

命题 13 对任意有限素数集 P，采用公共步长 2∏(p−1)，p=5 选底数 3，其他坐标选 5。所得模数充分，未要求最小。验证 P={5} 时 f₆₂₅=f₅，模 5 零类上 μ 质量为 0，ρ 质量为 4/25。

A2 式 (16) 的前提 RelativeBound 要求同一个正实数控制所有素数截断，且只在条件均值严格为正的点使用。真实模 5 的非恒定密度在每层都可取系数 1，未据此推断极限密度有同样性质。

`AC.Tail.PrimeTail B` 要求每个整数 P≥5 和每个有限素数集 S，若 p∈S 都满足 p>P 且 ordₚ(5) 的素因子全部 ≤P，则 ∑ₚ∈S 1/p ≤ B。未形式化 PS02。由该条件推出 (11) 的一致界 c。直接对冻结小素数的有限联合分布求平均，得到系数 2c 的 (16)，无需假设逐个 θ 的 (14)。模 7、49 的删余阶为 1、7，模 49 的除数和为 393/343。模 147 在全部输出上核验了小模 3 和尾模 49 的分解及条件界。

Romanoff 级数采用阶的二进分段，保留 5 的全部幂。所证辅助上界是 O((log T)²)，只用于收敛性。未证明 V 对 T1、T2 的定量尾界。

F6 同时给出有限阶梯和与 Lebesgue 积分两种写法。实极限 l 满足 l≤11/250，不要求 l<11/250。在面板 {7,19} 上，(E2)、(E3)、(Y3) 的实极限都等于 64/243。

在整数 CRT 接口之前，AC.IntCRT.L1_lift 对每个 genuine 素数证明一个 lift 同时适用四个 parity。对于普通的 7、19，另证同一倍率 1729 的全部指数对上的精确判据，以及原始每个 parity 都有漏点。

## 复现命令

在本目录按 [TOOLCHAIN.md](TOOLCHAIN.md) 设置环境，运行 `lake build && python3 -I -B code/compare.py --check && python3 -I -B code/compare_model.py --check && python3 -B code/audit.py --check`。

## 唯一最好的下一步

按 A2 第 8–9 页的证明形式化底数 5 的引理 8，先精确陈述 PS02 在有限区间 (7) 上的输入。
