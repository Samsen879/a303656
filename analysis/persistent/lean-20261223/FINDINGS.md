# FINDINGS

本次没有发现 D-CRIT §§2–5、P05、P113、R4 的 L2、P1 正向和整数 CRT 推论中新的数学错误。以下两点均为 R4 已经标明的适用范围，在这里用 Lean 独立重放。

## 1. 模 p² 的命中不能保证任意高精度的点态正性

[ACP 报告第 45 行](../../acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L45) 的原句是 “`s ≡ a (mod p²)` 的 class 是 good”。[R4 卡第 20 行](../../wave3/R4/card.md#L20) 已限定精度。

[AC.Local.depth_three 和 AC.Local.depth_four](A303656lean/R4Replay.lean) 分别给出有效范围和端点外的反例。设 p 是大于 3 的惰性素数，`a` 表示残差。若 p²∣a，则 k≤3 时 `0 < AC.Local.beta (a : ZMod (p^k))`。原因是奇数赋值必须严格小于 k 才能导致局部失败。

若把上面的点态正性理解为所有 k 都成立，会在下列具体目标上失败。

```lean
0 < AC.Local.beta (343 : ZMod 2401)
```

[AC.Small.precision7](A303656lean/R4Replay.lean#L46) 证明这里的 β 值等于 0。取 p=7，A=345，α=β=0，幂和是 2，残差 343 的精确赋值为 3。模 49 和 343 的 β 均严格为正，模 2401 的 β 恰好为零。一般式用 A=2+p³，对任意惰性 p 和所有 k≥4 都给出失败。这里检验的是点态说法，7 不满足 joint-nonregular，也没有从单点推断整个 tame class 都失败。

这不影响在 k=2 下选择共同 lift 的结论，也不影响 P1 正向。

## 2. 共享的指数相位不能拆开选取

[R4 卡第 21–30 行](../../wave3/R4/card.md#L21-L30) 的最后一个检验固定 α=19，β 只遍历 1、19、37。模 81 的局部目标为 5，模 271 的纤维目标为 195。

|β|5−5^β mod 81|模 81 正支撑|3¹⁹+5^β mod 271|
|---|---|---|---|
|1|0|是|195|
|19|54|否|45|
|37|27|否|59|

[AC.Small.shared_phase 和 AC.Small.shared_numbers](A303656lean/R4Replay.lean#L60) 证明三个点中，唯一在 3 处存活的指数恰好命中 271 的目标。其余两点的残差精确赋值均为 3。这个切片检验说明局部选择须兼容。它没有证明或否定普通单 class converse。

## 3. 全称条件与实例边界

[AC.IntCRT.no_obstructions](A303656lean/LiftPanel.lean) 证明，任一 parity 的普通共同避点都给出未被当前 lifts 排除的真实指数对。因而给出满足全称赋值假设的非空实例就会否定 (N)，再用整数 CRT 会得到整数反例。同样，[AC.Local.P1](A303656lean/P1.lean) 证明真实 f_q(A)=0 会否定 (N)。这些全称或零值前提没有在实例中假设为真。

[AC.Small.tame_panel、AC.Small.scaled_equivalence 和 AC.Small.tame_CRT](A303656lean/LiftExample.lean) 使用实际模 49、361 的 lifts 9、23。两素数均非 genuine。把实际指数写成 (1729x,1729y) 后，底数 3、5 在模 p² 的 1729 次幂均等于各自的 p 次幂。对全部 x,y 验证了两组相应纤维与赋值 1 的等价，且对未缩放指数的每个 parity 都证明存在漏点。这些定理只检验可实例化的部分。

## 4. 第二轮核对的原文范围

[A2 报告 PDF 第 8 页式 (7)](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8) 把下端写为 exp(√(log x) · log log x)，并称原文的根号只覆盖 log x。[修正说明](../../triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L26) 和 [Wave 3 R2](../../wave3/R2/card.md#L10) 给出的原下端是 exp(√(log x · log log x))。当 log log x ≥ 1 时，前一个条件更强，不能把它当作原定理的完整适用范围。核对时还须保留 x 的上截断，不能在其外继续调用光滑阶计数。

[2026-11-14 的 R2 PDF 第 1 页](../../triage_wave_2026_11_14/source/full_reports/A303656_R2_referee_report.pdf#page=1) 限定了自己的审稿范围，只涉及有限局部障碍等结论。它没有核验 PS02 或整数窗口的 L² 转移。本文的零集结论参照 Wave 3 R2，整数窗口参照 [Wave 3 R1](../../wave3/R1/card.md#L17-L21)。

### G1 对统一性的处理

[AC.Tail.ps_band](A303656lean/PSRange.lean) 在区间右端调用 PS，最后一个区间可能越过文中 X₀。若 L=log y≥exp(10)，[ps_range](A303656lean/PSRange.lean) 已验证 log x≤8L log L+1 仍合法。超出原截断的两段 [far_low](A303656lean/ExactOrders.lean) 和 [far_high](A303656lean/LemmaEight.lean) 均不调用 PS。此处只要上界一致，无需原文的衰减速度。

[AC.Tail.primeTail_of_bound](A303656lean/LemmaEight.lean) 给出的 B 依赖原文隐常数 A 和起点 x₀。对任意 y=n+5 先按单个固定门槛分割，前缀用调和和控制，大素数的光滑条件可以向上放宽。这样包含全部小参数，不需要对每个小 y 再假设 Euler 乘积的导数界。按 [修正稿](../../triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L78-L163) 的范围，形式化中未发现还需补充的输入。

## 5. 原始窗口的一阶矩

[式 (19) 与两端相减](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18) 在固定 q 下成立。整数闭窗口需要下端 X−s−1。若 s≤X/2 且 X>0，两前缀的主项相差 X+1 倍系数。若 s>X，定义中的自然数减法会截到 0，直接写 r₂(n−s) 会给负残差误加一个原点。[move](A303656lean/ShiftWindow.lean) 明确截零，n=s 才计原点。用非负性和同一圆盘估计直接控制外层，已证明 [完整的 First](A303656lean/WindowFirst.lean)。此处理不要求二阶矩。

## 6. Chamizo 引用的版本、原点与归一化

[V 审查报告 PDF 第 7–8 页](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=7) 采用正式版 Theorem 1.1 与 Lemma 2.3。[独立审查](../../triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L23) 明列本题区间及主系数。另见 [L 附录 C](../../triage_wave_2026_11_14/source/full_reports/A303656_L_Research_Report_2026-11-14.md#L651-L697)。后者从 t=1 开始，另引 Corollary 1.5 的更精细分段。两份资料并不需要合并成更强的假设。本轮未能独立取得期刊版，公式来源为上述仓库内转录，页码以 V PDF 为准。

[AC.Corr.Chamizo2022](A303656lean/Chamizo.lean) 严格沿用 V 的 t=0 起点。两个前缀都去掉原点只会同时减去 r₂(m)。不能在一个端点单独删去该项，也不能对偶 m 省略绝对值处理后的 κ₂。比如 S(12,2)−S(3,2)=32，八分之一为 4，移位系数是 4。九个整数项给出的主项为 9·4/8，与实际值相差 −1/2，见 [endpoints8](A303656lean/CorrExample.lean)。

## 7. 二阶矩的两个方向

[V 审查报告式 (11)–(17)](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=17) 通过同一个无穷除数和辨认两个极限。原项目已取 C 为极限函数的平方积分，且有 `second (fac j) → C`。在这个接口上可直接比较有限投影。下界来自非负的误差平方，故 [W_lower](A303656lean/WindowSecond.lean) 无条件成立。上界只需 [compare_coeff](A303656lean/KernelComparison.lean) 这一方向。它保留联合分布，使用有限模数 2^a Y!，逐项比较后依次控制奇除数尾和二进截断损失。证明不要求有限核随模数逐点单调，也没有使用不同素数处的独立性。

[BoxLimit](A303656lean/BoxLimit.lean) 另给出正文内矩形的主项极限、平方均值极限，以及完整 W 与内矩形之差的均方趋零。这里没有另证式 (11) 的无穷乘积表示、式 (21) 的定量速度，或 (Q.15) 的增长模数版本。它们均未成为条件。实际需要的 [Second、I3 和 V](A303656lean/WindowSecond.lean) 都只依赖 [Chamizo2022](A303656lean/Chamizo.lean)。

在 [X=64 的核算](A303656lean/MomentExample.lean) 中，两个内平移 2、4 的相关性非零，等平移贡献仍高达 15。有限窗口下不能删去这一项；[tieMass_limit](A303656lean/ShiftTies.lean) 控制其极限。

## 8. 对 A2 只需光滑阶计数的弱推论

[修正稿第 7–29 行](../../triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L29) 的 (PS) 含 Dickman 因子和指定的二变量范围。[WeakBound](A303656lean/WeakPS.lean) 保留范围，只用到上界 A·256 x log y/(log x)²。由原估计到弱界的步骤、弱界到 A2 的步骤均已证明。完整 PS02 的其余内容未证，不能将一个弱上界的数值检验当成较强原命题的验证。

对于引理 8 实际需要的弱计数，本轮 G5 在 [PowerLevels](A303656lean/PowerLevels.lean) 保留 ℓ≤√x 的低次幂。直接把每个 vℓ(d) 截到 K=⌊log_ℓ⌊√x⌋⌋ 后不乘常数会出错。例如 x=p=17、d=16 时 v₂(d)=4，而 K=2。用 ℓ^(2(K+1))>x 且 K≥1 后有 vℓ(d)≤3 min(vℓ(d),K)，另外单独处理 y>√x 的情形。见 [power17](A303656lean/OrderExample.lean)。这是对弱界实现的检查，原文未使用这项截断。

[weak_count](A303656lean/OrderMoment.lean) 对实数 2≤y≤x 均成立，所以可以把它用于全部分段，直接得到 [PrimeTail 38400](A303656lean/UnconditionalA2.lean)。没有在修正范围外调用 PS02。B 是显式的统一上界，无最优性主张。此步骤不需要任何 10⁷ 的数值证书。
