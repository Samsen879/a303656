我们要证明的是，不能写成两个平方数、一个 3 的幂和一个 5 的幂之和的整数，所占比例会趋于零。Lean 已经核实了局部模型与极限模型的零点几乎处处一致（A2），也算出了每个固定剩余类的平均计数。要控制计数的波动，还需引用 Chamizo 发表的一条估计。加上旧段数值证书和尾部条件 T，就能推出上述比例趋于零。这三项仍是前提，整条结论还没有无条件证明。

## 已形式化的定理

优先使用 [AlmostAll.lean](A303656lean/AlmostAll.lean) 中的 `AC` 入口。[FinalCheck.lean](code/FinalCheck.lean) 用展开后的公式再次检查各入口。三个终定理的结论均为原来的 [AC.Limit.DensityZero](A303656lean/Limit.lean#L52)。[例外](A303656lean/IntegerCRT.lean#L22-L23) 指 $n>1$，四个变量都取非负整数，计数区间为 $[1,N]$，分母为 $N$。

|目标|Lean 入口|核对的来源和结论|
|---|---|---|
|G0|[上轮 F1–F8](REPORT_R1.md) 和 [基线复核](TOOLCHAIN.md)|从 `2b1cd817` 重建，1432 个原证明体通过独立重放。原来的 188 个库模块保持原样|
|G1a|[`AC.Dickman.renewal`](A303656lean/Dickman.lean#L94)、[`AC.Dickman.unique`](A303656lean/Dickman.lean#L195)、[`AC.Dickman.decay`](A303656lean/Dickman.lean#L183)|[A2 第 9 页](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=9) 的 Dickman 函数，证明正性、单调性和需要的衰减|
|G1a|[`AC.Tail.PS02`](A303656lean/PS02.lean#L37)、[`AC.Tail.psMain_upper`](A303656lean/PS02.lean#L75)|[修正稿第 7–29 行](../../triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L29)，Pomerance–Shparlinski 2002 定理 3，印刷第 344、346 页。固定底数 5，根号覆盖整个乘积|
|G1b|[`AC.Tail.ps_near`](A303656lean/PSRange.lean#L172)、[`AC.Tail.far_low`](A303656lean/ExactOrders.lean#L117)、[`AC.Tail.far_high`](A303656lean/LemmaEight.lean#L18)、[`AC.Tail.primeTail_of_bound`](A303656lean/LemmaEight.lean#L98)|[A2 引理 8](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8) 和 [修正稿第 78–163 行](../../triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L78-L163)，保留合法上端、两个远端和依赖于文献常数的显式 B|
|G1c|[`AC.Tail.A2_of_PS02`](A303656lean/LemmaEight.lean#L114)、[`AC.Tail.POS_iff_LP_of_PS02`](A303656lean/LemmaEight.lean#L118)|[A2 定理 9–12 和命题 13](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=10)、[R2 卡](../../wave3/R2/card.md#L9-L10)。该路线保留 PS02 形参|
|G2|[`AC.Disk.prefix_bound`](A303656lean/DiskCount.lean#L99)、[`AC.Window.powers`](A303656lean/WindowLaw.lean#L80)、[`AC.Window.shifts`](A303656lean/WindowLaw.lean#L92)、[`AC.Window.domain_bounds`](A303656lean/Rectangles.lean#L96)、[`AC.Limit.first_W`](A303656lean/WindowFirst.lean#L105)|[V 第 18–19 页](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18) 的固定剩余类窗口均值。对完整 W 无条件成立|
|G3a|[`AC.Corr.coeff_eq`](A303656lean/Chamizo.lean#L87)、[`AC.Corr.E3`](A303656lean/CorrRange.lean#L35)、[`AC.Corr.specialize`](A303656lean/CorrRange.lean#L55)、[`AC.Corr.corr_error_dist`](A303656lean/CorrRange.lean#L142)|[V 第 7–8 页](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=7) 的 (E1)–(E4)，由 Chamizo2022 推出 $1\le m\le x$ 上的统一误差和两个前缀的差|
|G3b|[`AC.EqualNorm.diagonal`](A303656lean/NormPairs.lean#L91)、[`AC.Corr.tie_count`](A303656lean/ShiftTies.lean#L61)、[`AC.Corr.tieMass_limit`](A303656lean/ShiftTies.lean#L104)、[`AC.Corr.strip_limit`](A303656lean/CorrDiagonal.lean#L103)|[V 第 8–10 页](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=8) 及 [第 19 页](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。自证等范数上界、平移碰撞和边缘项所需的估计|
|G3c|[`AC.Corr.congruence_mean`](A303656lean/ShiftCongruence.lean#L91)、[`AC.Corr.tail_small`](A303656lean/CorrTail.lean#L87)|[V 第 12–13 页](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=12)，控制奇除数尾的经验均值|
|G3d|[`AC.Quad.primitive_lower`](A303656lean/OddBasel.lean#L65)、[`AC.Corr.compare_coeff`](A303656lean/KernelComparison.lean#L45)、[`AC.Corr.main_upper`](A303656lean/MainAverage.lean#L45)|[V 第 14–18 页](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=14)，用固定有限模数的核与主系数直接比较，保留两个显式余项|
|G3e|[`AC.Limit.W_lower`](A303656lean/WindowSecond.lean#L60)、[`AC.Limit.second_of_Chamizo`](A303656lean/WindowSecond.lean#L71)、[`AC.Corr.V14`](A303656lean/BoxLimit.lean#L45)、[`AC.Corr.V15`](A303656lean/BoxLimit.lean#L41)、[`AC.Corr.V21`](A303656lean/BoxLimit.lean#L62)|[V 第 17–20 页](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=17)，下界无条件。上界用 (E1) 的推论。内矩形平均与 W 的均方差趋于零|
|G3e、G4|[`AC.Limit.I3_of_Chamizo`](A303656lean/WindowSecond.lean#L75)、[`AC.Limit.I4a_of_Chamizo`](A303656lean/DensityZero.lean#L16)、[`AC.Limit.V_of_Chamizo`](A303656lean/WindowSecond.lean#L78)|[V 第 29–30 页](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29) 的 (I.3)、(I.4a) 和 [R1 卡](../../wave3/R1/card.md#L17-L21) 的窗口上界|
|G4|[`AC.Limit.density_zero`](A303656lean/DensityZero.lean#L28)、[`AC.Limit.density_zero_of_NoCover`](A303656lean/DensityZero.lean#L24)、[`AC.Limit.density_zero_of_LP`](A303656lean/DensityZero.lean#L20)|保留两个文献输入的原路线，便于逐步复核|
|G5|[`AC.Tail.ps_bounded`](A303656lean/BoundedPS.lean#L19)、[`AC.Tail.ps_four`](A303656lean/BoundedPS.lean#L33)、[`AC.Tail.H_PS_of_PS02`](A303656lean/WeakPS.lean#L33)、[`AC.Tail.A2_of_H_PS`](A303656lean/LemmaEight.lean#L106)|[修正稿第 54–76 行](../../triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L54-L76) 与 [第 78–86 行](../../triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L78-L86)。证明有界参数的原估计，分离出引理 8 所需的弱命题|
|G5|[`AC.Tail.Sieve.sift_bound`](A303656lean/SieveQuadratic.lean#L94)、[`AC.Tail.Sieve.prime_progression`](A303656lean/SievePrimes.lean#L88)、[`AC.Tail.Sieve.log_moment`](A303656lean/PowerLevels.lean#L116)、[`AC.Tail.weak_count`](A303656lean/OrderMoment.lean#L86)|[修正稿第 29 行](../../triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L29) 的小阶和光滑因子两部分。以 Selberg 平方权和有限对数和证明弱计数，不依赖原文的渐近式|
|G5|[`AC.Tail.H_PS_proved`](A303656lean/UnconditionalA2.lean#L25)、[`AC.Tail.primeTail`](A303656lean/UnconditionalA2.lean#L38)、[`AC.Tail.A2_unconditional`](A303656lean/UnconditionalA2.lean#L51)、[`AC.Tail.POS_iff_LP_unconditional`](A303656lean/UnconditionalA2.lean#L54)、[`AC.Tail.support_equiv`](A303656lean/UnconditionalA2.lean#L59)|无条件得到 [A2 引理 8](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8) 的底数 5 版本，$B=38400$。零集按 Haar 几乎处处相等，输出分布与支撑上限制的 Haar 测度双向绝对连续|
|最终入口|[`AC.density_zero`](A303656lean/AlmostAll.lean#L29)、[`AC.density_zero_of_NoCover`](A303656lean/AlmostAll.lean#L25)、[`AC.density_zero_of_LP`](A303656lean/AlmostAll.lean#L20)、[`AC.density_zero_of_uniform`](A303656lean/AlmostAll.lean#L14)|[V 第 30 页](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=30)、[`AC.tail_implies_N`](A303656lean/Extension.lean#L126)、[`AC.Local.N_implies_LP`](A303656lean/P1.lean#L45)。已去掉 PS02，以下逐项列出其余条件|

全部 550 条主陈述和来源见 [STATEMENTS.md](STATEMENTS.md)。其中本轮新增 143 条，均列在 F8，逐条公理输出与具体实例见 [AUDIT.md](AUDIT.md)。[原报告](REPORT_R1.md) 原样保存，里面的进度截至上一轮。

## 剩余前提的逐字陈述

下列 Lean 代码直接摘自本次构建的源码。主入口从 [AlmostAll.lean](A303656lean/AlmostAll.lean) 的 `namespace AC` 取出。

```lean
theorem density_zero (hc : Corr.Chamizo2022) (old : OldCertificate)
    (tail : TailCondition) : Limit.DensityZero
```

### 1. 唯一剩余的解析输入

Fernando Chamizo, *The Additive Problem for the Number of Representations as a Sum of Two Squares*, **Mediterranean Journal of Mathematics** 19 (2022), Article 44, 17 pp., [DOI 10.1007/s00009-021-01959-3](https://doi.org/10.1007/s00009-021-01959-3)，Theorem 1.1、Lemma 2.3 及 §2。依据 [V audit 第 7 页，印刷页 6 的 (E1)](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=7) 和 [第 62 页文献 1](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=62)，另核对了 [独立审查第 23 行](../../triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L23) 和 [L 报告附录 C](../../triage_wave_2026_11_14/source/full_reports/A303656_L_Research_Report_2026-11-14.md#L651-L697)。本机无法直接读取 Springer 期刊全文，所列文献版本、定理编号和计数起点据冻结材料。未独立确认期刊内更细的单页页码。[逐字摘录及差异](STATEMENTS.md) 可按 `AC.Corr.E3` 检索。

[Chamizo.lean](A303656lean/Chamizo.lean) 的命名空间为 `AC.Corr`。这里 $r_2(t)$ 计带符号、有顺序的整数对，$r_2(0)=1$。$\mathrm{ordCompl}[2]\ m$ 表示除掉全部 2 因子的奇数部分。把文献允许的 $\theta=7/64$ 代入，并将实上端限制到所用的正整数。常数 $A$ 对所有 $x,m$ 一致。

```lean
def S (x m : ℕ) := ∑ t ∈ range (x+1), (r2 t:ℝ) * r2 (t+m)

def sigma (u : ℕ) := ∑ d ∈ u.divisors, (d:ℝ)

def coeff (m : ℕ) :=
  8 * |(2:ℝ)^(m.factorization 2 + 1) - 3| * sigma (ordCompl[2] m) / m

def E (x m : ℕ) := S x m - (x:ℝ)*coeff m

def branches (x m : ℝ) :=
  if m ^ (117/64:ℝ) ≤ x then x ^ (2/3:ℝ)
  else if m ^ (89/64:ℝ) ≤ x then m ^ (39/128:ℝ) * x ^ (1/2:ℝ)
  else if m ≤ x then m ^ (7/96:ℝ) * x ^ (2/3:ℝ)
  else m ^ (13/32:ℝ) * x ^ (1/3:ℝ)

def Chamizo2022 : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ A : ℝ, 0 < A ∧ ∀ x m : ℕ, 1 ≤ x → 1 ≤ m →
    (m:ℝ) ^ (-ε) * |E x m| ≤ A * branches x m
```

[CorrRange.lean](A303656lean/CorrRange.lean) 中已经证明 `Chamizo2022` 推出某个正 $A$ 满足以下条件。仅有这一步的结论也足够调用 `AC.density_zero_of_uniform`，与完整 (E1) 无须同时假设。

```lean
def uniform (A : ℝ) : Prop :=
  ∀ x m : ℕ, 1 ≤ m → m ≤ x → |E x m| ≤ A * (x:ℝ)^(3/4:ℝ)
```

### 2. 旧段数值证书

[Extension.lean](A303656lean/Extension.lean) 中的界对所有后续有限面板、奇偶选择和目标成立，使用旧段与新段合并后的完整历史。

```lean
def oldCharge (M : Grid) (c : Parity) (z : Targets) (O V : Panel) (δ : ℕ → ℝ) (l : ℝ) :=
  reserve (rounds M c (O ∪ V) z) (onGrid M δ) l (alpha (rounds M c O z))

def OldCertificate : Prop :=
  ∀ V, Beyond (10^7) V → ∀ c z, let O := initial (10^7)
    oldCharge (ambient (O ∪ V)) c z O V schedC (78/100) ≤ 798137/1000000
```

### 3. 尾部条件 T

[ScheduleC.lean](A303656lean/ScheduleC.lean) 逐个有限面板取严格不等式。面板由大于 3、模 4 余 3 的素数组成。

```lean
def schedC (k : ℕ) : ℝ := if k ≤ 31 then 1 / 4 else 1 / 2

def initial (L : ℕ) : Panel := (range (L + 1)).subtype Inert

def Beyond (L : ℕ) (V : Panel) : Prop := ∀ p ∈ V, L < p.val

def tailBill (V : Panel) := bill V schedC periodWeight

def TailBound (L : ℕ) (b : ℝ) : Prop := ∀ V : Panel, Beyond L V → tailBill V < b

def TailCondition : Prop := TailBound (10^7) (44 / 1000)
```

上轮 `AC.finite_certificate` 的 $0.892035$ 是另一条有限结论的前提，见 [ScheduleC.lean](A303656lean/ScheduleC.lean)。主入口只需 $0.798137$ 所对应的 `OldCertificate` 与 T。两张数值证书本轮都没有验算。另一个有限界的原签名如下。

```lean
theorem finite_certificate (L : ℕ)
    (hc : tailBill (initial L) ≤ 892035 / 1000000)
    (c : Parity) (V : Panel) (hv : ∀ p ∈ V, p.val ≤ L) (z : Targets) :
    Avoids c V z
```

### 4. 可替代第 2、3 项的条件

可以只保留解析输入与 [Criterion.lean](A303656lean/Criterion.lean) 中的 `AC.NoCover`。

```lean
def Avoids (c : Parity) (V : Panel) (z : Targets) : Prop :=
  ∃ x : (ambient V).Torus, ∀ p (hp : p ∈ V), ¬p.fibre c (z p) ((fits_ambient hp).proj x)

def NoCover : Prop := ∀ c V z, Avoids c V z
```

也可以只保留解析输入与 [Profile.lean](A303656lean/Profile.lean) 中的 `AC.Local.LP`。

```lean
def LP : Prop := ∀ q : ℕ, 0 < q → ∀ A : ZMod q, 0 < f q A.val
```

用到的方向是 $\mathrm{OldCertificate}\land T\Rightarrow\mathrm{NoCover}\Rightarrow\mathrm{LP}\Leftrightarrow\mathrm{POS}$。[A2](A303656lean/Limit.lean#L27-L39) 给出最后的等价。没有从一个普通覆盖类反推真实的有限零点。

## FINDINGS

- **光滑阶引用范围。** [A2 第 8 页](../../triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8) 对原下端的说明与 [修正稿](../../triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L29) 不同。原下端为 $\exp\sqrt{\log x\,\log\log x}$。G1 保留此范围，并证明最后一段向右放大一个对数单位仍合法。PS02 的书目信息和排版据冻结修正稿，本机未独立取得原刊。G5 在整个 $2\le y\le x$ 上另证弱界，因此新的入口不需要 PS02。
- **闭窗口。** $[X,2X]$ 有 $X+1$ 个整数，分母仍是 $X$。若 $s>n$，[move](A303656lean/ShiftWindow.lean) 取零，避免自然数减法截零后误计一个原点。两个相关和前缀为 $2X-s$ 与 $X-s-1$。在两个前缀中同时去掉 $t=0$ 会精确抵消。
- **偶平移。** 主项中的绝对值和 2 进因子均已保留。对 $X=8$、平移 4 与 2，[endpoints8](A303656lean/CorrExample.lean) 算得实际值 4，主项 $9\cdot4/8$，差为 $-1/2$。[X=64 的例子](A303656lean/MomentExample.lean) 中，相同平移仍贡献 15，不能在有限窗口中直接删掉。
- **证明范围。** 原有 DONE 声明没有发现需要更改的地方。V 证明只需要固定模数极限，未声称增长模数的 (Q.15)、显式密度速度或逐点表示。原文差异与具体反例见 [FINDINGS.md](FINDINGS.md)。

## 难点

**A2 的一致常数。** 设 $L=\log y$。G1 用修正稿原路线，取 $A,x_0$ 为 PS02 提供的常数，$M=\lceil\max(x_0,\exp(\exp 10))\rceil$。对 $y=n+5$ 先处理 $p\le M+5$，其余必要时放宽光滑条件。最终 [witnessB](A303656lean/LemmaEight.lean) 为

$$
B=1+\log(M+5)+768A+3+3648\exp(28).
$$

G5 证明实际所需的弱上界。由经典 Selberg 上界筛的平方权恒等式，对素数幂 $h\le\sqrt x$ 证明 $\pi(x;h,1)\le264x/(h\log x)$。若 $y\le\sqrt x$，对 $p\nmid5$，把阶 $d=\mathrm{ord}_p5$ 的 $\log d$ 按小素数幂展开。每个 $\ell\le y$ 只计 $\ell^j\le\sqrt x$，保留的次数乘 3 足以覆盖完整赋值。小阶 $d\le x^{1/4}$ 的素数个数用 $\prod_{t\le x^{1/4}}(5^t-1)$ 控制。两段合并并处理 $y>\sqrt x$，得

$$
L_5(x,y)\le12800\frac{x\log y}{(\log x)^2}\qquad(2\le y\le x).
$$

这里 $L_5(x,y)$ 统计 $p\le x$、$p\nmid5$ 且阶的所有素因子都不超过 $y$ 的素数。将其中 $p>y$ 的项按 $k=\lfloor\log p-L\rfloor$ 分组。每组倒数和至多 $38400\big(L/(L+k)-L/(L+k+1)\big)$，望远镜求和得到 $B=38400$。这个界没有用到数值证书。完整 PS02 对无界 $u$ 的 Dickman 衰减没有在 Lean 中证明。

**一阶矩的平移一致性。** 固定 $q$，对半径平方 $Y\le 2X$ 的圆盘，按每个坐标模 $q$ 划分格点，用边长 $q$ 的半开方格夹住圆盘。对任意平方和剩余类，实际加权计数与主项的差至多 $\pi(4q\sqrt{2X}+4q^2)$。这个界同时适用于所有内层平移的两个端点。底数和模数有公因子时，先去掉预周期。内矩形外的指数对与内矩形大小之比趋零，最后回到逐个整数自己的分母。

**二阶矩的主项和边缘。** 产生相同平移的有序对数至多是内矩形大小的 3 倍。对 $Y\ge1$，等范数计数给出 $\sum_{m\le Y}r_2(m)^2\le1280Y(1+\log(2Y))$，足够使对角贡献消失。不同平移的误差由 (E1) 取 $\varepsilon=1/96$ 得到。对主系数，先把奇除数截断在 $Y$，对正整数 $a,Y$ 和固定的 $q=2^aY!$ 证明

$$
\mathrm{coeff}(m)\le\pi^2\,\mathrm{kernel}_q(x,y)
 +16\,\mathrm{tailMass}(Y,m)+24\,(1+\log Y)2^{-a},
\qquad y-x\equiv m\pmod q,\quad m>0.
$$

先选 $Y$ 控制平均尾部，再取 $a$，最后令 $X$ 趋于无穷。由此得到二阶矩的上极限不超过原来的 $C=\int f_\infty^2\,dH$。下极限只需一阶矩、固定模数的混合矩和误差平方非负。两边都使用原有联合分布，未假设不同素数处独立。

**未证的分析部分。** 锁定的 Mathlib 中未找到可直接给出 (E1) 的 Maaß 形式谱展开、相应 Hecke 特征值界及统一平移误差定理。重现该文完整谱论证明预计需要单独建设多组基础模块，按月计。本轮把使用文献的地方压在一个命题上，未把任何谱论结论注册成公理。

## 复现命令

工作目录为 `analysis/persistent/lean-20261223/`。工具链为 Lean 4.38.0-rc2 和 Mathlib `3b556f815b813d7d43e156c4ffc2c07abb413ce0`。当前工作区使用第一行，新环境按 [TOOLCHAIN.md](TOOLCHAIN.md) 部署同一清单。官方缓存返回 CONNECT 403 后，本次从锁定的依赖源码分批编译了 Mathlib。

```sh
source .lake/setup/env.sh
lake build
lake --no-cache --rehash --no-build --wfail build
lake env lean code/FinalCheck.lean
python3 -I -B code/compare.py --check
python3 -I -B code/compare_model.py --check
python3 -I -B code/ps_sample.py --check
python3 -I -B code/window_sample.py --check
python3 -I -B code/chamizo_sample.py --check
python3 -I -B code/sieve_sample.py --check
python3 -B code/audit.py --check
python3 -I -B code/check_sources.py --core
python3 -I -B code/replay.py
```

完整构建 18989 jobs。另在空构建目录通过 250 个库模块与两个入口的源码重建。原 F1–F7 的 323 个声明单独导入通过。$p\le10^7$ 的 [664578 个阶](code/ps-output.md)、[9 组窗口与 9 个模数](code/window-output.md)、[21504 组四段相关和及 15851 对平移](code/chamizo-output.md)、[筛法与弱界](code/sieve-output.md) 均已核对。这些数值只作检查，证明不读取其输出。

全量重算 715 项 `#print axioms`，没有超出 `propext`、`Classical.choice`、`Quot.sound` 的依赖。项目 Lean 源文件中 `sorry`、`admit`、自定义 `axiom`、`native_decide` 均为 0。`leanchecker-paranoid` 用默认内核接受了全部 1812 个项目证明体，传递闭包中共有 48896 条定理。未证的前提保留在定理类型中。

## 唯一最好的下一步

把剩余分析工作集中在 [AC.Corr.uniform](A303656lean/CorrRange.lean) 上。先按正式版 §2 的起点、主系数和谱归一化核对 (E1)，再以 $1\le m\le x$、误差 $O(x^{3/4})$ 为 Lean 目标。一旦得到 $\exists A>0,\ \mathrm{uniform}(A)$，已有 [`AC.Limit.second_of_uniform`](A303656lean/WindowSecond.lean#L68) 和 [`AC.density_zero_of_uniform`](A303656lean/AlmostAll.lean#L14) 就能直接去掉最后一条解析文献假设。
