G0–G5 DONE。A2 和 First 无条件成立。Second、I3、V 仅需 Chamizo2022。1812 个项目证明体已通过 Lean 默认内核重放。

|目标|状态|主定理或检查|剩余前提|
|---|---|---|---|
|G0|DONE|[锁定版本重建和五项复核](TOOLCHAIN.md)，1432 个原证明体|无|
|G1|DONE|[AC.Tail.primeTail_of_bound、A2_of_PS02、POS_iff_LP_of_PS02](A303656lean/LemmaEight.lean)|按指定路线使用 [PS02](A303656lean/PS02.lean)。G5 已去掉这项前提|
|G2|DONE|[AC.Limit.first_W](A303656lean/WindowFirst.lean)、[AC.Disk.prefix_bound](A303656lean/DiskCount.lean)|无|
|G3|DONE|[AC.Limit.second_of_Chamizo、I3_of_Chamizo、V_of_Chamizo](A303656lean/WindowSecond.lean)、[AC.Corr.V14、V15、V21](A303656lean/BoxLimit.lean)|[AC.Corr.Chamizo2022](A303656lean/Chamizo.lean)，V audit 第 7 页 (E1)|
|G4|DONE|[AC.density_zero、density_zero_of_NoCover、density_zero_of_LP](A303656lean/AlmostAll.lean)。[AC.Limit.I4a_of_Chamizo 和保留 PS02 的版本](A303656lean/DensityZero.lean)|最简主入口需 Chamizo2022 加 OldCertificate ∧ TailCondition，或改用 NoCover 或 Local.LP。I4a 仅需 Chamizo2022|
|G5|DONE|[weak_count](A303656lean/OrderMoment.lean)、[AC.Tail.H_PS_proved、primeTail、A2_unconditional、POS_iff_LP_unconditional、support_equiv](A303656lean/UnconditionalA2.lean)|无。证明了实际所需的 H_PS 和 PrimeTail 38400。未证明完整 PS02，最终入口也无此参数|

本轮不核算数值证书，不证明 TailCondition 或 NoCover。文献输入的转录、差异和小例子见 [STATEMENTS.md](STATEMENTS.md)、[AUDIT.md](AUDIT.md)。以下表格只记录上轮结束时的情况。

## 上轮结果（详见 [原报告](REPORT_R1.md)）

F1–F7 DONE。F8 已把 A2 和 V 分别归约到引理 8 的底数 5 版本、W 的一阶与二阶矩。完整 Mathlib 导入通过。

|目标|状态|主定理|
|---|---|---|
|F1|DONE|[`AC.P_step`](A303656lean/Adaptive.lean#L161)、[`AC.P_marginal`](A303656lean/Adaptive.lean#L174)、[`AC.prefix_atom`](A303656lean/Lemma32.lean#L20)、[`AC.lemma32`](A303656lean/Lemma32.lean#L78)、[`AC.exists_uncovered`](A303656lean/Lemma32.lean#L100)|
|F2|DONE|[`AC.inflate`](A303656lean/Inflation.lean#L65)、[`AC.density_inflation`](A303656lean/Inflation.lean#L71)|
|F3|DONE|[`AC.Grid.pair_identity`](A303656lean/Trace.lean#L132)、[`AC.Grid.pair_le`](A303656lean/Trace.lean#L152)、[`AC.second_le_psi`](A303656lean/Panel.lean#L126)、[`AC.subfamily_second`](A303656lean/Panel.lean#L98)|
|F4|DONE|[`AC.IP.periods`](A303656lean/Inert.lean#L113)、[`AC.IP.fibre_matching`](A303656lean/Fibre.lean#L64)、[`AC.IP.row_class`](A303656lean/Fibre.lean#L75)、[`AC.IP.weight_bound`](A303656lean/Fibre.lean#L112)、[`AC.IP.count_bound`](A303656lean/Slice.lean#L100)、[`AC.IP.trace_one`](A303656lean/Slice.lean#L104)|
|F5|DONE|[`AC.dcrit_phi`](A303656lean/Phi.lean#L56)、[`AC.dcrit`](A303656lean/Criterion.lean#L150)、[`AC.dcrit_period`](A303656lean/Criterion.lean#L157)、[`AC.extension12`](A303656lean/Extension.lean#L46)、[`AC.extension14`](A303656lean/Extension.lean#L74)、[`AC.from_tail`](A303656lean/Extension.lean#L114)|
|F6|DONE|[`AC.Energy.T_iff_equal`](A303656lean/Energy.lean#L109)、[`AC.Positive.plus_implies_T`](A303656lean/Plus.lean#L109)、[`AC.Ratio.E6`](A303656lean/EqualRatio.lean#L142)、[`AC.Ratio.T_iff_ratio`](A303656lean/Ratio.lean#L91)、[`AC.Ratio.Y3_finite`](A303656lean/Ratio.lean#L62)、[`AC.Ratio.Y4_finite`](A303656lean/Same.lean#L64)、[`AC.Ratio.Y5_panel`](A303656lean/Endpoint.lean#L47)、[`AC.Ratio.via_array`](A303656lean/Directions.lean#L43)、[`AC.Energy.T_iff_integral`](A303656lean/Lebesgue.lean#L81)、[`AC.Positive.E3_limit`](A303656lean/CutLimit.lean#L28)、[`AC.T_iff_limits`](A303656lean/CutLimit.lean#L53)|
|F7|DONE|[`AC.Local.L2_two`](A303656lean/TwoMass.lean#L89)、[`AC.Local.beta_inert`](A303656lean/OddNorm.lean#L93)、[`AC.Local.L2_three`](A303656lean/ThreeProportion.lean#L69)、[`AC.Local.L2_truncate`](A303656lean/Truncate.lean#L30)、[`AC.Local.L2_truncate_pos`](A303656lean/Trim.lean#L29)、[`AC.Local.P1`](A303656lean/P1.lean#L31)、[`AC.Local.N_implies_LP`](A303656lean/P1.lean#L45)、[`AC.IntCRT.genuine_integer_CRT`](A303656lean/IntegerCRT.lean#L67)、[`AC.IntCRT.L1_lift`](A303656lean/SharedLift.lean#L106)、[`AC.IntCRT.CRT_from_all_classes`](A303656lean/LiftPanel.lean#L48)|
|F8|PARTIAL（0 sorry，A2 与 V 本体未证）|[`AC.Limit.A2`](A303656lean/Limit.lean#L37)、[`AC.Limit.V`](A303656lean/Limit.lean#L55)（命题定义），[`AC.Limit.convergence`](A303656lean/Profinite.lean#L18)、[`AC.Precision.Prop13`](A303656lean/PrimeMarginal.lean#L79)、[`AC.Tail.T9`](A303656lean/T9.lean#L76)、[`AC.Tail.A2_16`](A303656lean/PassTail.lean#L86)、[`AC.Precision.A2_17`](A303656lean/Detection.lean#L52)、[`AC.Precision.A2_19`](A303656lean/Detection.lean#L57)、[`AC.Tail.A2_of_L8`](A303656lean/T9.lean#L87)、[`AC.Limit.V_from_I3`](A303656lean/Profinite.lean#L66)、[`AC.Limit.I3_iff_second`](A303656lean/VMoments.lean#L104)、[`AC.Limit.V_by_moments`](A303656lean/VMoments.lean#L109)、[`AC.Limit.from_inputs`](A303656lean/VMoments.lean#L112)|

[结论与复现](REPORT.md) · [原文、差异与 Lean 类型](STATEMENTS.md) · [公理和实例](AUDIT.md) · [适用范围与反例](FINDINGS.md) · [工具链](TOOLCHAIN.md) · [日志](LOG.md)
