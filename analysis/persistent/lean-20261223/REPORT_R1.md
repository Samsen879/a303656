F1–F7 已由 Lean 核验，F8 部分完成，已证明底数 5 的引理 8 足以推出 A2，W 的两个矩估计足以推出 V。

## 已形式化的定理

下表列出主要入口，名称链接到对应 Lean 源码。全部陈述、原文和逐项差异见 [STATEMENTS.md](STATEMENTS.md)。

|目标|Lean 名称|原文出处|
|---|---|---|
|F1|[`AC.adapted_iff`](A303656lean/Coordinates.lean#L53)、[`AC.adapted_slice`](A303656lean/Coordinates.lean#L65)|D-CRIT §3，L50–53|
|F1|[`AC.normalize`](A303656lean/Kernel.lean#L43)、[`AC.badFactor_mass`](A303656lean/Kernel.lean#L32)、[`AC.charge_le`](A303656lean/Kernel.lean#L93)、[`AC.r_le`](A303656lean/Kernel.lean#L70)|D-CRIT §§3–4，L54–68、90|
|F1|[`AC.P_step`](A303656lean/Adaptive.lean#L161)、[`AC.P_marginal`](A303656lean/Adaptive.lean#L174)、[`AC.prefix_atom`](A303656lean/Lemma32.lean#L20)、[`AC.final_mass`](A303656lean/Adaptive.lean#L215)|D-CRIT §3，L54–61|
|F1|[`AC.lemma32`](A303656lean/Lemma32.lean#L78)、[`AC.exists_uncovered`](A303656lean/Lemma32.lean#L100)|D-CRIT §3 式 (2)–(3)，L63–75|
|F2|[`AC.inflate`](A303656lean/Inflation.lean#L65)、[`AC.density_inflation`](A303656lean/Inflation.lean#L71)|D-CRIT §4 式 (4)，L83–90|
|F3|[`AC.Grid.Fits.trace_count`](A303656lean/Trace.lean#L39)、[`AC.Grid.Fits.trace_le`](A303656lean/Trace.lean#L44)|D-CRIT §2 (1)，L30–46|
|F3|[`AC.Grid.pair_identity`](A303656lean/Trace.lean#L132)、[`AC.Grid.pair_le`](A303656lean/Trace.lean#L152)|D-CRIT §5 (7)–(8)，L111–131|
|F3|[`AC.second_le_psi`](A303656lean/Panel.lean#L126)、[`AC.subfamily_second`](A303656lean/Panel.lean#L98)|D-CRIT §§4–5 (5)、(9)，L92–137 与 TARGET §2 L36–49|
|F4|[`AC.IP.periods`](A303656lean/Inert.lean#L113)、[`AC.IP.support_nonempty`](A303656lean/Inert.lean#L134)、[`AC.value_exp`](A303656lean/Inert.lean#L25)|dossier §2.1 L73–81，D-CRIT §2 L15–28|
|F4|[`AC.IP.fibre_nat`](A303656lean/Fibre.lean#L38)、[`AC.IP.partition`](A303656lean/Fibre.lean#L35)、[`AC.IP.row_formula`](A303656lean/Fibre.lean#L46)、[`AC.IP.row_class`](A303656lean/Fibre.lean#L75)、[`AC.IP.fibre_matching`](A303656lean/Fibre.lean#L64)|dossier §2.1 L77–86|
|F4|[`AC.IP.weight_eq`](A303656lean/Fibre.lean#L100)、[`AC.IP.weight_bound`](A303656lean/Fibre.lean#L112)、[`AC.IP.lifted_density`](A303656lean/Fibre.lean#L115)|D-CRIT §2 L24–28，TARGET §2 L23|
|F4|[`AC.Grid.sliceCard_eq`](A303656lean/Slice.lean#L57)、[`AC.IP.count_bound`](A303656lean/Slice.lean#L100)、[`AC.IP.trace_one`](A303656lean/Slice.lean#L104)|D-CRIT §2 式 (1)，L30–46|
|F5|[`AC.avoids_iff`](A303656lean/Criterion.lean#L54)、[`AC.bill_eq`](A303656lean/Criterion.lean#L114)|dossier §2.2 L90–108，TARGET §2 L46–54|
|F5|[`AC.second_le_Phi`](A303656lean/Phi.lean#L18)、[`AC.Phi_le_Psi`](A303656lean/Phi.lean#L35)、[`AC.dcrit_phi`](A303656lean/Phi.lean#L56)|D-CRIT §§4–5 式 (5)、(6)、(9)|
|F5|[`AC.dcrit`](A303656lean/Criterion.lean#L150)、[`AC.dcrit_period`](A303656lean/Criterion.lean#L157)、[`AC.finite_certificate`](A303656lean/ScheduleC.lean#L49)|D-CRIT §§2–6，尤其 L103–107、131–137、153–161|
|F5|[`AC.subpanel_bound`](A303656lean/Criterion.lean#L123)|D-CRIT §10 L395，TARGET §2 L46–54|
|F5|[`AC.extension12`](A303656lean/Extension.lean#L46)、[`AC.extension14`](A303656lean/Extension.lean#L74)、[`AC.extension44`](A303656lean/Extension.lean#L94)|D-CRIT §10 L395–418、458–460|
|F5|[`AC.from_tail`](A303656lean/Extension.lean#L114)、[`AC.tail_implies_N`](A303656lean/Extension.lean#L126)|TARGET §2 L50–54、§3 L60–61，D-CRIT §10 L460|
|F5|[`AC.Small.fractions`](A303656lean/OneRound.lean#L84)、[`AC.Small.adaptive_values`](A303656lean/OneRound.lean#L98)|D-CRIT §10 L448|
|F6|[`AC.Grid.C_eq_star`](A303656lean/Numerator.lean#L79)、[`AC.tailBill_pairs`](A303656lean/PairSum.lean#L76)、[`AC.group_cells`](A303656lean/Cells.lean#L91)|ENERGY §2 L59–67 (E4)|
|F6|[`AC.strict_iff_weak`](A303656lean/Fresh.lean#L55)、[`AC.jointCut_bill`](A303656lean/JointCut.lean#L75)、[`AC.tail_iff_joint`](A303656lean/JointCut.lean#L87)|ENERGY §§1–2 L14–20、L82|
|F6|[`AC.E1_exact`](A303656lean/NativeCounts.lean#L60)、[`AC.E1_cyclo`](A303656lean/CycloCounts.lean#L66)|ENERGY §1 L5–12 (E1)|
|F6|[`AC.stair_square`](A303656lean/Stair.lean#L71)、[`AC.Energy.collapse`](A303656lean/FiveSum.lean#L54)、[`AC.Energy.signed_pair`](A303656lean/EnergyPair.lean#L60)|ENERGY §1 L22–38、§2 L63–80|
|F6|[`AC.Energy.E2_finite`](A303656lean/Energy.lean#L99)、[`AC.Energy.T_iff_equal`](A303656lean/Energy.lean#L109)|ENERGY (E2) L22–38、L55–82，TARGET L41–54|
|F6|[`AC.Positive.b_pos`](A303656lean/LocalPositive.lean#L134)、[`AC.Positive.cap_bound`](A303656lean/Geometric.lean#L55)、[`AC.Positive.cap_exact`](A303656lean/Geometric.lean#L76)|ENERGY §3 L84–106|
|F6|[`AC.Positive.E3_panel`](A303656lean/PlusPanel.lean#L18)、[`AC.Positive.E3_equal_panel`](A303656lean/PlusPanel.lean#L23)、[`AC.Positive.plus_implies_T`](A303656lean/Plus.lean#L109)|ENERGY (E3) L40–55、L94–106|
|F6|[`AC.Energy.E5`](A303656lean/Diagonal.lean#L43)、[`AC.Energy.E7`](A303656lean/Diagonal.lean#L96)|ENERGY §4 L110–126|
|F6|[`AC.Positive.E8_finite`](A303656lean/Remainder.lean#L58)、[`AC.Positive.E8_panels`](A303656lean/Remainder.lean#L79)、[`AC.Positive.E8`](A303656lean/Remainder.lean#L95)|ENERGY §4 L128–130|
|F6|[`AC.Shape.Y1_mem`](A303656lean/Shape.lean#L132)、[`AC.Shape.Y1`](A303656lean/Shape.lean#L122)、[`AC.Grid.shape_unique`](A303656lean/Shape.lean#L80)|SHAPES (Y1) L7–11、L42|
|F6|[`AC.Grid.shape_axes`](A303656lean/ShapeAxes.lean#L67)、[`AC.Ratio.Y2`](A303656lean/ShapeWeight.lean#L88)、[`AC.Ratio.Y2_native`](A303656lean/ShapeWeight.lean#L99)|SHAPES (Y2) L12–18、L42–46|
|F6|[`AC.Ratio.numerator_shape`](A303656lean/RatioKernel.lean#L49)、[`AC.Ratio.cellBill_shapes`](A303656lean/RatioKernel.lean#L104)|SHAPES §§1 L18–24、L47|
|F6|[`AC.Ratio.E6_finite`](A303656lean/EqualRatio.lean#L123)、[`AC.Ratio.E6_panel`](A303656lean/EqualRatio.lean#L134)、[`AC.Ratio.E6`](A303656lean/EqualRatio.lean#L142)|ENERGY §4 (E6) L117–124|
|F6|[`AC.Ratio.Gamma_split`](A303656lean/SplitKernel.lean#L48)、[`AC.Ratio.J_pos`](A303656lean/SingleCoeff.lean#L131)、[`AC.Ratio.X_expansion`](A303656lean/DivisorPair.lean#L62)|SHAPES L18–32、L47|
|F6|[`AC.Ratio.Y3_finite`](A303656lean/Ratio.lean#L62)、[`AC.Ratio.Y3_native`](A303656lean/Ratio.lean#L73)、[`AC.Ratio.T_iff_ratio`](A303656lean/Ratio.lean#L91)|SHAPES (Y3) L34–47，TARGET L41–54|
|F6|[`AC.Ratio.Y4_finite`](A303656lean/Same.lean#L64)、[`AC.Ratio.Y4_native`](A303656lean/Same.lean#L70)、[`AC.Ratio.E6_square`](A303656lean/SameExample.lean#L12)|SHAPES (Y4) L49–58|
|F6|[`AC.Ratio.bucket_gcd`](A303656lean/Bucket.lean#L41)、[`AC.Ratio.Y5_panel`](A303656lean/Endpoint.lean#L47)、[`AC.Ratio.Y5_native`](A303656lean/Endpoint.lean#L69)|SHAPES (Y5) L62–77|
|F6|[`AC.Sieve.compute_eq`](A303656lean/SieveResult.lean#L42)、[`AC.Sieve.intermediate_nonneg`](A303656lean/SieveResult.lean#L48)、[`AC.Sieve.round_bounds`](A303656lean/Rounding.lean#L42)|SHAPES L62–66|
|F6|[`AC.Ratio.array_panel`](A303656lean/SieveResult.lean#L78)、[`AC.Ratio.directions`](A303656lean/Directions.lean#L33)、[`AC.Ratio.via_array`](A303656lean/Directions.lean#L43)|SHAPES L72–79|
|F6|[`AC.stair_lebesgue`](A303656lean/Lebesgue.lean#L32)、[`AC.Energy.U_integral`](A303656lean/Lebesgue.lean#L63)、[`AC.Energy.E2_lebesgue`](A303656lean/Lebesgue.lean#L77)、[`AC.Energy.T_iff_integral`](A303656lean/Lebesgue.lean#L81)|ENERGY L22–38、55–82，阶梯和与 [0,∞) 上实积分的等价性|
|F6|[`AC.Positive.E3_limit`](A303656lean/CutLimit.lean#L28)、[`AC.Positive.E3_limit_panel`](A303656lean/CutLimit.lean#L32)|ENERGY L40–55、84–106，极限形式与有限截断界|
|F6|[`AC.E2_Y3`](A303656lean/CutLimit.lean#L41)、[`AC.E2_Y3_panel`](A303656lean/CutLimit.lean#L45)、[`AC.T_iff_limits`](A303656lean/CutLimit.lean#L53)|ENERGY L22–38、SHAPES L34–47，同一 M 下 (E2)=(Y3) 以及两极限的等价改写|
|F7|[`AC.Local.beta_pos_iff`](A303656lean/Beta.lean#L33)、[`AC.Local.coset_beta`](A303656lean/Coset.lean#L52)|ACP model.py L4–7、L22–33，R4 L10–11|
|F7|[`AC.Local.period9`](A303656lean/Orbits.lean#L43)、[`AC.Local.period25_two`](A303656lean/Orbits.lean#L46)、[`AC.Local.two_uniform`](A303656lean/TwoPhase.lean#L43)、[`AC.Local.mass2_fixed`](A303656lean/TwoMass.lean#L53)|ACP REPORT L49，R4 L11|
|F7|[`AC.Local.L2_two`](A303656lean/TwoMass.lean#L89)、[`AC.Local.L2_two_low`](A303656lean/TwoMass.lean#L95)、[`AC.Local.two_pattern`](A303656lean/TwoPhase.lean#L57)、[`AC.Local.choose_two`](A303656lean/TwoPhase.lean#L64)、[`AC.Local.support2_cylinder`](A303656lean/TwoPhase.lean#L37)|R4 L11、L13，ACP REPORT L49|
|F7|[`AC.Local.beta_unit`](A303656lean/OddLift.lean#L70)、[`AC.Local.beta_split`](A303656lean/OddLift.lean#L80)、[`AC.Local.beta_inert`](A303656lean/OddNorm.lean#L93)、[`AC.Local.bad_fibre`](A303656lean/Obstruction.lean#L38)|R4 L9、L13，ACP model.py L36–48|
|F7|[`AC.Local.period25_three`](A303656lean/Orbits.lean#L49)、[`AC.Local.mass3_eq`](A303656lean/ThreeMass.lean#L35)、[`AC.Local.L2_three_safe`](A303656lean/ThreeMass.lean#L54)、[`AC.Local.three_point`](A303656lean/ThreePoint.lean#L64)、[`AC.Local.L2_three`](A303656lean/ThreeProportion.lean#L69)|R4 L11，ACP REPORT L50|
|F7|[`AC.Local.f_congr`](A303656lean/Profile.lean#L71)、[`AC.Local.summand_mul`](A303656lean/ProfileProduct.lean#L43)、[`AC.Local.f_pos_iff`](A303656lean/Profile.lean#L112)、[`AC.Local.LP_iff`](A303656lean/Profile.lean#L84)|ACP model.py L4–7、L59–99，DOSSIER L46–48|
|F7|[`AC.Small.minimum120`](A303656lean/ModelExample.lean#L22)、[`AC.Small.moments120`](A303656lean/ModelExample.lean#L32)|ACP REPORT L70，核验最小值 7/15、四个取等余数、均值 1 和二阶矩 107/96|
|F7|[`AC.Local.InertMod.period_odd`](A303656lean/InertMod.lean#L59)、[`AC.Local.f_resample`](A303656lean/ProfileAverage.lean#L38)、[`AC.Local.L2_truncate`](A303656lean/Truncate.lean#L30)、[`AC.Local.L2_truncate_pos`](A303656lean/Trim.lean#L29)|R4 L12，固定同一整数目标，含 m=1、49、19 的实例|
|F7|[`AC.Local.mem_active`](A303656lean/Glue.lean#L17)、[`AC.Local.glue`](A303656lean/Glue.lean#L38)、[`AC.Local.synchronize`](A303656lean/Synchronize.lean#L57)、[`AC.Local.P1_positive`](A303656lean/Synchronize.lean#L77)|R4 L13，ACP REPORT L49、L52|
|F7|[`AC.Local.P1_alternative`](A303656lean/P1.lean#L23)、[`AC.Local.P1`](A303656lean/P1.lean#L31)、[`AC.Local.P1_panel`](A303656lean/P1.lean#L40)、[`AC.Local.N_implies_LP`](A303656lean/P1.lean#L45)|R4 L13，ACP REPORT L52、L56–57，DOSSIER L46–54|
|F7|[`AC.Local.tail_implies_LP`](A303656lean/P1.lean#L49)|D-CRIT §10、TARGET L41–54、R4 L13 的条件合成|
|F7|[`AC.IntCRT.unique_class`](A303656lean/SquareCRT.lean#L58)、[`AC.IntCRT.obstruction_iff`](A303656lean/IntegerCRT.lean#L25)、[`AC.IntCRT.integer_point`](A303656lean/IntegerCRT.lean#L37)、[`AC.IntCRT.integer_CRT_for`](A303656lean/IntegerCRT.lean#L48)|R4 L16，整数 CRT 的单点及选定指数集合版本|
|F7|[`AC.IntCRT.integer_CRT`](A303656lean/IntegerCRT.lean#L56)、[`AC.IntCRT.genuine_integer_CRT`](A303656lean/IntegerCRT.lean#L67)|R4 L16，DOSSIER L26–30、L56|
|F7|[`AC.Small.F120`](A303656lean/Profile120.lean#L67) 与 [`AC.Small.raw120`](A303656lean/ModelExample.lean#L15) 的独立重放|ACP model.py L22–48、L59–99，数值见 AUDIT.md|
|F7|[`AC.IntCRT.lift_counts`](A303656lean/SharedLift.lean#L44)、[`AC.IntCRT.spare`](A303656lean/SharedLift.lean#L54)、[`AC.IntCRT.tame_lift`](A303656lean/SharedLift.lean#L86)、[`AC.IntCRT.L1_lift`](A303656lean/SharedLift.lean#L106)|R4 L9、ACP REPORT L42–43，p² 上选出同一 lift|
|F7|[`AC.IntCRT.all_parities`](A303656lean/LiftPanel.lean#L15)、[`AC.IntCRT.cover_iff`](A303656lean/LiftPanel.lean#L30)、[`AC.IntCRT.CRT_from_all_classes`](A303656lean/LiftPanel.lean#L48)、[`AC.IntCRT.no_obstructions`](A303656lean/LiftPanel.lean#L58)|R4 L9、L16，固定所有 targets 后合并四个 parity，及避点对全称障碍的限制|
|F7|[`AC.Local.depth_three`](A303656lean/R4Replay.lean#L14)、[`AC.Local.depth_four`](A303656lean/R4Replay.lean#L22)、[`AC.Small.shared_phase`](A303656lean/R4Replay.lean#L60)|R4 L20–30 的精度限定和三个真实相位的复验|
|F8|[`AC.Limit.cylinder_mass`](A303656lean/Cylinder.lean#L25)、[`AC.Limit.proj_integral`](A303656lean/Cylinder.lean#L38)、[`AC.Small.profinite120`](A303656lean/LimitExample.lean#L14)|R2 L9 及 dossier L46–48，有限投影与 q=120 检验|
|F8|[`AC.Limit.LP_iff_null`](A303656lean/PosLP.lean#L52)、[`AC.Limit.POS_iff_LP`](A303656lean/PosLP.lean#L61)|R2 L9，后者显式以 ZeroLaw 为假设|
|F8|[`AC.Limit.density_of_windows`](A303656lean/Windows.lean#L61)、[`AC.Limit.V_density`](A303656lean/Windows.lean#L77)、[`AC.Limit.chain`](A303656lean/Windows.lean#L82)|R1 L17–21、dossier L46–54，V 和合成均为条件式|
|F8|[`AC.Limit.finite_pos_project`](A303656lean/Persistence.lean#L38)、[`AC.Limit.finite_zero_lift`](A303656lean/Persistence.lean#L46)、[`AC.Limit.finite_zero_limit`](A303656lean/Persistence.lean#L52)、[`AC.Limit.POS_implies_LP`](A303656lean/Persistence.lean#L61)、[`AC.Limit.zeroLaw_iff`](A303656lean/Persistence.lean#L64)|R2 L9，有限零见证蕴含极限零，且 POS 蕴含 LP|
|F8|[`AC.Limit.mem_pairs`](A303656lean/Weight.lean#L21)、[`AC.Limit.r2_pos`](A303656lean/Weight.lean#L33)、[`AC.Limit.mem_domain`](A303656lean/Weight.lean#L50)、[`AC.Limit.W_pos`](A303656lean/Weight.lean#L63)、[`AC.Limit.W_zero`](A303656lean/Weight.lean#L86)|Lane V PDF 第 5、29 页，完整指数域与式 (I.1)|
|F8|[`AC.Limit.full_period`](A303656lean/Periodic.lean#L20)、[`AC.Limit.window_error`](A303656lean/Periodic.lean#L44)、[`AC.Limit.periodic`](A303656lean/Periodic.lean#L60)|Lane V PDF 第 30 页 §7.2，R1 L17–21|
|F8|[`AC.Limit.small_frequency`](A303656lean/Threshold.lean#L34)、[`AC.Limit.I4a_fixed`](A303656lean/Threshold.lean#L93)、[`AC.Limit.I4a`](A303656lean/Threshold.lean#L103)|Lane V PDF 第 30 页 (I.4a)，保留积分误差|
|F8|[`AC.Limit.integral_sq`](A303656lean/Transfer.lean#L18)、[`AC.Limit.energy_zero`](A303656lean/Transfer.lean#L26)、[`AC.Limit.tail_mass`](A303656lean/Transfer.lean#L63)、[`AC.Limit.V_of_I3`](A303656lean/Transfer.lean#L71)|Lane V PDF 第 29–30 页 (I.3)–(I.4) 的条件推导|
|F8|[`AC.Limit.chain_I3`](A303656lean/Transfer.lean#L83)、[`AC.Small.mask_test`](A303656lean/TransferExample.lean#L78)|R1 L17–21、R2 L9，条件合成和定模检验|
|F8|[`AC.Limit.beta_crt`](A303656lean/BetaCRT.lean#L70)、[`AC.Limit.powerAt_project`](A303656lean/Eventual.lean#L32)、[`AC.Limit.continuous_eventualPower`](A303656lean/Eventual.lean#L77)、[`AC.Limit.proj_power_large`](A303656lean/Eventual.lean#L91)|A2 PDF 第 4 页 §2，真实平方对和 eventual powers|
|F8|[`AC.Limit.output_integral`](A303656lean/Output.lean#L91)、[`AC.Limit.summand_beta`](A303656lean/Marginal.lean#L16)、[`AC.Limit.finite_count`](A303656lean/Marginal.lean#L24)、[`AC.Limit.rho_cylinder`](A303656lean/Marginal.lean#L42)、[`AC.Limit.finite_eq_mass`](A303656lean/Marginal.lean#L53)|R2 L9，F_q=qρ(柱集)，f_q=πF_q|
|F8|[`AC.Limit.K_eq_range`](A303656lean/OutputSupport.lean#L17)、[`AC.Limit.support_finite`](A303656lean/OutputSupport.lean#L52)、[`AC.Limit.LP_iff_full`](A303656lean/OutputSupport.lean#L65)、[`AC.Limit.off_support_zero`](A303656lean/OutputSupport.lean#L72)、[`AC.Limit.zeroLaw_on_K`](A303656lean/OutputSupport.lean#L76)|A2 PDF 第 13 页 L40–42，R2 L9，支集与点态零集|
|F8|[`AC.Limit.test_dvd`](A303656lean/FiniteProjection.lean#L45)、[`AC.Limit.mixed`](A303656lean/FiniteProjection.lean#L57)、[`AC.Limit.difference`](A303656lean/FiniteProjection.lean#L67)、[`AC.Limit.cond_finite`](A303656lean/Expectation.lean#L17)|V PDF 第 18 页 (18)，任意正模数的投影和正交恒等式|
|F8|[`AC.Limit.along_martingale`](A303656lean/Martingale.lean#L17)、[`AC.Limit.along_ae`](A303656lean/Martingale.lean#L25)、[`AC.Limit.convergence_iff`](A303656lean/Martingale.lean#L38)、[`AC.Limit.A2_iff_bound_zero`](A303656lean/Martingale.lean#L41)|A2 PDF 第 3、8 页，V §4.2，鞅与一致二阶矩条件|
|F8|[`AC.Limit.cond_limit`](A303656lean/Expectation.lean#L26)、[`AC.Limit.rho_withDensity`](A303656lean/OutputDensity.lean#L27)、[`AC.Limit.support_ac_iff`](A303656lean/OutputDensity.lean#L60)|A2 PDF 第 3、8 页、V PDF 第 20 页，条件密度公式与支集上的绝对连续性|
|F8|[`AC.Limit.energy_eq`](A303656lean/L2Limit.lean#L53)、[`AC.Limit.I4a_difference`](A303656lean/Martingale.lean#L44)、[`AC.Limit.V_of_bound`](A303656lean/Martingale.lean#L49)|V 式 (I.3) 第二等式及式 (I.4a) 的条件证明|
|F8|[`AC.Romanoff.weight_bound`](A303656lean/SigmaDiv.lean#L29)、[`AC.Romanoff.prime_weight_bound`](A303656lean/SigmaDiv.lean#L68)、[`AC.Romanoff.horizon`](A303656lean/SmallOrders.lean#L75)|A2 引理 6，V 的 T1，收敛证明采用较宽的对数平方界|
|F8|[`AC.Romanoff.period_iff`](A303656lean/PeriodOrder.lean#L18)、[`AC.Romanoff.axis_order`](A303656lean/PeriodOrder.lean#L49)、[`AC.Romanoff.T1_summable`](A303656lean/PeriodOrder.lean#L88)、[`AC.Romanoff.T2_summable`](A303656lean/PeriodOrder.lean#L80)|A2 PDF 第 4、7 页，V PDF 第 11–12 页 T1–T2，定性收敛|
|F8|[`AC.Quad.linear_atom`](A303656lean/Plane.lean#L73)、[`AC.Quad.entry_price`](A303656lean/Entry.lean#L52)、[`AC.Quad.pair_bound`](A303656lean/Entry.lean#L84)、[`AC.Quad.kernel_le`](A303656lean/QuadKernel.lean#L51)|V 第 14、18 页，用包含偶数的除数和上界控制二次型之差|
|F8|[`AC.Quad.kernel_identity`](A303656lean/QuadKernel.lean#L31)、[`AC.Quad.V16`](A303656lean/QuadKernel.lean#L80)、[`AC.Quad.power_atom`](A303656lean/SecondBound.lean#L21)、[`AC.Quad.collision`](A303656lean/SecondBound.lean#L40)、[`AC.Quad.mean_divSum`](A303656lean/SecondBound.lean#L52)|V 式 (16) 与 A2 第 8 页的指数平均|
|F8|[`AC.Quad.second_upper`](A303656lean/SecondBound.lean#L72)、[`AC.Quad.bounded`](A303656lean/SecondBound.lean#L77)、[`AC.Limit.convergence`](A303656lean/Profinite.lean#L18)|A2 第 8 页，有限二阶矩一致有界、阶乘层 L² 和几乎处处收敛|
|F8|[`AC.Limit.A2_density`](A303656lean/Profinite.lean#L21)、[`AC.Limit.A2_projection`](A303656lean/Profinite.lean#L26)、[`AC.Limit.A2_iff_support`](A303656lean/Profinite.lean#L38)、[`AC.Limit.A2_iff_zero_on_support`](A303656lean/Profinite.lean#L41)|A2 主定理 A 的第 1、2 项和第 3 项的等价改写|
|F8|[`AC.Limit.Aloc`](A303656lean/Profinite.lean#L44)、[`AC.Limit.C_eq`](A303656lean/Profinite.lean#L57)、[`AC.Limit.I3_iff`](A303656lean/Profinite.lean#L61)、[`AC.Limit.V_from_I3`](A303656lean/Profinite.lean#L66)|V 第 18、20、29 页，绝对连续、能量差及条件推论|
|F8|[`AC.Limit.checked_chain`](A303656lean/Profinite.lean#L69)、[`AC.Limit.tail_density`](A303656lean/Profinite.lean#L72)|条件推论，将支集内零集零测、(I.3) 第一等式与 (N) 或旧证书和尾条件合并|
|F8|[`AC.Precision.axis_stride`](A303656lean/Tame.lean#L54)、[`AC.Precision.local_period`](A303656lean/Tame.lean#L79)、[`AC.Precision.cutoff_primes`](A303656lean/Cutoff.lean#L36)、[`AC.Precision.cutoff_depth`](A303656lean/Cutoff.lean#L49)|A2 命题 13，公共步长与显式截断模数|
|F8|[`AC.Precision.spin_inj`](A303656lean/Spin.lean#L37)、[`AC.Precision.spin_red`](A303656lean/Spin.lean#L54)、[`AC.Precision.single_reduce`](A303656lean/PowerMean.lean#L79)、[`AC.Precision.two_reduce`](A303656lean/Stabilize.lean#L35)|A2 命题 13，完整剩余类和共同指数的降层平均|
|F8|[`AC.Precision.stabilize`](A303656lean/Stabilize.lean#L46)、[`AC.Precision.finite_stable`](A303656lean/Stabilize.lean#L69)、[`AC.Precision.f_stable`](A303656lean/Stabilize.lean#L74)|A2 命题 13，幂和与两平方卷积在全部更高精度稳定|
|F8|[`AC.Precision.two_mass`](A303656lean/PowerLaw.lean#L47)、[`AC.Precision.law_trim`](A303656lean/PrimeMarginal.lean#L64)、[`AC.Precision.Prop13`](A303656lean/PrimeMarginal.lean#L79)、[`AC.Precision.cond_complete`](A303656lean/PrimeMarginal.lean#L97)|A2 第 13 页，完整素数坐标的边缘律和条件期望|
|F8|[`AC.Precision.past_full`](A303656lean/PrimeFiltration.lean#L42)、[`AC.Precision.low_cond`](A303656lean/PrimeFiltration.lean#L52)、[`AC.Precision.low_zeros`](A303656lean/PrimeFiltration.lean#L58)|A2 第 12–13 页，完整素数坐标的滤过与有限零柱集|
|F8|[`AC.Precision.tangent`](A303656lean/Relative.lean#L53)、[`AC.Precision.relative_algebra`](A303656lean/Relative.lean#L73)、[`AC.Precision.inherit_bound`](A303656lean/Detection.lean#L27)、[`AC.Precision.A2_17`](A303656lean/Detection.lean#L52)|A2 定理 11，式 (16) ⇒ (17)|
|F8|[`AC.Precision.mark_limit`](A303656lean/Relative.lean#L39)、[`AC.Precision.detect`](A303656lean/Detection.lean#L42)、[`AC.Precision.A2_19`](A303656lean/Detection.lean#L57)|A2 定理 12，给定 (17) 的条件证明|
|F8|[`AC.Precision.A2_from_relative`](A303656lean/Detection.lean#L65)、[`AC.Precision.positive_iff`](A303656lean/Detection.lean#L71)、[`AC.Precision.density_from_relative`](A303656lean/Detection.lean#L75)|A2 主定理 A 与式 (2) 的条件推论，合成 (N) 和 (I.3)|
|F8| [`AC.Tail.large_eq`](A303656lean/Rough.lean#L35)、[`AC.Tail.orderTail_eq`](A303656lean/Rough.lean#L105)、[`AC.Tail.frozen_atom`](A303656lean/Frozen.lean#L44)、[`AC.Tail.weighted_kernel`](A303656lean/Weighted.lean#L75) | A2 第 8–11 页，删除小素数幂，固定过去后的带权碰撞界 |
|F8| [`AC.Tail.finite_local`](A303656lean/Blend.lean#L63)、[`AC.Tail.finite_relative`](A303656lean/Blend.lean#L73)、[`AC.Tail.relative_tail`](A303656lean/PassTail.lean#L70)、[`AC.Tail.A2_16`](A303656lean/PassTail.lean#L86) | A2 第 11–12 页，定理 9 的一致界推出式 (16) |
|F8| [`AC.Tail.weight_drop`](A303656lean/Drop.lean#L48)、[`AC.Tail.tail_horizon`](A303656lean/T9.lean#L26)、[`AC.Tail.tail_band`](A303656lean/T9.lean#L55)、[`AC.Tail.T9`](A303656lean/T9.lean#L76) | A2 第 8–9 页，引理 8 ⇒ 定理 9 的底数 5 版本 |
|F8| [`AC.Tail.A2_of_L8`](A303656lean/T9.lean#L87)、[`AC.Tail.POS_iff_LP_of_L8`](A303656lean/T9.lean#L90)、[`AC.Tail.density_of_L8`](A303656lean/T9.lean#L93)、[`AC.Tail.from_tail`](A303656lean/T9.lean#L96) | R2 L9、R1 L17–21、D-CRIT §10 的条件合成 |
|F8| [`AC.Small.orders7`](A303656lean/TailExample.lean#L20)、[`AC.Small.sample_tail`](A303656lean/TailExample.lean#L61)、[`AC.Small.frozen147`](A303656lean/TailExample.lean#L79) | A2 式 (11)、(16) 的有限实例 |
|F8|[`AC.Limit.empirical_mixed`](A303656lean/VMoments.lean#L30)、[`AC.Limit.first_mixed`](A303656lean/VMoments.lean#L44)、[`AC.Limit.second_periodic`](A303656lean/VMoments.lean#L55)、[`AC.Limit.expand_error`](A303656lean/VMoments.lean#L61)|V 第 19 页 §4.3，闭区间上逐类求和与混合矩|
|F8|[`AC.Limit.first_profile`](A303656lean/VMoments.lean#L83)、[`AC.Limit.profile_error`](A303656lean/VMoments.lean#L100)、[`AC.Small.window120`](A303656lean/VExample.lean#L14)|V 第 18–19 页，实际周期函数和约数投影的无条件实例|
|F8|[`AC.Limit.error_iff_second`](A303656lean/VMoments.lean#L68)、[`AC.Limit.I3_iff_second`](A303656lean/VMoments.lean#L104)、[`AC.Limit.V_by_moments`](A303656lean/VMoments.lean#L109)|V 第 19、29 页，在一阶矩条件下 (I.3) 与二阶矩的等价性及条件推论|
|F8|[`AC.Limit.from_inputs`](A303656lean/VMoments.lean#L112)|R1 L17–21、R2 L9、TARGET L41–54 的条件合成|

## FINDINGS

未发现新的数学错误。已在 Lean 中重放 R4 指出的两处限定，详见 [FINDINGS.md](FINDINGS.md)。

取 p=7、A=345、α=β=0，残差 343 在模 49 和模 343 有正支撑，模 2401 密度为零。另取 α=19，β∈{1,19,37}，在模 81 唯一有正支撑的相位恰好命中 271 的目标 195。这些例子限定了原文推理的范围，没有推翻 P1 正向。

逐项的 `#print axioms` 和小实例见 [AUDIT.md](AUDIT.md)。F1–F7 共 231 条主陈述、323 个不同声明。含 F8 在内共 407 条主陈述、525 个不同声明。其中 121 个声明用于小实例，有 3 个也列为主陈述。仅出现 `propext`、`Classical.choice` 和 `Quot.sound`。

另起 Lean 进程只加载 F1–F7，323 个声明全部可用。此时环境中不存在 F8 的主定理、A2、V 和三个待证算术输入。

对照基准提交逐行复核了 10 份源文件的 700 段引文。另有 161 段按页摘录的 PDF 原文，两份 PDF 均与基准版本一致。

另用 `leanexport` 导出项目内全部 1432 条显式定理和引理，连同依赖共 40051 条定理。核对每个目标都有证明体后，`leanchecker-paranoid` 重放通过。

与 fibrekit 对照 400 个纤维和 11816 个切片，与 ACP model.py 对照 353 个局部解数及零判定、1904 个幂项、960 个乘积项和模 120 的全部 120 个输出，均一致。

## 剩余的 sorry 和难点

项目 Lean 源码中没有 `sorry`、`admit`、自定义公理或 `native_decide`。各项状态见 [STATUS.md](STATUS.md)。下列开放前提均保留在定理类型中。

**F5 与 F6**　有限 D-CRIT 判据对任意合规 schedule、固定 targets 及权重上界成立。没有在 Lean 内认证截断至 10⁷ 的 0.892035 或 0.798137。条件推论 `tail_implies_N` 需要 OldCertificate 和全称 TailCondition。可验证的非空实例取参数化定理 `from_tail` 的 L=7 与面板 {7,19}，所有 c、z 都适用。

F6 同时给出有限阶梯和与 Lebesgue 积分两种写法。T 等价于 (E2)、(Y3) 的截断趋于同一个实数 l 且 l≤11/250。未无条件断言此极限存在。在面板 {7,19} 上，(E2)、(E3)、(Y3) 的实极限都等于 64/243。

**F7**　P1 的真实零值前提与 (N) 的全称前提均未声称有独立证明。非空验证取 q=2⁵·3³·5²·7²·19²·11，活跃面板恰为 {7,19}，对所有输出由 F5 推出 f_q>0。没有证明单 class 逆向。

整数 CRT 假设每个非负指数对都被某个赋值 1 的素数排除。未证明该全称假设，也未构造 genuine joint-nonregular 素数。实例取 7、19 和 lifts 9、23，得到 7604 mod 17689，排除 (0,0)、(1,0)，并证明 (0,1) 未被这组 lifts 排除。因此实例没有给出整数反例。

在整数 CRT 接口之前，`AC.IntCRT.L1_lift` 对每个 genuine 素数证明一个 lift 同时适用四个 parity。对于普通的 7、19，另证同一倍率 1729 的全部指数对上的精确判据，以及原始每个 parity 都有漏点。

**F8**　SecondBound、L² 与几乎处处收敛、ρ 的密度和条件期望均已证明。若给出引理 8 的底数 5 版本 PrimeTail，已证支集内零集为零测集。尚未证明 PrimeTail 和 V 的算术估计。A2、V 是可展开的命题定义，未加入任何公理。

`I3` 是原文 (I.3) 第一等式，即每个固定 q 上实际 W 与 f_q 之差的窗口均方趋于 ‖f∞−f_q‖²。保留了完整指数域和零余数。模 120 的定模实例只把真实 f₁₂₀ 在四个最小值类上置零，证明对应频率 1/30 与上界 2/15。该实例没有代替 W 的算术估计。

在原始 W 上，`First` 要求每个固定 q、a 的 [X,2X] 剩余类和除以 X 趋于 f_q(a)/q。`Second` 要求 W² 的同窗平均趋于 C=∫f∞²dH。给定 First，(I.3) 与 Second 等价。尚缺格点一阶矩、平移相关的二阶矩和带权区域转移。由真实周期函数 f₁₂₀ 检验模 24 全部类，模 120 的 50 类极限为 7π/1800，和模 1 的均方差极限为 11π²/96。

`AC.Limit.from_inputs` 的五项前提是 PrimeTail、First、Second、OldCertificate 与 TailCondition。没有无条件推出 (N)、LP、POS 或 density(E)=0。

四个独立 Haar 输入的连续像给出实际输出律 ρ。核验模 120 余类 50 的 ρ 质量为 7/1800，四个零输入的输出模 120 为 106。50 类的极限函数积分为 π·7/1800，存在支集内极限严格为正的点。已知支集外逐点为零，在 PrimeTail 下亦有 H({f∞=0} ∩ supp ρ)=0。

命题 13 对任意有限素数集 P，采用公共步长 2∏(p−1)，p=5 选底数 3，其他坐标选 5。所得模数充分，未要求最小。验证 P={5} 时 f₆₂₅=f₅，模 5 零类上 μ 质量为 0，ρ 质量为 4/25。

A2 式 (16) 的前提 RelativeBound 要求同一个正实数控制所有素数截断，且只在条件均值严格为正的点使用。真实模 5 的非恒定密度在每层都可取系数 1，未据此推断极限密度有同样性质。

`AC.Tail.PrimeTail B` 要求每个整数 P≥5 和每个有限素数集 S，若 p∈S 都满足 p>P 且 ordₚ(5) 的素因子全部 ≤P，则 ∑ₚ∈S 1/p ≤ B。未形式化 PS02。由该条件推出 (11) 的一致界 c。直接对冻结小素数的有限联合分布求平均，得到系数 2c 的 (16)，无需假设逐个 θ 的 (14)。模 7、49 的删余阶为 1、7，模 49 的除数和为 393/343。模 147 在全部输出上核验了小模 3 和尾模 49 的分解及条件界。

Romanoff 级数采用阶的二进分段，保留 5 的全部幂。所证辅助上界是 O((log T)²)，只用于收敛性。未证明 V 对 T1、T2 的定量尾界。

## 复现命令

本机没有预装 Lean。官方缓存返回 CONNECT 403 后，已从锁定的源码分批编译完整 Mathlib。默认构建同时检查 `import Mathlib` 和 `import A303656lean`。在空构建目录中复用已锁定的外部依赖并从源码重建全部 190 个项目模块及入口，零警告通过。在项目目录中执行以下命令，新环境的安装步骤见 [TOOLCHAIN.md](TOOLCHAIN.md)。

```sh
source .lake/setup/env.sh  # 本工作区。新环境使用 source ~/.elan/env
lake build
python3 -I -B code/compare.py --check
python3 -I -B code/compare_model.py --check
python3 -B code/audit.py --check
python3 -I -B code/check_sources.py --core
python3 -I -B code/replay.py
```

## 唯一最好的下一步

按 A2 第 8–9 页的证明形式化底数 5 的引理 8，先精确陈述 PS02 在有限区间 (7) 上的输入。
