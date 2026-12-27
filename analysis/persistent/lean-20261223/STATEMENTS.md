# 主定理逐项对照

源文件摘录保留 Lean 原文。其下的 `#check @…` 给出包含节变量的完整类型。原文行号对应基准提交 `746e4ff051208df29c8ecaf2069cc1875ced14c8`。

## 定义和条件的索引

下列摘录保留源文件中的节变量。各主定理的完整量词见相应的类型输出。

### F1–F3 的概率核和代价

`A303656lean/Coordinates.lean` [L18](A303656lean/Coordinates.lean#L18)、[L50](A303656lean/Coordinates.lean#L50)

```lean
abbrev Point (G : ι → Type*) := ∀ i, G i

def Adapted (B : ι → Point G → Prop) : Prop :=
  ∀ k, DependsOn (B k) {i | i ≤ k}
```

`A303656lean/Kernel.lean` [L13](A303656lean/Kernel.lean#L13)、[L18](A303656lean/Kernel.lean#L18)、[L21](A303656lean/Kernel.lean#L21)、[L25](A303656lean/Kernel.lean#L25)、[L28](A303656lean/Kernel.lean#L28)、[L30](A303656lean/Kernel.lean#L30)、[L107](A303656lean/Kernel.lean#L107)

```lean
def Schedule {ι : Type*} (δ : ι → ℝ) : Prop := ∀ i, 0 < δ i ∧ δ i ≤ 1 / 2

def badFactor (a d : ℝ) : ℝ :=
  if a ≤ d then 0 else (a - d) / (a * (1 - d))

def goodFactor (a d : ℝ) : ℝ :=
  if a ≤ d then 1 / (1 - a) else 1 / (1 - d)

def r (a d : ℝ) (bad : Prop) : ℝ :=
  if bad then badFactor a d else goodFactor a d

def charge (a d : ℝ) : ℝ := max (a - d) 0 / (1 - d)

def κ (d : ℝ) : ℝ := 1 / (4 * d * (1 - d))

def bit (b : Prop) : ℝ := if b then 1 else 0
```

`A303656lean/Adaptive.lean` [L25](A303656lean/Adaptive.lean#L25)、[L27](A303656lean/Adaptive.lean#L27)、[L40](A303656lean/Adaptive.lean#L40)、[L43](A303656lean/Adaptive.lean#L43)、[L46](A303656lean/Adaptive.lean#L46)、[L50](A303656lean/Adaptive.lean#L50)、[L53](A303656lean/Adaptive.lean#L53)、[L57](A303656lean/Adaptive.lean#L57)

```lean
def past (k : ι) : Finset ι := univ.filter (· < k)

def through (k : ι) : Finset ι := univ.filter (· ≤ k)

def alpha (k : ι) (x : Point G) : ℝ :=
  avg (fun y : G k => bit (B k (update x k y)))

def multiplier (k : ι) (x : Point G) : ℝ :=
  r (alpha B k x) (δ k) (B k x)

def density (S : Finset ι) (x : Point G) : ℝ :=
  ∏ i ∈ S, multiplier B δ i x

def E (S : Finset ι) (f : Point G → ℝ) : ℝ :=
  avg (fun x => density B δ S x * f x)

def mass (S : Finset ι) (D : Point G → Prop) : ℝ :=
  E B δ S (fun x => bit (D x))

def P (S : Finset ι) (x : Point G) : ℝ :=
  density B δ S x / ∏ i ∈ S, (Fintype.card (G i) : ℝ)
```

`A303656lean/Moment.lean` [L63](A303656lean/Moment.lean#L63)、[L114](A303656lean/Moment.lean#L114)

```lean
def phi (δ : ι → ℝ) (R : Finset I) (J : I → Finset ι)
    (τ : I → Point G → ℝ) (w : I → ℝ) : ℝ :=
  (∑ p ∈ R, infl δ (J p) * univ.sup' univ_nonempty (τ p) * w p) +
  ∑ p ∈ R, ∑ q ∈ R.erase p, infl δ (J p ∪ J q) * avg (fun x => τ p x * τ q x)

def psi (δ : ι → ℝ) (R : Finset I) (J : I → Finset ι)
    (w L : I → ℝ) (C : I → I → ℝ) : ℝ :=
  (∑ p ∈ R, infl δ (J p) * w p / L p) +
  ∑ p ∈ R, ∑ q ∈ R.erase p, infl δ (J p ∪ J q) * C p q
```

`A303656lean/Panel.lean` [L19](A303656lean/Panel.lean#L19)、[L22](A303656lean/Panel.lean#L22)

```lean
def roundAt (A : I → Grid) (V : Finset I) (k : ℕ) : Finset I :=
  V.filter (fun p => (A p).top = k)

def Psi (A : I → Grid) (V : Finset I) (δ : ℕ → ℝ) (W : I → ℝ) (k : ℕ) : ℝ :=
  psi δ (roundAt A V k) (fun p => (A p).lower k) W
    (fun p => ((A p).primary k).H) (fun p q => (A p).C (A q) k (W p) (W q))
```

`A303656lean/Trace.lean` [L50](A303656lean/Trace.lean#L50)、[L81](A303656lean/Trace.lean#L81)、[L148](A303656lean/Trace.lean#L148)

```lean
def lower (A : Grid) (k : ℕ) : Finset ℕ := A.primes.filter (· < k)

def shared (A B : Grid) (k : ℕ) := (A.low k).common (B.low k)

def C (A B : Grid) (k : ℕ) (w w' : ℝ) : ℝ :=
  pairCap (A.shared B k).size (A.quotientH (A.shared B k)) (B.quotientH (A.shared B k)) w w'
```

### F4–F6 的素数、纤维与量词

`A303656lean/Inert.lean` [L15](A303656lean/Inert.lean#L15)、[L18](A303656lean/Inert.lean#L18)、[L19](A303656lean/Inert.lean#L19)、[L22](A303656lean/Inert.lean#L22)、[L97](A303656lean/Inert.lean#L97)、[L98](A303656lean/Inert.lean#L98)、[L123](A303656lean/Inert.lean#L123)

```lean
def Inert (n : ℕ) : Prop := n.Prime ∧ 3 < n ∧ n % 4 = 3

abbrev IP := {n : ℕ // Inert n}

abbrev Parity := Fin 2 × Fin 2

def value (n : ℕ) (c : Parity) (a b : ℕ) : ZMod n :=
  3 ^ c.1.val * 9 ^ a + 5 ^ c.2.val * 25 ^ b

noncomputable def h := orderOf (9 : ZMod p.val)

noncomputable def g := orderOf (25 : ZMod p.val)

noncomputable def grid : Grid := ⟨p.h, p.g, p.h_pos, p.g_pos⟩
```

`A303656lean/Fibre.lean` [L14](A303656lean/Fibre.lean#L14)、[L21](A303656lean/Fibre.lean#L21)、[L24](A303656lean/Fibre.lean#L24)、[L31](A303656lean/Fibre.lean#L31)、[L87](A303656lean/Fibre.lean#L87)、[L89](A303656lean/Fibre.lean#L89)

```lean
def fibreOn (A : Grid) (n : ℕ) (c : Parity) (z : ZMod n) (t : A.Torus) : Prop :=
  value n c t.1.val t.2.val = z

def fibreSize (A : Grid) (n : ℕ) (c : Parity) (z : ZMod n) : ℕ :=
  (univ.filter (fibreOn A n c z)).card

def largest (A : Grid) (n : ℕ) [NeZero n] (c : Parity) : ℕ :=
  univ.sup (fibreSize A n c)

def fibre : p.grid.Torus → Prop := fibreOn p.grid p.val c z

noncomputable def omega : ℝ := avg (fun t => bit (p.fibre c z t))

noncomputable def weight : ℝ :=
  univ.sup' univ_nonempty (p.omega c)
```

`A303656lean/Criterion.lean` [L16](A303656lean/Criterion.lean#L16)、[L17](A303656lean/Criterion.lean#L17)、[L25](A303656lean/Criterion.lean#L25)、[L41](A303656lean/Criterion.lean#L41)、[L45](A303656lean/Criterion.lean#L45)、[L98](A303656lean/Criterion.lean#L98)、[L101](A303656lean/Criterion.lean#L101)、[L104](A303656lean/Criterion.lean#L104)

```lean
abbrev Panel := Finset IP

abbrev Targets := ∀ p : IP, ZMod p.val

def ambient (V : Panel) : Grid :=
  ⟨V.lcm IP.h, V.lcm IP.g,
    Nat.pos_of_ne_zero (lcm_ne_zero_iff.mpr fun p _ => p.h_pos.ne'),
    Nat.pos_of_ne_zero (lcm_ne_zero_iff.mpr fun p _ => p.g_pos.ne')⟩

def Avoids (c : Parity) (V : Panel) (z : Targets) : Prop :=
  ∃ x : (ambient V).Torus, ∀ p (hp : p ∈ V), ¬p.fibre c (z p) ((fits_ambient hp).proj x)

def NoCover : Prop := ∀ c V z, Avoids c V z

def tops (V : Panel) := V.image fun p => p.grid.top

def bill (V : Panel) (δ : ℕ → ℝ) (W : IP → ℝ) : ℝ :=
  ∑ k ∈ tops V, κ (δ k) * Psi IP.grid V δ W k

def periodWeight (p : IP) : ℝ := 1 / (p.grid.H : ℝ)
```

`A303656lean/ScheduleC.lean` [L14](A303656lean/ScheduleC.lean#L14)、[L24](A303656lean/ScheduleC.lean#L24)、[L29](A303656lean/ScheduleC.lean#L29)、[L31](A303656lean/ScheduleC.lean#L31)、[L33](A303656lean/ScheduleC.lean#L33)、[L36](A303656lean/ScheduleC.lean#L36)

```lean
def schedC (k : ℕ) : ℝ := if k ≤ 31 then 1 / 4 else 1 / 2

def initial (L : ℕ) : Panel := (range (L + 1)).subtype Inert

def Beyond (L : ℕ) (V : Panel) : Prop := ∀ p ∈ V, L < p.val

def tailBill (V : Panel) := bill V schedC periodWeight

def TailBound (L : ℕ) (b : ℝ) : Prop := ∀ V : Panel, Beyond L V → tailBill V < b

def TailCondition : Prop := TailBound (10^7) (44 / 1000)
```

`A303656lean/Extension.lean` [L63](A303656lean/Extension.lean#L63)、[L122](A303656lean/Extension.lean#L122)

```lean
def oldCharge (M : Grid) (c : Parity) (z : Targets) (O V : Panel) (δ : ℕ → ℝ) (l : ℝ) :=
  reserve (rounds M c (O ∪ V) z) (onGrid M δ) l (alpha (rounds M c O z))

def OldCertificate : Prop :=
  ∀ V, Beyond (10^7) V → ∀ c z, let O := initial (10^7)
    oldCharge (ambient (O ∪ V)) c z O V schedC (78/100) ≤ 798137/1000000
```

`A303656lean/Energy.lean` [L89](A303656lean/Energy.lean#L89)、[L103](A303656lean/Energy.lean#L103)

```lean
def J (M : ℕ) (c : Grid → ℝ) :=
  ∑ k ∈ heads M, κ (schedC k) * energyRow M (row (cells M) k) c k

def EqualCondition (L : ℕ) (b : ℝ) := ∀ M : ℕ, 1 ≤ M → J M (E1 L) ≤ b
```

`A303656lean/Ratio.lean` [L22](A303656lean/Ratio.lean#L22)、[L85](A303656lean/Ratio.lean#L85)

```lean
def Y3 (M : ℕ) (C : Shape → ℕ → ℝ) :=
  ∑ q ∈ heads M, κ (schedC q) * ∑ s ∈ shapes M, ∑ t ∈ shapes M, Y3pair M q C s t

def RatioCondition (L : ℕ) (b : ℝ) := ∀ M : ℕ, 1 ≤ M → Y3 M (native L) ≤ b
```

### F7 的局部函数和整数障碍

`A303656lean/Profile.lean` [L15](A303656lean/Profile.lean#L15)、[L18](A303656lean/Profile.lean#L18)、[L21](A303656lean/Profile.lean#L21)、[L45](A303656lean/Profile.lean#L45)、[L48](A303656lean/Profile.lean#L48)、[L51](A303656lean/Profile.lean#L51)、[L55](A303656lean/Profile.lean#L55)、[L57](A303656lean/Profile.lean#L57)

```lean
def term (p k b x : ℕ) : ZMod (p^k) :=
  if p ∣ b then 0 else (b : ZMod (p^k)) ^ x

def termPeriod (p k b : ℕ) : ℕ :=
  if p ∣ b then 1 else orderOf (b : ZMod (p^k))

def axis (q b : ℕ) : ℕ :=
  q.primeFactors.lcm fun p => termPeriod p (q.factorization p) b

def factor (p k : ℕ) (A : ℤ) (x y : ℕ) : ℝ :=
  beta ((A : ZMod (p^k)) - term p k 3 x - term p k 5 y)

def summand (q : ℕ) (A : ℤ) (x y : ℕ) : ℝ :=
  ∏ p ∈ q.primeFactors, factor p (q.factorization p) A x y

def F (q : ℕ) (A : ℤ) : ℝ :=
  avg (fun x : ZMod (axis q 3) =>
    avg (fun y : ZMod (axis q 5) => summand q A x.val y.val))

def f (q : ℕ) (A : ℤ) : ℝ := Real.pi * F q A

def LP : Prop := ∀ q : ℕ, 0 < q → ∀ A : ZMod q, 0 < f q A.val
```

`A303656lean/IntegerCRT.lean` [L14](A303656lean/IntegerCRT.lean#L14)、[L16](A303656lean/IntegerCRT.lean#L16)、[L19](A303656lean/IntegerCRT.lean#L19)、[L22](A303656lean/IntegerCRT.lean#L22)

```lean
def residual (n : ℤ) (x y : ℕ) := n - ((3:ℤ)^x + 5^y)

def obstructs (p : IP) (z : Lifts) (x y : ℕ) :=
  Exact p.val 1 (residual (z p).val x y)

def jointNR (p : IP) : Prop :=
  (3:ZMod (p.val^2))^(p.val-1) = 1 ∧ (5:ZMod (p.val^2))^(p.val-1) = 1

def exceptional (n : ℕ) : Prop :=
  1 < n ∧ ¬ ∃ a b x y : ℕ, n = a^2 + b^2 + 3^x + 5^y
```

## F1 · `AC.adapted_iff`

[`A303656lean/Coordinates.lean` L53](A303656lean/Coordinates.lean#L53)

```lean
theorem adapted_iff (B : ι → Point G → Prop) :
    Adapted B ↔ ∀ k, ∃ D : (∀ i : {i // i ≤ k}, G i) → Prop,
      ∀ x : Point G, B k x ↔ D (fun i => x i)
```

```text
@AC.adapted_iff : ∀ {ι : Type u_1} {G : ι → Type u_2} [inst : LinearOrder ι] (B : ι → AC.Point G → Prop),
  AC.Adapted B ↔ ∀ (k : ι), ∃ D, ∀ (x : AC.Point G), B k x ↔ D fun i => x ↑i
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L50–53](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L50-L53)

~~~~text
**PROVED（变参数的 Lemma 3.2）**　令 $B_k=\bigcup_{p\in R_k}F_p$，读作 $Q_k$ 上的集合。定义
$$
\alpha_k(x)=\frac{|\{y\in G_k:(x,y)\in B_k\}|}{|G_k|}.
$$
~~~~

等价。左侧是完整乘积上前缀依赖的谓词，右侧给出原文的前缀集合。坐标用线性序索引，前缀为所有不大于 k 的指标。此处还无需有限性。

实例见 `AC.Coin.coinPrefix`。

## F1 · `AC.adapted_slice`

[`A303656lean/Coordinates.lean` L65](A303656lean/Coordinates.lean#L65)

```lean
theorem adapted_slice {B : ι → Point G → Prop} (h : Adapted B) (k : ι) (y : G k) :
    DependsOn (fun x => B k (update x k y)) {i | i < k}
```

```text
@AC.adapted_slice : ∀ {ι : Type u_1} {G : ι → Type u_2} [inst : LinearOrder ι] {B : ι → AC.Point G → Prop},
  AC.Adapted B → ∀ (k : ι) (y : G k), DependsOn (fun x => B k (Function.update x k y)) {i | i < k}
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L50–53](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L50-L53)

~~~~text
**PROVED（变参数的 Lemma 3.2）**　令 $B_k=\bigcup_{p\in R_k}F_p$，读作 $Q_k$ 上的集合。定义
$$
\alpha_k(x)=\frac{|\{y\in G_k:(x,y)\in B_k\}|}{|G_k|}.
$$
~~~~

对该步骤的加强。这是定义中的依赖性引理。固定新坐标 y 后，切片只读严格小于 k 的坐标。对任意线性序均成立。

实例见 `AC.Coin.coinPrefix`。

## F1 · `AC.normalize`

[`A303656lean/Kernel.lean` L43](A303656lean/Kernel.lean#L43)

```lean
theorem normalize {a d : ℝ} (hd : 0 < d) (hu : d ≤ 1 / 2) :
    a * badFactor a d + (1 - a) * goodFactor a d = 1
```

```text
@AC.normalize : ∀ {a d : ℝ}, 0 < d → d ≤ 1 / 2 → a * AC.badFactor a d + (1 - a) * AC.goodFactor a d = 1
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L54–61](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L54-L61)

~~~~text
从 $P_0(Q_0)=1$ 出发。给定 $x$，记 $\alpha=\alpha_k(x), d=\delta_k$。在新块上均匀点质量 $1/|G_k|$ 的基础上，按下表乘以权数 $r$。

| 条件 | $y\in B_k(x)$ | $y\notin B_k(x)$ |
|---|---:|---:|
| $0\le\alpha\le d$ | $0$ | $1/(1-\alpha)$ |
| $d<\alpha\le1$ | $(\alpha-d)/[\alpha(1-d)]$ | $1/(1-d)$ |

令 $P_k(x,y)=P_{k-1}(x)r/|G_k|$。第一行中 $r$ 的纤维平均为 $(1-\alpha)/(1-\alpha)=1$。第二行中平均为 $(\alpha-d+1-\alpha)/(1-d)=1$。当 $\alpha=0$ 或 1 时，只在非空的一边取点，分母均有定义。因而 $\sum_yP_k(x,y)=P_{k-1}(x)$，每个 $Q_{k-1}$-可测集合的质量保存。迭代给出 $P_n(B_k)=P_k(B_k)$。
~~~~

等价于核表的标量归一化计算。Lean 允许任意实数 a，除去了 0 ≤ a ≤ 1 的限制。实际代入的 a 是坏比例。

实例见 `AC.kernelEdges`。

## F1 · `AC.badFactor_mass`

[`A303656lean/Kernel.lean` L32](A303656lean/Kernel.lean#L32)

```lean
theorem badFactor_mass {a d : ℝ} (hd : 0 < d) :
    a * badFactor a d = charge a d
```

```text
@AC.badFactor_mass : ∀ {a d : ℝ}, 0 < d → a * AC.badFactor a d = AC.charge a d
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L56–65](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L56-L65)

~~~~text
| 条件 | $y\in B_k(x)$ | $y\notin B_k(x)$ |
|---|---:|---:|
| $0\le\alpha\le d$ | $0$ | $1/(1-\alpha)$ |
| $d<\alpha\le1$ | $(\alpha-d)/[\alpha(1-d)]$ | $1/(1-d)$ |

令 $P_k(x,y)=P_{k-1}(x)r/|G_k|$。第一行中 $r$ 的纤维平均为 $(1-\alpha)/(1-\alpha)=1$。第二行中平均为 $(\alpha-d+1-\alpha)/(1-d)=1$。当 $\alpha=0$ 或 1 时，只在非空的一边取点，分母均有定义。因而 $\sum_yP_k(x,y)=P_{k-1}(x)$，每个 $Q_{k-1}$-可测集合的质量保存。迭代给出 $P_n(B_k)=P_k(B_k)$。

给定 $x$ 的坏子点质量恰为 $(\alpha-d)_+/(1-d)$。当 $\alpha\ge d$，恒等式 $\alpha^2-4d(\alpha-d)=(\alpha-2d)^2\ge0$。当 $\alpha<d$，正部为零。故
$$
P_k(B_k)=\mathbb E_{P_{k-1}}\frac{(\alpha_k-\delta_k)_+}{1-\delta_k}
~~~~

对该步骤的加强。给出 (2) 条件质量的标量部分。该恒等式只需 d > 0。在 d = 1 的总化除法上也成立，但概率使用时始终有 d ≤ 1/2。

实例见 `AC.kernelEdges`。

## F1 · `AC.charge_le`

[`A303656lean/Kernel.lean` L93](A303656lean/Kernel.lean#L93)

```lean
theorem charge_le (a : ℝ) {d : ℝ} (hd : 0 < d) (hu : d ≤ 1 / 2) :
    charge a d ≤ a ^ 2 / (4 * d * (1 - d))
```

```text
AC.charge_le : ∀ (a : ℝ) {d : ℝ}, 0 < d → d ≤ 1 / 2 → AC.charge a d ≤ a ^ 2 / (4 * d * (1 - d))
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L63–68](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L63-L68)

~~~~text
给定 $x$ 的坏子点质量恰为 $(\alpha-d)_+/(1-d)$。当 $\alpha\ge d$，恒等式 $\alpha^2-4d(\alpha-d)=(\alpha-2d)^2\ge0$。当 $\alpha<d$，正部为零。故
$$
P_k(B_k)=\mathbb E_{P_{k-1}}\frac{(\alpha_k-\delta_k)_+}{1-\delta_k}
\le\frac{\mathbb E_{P_{k-1}}\alpha_k^2}{4\delta_k(1-\delta_k)}.
\tag{2}
$$
~~~~

对该步骤的加强。(2) 取期望前的逐点不等式。结论对任意实数 a 成立，用 4d(a−d) ≤ (d+(a−d))² 证明。

实例见 `AC.kernelEdges`。

## F1 · `AC.r_le`

[`A303656lean/Kernel.lean` L70](A303656lean/Kernel.lean#L70)

```lean
theorem r_le {a d : ℝ} (hd : 0 < d) (hu : d ≤ 1 / 2) (b : Prop) :
    r a d b ≤ 1 / (1 - d)
```

```text
@AC.r_le : ∀ {a d : ℝ}, 0 < d → d ≤ 1 / 2 → ∀ (b : Prop), AC.r a d b ≤ 1 / (1 - d)
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L56–61](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L56-L61)

~~~~text
| 条件 | $y\in B_k(x)$ | $y\notin B_k(x)$ |
|---|---:|---:|
| $0\le\alpha\le d$ | $0$ | $1/(1-\alpha)$ |
| $d<\alpha\le1$ | $(\alpha-d)/[\alpha(1-d)]$ | $1/(1-d)$ |

令 $P_k(x,y)=P_{k-1}(x)r/|G_k|$。第一行中 $r$ 的纤维平均为 $(1-\alpha)/(1-\alpha)=1$。第二行中平均为 $(\alpha-d+1-\alpha)/(1-d)=1$。当 $\alpha=0$ 或 1 时，只在非空的一边取点，分母均有定义。因而 $\sum_yP_k(x,y)=P_{k-1}(x)$，每个 $Q_{k-1}$-可测集合的质量保存。迭代给出 $P_n(B_k)=P_k(B_k)$。
~~~~

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L90–90](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L90-L90)

~~~~text
先固定原子 $X_j=u_j\ (j\in J)$。按 $j=1,\ldots,m$ 递推其已揭示部分的质量。若 $j\notin J$，用 §3 的质量保存，因子为 1。若 $j\in J$，表中所有非空子点的权数最多 $1/(1-\delta_j)$，故给定任一先前状态，取指定 $u_j$ 的核概率最多 $1/[|G_j|(1-\delta_j)]$。对满足前面限制的状态求和，再将这些因子相乘，得到原子不等式。将 $D$ 的互异原子相加即得 (4)。同样，对每个仅依赖 $J$ 的非负函数 $f$，$\mathbb E_{P_m}f\le I(J)\mathbb E_\mu f$。此乘积常数在一般乘积核中可达：对每个 $j\in J$，取新块一个指定子点之外的全部子点为坏，其坏占比 $1-1/|G_j|\ge\delta_j$。指定子点在每一轮恰好取得因子 $(1-\delta_j)^{-1}$。此最优性陈述的对象是一般可测坏集。
~~~~

对该步骤的加强。表中每个乘数均不超过 1/(1−δ)。证明包括事件为空的一侧，对任意实数 a 成立。

实例见 `AC.kernelEdges`。

## F1 · `AC.P_step`

[`A303656lean/Adaptive.lean` L161](A303656lean/Adaptive.lean#L161)

```lean
theorem P_step (hb : Adapted B) (δ : ι → ℝ) (k : ι) (x : Point G) (y : G k) :
    P B δ (through k) (update x k y) =
      P B δ (past k) x * r (alpha B k x) (δ k) (B k (update x k y)) / Fintype.card (G k)
```

```text
@AC.P_step : ∀ {ι : Type u_1} [inst : LinearOrder ι] [inst_1 : Fintype ι] {G : ι → Type u_2}
  [inst_2 : (i : ι) → Fintype (G i)] {B : ι → AC.Point G → Prop},
  AC.Adapted B →
    ∀ (δ : ι → ℝ) (k : ι) (x : AC.Point G) (y : G k),
      AC.P B δ (AC.through k) (Function.update x k y) =
        AC.P B δ (AC.past k) x * AC.r (AC.alpha B k x) (δ k) (B k (Function.update x k y)) / ↑(Fintype.card (G k))
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L50–61](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L50-L61)

~~~~text
**PROVED（变参数的 Lemma 3.2）**　令 $B_k=\bigcup_{p\in R_k}F_p$，读作 $Q_k$ 上的集合。定义
$$
\alpha_k(x)=\frac{|\{y\in G_k:(x,y)\in B_k\}|}{|G_k|}.
$$
从 $P_0(Q_0)=1$ 出发。给定 $x$，记 $\alpha=\alpha_k(x), d=\delta_k$。在新块上均匀点质量 $1/|G_k|$ 的基础上，按下表乘以权数 $r$。

| 条件 | $y\in B_k(x)$ | $y\notin B_k(x)$ |
|---|---:|---:|
| $0\le\alpha\le d$ | $0$ | $1/(1-\alpha)$ |
| $d<\alpha\le1$ | $(\alpha-d)/[\alpha(1-d)]$ | $1/(1-d)$ |

令 $P_k(x,y)=P_{k-1}(x)r/|G_k|$。第一行中 $r$ 的纤维平均为 $(1-\alpha)/(1-\alpha)=1$。第二行中平均为 $(\alpha-d+1-\alpha)/(1-d)=1$。当 $\alpha=0$ 或 1 时，只在非空的一边取点，分母均有定义。因而 $\sum_yP_k(x,y)=P_{k-1}(x)$，每个 $Q_{k-1}$-可测集合的质量保存。迭代给出 $P_n(B_k)=P_k(B_k)$。
~~~~

等价。参数 x 是完整样本，update x k y 覆盖第 k 个坐标。P 由核表乘数的积除以已揭示坐标基数的积给出，空积为 1。AC.prefix_atom 将这个点质量与期望定义相连。递推本身不依赖 δ 的界。

实例见 `AC.Coin.coinAtom`。

## F1 · `AC.P_marginal`

[`A303656lean/Adaptive.lean` L174](A303656lean/Adaptive.lean#L174)

```lean
theorem P_marginal (hb : Adapted B) (hd : Schedule δ) (k : ι) (x : Point G) :
    ∑ y : G k, P B δ (through k) (update x k y) = P B δ (past k) x
```

```text
@AC.P_marginal : ∀ {ι : Type u_1} [inst : LinearOrder ι] [inst_1 : Fintype ι] {G : ι → Type u_2}
  [inst_2 : (i : ι) → Fintype (G i)] {B : ι → AC.Point G → Prop} {δ : ι → ℝ} [∀ (i : ι), Nonempty (G i)],
  AC.Adapted B →
    AC.Schedule δ →
      ∀ (k : ι) (x : AC.Point G), ∑ y, AC.P B δ (AC.through k) (Function.update x k y) = AC.P B δ (AC.past k) x
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L54–61](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L54-L61)

~~~~text
从 $P_0(Q_0)=1$ 出发。给定 $x$，记 $\alpha=\alpha_k(x), d=\delta_k$。在新块上均匀点质量 $1/|G_k|$ 的基础上，按下表乘以权数 $r$。

| 条件 | $y\in B_k(x)$ | $y\notin B_k(x)$ |
|---|---:|---:|
| $0\le\alpha\le d$ | $0$ | $1/(1-\alpha)$ |
| $d<\alpha\le1$ | $(\alpha-d)/[\alpha(1-d)]$ | $1/(1-d)$ |

令 $P_k(x,y)=P_{k-1}(x)r/|G_k|$。第一行中 $r$ 的纤维平均为 $(1-\alpha)/(1-\alpha)=1$。第二行中平均为 $(\alpha-d+1-\alpha)/(1-d)=1$。当 $\alpha=0$ 或 1 时，只在非空的一边取点，分母均有定义。因而 $\sum_yP_k(x,y)=P_{k-1}(x)$，每个 $Q_{k-1}$-可测集合的质量保存。迭代给出 $P_n(B_k)=P_k(B_k)$。
~~~~

等价。精确求和遍历当前块 G k。AC.preserve 还证明对所有不读这块的函数都保持期望。

实例见 `AC.Coin.coinAtom`。

## F1 · `AC.prefix_atom`

[`A303656lean/Lemma32.lean` L20](A303656lean/Lemma32.lean#L20)

```lean
theorem prefix_atom (hb : Adapted B) (δ : ι → ℝ) (k : ι) (u : Point G) :
    mass B δ (through k) (fun x => ∀ i ∈ through k, x i = u i) =
      P B δ (through k) u
```

```text
@AC.prefix_atom : ∀ {ι : Type u_1} [inst : LinearOrder ι] [inst_1 : Fintype ι] {G : ι → Type u_2}
  [inst_2 : (i : ι) → Fintype (G i)] [∀ (i : ι), Nonempty (G i)] {B : ι → AC.Point G → Prop},
  AC.Adapted B →
    ∀ (δ : ι → ℝ) (k : ι) (u : AC.Point G),
      (AC.mass B δ (AC.through k) fun x => ∀ i ∈ AC.through k, x i = u i) = AC.P B δ (AC.through k) u
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L50–61](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L50-L61)

~~~~text
**PROVED（变参数的 Lemma 3.2）**　令 $B_k=\bigcup_{p\in R_k}F_p$，读作 $Q_k$ 上的集合。定义
$$
\alpha_k(x)=\frac{|\{y\in G_k:(x,y)\in B_k\}|}{|G_k|}.
$$
从 $P_0(Q_0)=1$ 出发。给定 $x$，记 $\alpha=\alpha_k(x), d=\delta_k$。在新块上均匀点质量 $1/|G_k|$ 的基础上，按下表乘以权数 $r$。

| 条件 | $y\in B_k(x)$ | $y\notin B_k(x)$ |
|---|---:|---:|
| $0\le\alpha\le d$ | $0$ | $1/(1-\alpha)$ |
| $d<\alpha\le1$ | $(\alpha-d)/[\alpha(1-d)]$ | $1/(1-d)$ |

令 $P_k(x,y)=P_{k-1}(x)r/|G_k|$。第一行中 $r$ 的纤维平均为 $(1-\alpha)/(1-\alpha)=1$。第二行中平均为 $(\alpha-d+1-\alpha)/(1-d)=1$。当 $\alpha=0$ 或 1 时，只在非空的一边取点，分母均有定义。因而 $\sum_yP_k(x,y)=P_{k-1}(x)$，每个 $Q_{k-1}$-可测集合的质量保存。迭代给出 $P_n(B_k)=P_k(B_k)$。
~~~~

表示等价的核验。E 在完整有限乘积上按乘数之积加权，未揭示部分为均匀分布。这里证明单个前缀事件的质量就是原文 P_k 的点质量。该恒等式不需要 δ 的范围。

实例见 `AC.Coin.coinAtom`。

## F1 · `AC.final_mass`

[`A303656lean/Adaptive.lean` L215](A303656lean/Adaptive.lean#L215)

```lean
theorem final_mass (hb : Adapted B) (hd : Schedule δ) (k : ι) :
    mass B δ univ (B k) = mass B δ (through k) (B k)
```

```text
@AC.final_mass : ∀ {ι : Type u_1} [inst : LinearOrder ι] [inst_1 : Fintype ι] {G : ι → Type u_2}
  [inst_2 : (i : ι) → Fintype (G i)] {B : ι → AC.Point G → Prop} {δ : ι → ℝ} [∀ (i : ι), Nonempty (G i)],
  AC.Adapted B → AC.Schedule δ → ∀ (k : ι), AC.mass B δ Finset.univ (B k) = AC.mass B δ (AC.through k) (B k)
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L61–61](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L61-L61)

~~~~text
令 $P_k(x,y)=P_{k-1}(x)r/|G_k|$。第一行中 $r$ 的纤维平均为 $(1-\alpha)/(1-\alpha)=1$。第二行中平均为 $(\alpha-d+1-\alpha)/(1-d)=1$。当 $\alpha=0$ 或 1 时，只在非空的一边取点，分母均有定义。因而 $\sum_yP_k(x,y)=P_{k-1}(x)$，每个 $Q_{k-1}$-可测集合的质量保存。迭代给出 $P_n(B_k)=P_k(B_k)$。
~~~~

等价。完整有限有序指标集 univ 对应 n，through k 为前 k 个坐标。AC.E_restrict 给出对任意前缀函数的保存性。

实例见 `AC.Coin.twoCoins`。

## F1 · `AC.lemma32`

[`A303656lean/Lemma32.lean` L78](A303656lean/Lemma32.lean#L78)

```lean
theorem lemma32 (hb : Adapted B) (hd : Schedule δ) :
    (∀ k, mass B δ (through k) (B k) =
        E B δ (past k) (fun x => max (alpha B k x - δ k) 0 / (1 - δ k)) ∧
      mass B δ (through k) (B k) ≤
        E B δ (past k) (fun x => alpha B k x ^ 2) / (4 * δ k * (1 - δ k))) ∧
    1 - ∑ k, mass B δ (through k) (B k) ≤ mass B δ univ (uncovered B) ∧
    1 - ∑ k, E B δ (past k) (fun x => alpha B k x ^ 2) / (4 * δ k * (1 - δ k)) ≤
      1 - ∑ k, mass B δ (through k) (B k)
```

```text
@AC.lemma32 : ∀ {ι : Type u_1} [inst : LinearOrder ι] [inst_1 : Fintype ι] {G : ι → Type u_2}
  [inst_2 : (i : ι) → Fintype (G i)] [∀ (i : ι), Nonempty (G i)] {B : ι → AC.Point G → Prop} {δ : ι → ℝ},
  AC.Adapted B →
    AC.Schedule δ →
      (∀ (k : ι),
          (AC.mass B δ (AC.through k) (B k) = AC.E B δ (AC.past k) fun x => max (AC.alpha B k x - δ k) 0 / (1 - δ k)) ∧
            AC.mass B δ (AC.through k) (B k) ≤
              (AC.E B δ (AC.past k) fun x => AC.alpha B k x ^ 2) / (4 * δ k * (1 - δ k))) ∧
        1 - ∑ k, AC.mass B δ (AC.through k) (B k) ≤ AC.mass B δ Finset.univ (AC.uncovered B) ∧
          1 - ∑ k, (AC.E B δ (AC.past k) fun x => AC.alpha B k x ^ 2) / (4 * δ k * (1 - δ k)) ≤
            1 - ∑ k, AC.mass B δ (AC.through k) (B k)
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L48–75](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L48-L75)

~~~~text
## 3. 自适应核与未覆盖质量

**PROVED（变参数的 Lemma 3.2）**　令 $B_k=\bigcup_{p\in R_k}F_p$，读作 $Q_k$ 上的集合。定义
$$
\alpha_k(x)=\frac{|\{y\in G_k:(x,y)\in B_k\}|}{|G_k|}.
$$
从 $P_0(Q_0)=1$ 出发。给定 $x$，记 $\alpha=\alpha_k(x), d=\delta_k$。在新块上均匀点质量 $1/|G_k|$ 的基础上，按下表乘以权数 $r$。

| 条件 | $y\in B_k(x)$ | $y\notin B_k(x)$ |
|---|---:|---:|
| $0\le\alpha\le d$ | $0$ | $1/(1-\alpha)$ |
| $d<\alpha\le1$ | $(\alpha-d)/[\alpha(1-d)]$ | $1/(1-d)$ |

令 $P_k(x,y)=P_{k-1}(x)r/|G_k|$。第一行中 $r$ 的纤维平均为 $(1-\alpha)/(1-\alpha)=1$。第二行中平均为 $(\alpha-d+1-\alpha)/(1-d)=1$。当 $\alpha=0$ 或 1 时，只在非空的一边取点，分母均有定义。因而 $\sum_yP_k(x,y)=P_{k-1}(x)$，每个 $Q_{k-1}$-可测集合的质量保存。迭代给出 $P_n(B_k)=P_k(B_k)$。

给定 $x$ 的坏子点质量恰为 $(\alpha-d)_+/(1-d)$。当 $\alpha\ge d$，恒等式 $\alpha^2-4d(\alpha-d)=(\alpha-2d)^2\ge0$。当 $\alpha<d$，正部为零。故
$$
P_k(B_k)=\mathbb E_{P_{k-1}}\frac{(\alpha_k-\delta_k)_+}{1-\delta_k}
\le\frac{\mathbb E_{P_{k-1}}\alpha_k^2}{4\delta_k(1-\delta_k)}.
\tag{2}
$$
令 $U=G\setminus\bigcup_k B_k$。在同一个最终概率下作并集估计，得到
$$
P_n(U)\ge 1-\sum_{k=1}^nP_k(B_k)
\ge 1-\sum_{k=1}^n\frac{\mathbb E_{P_{k-1}}\alpha_k^2}{4\delta_k(1-\delta_k)}.
\tag{3}
$$
右边严格为正即给出 $U$ 的一个点。两坐标分别取在 $[0,N_3)$、$[0,N_5)$ 内的代表，便得到同一个非负整数对 $(a,b)$，原指数为 $(c_1+2a,c_2+2b)$。若某些轮的精确正部费用已知，可在该轮使用 (2) 的等式。
~~~~

与 (2)–(3) 等价。假设 Adapted 允许任意只读前缀的事件，Schedule 逐坐标要求 0 < δ ≤ 1/2。AC.alpha_card 是原式的坏点计数除以块大小。P_k 用完整空间上的均匀延拓表示，AC.P_step、AC.P_marginal、AC.prefix_atom 和 AC.final_mass 验证递推与边际。指标可空，各块必须有限非空，否则均匀概率无定义。结论保留精确正部费用和两级不等式。

实例见 `AC.Coin.twoCoins`。

## F1 · `AC.exists_uncovered`

[`A303656lean/Lemma32.lean` L100](A303656lean/Lemma32.lean#L100)

```lean
theorem exists_uncovered (hb : Adapted B) (hd : Schedule δ)
    (h : ∑ k, E B δ (past k) (fun x => alpha B k x ^ 2) / (4 * δ k * (1 - δ k)) < 1) :
    ∃ x : Point G, ∀ k, ¬ B k x
```

```text
@AC.exists_uncovered : ∀ {ι : Type u_1} [inst : LinearOrder ι] [inst_1 : Fintype ι] {G : ι → Type u_2}
  [inst_2 : (i : ι) → Fintype (G i)] [∀ (i : ι), Nonempty (G i)] {B : ι → AC.Point G → Prop} {δ : ι → ℝ},
  AC.Adapted B →
    AC.Schedule δ →
      ∑ k, (AC.E B δ (AC.past k) fun x => AC.alpha B k x ^ 2) / (4 * δ k * (1 - δ k)) < 1 → ∃ x, ∀ (k : ι), ¬B k x
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L69–75](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L69-L75)

~~~~text
令 $U=G\setminus\bigcup_k B_k$。在同一个最终概率下作并集估计，得到
$$
P_n(U)\ge 1-\sum_{k=1}^nP_k(B_k)
\ge 1-\sum_{k=1}^n\frac{\mathbb E_{P_{k-1}}\alpha_k^2}{4\delta_k(1-\delta_k)}.
\tag{3}
$$
右边严格为正即给出 $U$ 的一个点。两坐标分别取在 $[0,N_3)$、$[0,N_5)$ 内的代表，便得到同一个非负整数对 $(a,b)$，原指数为 $(c_1+2a,c_2+2b)$。若某些轮的精确正部费用已知，可在该轮使用 (2) 的等式。
~~~~

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L81–81](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L81-L81)

~~~~text
**PROVED（文献原文核验）**　唯一打开的外部原文为 BBMST, *Erdős covering systems*, arXiv:2211.01417v1, 2022-11-02, Definition 3.1、Lemmas 3.2, 4.1, 4.2。原文 §§3–4 的 $Q$ 为有限乘积，各因子至少两点。对象为 hyperplanes，每个坐标取单点或整个因子。构造用固定参数 $0\le\delta\le1/2$。Lemma 3.2 的分母要求 $\delta>0$，归一化二阶矩和 $<1$ 时推出不覆盖。Lemma 4.2 对 $0\le k\le n$ 和固定坐标集合 $F(A)\subseteq[k]$ 的 hyperplane 给出 $\prod_{j\in F(A)}[(1-\delta)|S_j|]^{-1}$。Lemma 4.1 另假设 hyperplanes 两两不平行，对 $1\le k\le n$ 给出 $|S_k|^{-2}\prod_{j<k}(1+3/((1-\delta)|S_j|))$ 的二阶矩上界。本文对一般 $Q_k$-可测集合从定义证明 (2)–(5)，数值中没有调用 Lemma 4.1。[arXiv:2211.01417，§§3–4](https://arxiv.org/pdf/2211.01417)
~~~~

等价。结论为存在同时不在任何 B k 中的点，即并集不等于全空间。允许单点因子和零轮。

实例见 `AC.Coin.twoCoins`。

## F1 · `AC.alpha_card`

[`A303656lean/Adaptive.lean` L61](A303656lean/Adaptive.lean#L61)

```lean
theorem alpha_card (k : ι) (x : Point G) :
    alpha B k x = ((univ.filter (fun y : G k => B k (update x k y))).card : ℝ) /
      Fintype.card (G k)
```

```text
@AC.alpha_card : ∀ {ι : Type u_1} [inst : LinearOrder ι] {G : ι → Type u_2} [inst_1 : (i : ι) → Fintype (G i)]
  (B : ι → AC.Point G → Prop) (k : ι) (x : AC.Point G),
  AC.alpha B k x = ↑{y | B k (Function.update x k y)}.card / ↑(Fintype.card (G k))
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L50–53](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L50-L53)

~~~~text
**PROVED（变参数的 Lemma 3.2）**　令 $B_k=\bigcup_{p\in R_k}F_p$，读作 $Q_k$ 上的集合。定义
$$
\alpha_k(x)=\frac{|\{y\in G_k:(x,y)\in B_k\}|}{|G_k|}.
$$
~~~~

等价。把指示函数的均匀平均写成覆盖数除以块基数，不改变更新坐标时的固定前缀。

实例见 `AC.Coin.half`。

## F1 · `AC.preserve`

[`A303656lean/Adaptive.lean` L183](A303656lean/Adaptive.lean#L183)

```lean
theorem preserve (hb : Adapted B) (hd : Schedule δ) {S : Finset ι} {k : ι}
    (hl : ∀ i ∈ S, i < k) (f : Point G → ℝ)
    (hf : ∀ x y, f (update x k y) = f x) :
    E B δ (insert k S) f = E B δ S f
```

```text
@AC.preserve : ∀ {ι : Type u_1} [inst : LinearOrder ι] [inst_1 : Fintype ι] {G : ι → Type u_2}
  [inst_2 : (i : ι) → Fintype (G i)] {B : ι → AC.Point G → Prop} {δ : ι → ℝ} [∀ (i : ι), Nonempty (G i)],
  AC.Adapted B →
    AC.Schedule δ →
      ∀ {S : Finset ι} {k : ι},
        (∀ i ∈ S, i < k) →
          ∀ (f : AC.Point G → ℝ),
            (∀ (x : (a : ι) → G a) (y : G k), f (Function.update x k y) = f x) → AC.E B δ (insert k S) f = AC.E B δ S f
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L54–61](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L54-L61)

~~~~text
从 $P_0(Q_0)=1$ 出发。给定 $x$，记 $\alpha=\alpha_k(x), d=\delta_k$。在新块上均匀点质量 $1/|G_k|$ 的基础上，按下表乘以权数 $r$。

| 条件 | $y\in B_k(x)$ | $y\notin B_k(x)$ |
|---|---:|---:|
| $0\le\alpha\le d$ | $0$ | $1/(1-\alpha)$ |
| $d<\alpha\le1$ | $(\alpha-d)/[\alpha(1-d)]$ | $1/(1-d)$ |

令 $P_k(x,y)=P_{k-1}(x)r/|G_k|$。第一行中 $r$ 的纤维平均为 $(1-\alpha)/(1-\alpha)=1$。第二行中平均为 $(\alpha-d+1-\alpha)/(1-d)=1$。当 $\alpha=0$ 或 1 时，只在非空的一边取点，分母均有定义。因而 $\sum_yP_k(x,y)=P_{k-1}(x)$，每个 $Q_{k-1}$-可测集合的质量保存。迭代给出 $P_n(B_k)=P_k(B_k)$。
~~~~

更强。S 可为任意较早轮的集合，f 可以是任何对当前块重新赋值不变的实函数。应用到旧前缀事件即得质量保存。

实例见 `AC.Coin.coinAtom`、`AC.Coin.coinInflation`。

## F1 · `AC.E_restrict`

[`A303656lean/Adaptive.lean` L201](A303656lean/Adaptive.lean#L201)

```lean
theorem E_restrict (hb : Adapted B) (hd : Schedule δ) (S : Finset ι) {k : ι}
    {f : Point G → ℝ} (hf : DependsOn f {i | i ≤ k}) :
    E B δ S f = E B δ (S.filter (· ≤ k)) f
```

```text
@AC.E_restrict : ∀ {ι : Type u_1} [inst : LinearOrder ι] [inst_1 : Fintype ι] {G : ι → Type u_2}
  [inst_2 : (i : ι) → Fintype (G i)] {B : ι → AC.Point G → Prop} {δ : ι → ℝ} [∀ (i : ι), Nonempty (G i)],
  AC.Adapted B →
    AC.Schedule δ →
      ∀ (S : Finset ι) {k : ι} {f : AC.Point G → ℝ},
        DependsOn f {i | i ≤ k} → AC.E B δ S f = AC.E B δ ({x ∈ S | x ≤ k}) f
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L54–61](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L54-L61)

~~~~text
从 $P_0(Q_0)=1$ 出发。给定 $x$，记 $\alpha=\alpha_k(x), d=\delta_k$。在新块上均匀点质量 $1/|G_k|$ 的基础上，按下表乘以权数 $r$。

| 条件 | $y\in B_k(x)$ | $y\notin B_k(x)$ |
|---|---:|---:|
| $0\le\alpha\le d$ | $0$ | $1/(1-\alpha)$ |
| $d<\alpha\le1$ | $(\alpha-d)/[\alpha(1-d)]$ | $1/(1-d)$ |

令 $P_k(x,y)=P_{k-1}(x)r/|G_k|$。第一行中 $r$ 的纤维平均为 $(1-\alpha)/(1-\alpha)=1$。第二行中平均为 $(\alpha-d+1-\alpha)/(1-d)=1$。当 $\alpha=0$ 或 1 时，只在非空的一边取点，分母均有定义。因而 $\sum_yP_k(x,y)=P_{k-1}(x)$，每个 $Q_{k-1}$-可测集合的质量保存。迭代给出 $P_n(B_k)=P_k(B_k)$。
~~~~

更强。按全部有限子集 S 陈述，对只读通过 k 的函数，期望可丢掉 S 中晚于 k 的全部乘子。取 S 为全集和指示函数即得到原文事件版本。

实例见 `AC.Coin.twoCoins`、`AC.Coin.coinInflation`。

## F2 · `AC.inflate`

[`A303656lean/Inflation.lean` L65](A303656lean/Inflation.lean#L65)

```lean
theorem inflate (hb : Adapted B) (hd : Schedule δ) {S J : Finset ι} (hs : J ⊆ S)
    {f : Point G → ℝ} (hj : DependsOn f (↑J : Set ι)) (hf : ∀ x, 0 ≤ f x) :
    E B δ S f ≤ infl δ J * avg f
```

```text
@AC.inflate : ∀ {ι : Type u_1} [inst : LinearOrder ι] [inst_1 : Fintype ι] {G : ι → Type u_2}
  [inst_2 : (i : ι) → Fintype (G i)] [∀ (i : ι), Nonempty (G i)] {B : ι → AC.Point G → Prop} {δ : ι → ℝ},
  AC.Adapted B →
    AC.Schedule δ →
      ∀ {S J : Finset ι},
        J ⊆ S →
          ∀ {f : AC.Point G → ℝ}, DependsOn f ↑J → (∀ (x : AC.Point G), 0 ≤ f x) → AC.E B δ S f ≤ AC.infl δ J * AC.avg f
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L85–90](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L85-L90)

~~~~text
**PROVED（任意坐标子集）**　对 $J\subseteq[m]$ 写 $I(J)=\prod_{j\in J}(1-\delta_j)^{-1}$，$I(\varnothing)=1$。对任意 $D\subseteq\prod_{j\in J}G_j$，
$$
P_m(X_J\in D)\le I(J)\,\mu_J(D).
\tag{4}
$$
先固定原子 $X_j=u_j\ (j\in J)$。按 $j=1,\ldots,m$ 递推其已揭示部分的质量。若 $j\notin J$，用 §3 的质量保存，因子为 1。若 $j\in J$，表中所有非空子点的权数最多 $1/(1-\delta_j)$，故给定任一先前状态，取指定 $u_j$ 的核概率最多 $1/[|G_j|(1-\delta_j)]$。对满足前面限制的状态求和，再将这些因子相乘，得到原子不等式。将 $D$ 的互异原子相加即得 (4)。同样，对每个仅依赖 $J$ 的非负函数 $f$，$\mathbb E_{P_m}f\le I(J)\mathbb E_\mu f$。此乘积常数在一般乘积核中可达：对每个 $j\in J$，取新块一个指定子点之外的全部子点为坏，其坏占比 $1-1/|G_j|\ge\delta_j$。指定子点在每一轮恰好取得因子 $(1-\delta_j)^{-1}$。此最优性陈述的对象是一般可测坏集。
~~~~

函数版在原范围内等价，另允许任意指标子集。S 是已使用核的指标集，J ⊆ S。对任意 S 都成立，取前缀 S 得原文 P_m。证明对不在 J 的坐标用质量保存，对在 J 的坐标才乘一次 1/(1−δ)。

实例见 `AC.Coin.coinInflation`。

## F2 · `AC.density_inflation`

[`A303656lean/Inflation.lean` L71](A303656lean/Inflation.lean#L71)

```lean
theorem density_inflation (hb : Adapted B) (hd : Schedule δ) {S J : Finset ι} (hs : J ⊆ S)
    (D : Set (∀ j : J, G j)) :
    mass B δ S (fun x => (fun j : J => x j) ∈ D) ≤ infl δ J * uniformMass D
```

```text
@AC.density_inflation : ∀ {ι : Type u_1} [inst : LinearOrder ι] [inst_1 : Fintype ι] {G : ι → Type u_2}
  [inst_2 : (i : ι) → Fintype (G i)] [∀ (i : ι), Nonempty (G i)] {B : ι → AC.Point G → Prop} {δ : ι → ℝ},
  AC.Adapted B →
    AC.Schedule δ →
      ∀ {S J : Finset ι},
        J ⊆ S →
          ∀ (D : Set ((j : ↥J) → G ↑j)), (AC.mass B δ S fun x => (fun j => x ↑j) ∈ D) ≤ AC.infl δ J * AC.uniformMass D
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L83–90](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L83-L90)

~~~~text
## 4. 任意边际的 density inflation 与指定的 $\Phi_k$

**PROVED（任意坐标子集）**　对 $J\subseteq[m]$ 写 $I(J)=\prod_{j\in J}(1-\delta_j)^{-1}$，$I(\varnothing)=1$。对任意 $D\subseteq\prod_{j\in J}G_j$，
$$
P_m(X_J\in D)\le I(J)\,\mu_J(D).
\tag{4}
$$
先固定原子 $X_j=u_j\ (j\in J)$。按 $j=1,\ldots,m$ 递推其已揭示部分的质量。若 $j\notin J$，用 §3 的质量保存，因子为 1。若 $j\in J$，表中所有非空子点的权数最多 $1/(1-\delta_j)$，故给定任一先前状态，取指定 $u_j$ 的核概率最多 $1/[|G_j|(1-\delta_j)]$。对满足前面限制的状态求和，再将这些因子相乘，得到原子不等式。将 $D$ 的互异原子相加即得 (4)。同样，对每个仅依赖 $J$ 的非负函数 $f$，$\mathbb E_{P_m}f\le I(J)\mathbb E_\mu f$。此乘积常数在一般乘积核中可达：对每个 $j\in J$，取新块一个指定子点之外的全部子点为坏，其坏占比 $1-1/|G_j|\ge\delta_j$。指定子点在每一轮恰好取得因子 $(1-\delta_j)^{-1}$。此最优性陈述的对象是一般可测坏集。
~~~~

较前缀形式更强。原式 (4) 的事件版，允许任意 S 而不限于前缀。D 在真实子积 (∀ j : J, G j) 上。uniformMass 是均匀平均，AC.uniformMass_eq 将它化为基数之比。J 可空，无须各块至少有两个点。

实例见 `AC.Coin.coinInflation`。

## F2 · `AC.uniformMass_eq`

[`A303656lean/Inflation.lean` L26](A303656lean/Inflation.lean#L26)

```lean
theorem uniformMass_eq {X : Type*} [Fintype X] (D : Set X) [DecidablePred (· ∈ D)] :
    uniformMass D = ((univ.filter (· ∈ D)).card : ℝ) / Fintype.card X
```

```text
@AC.uniformMass_eq : ∀ {X : Type u_1} [inst : Fintype X] (D : Set X) [inst_1 : DecidablePred fun x => x ∈ D],
  AC.uniformMass D = ↑{x | x ∈ D}.card / ↑(Fintype.card X)
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L83–90](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L83-L90)

~~~~text
## 4. 任意边际的 density inflation 与指定的 $\Phi_k$

**PROVED（任意坐标子集）**　对 $J\subseteq[m]$ 写 $I(J)=\prod_{j\in J}(1-\delta_j)^{-1}$，$I(\varnothing)=1$。对任意 $D\subseteq\prod_{j\in J}G_j$，
$$
P_m(X_J\in D)\le I(J)\,\mu_J(D).
\tag{4}
$$
先固定原子 $X_j=u_j\ (j\in J)$。按 $j=1,\ldots,m$ 递推其已揭示部分的质量。若 $j\notin J$，用 §3 的质量保存，因子为 1。若 $j\in J$，表中所有非空子点的权数最多 $1/(1-\delta_j)$，故给定任一先前状态，取指定 $u_j$ 的核概率最多 $1/[|G_j|(1-\delta_j)]$。对满足前面限制的状态求和，再将这些因子相乘，得到原子不等式。将 $D$ 的互异原子相加即得 (4)。同样，对每个仅依赖 $J$ 的非负函数 $f$，$\mathbb E_{P_m}f\le I(J)\mathbb E_\mu f$。此乘积常数在一般乘积核中可达：对每个 $j\in J$，取新块一个指定子点之外的全部子点为坏，其坏占比 $1-1/|G_j|\ge\delta_j$。指定子点在每一轮恰好取得因子 $(1-\delta_j)^{-1}$。此最优性陈述的对象是一般可测坏集。
~~~~

与对应步骤等价。定义对照。μ_J 是真实有限子积上被选原子数占全部原子数的比例。此处对任意有限类型 X 计算。

实例见 `AC.Coin.coinInflation`。

## F3 · `AC.Grid.split_bij`

[`A303656lean/Primary.lean` L73](A303656lean/Primary.lean#L73)

```lean
theorem split_bij (M : Grid) : Bijective M.splitMap
```

```text
AC.Grid.split_bij : ∀ (M : AC.Grid), Function.Bijective ⇑M.splitMap
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L15–23](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L15-L23)

~~~~text
**PROVED（乘积表示）**　本文的统一条件为「固定 $c\in\{0,1\}^2$，$T$ 为有限个互异的素数 $p>3,\ p\equiv3\bmod4$，每个 $z_p\in\mathbb F_p$ 在所有行和低位状态中固定，按素数递增揭示完整 prime-primary 坐标，$0<\delta_k\le1/2$。」空 $T$ 的空并集有避点，以下取非空 $T$。

记 $h_p=\operatorname{ord}_p9,\ g_p=\operatorname{ord}_p25,\ H_p=\max(h_p,g_p)$，两周期均整除奇数 $(p-1)/2$。事实上，乘以非零域元素会置换全部非零剩余类，将它们相乘即得该元素的 $(p-1)$ 次幂为 1，再分别取底 3 和 5 即可。设 $N_3=\operatorname{lcm}_{p\in T}h_p,\ N_5=\operatorname{lcm}_{p\in T}g_p$。取 $\ell_1<\cdots<\ell_n$ 为 $N_3N_5$ 的不同素因子，写
$$
G=\mathbb Z/N_3\times\mathbb Z/N_5=\prod_{k=1}^{n}G_k,\qquad
G_k=\mathbb Z/\ell_k^{v_{\ell_k}(N_3)}\times\mathbb Z/\ell_k^{v_{\ell_k}(N_5)},\qquad
Q_k=\prod_{j\le k}G_j .
$$
指数为零的因子是单点，$Q_0$ 也是单点。上述分解来自各 prime-power 模数互素的 CRT。用 $\mu$ 表示相应空间的均匀乘积概率。写
~~~~

等价。Grid 含两个正模数，索引 M.Ix 是乘积的不同素因子按自然序排列，两个 primary 轴为 ordProj。双射由有限 CRT 的满射和实际基数相等得到，指数为 0 的轴和空指标集均保留。

实例见 `AC.Lines.linesEquation`。

## F3 · `AC.Grid.Fits.trace_count`

[`A303656lean/Trace.lean` L39](A303656lean/Trace.lean#L39)

```lean
theorem Fits.trace_count (h : A.Fits M) (k : M.Ix) (F : A.Torus → Prop) (x : M.States) :
    h.tau k F x = (hits (A.low_fits k.val).proj F ((A.low_fits k.val).proj (h.read x)) : ℝ)
      / (A.primary k.val).size
```

```text
@AC.Grid.Fits.trace_count : ∀ {A M : AC.Grid} (h : A.Fits M) (k : M.Ix) (F : A.Torus → Prop) (x : M.States),
  h.tau k F x = ↑(AC.hits (⇑⋯.proj) F (⋯.proj (h.read x))) / ↑(A.primary ↑k).size
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L30–45](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L30-L45)

~~~~text
对 $p\in R_k$ 分解
$$
h_p=m_ps_p,\quad g_p=n_pt_p,\qquad
s_p=\ell^{v_\ell(h_p)},\quad t_p=\ell^{v_\ell(g_p)} .
$$
给定低位 $x\in Q_{k-1}$，只需读取它给出的 $a_0\bmod m_p,b_0\bmod n_p$。新块在原环面上均匀走遍
$$
(a_0+m_pi,\ b_0+n_pj),\qquad 0\le i<s_p,\quad0\le j<t_p .
$$
这是因为 $m_p,n_p$ 分别与 $s_p,t_p$ 互素，且从环境的 $\ell$-坐标到该商的所有 lift 等重。令 $N_p(x)$ 为这些点中满足 $F_p$ 的个数，则
$$
\tau_p(x)=\frac{N_p(x)}{s_pt_p},\qquad
\mathbb E_\mu\tau_p=\omega_p,\qquad
\|\tau_p\|_\infty\le\frac1{L_p},\quad L_p=\max(s_p,t_p).
\tag{1}
$$
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L27–31](../../../analysis/persistent/n-tail-20261213/TARGET.md#L27-L31)

~~~~text
支撑即 $h_pg_p$ 的素因子集，$\ell=\operatorname{top}(p)$。同轮作 §2 式 (1) 分解
$$
 h_p=m_ps_p,\quad g_p=n_pt_p,\quad s_p=\ell^{v_\ell(h_p)},\quad t_p=\ell^{v_\ell(g_p)},\quad L_p=\max(s_p,t_p).
$$
给定 $x\in Q_{k-1}$，取其 $a_0\bmod m_p,b_0\bmod n_p$，实际新块 $(a_0+m_pi,b_0+n_pj)$ 取遍 $0\le i<s_p,0\le j<t_p$，解数 $N_p(x)$，$\tau_p(x)=N_p(x)/(s_pt_p)\le1/L_p$。轮并集在同一低位上的新块覆盖比例为 $\alpha_k$。§6 的 **schedule C** 及 §4 式 (4) 的 inflation 为
~~~~

等价。低位投影的逆像在原环面上计数，分母为两个 primary 块大小的积。AC.Grid.Fits.replace 和 AC.one_sample 保证从环境块投影到原环面上的所有 lift 等重。使用模低位的原像描述，F4 再与显式等差步长对应。

实例见 `AC.Lines.linesEquation`。

## F3 · `AC.Grid.Fits.trace_avg`

[`A303656lean/Trace.lean` L26](A303656lean/Trace.lean#L26)

```lean
theorem Fits.trace_avg (h : A.Fits M) (k : M.Ix) (F : A.Torus → Prop) :
    avg (h.tau k F) = avg (fun t => bit (F t))
```

```text
@AC.Grid.Fits.trace_avg : ∀ {A M : AC.Grid} (h : A.Fits M) (k : M.Ix) (F : A.Torus → Prop),
  AC.avg (h.tau k F) = AC.avg fun t => AC.bit (F t)
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L39–45](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L39-L45)

~~~~text
这是因为 $m_p,n_p$ 分别与 $s_p,t_p$ 互素，且从环境的 $\ell$-坐标到该商的所有 lift 等重。令 $N_p(x)$ 为这些点中满足 $F_p$ 的个数，则
$$
\tau_p(x)=\frac{N_p(x)}{s_pt_p},\qquad
\mathbb E_\mu\tau_p=\omega_p,\qquad
\|\tau_p\|_\infty\le\frac1{L_p},\quad L_p=\max(s_p,t_p).
\tag{1}
$$
~~~~

等价。左侧为完整环境均匀平均，trace 只读旧坐标，右侧为原始环面的实际目标密度。无需行列约束。

实例见 `AC.Lines.linesMoment`。

## F3 · `AC.Grid.pair_identity`

[`A303656lean/Trace.lean` L132](A303656lean/Trace.lean#L132)

```lean
theorem pair_identity (ha : A.Fits M) (hb : B.Fits M) (k : M.Ix)
    (F : A.Torus → Prop) (F' : B.Torus → Prop) :
    avg (fun x => ha.tau k F x * hb.tau k F' x) =
      (1 / ((A.shared B k.val).size : ℝ)) * ∑ u, bMean (A.shared_left B k.val).proj F u *
        bMean (A.shared_right B k.val).proj F' u ∧
    avg (fun x => ha.tau k F x * hb.tau k F' x) =
      ((A.shared B k.val).size : ℝ) / ((A.size : ℝ) * B.size) *
        ∑ u, (hits (A.shared_left B k.val).proj F u : ℝ) *
          hits (A.shared_right B k.val).proj F' u
```

```text
@AC.Grid.pair_identity : ∀ {A B M : AC.Grid} (ha : A.Fits M) (hb : B.Fits M) (k : M.Ix) (F : A.Torus → Prop)
  (F' : B.Torus → Prop),
  (AC.avg fun x => ha.tau k F x * hb.tau k F' x) =
      1 / ↑(A.shared B ↑k).size * ∑ u, AC.bMean (⇑⋯.proj) F u * AC.bMean (⇑⋯.proj) F' u ∧
    (AC.avg fun x => ha.tau k F x * hb.tau k F' x) =
      ↑(A.shared B ↑k).size / (↑A.size * ↑B.size) * ∑ u, ↑(AC.hits (⇑⋯.proj) F u) * ↑(AC.hits (⇑⋯.proj) F' u)
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L109–123](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L109-L123)

~~~~text
## 5. 可计算的 pair 上界

**PROVED（共同低位的精确条件化）**　对同轮 $p\ne q$ 设
$$
d_3=\gcd(m_p,m_q),\quad d_5=\gcd(n_p,n_q),\quad D=d_3d_5,\qquad
H_{p|d}=\max(h_p/d_3,g_p/d_5).
$$
给定共同的 $u=(a\bmod d_3,b\bmod d_5)$，令 $K_p(u)$ 为原始 $h_p\times g_p$ 环面上属于 $F_p$ 且投影为 $u$ 的点数。设 $b_p(u)=DK_p(u)/(h_pg_p)$。则
$$
\mathbb E_\mu[\tau_p\tau_q]=\frac1D\sum_u b_p(u)b_q(u)
=\frac{D}{h_pg_ph_qg_q}\sum_u K_p(u)K_q(u).
\tag{7}
$$

固定 $a\bmod d_3$ 后，每一对分别模 $m_p,m_q$ 的兼容 lift 唯一确定一个模其 lcm 的数。事实上，联立 $a=r_p+m_pj\equiv r_q\bmod m_q$，除以 $d_3$ 后 $m_p/d_3$ 在模 $m_q/d_3$ 可逆。这证明两套剩余低位给定共同部分后均匀且独立。第二指数同理，两条指数轴在 $\mu$ 下独立。两个 $\tau$ 的条件期望因而相乘。对单个 $p$，平均掉其余低位再平均新块，等于在 $u$ 的 $h_pg_p/D$ 个 lift 中计数 $F_p$ 的比例，正好为 $b_p(u)$。最后对均匀的 $u$ 求平均得 (7)。这一步仅在 Haar 测度下进行，(4) 已单独承担 distortion 的影响。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L36–40](../../../analysis/persistent/n-tail-20261213/TARGET.md#L36-L40)

~~~~text
对同轮不同 $p,q$ 定义（§5 (7)–(9)）
$$
 d_3=\gcd(m_p,m_q),\quad d_5=\gcd(n_p,n_q),\quad D=d_3d_5,\quad
 H_{p|d}=\max(h_p/d_3,g_p/d_5),\quad H_{q|d}=\max(h_q/d_3,g_q/d_5).
$$
~~~~

等价并稍强。shared 是两低位模数逐轴的 gcd，size 为 D，hits 为原环面中的 K，bMean = D·K/|原环面|。第二个等号也以左侧为起点。允许任意正模数、兼容的环境倍数和事件，甚至允许同一标签。AC.Grid.shared_lift 证明共同投影相等足以 lift，AC.two_samples 明确使用两个新点。

实例见 `AC.Lines.linesEquation`。

## F3 · `AC.Grid.pair_le`

[`A303656lean/Trace.lean` L152](A303656lean/Trace.lean#L152)

```lean
theorem pair_le (ha : A.Fits M) (hb : B.Fits M) (k : M.Ix)
    {F : A.Torus → Prop} {F' : B.Torus → Prop} (hf : Matching F) (hf' : Matching F')
    {w w' : ℝ} (hw : avg (fun x => bit (F x)) ≤ w)
    (hw' : avg (fun x => bit (F' x)) ≤ w') :
    avg (fun x => ha.tau k F x * hb.tau k F' x) ≤ A.C B k.val w w'
```

```text
@AC.Grid.pair_le : ∀ {A B M : AC.Grid} (ha : A.Fits M) (hb : B.Fits M) (k : M.Ix) {F : A.Torus → Prop}
  {F' : B.Torus → Prop},
  AC.Matching F →
    AC.Matching F' →
      ∀ {w w' : ℝ},
        (AC.avg fun x => AC.bit (F x)) ≤ w →
          (AC.avg fun x => AC.bit (F' x)) ≤ w' → (AC.avg fun x => ha.tau k F x * hb.tau k F' x) ≤ A.C B (↑k) w w'
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L125–130](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L125-L130)

~~~~text
若 $\bar w_p\ge w_p$，则 $b_p(u)\le D\bar w_p$。原环面每行、每列各至多一个点，因此 $K_p(u)\le\min(h_p/d_3,g_p/d_5)$，给出 $b_p(u)\le1/H_{p|d}$。用 $\mathbb E_u b_p=\omega_p\le\bar w_p$ 得
$$
C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\}
\ \ge\ \mathbb E_\mu[\tau_p\tau_q].
\tag{8}
$$
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L36–44](../../../analysis/persistent/n-tail-20261213/TARGET.md#L36-L44)

~~~~text
对同轮不同 $p,q$ 定义（§5 (7)–(9)）
$$
 d_3=\gcd(m_p,m_q),\quad d_5=\gcd(n_p,n_q),\quad D=d_3d_5,\quad
 H_{p|d}=\max(h_p/d_3,g_p/d_5),\quad H_{q|d}=\max(h_q/d_3,g_q/d_5).
$$
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
~~~~

等价的三项上界，且只要求 W 支配本次目标的密度。C 和 pairCap 依次取 D·W·W′、W/H_{q|d}、W′/H_{p|d} 的最小值。Matching 明列两条单射性质，AC.Grid.grid_hits_le 证明 K 的原环面界。F4 的 AC.IP.fibre_matching 已从实际纤维定义证明两条单射。

实例见 `AC.Lines.linesEquation`。

## F3 · `AC.second_le_phi`

[`A303656lean/Moment.lean` L68](A303656lean/Moment.lean#L68)

```lean
theorem second_le_phi (hb : Adapted B) (hd : Schedule δ) (S : Finset ι) (R : Finset I)
    (J : I → Finset ι) (τ : I → Point G → ℝ) (w : I → ℝ) (a : Point G → ℝ)
    (hs : ∀ p ∈ R, J p ⊆ S)
    (hdep : ∀ p ∈ R, DependsOn (τ p) (↑(J p) : Set ι))
    (hn : ∀ p ∈ R, ∀ x, 0 ≤ τ p x)
    (hw : ∀ p ∈ R, avg (τ p) ≤ w p)
    (ha : ∀ x, 0 ≤ a x) (hcover : ∀ x, a x ≤ ∑ p ∈ R, τ p x) :
    E B δ S (fun x => a x ^ 2) ≤ phi δ R J τ w
```

```text
@AC.second_le_phi : ∀ {I : Type u_1} [inst : DecidableEq I] {ι : Type u_2} [inst_1 : LinearOrder ι] [inst_2 : Fintype ι]
  {G : ι → Type u_3} [inst_3 : (i : ι) → Fintype (G i)] [inst_4 : ∀ (i : ι), Nonempty (G i)] {B : ι → AC.Point G → Prop}
  {δ : ι → ℝ},
  AC.Adapted B →
    AC.Schedule δ →
      ∀ (S : Finset ι) (R : Finset I) (J : I → Finset ι) (τ : I → AC.Point G → ℝ) (w : I → ℝ) (a : AC.Point G → ℝ),
        (∀ p ∈ R, J p ⊆ S) →
          (∀ p ∈ R, DependsOn (τ p) ↑(J p)) →
            (∀ p ∈ R, ∀ (x : AC.Point G), 0 ≤ τ p x) →
              (∀ p ∈ R, AC.avg (τ p) ≤ w p) →
                (∀ (x : AC.Point G), 0 ≤ a x) →
                  (∀ (x : AC.Point G), a x ≤ ∑ p ∈ R, τ p x) → (AC.E B δ S fun x => a x ^ 2) ≤ AC.phi δ R J τ w
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L92–103](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L92-L103)

~~~~text
**PROVED（含有序 pair 的判据）**　定义
$$
\Phi_k=\sum_{p\in R_k}I(J_p)\|\tau_p\|_\infty w_p+
\sum_{\substack{p,q\in R_k\\p\ne q}}I(J_p\cup J_q)\mathbb E_\mu[\tau_p\tau_q].
\tag{5}
$$
后一和是有序对。Haar 乘积是在同一低位状态处将两个**比例**相乘。原来两条 fibre 在同一个新点相交的概率是另一个量。点态并集界 $0\le\alpha_k\le\sum_{p\in R_k}\tau_p$，故平方展开只含非负项。对角线上
$$
\mathbb E_{P_{k-1}}\tau_p^2\le\|\tau_p\|_\infty\mathbb E_{P_{k-1}}\tau_p
\le\|\tau_p\|_\infty I(J_p)\omega_p\le\|\tau_p\|_\infty I(J_p)w_p.
$$
交叉项的乘积只依赖 $J_p\cup J_q$，用 (4) 即得 $\mathbb E_{P_{k-1}}\alpha_k^2\le\Phi_k$。共享坐标只乘一次，本轮新坐标也不付 inflation。代入 (3) 得
~~~~

对该步骤的加强。以可复用的逐项形式证明 (5) 对二阶矩的支配。w 可取任意均值上界，列明所有函数只读的坐标和逐点并集界。AC.frac_union 及 AC.subfamily_second 在实际块上提供这些前提。

实例见 `AC.Lines.linesMoment`。

## F3 · `AC.phi_le_psi`

[`A303656lean/Moment.lean` L119](A303656lean/Moment.lean#L119)

```lean
theorem phi_le_psi (hd : Schedule δ) (R : Finset I) (J : I → Finset ι)
    (τ : I → Point G → ℝ) (w W L : I → ℝ) (C : I → I → ℝ)
    (hn : ∀ p ∈ R, ∀ x, 0 ≤ τ p x)
    (hw : ∀ p ∈ R, 0 ≤ w p ∧ w p ≤ W p)
    (ht : ∀ p ∈ R, ∀ x, τ p x ≤ 1 / L p)
    (hc : ∀ p ∈ R, ∀ q ∈ R, q ≠ p → avg (fun x => τ p x * τ q x) ≤ C p q) :
    phi δ R J τ w ≤ psi δ R J W L C
```

```text
@AC.phi_le_psi : ∀ {I : Type u_1} [inst : DecidableEq I] {ι : Type u_2} [inst_1 : LinearOrder ι] [inst_2 : Fintype ι]
  {G : ι → Type u_3} [inst_3 : (i : ι) → Fintype (G i)] [inst_4 : ∀ (i : ι), Nonempty (G i)] {δ : ι → ℝ},
  AC.Schedule δ →
    ∀ (R : Finset I) (J : I → Finset ι) (τ : I → AC.Point G → ℝ) (w W L : I → ℝ) (C : I → I → ℝ),
      (∀ p ∈ R, ∀ (x : AC.Point G), 0 ≤ τ p x) →
        (∀ p ∈ R, 0 ≤ w p ∧ w p ≤ W p) →
          (∀ p ∈ R, ∀ (x : AC.Point G), τ p x ≤ 1 / L p) →
            (∀ p ∈ R, ∀ q ∈ R, q ≠ p → (AC.avg fun x => τ p x * τ q x) ≤ C p q) → AC.phi δ R J τ w ≤ AC.psi δ R J W L C
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L125–137](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L125-L137)

~~~~text
若 $\bar w_p\ge w_p$，则 $b_p(u)\le D\bar w_p$。原环面每行、每列各至多一个点，因此 $K_p(u)\le\min(h_p/d_3,g_p/d_5)$，给出 $b_p(u)\le1/H_{p|d}$。用 $\mathbb E_u b_p=\omega_p\le\bar w_p$ 得
$$
C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\}
\ \ge\ \mathbb E_\mu[\tau_p\tau_q].
\tag{8}
$$
当 $D=1$，精确值是 $\omega_p\omega_q$。对重叠周期，(8) 保留共同低位的代价。由 (1)、(5) 得
$$
\Psi_k=\sum_{p\in R_k}\frac{I(J_p)\bar w_p}{L_p}
+\sum_{\substack{p,q\in R_k\\p\ne q}}I(J_p\cup J_q) C_{pq}\ \ge\ \Phi_k .
\tag{9}
$$
原环面的行列计数给出 $w_p\le1/H_p$，因此 (9) 总有一个只用周期的版本。
~~~~

对该步骤的加强。(9) 的第二步。允许输入满足逐项不等式的任意上界。具体上界由 AC.Grid.pair_le 和 AC.Grid.Fits.trace_le 在下游无条件构造。

实例见 `AC.Lines.linesMoment`。

## F3 · `AC.subfamily_second`

[`A303656lean/Panel.lean` L98](A303656lean/Panel.lean#L98)

```lean
theorem subfamily_second {B : M.Ix → M.States → Prop} (hb : Adapted B)
    (hd : Schedule (onGrid M δ)) (hfit : ∀ p ∈ V, (A p).Fits M)
    (hf : ∀ p ∈ V, Matching (F p))
    (hw : ∀ p ∈ V, avg (fun x => bit (F p x)) ≤ W p) (k : M.Ix) :
    E B (onGrid M δ) (past k) (fun x => fracAt k (badSets M A V F k) x ^ 2) ≤
      Psi A V δ W k.val
```

```text
@AC.subfamily_second : ∀ {I : Type u_1} [inst : DecidableEq I] {A : I → AC.Grid} {V : Finset I} {M : AC.Grid}
  {δ : ℕ → ℝ} {F : (p : I) → (A p).Torus → Prop} {W : I → ℝ} {B : M.Ix → M.States → Prop},
  AC.Adapted B →
    AC.Schedule (AC.onGrid M δ) →
      (∀ p ∈ V, (A p).Fits M) →
        (∀ p ∈ V, AC.Matching (F p)) →
          (∀ p ∈ V, (AC.avg fun x => AC.bit (F p x)) ≤ W p) →
            ∀ (k : M.Ix),
              (AC.E B (AC.onGrid M δ) (AC.past k) fun x => AC.fracAt k (AC.badSets M A V F k) x ^ 2) ≤ AC.Psi A V δ W ↑k
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L131–137](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L131-L137)

~~~~text
当 $D=1$，精确值是 $\omega_p\omega_q$。对重叠周期，(8) 保留共同低位的代价。由 (1)、(5) 得
$$
\Psi_k=\sum_{p\in R_k}\frac{I(J_p)\bar w_p}{L_p}
+\sum_{\substack{p,q\in R_k\\p\ne q}}I(J_p\cup J_q) C_{pq}\ \ge\ \Phi_k .
\tag{9}
$$
原环面的行列计数给出 $w_p\le1/H_p$，因此 (9) 总有一个只用周期的版本。
~~~~

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L393–399](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L393-L399)

~~~~text
## 10. 控制未截断部分时可省去旧新 pair

**PROVED（同一 distorted measure 上的分组）**　把每轮的素数分为旧集 $O$ 与新集 $V$。令 $\alpha_{O,k},\alpha_{V,k}$ 分别为两子族在同一个低位状态上的覆盖比例。全轮的比例最多为两者之和。无论哪些低位 targets 已经揭示，(4) 和 (5) 都分别给出 $\mathbb E_{P_{k-1}}\alpha_{O,k}^2\le\Phi_{O,k}$、$\mathbb E_{P_{k-1}}\alpha_{V,k}^2\le\Phi_{V,k}$；两者均在**全体新旧先前 targets 共同决定的** $P_{k-1}$ 下成立。把每个子族自身的 (5) 或 (9) 的已认证上界除以 $4\delta_k(1-\delta_k)$ 后求和，记作 $B_O,B_V$。先逐轮对交叉项使用 Cauchy–Schwarz，再对轮索引使用同一不等式，得
$$
\sum_k\frac{\mathbb E_{P_{k-1}}\alpha_k^2}{4\delta_k(1-\delta_k)}
\le (\sqrt{B_O}+\sqrt{B_V})^2 .
\tag{12}
~~~~

对该步骤的加强。适用于任意满足前缀依赖的历史 B，故涵盖 §10 的全体新旧先前 targets 情形。B 与本轮取出的子族不要求相同。此处只证明逐轮子族上界，尚未使用跨组的 Cauchy–Schwarz。

实例见 `AC.Lines.linesMoment`。

## F3 · `AC.second_le_psi`

[`A303656lean/Panel.lean` L126](A303656lean/Panel.lean#L126)

```lean
theorem second_le_psi (hd : Schedule (onGrid M δ)) (hfit : ∀ p ∈ V, (A p).Fits M)
    (hf : ∀ p ∈ V, Matching (F p))
    (hw : ∀ p ∈ V, avg (fun x => bit (F p x)) ≤ W p) (k : M.Ix) :
    E (badSets M A V F) (onGrid M δ) (past k)
      (fun x => alpha (badSets M A V F) k x ^ 2) ≤ Psi A V δ W k.val
```

```text
@AC.second_le_psi : ∀ {I : Type u_1} [inst : DecidableEq I] {A : I → AC.Grid} {V : Finset I} {M : AC.Grid} {δ : ℕ → ℝ}
  {F : (p : I) → (A p).Torus → Prop} {W : I → ℝ},
  AC.Schedule (AC.onGrid M δ) →
    (∀ p ∈ V, (A p).Fits M) →
      (∀ p ∈ V, AC.Matching (F p)) →
        (∀ p ∈ V, (AC.avg fun x => AC.bit (F p x)) ≤ W p) →
          ∀ (k : M.Ix),
            (AC.E (AC.badSets M A V F) (AC.onGrid M δ) (AC.past k) fun x => AC.alpha (AC.badSets M A V F) k x ^ 2) ≤
              AC.Psi A V δ W ↑k
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L109–137](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L109-L137)

~~~~text
## 5. 可计算的 pair 上界

**PROVED（共同低位的精确条件化）**　对同轮 $p\ne q$ 设
$$
d_3=\gcd(m_p,m_q),\quad d_5=\gcd(n_p,n_q),\quad D=d_3d_5,\qquad
H_{p|d}=\max(h_p/d_3,g_p/d_5).
$$
给定共同的 $u=(a\bmod d_3,b\bmod d_5)$，令 $K_p(u)$ 为原始 $h_p\times g_p$ 环面上属于 $F_p$ 且投影为 $u$ 的点数。设 $b_p(u)=DK_p(u)/(h_pg_p)$。则
$$
\mathbb E_\mu[\tau_p\tau_q]=\frac1D\sum_u b_p(u)b_q(u)
=\frac{D}{h_pg_ph_qg_q}\sum_u K_p(u)K_q(u).
\tag{7}
$$

固定 $a\bmod d_3$ 后，每一对分别模 $m_p,m_q$ 的兼容 lift 唯一确定一个模其 lcm 的数。事实上，联立 $a=r_p+m_pj\equiv r_q\bmod m_q$，除以 $d_3$ 后 $m_p/d_3$ 在模 $m_q/d_3$ 可逆。这证明两套剩余低位给定共同部分后均匀且独立。第二指数同理，两条指数轴在 $\mu$ 下独立。两个 $\tau$ 的条件期望因而相乘。对单个 $p$，平均掉其余低位再平均新块，等于在 $u$ 的 $h_pg_p/D$ 个 lift 中计数 $F_p$ 的比例，正好为 $b_p(u)$。最后对均匀的 $u$ 求平均得 (7)。这一步仅在 Haar 测度下进行，(4) 已单独承担 distortion 的影响。

若 $\bar w_p\ge w_p$，则 $b_p(u)\le D\bar w_p$。原环面每行、每列各至多一个点，因此 $K_p(u)\le\min(h_p/d_3,g_p/d_5)$，给出 $b_p(u)\le1/H_{p|d}$。用 $\mathbb E_u b_p=\omega_p\le\bar w_p$ 得
$$
C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\}
\ \ge\ \mathbb E_\mu[\tau_p\tau_q].
\tag{8}
$$
当 $D=1$，精确值是 $\omega_p\omega_q$。对重叠周期，(8) 保留共同低位的代价。由 (1)、(5) 得
$$
\Psi_k=\sum_{p\in R_k}\frac{I(J_p)\bar w_p}{L_p}
+\sum_{\substack{p,q\in R_k\\p\ne q}}I(J_p\cup J_q) C_{pq}\ \ge\ \Phi_k .
\tag{9}
$$
原环面的行列计数给出 $w_p\le1/H_p$，因此 (9) 总有一个只用周期的版本。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L25–48](../../../analysis/persistent/n-tail-20261213/TARGET.md#L25-L48)

~~~~text
> 将 $p$ 分配给其支撑中最大素因子 $\ell=\ell_k$ 所在的轮 $R_k$。记 $J_p=\{j<k:\ell_j\mid h_pg_p\}$。

支撑即 $h_pg_p$ 的素因子集，$\ell=\operatorname{top}(p)$。同轮作 §2 式 (1) 分解
$$
 h_p=m_ps_p,\quad g_p=n_pt_p,\quad s_p=\ell^{v_\ell(h_p)},\quad t_p=\ell^{v_\ell(g_p)},\quad L_p=\max(s_p,t_p).
$$
给定 $x\in Q_{k-1}$，取其 $a_0\bmod m_p,b_0\bmod n_p$，实际新块 $(a_0+m_pi,b_0+n_pj)$ 取遍 $0\le i<s_p,0\le j<t_p$，解数 $N_p(x)$，$\tau_p(x)=N_p(x)/(s_pt_p)\le1/L_p$。轮并集在同一低位上的新块覆盖比例为 $\alpha_k$。§6 的 **schedule C** 及 §4 式 (4) 的 inflation 为
$$
 \delta_k=\begin{cases}1/4&\ell_k\le31,\\1/2&\ell_k>31,\end{cases}
 \qquad I(J)=\prod_{j\in J}(1-\delta_j)^{-1},\qquad I(\varnothing)=1 .
$$
对同轮不同 $p,q$ 定义（§5 (7)–(9)）
$$
 d_3=\gcd(m_p,m_q),\quad d_5=\gcd(n_p,n_q),\quad D=d_3d_5,\quad
 H_{p|d}=\max(h_p/d_3,g_p/d_5),\quad H_{q|d}=\max(h_q/d_3,g_q/d_5).
$$
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
$$
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
~~~~

式 (9) 与二阶矩上界的合成。A 是任意正周期对，F 是逐行逐列至多一点的真实集合。hfit 仅为两个轴的整除，hw 是实际密度上界。AC.Psi 取 top=k 的标签、低位素因子集合、L=max(s,t)、逐轴 gcd 和三项 C。用 R.erase p 实现有序异标签对，AC.psi_onGrid 保证共享坐标只计一次。取 W=1/H 即 TARGET 版本。比惰性素数情形更强，F4–F5 已验证该具体代入。

实例见 `AC.Lines.linesMoment`、`AC.Lines.linesEquation`。

## F3 · `AC.frac_union`

[`A303656lean/Moment.lean` L48](A303656lean/Moment.lean#L48)

```lean
theorem frac_union (k : ι) (R : Finset I) (F : I → Point G → Prop) (x : Point G) :
    fracAt k (hitUnion R F) x ≤ ∑ p ∈ R, fracAt k (F p) x
```

```text
@AC.frac_union : ∀ {I : Type u_1} {ι : Type u_2} [inst : LinearOrder ι] {G : ι → Type u_3}
  [inst_1 : (i : ι) → Fintype (G i)] (k : ι) (R : Finset I) (F : I → AC.Point G → Prop) (x : AC.Point G),
  AC.fracAt k (AC.hitUnion R F) x ≤ ∑ p ∈ R, AC.fracAt k (F p) x
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L92–103](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L92-L103)

~~~~text
**PROVED（含有序 pair 的判据）**　定义
$$
\Phi_k=\sum_{p\in R_k}I(J_p)\|\tau_p\|_\infty w_p+
\sum_{\substack{p,q\in R_k\\p\ne q}}I(J_p\cup J_q)\mathbb E_\mu[\tau_p\tau_q].
\tag{5}
$$
后一和是有序对。Haar 乘积是在同一低位状态处将两个**比例**相乘。原来两条 fibre 在同一个新点相交的概率是另一个量。点态并集界 $0\le\alpha_k\le\sum_{p\in R_k}\tau_p$，故平方展开只含非负项。对角线上
$$
\mathbb E_{P_{k-1}}\tau_p^2\le\|\tau_p\|_\infty\mathbb E_{P_{k-1}}\tau_p
\le\|\tau_p\|_\infty I(J_p)\omega_p\le\|\tau_p\|_\infty I(J_p)w_p.
$$
交叉项的乘积只依赖 $J_p\cup J_q$，用 (4) 即得 $\mathbb E_{P_{k-1}}\alpha_k^2\le\Phi_k$。共享坐标只乘一次，本轮新坐标也不付 inflation。代入 (3) 得
~~~~

与对应步骤等价。原文平方展开前的点态并集界。每一项都在同一个低位状态计算，新块取均匀平均。无需事件独立或互斥。

实例见 `AC.Lines.linesMoment`、`AC.Small.fractions`。

## F3 · `AC.one_sample`

[`A303656lean/Resampling.lean` L90](A303656lean/Resampling.lean#L90)

```lean
theorem one_sample (k : ι) (a : Point G →+ X) (p : X →+ U) (hs : Surjective p)
    (he : ∀ x y, AgreeOff k x y → p (a x) = p (a y))
    (hl : ∀ t, p t = 0 → ∃ y : G k, a (update (0 : Point G) k y) = t)
    (F : X → Prop) (x : Point G) :
    fracAt k (fun z => F (a z)) x = bMean p F (p (a x))
```

```text
@AC.one_sample : ∀ {ι : Type u_1} [inst : LinearOrder ι] {G : ι → Type u_2} {X : Type u_3} {U : Type u_4}
  [inst_1 : AddCommGroup X] [inst_2 : AddCommGroup U] [inst_3 : (i : ι) → AddCommGroup (G i)]
  [inst_4 : (i : ι) → Fintype (G i)] [inst_5 : Fintype X] [inst_6 : Fintype U] (k : ι) (a : AC.Point G →+ X)
  (p : X →+ U),
  Function.Surjective ⇑p →
    (∀ (x y : AC.Point G), AC.AgreeOff k x y → p (a x) = p (a y)) →
      (∀ (t : X), p t = 0 → ∃ y, a (Function.update 0 k y) = t) →
        ∀ (F : X → Prop) (x : AC.Point G), AC.fracAt k (fun z => F (a z)) x = AC.bMean (⇑p) F (p (a x))
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L35–45](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L35-L45)

~~~~text
给定低位 $x\in Q_{k-1}$，只需读取它给出的 $a_0\bmod m_p,b_0\bmod n_p$。新块在原环面上均匀走遍
$$
(a_0+m_pi,\ b_0+n_pj),\qquad 0\le i<s_p,\quad0\le j<t_p .
$$
这是因为 $m_p,n_p$ 分别与 $s_p,t_p$ 互素，且从环境的 $\ell$-坐标到该商的所有 lift 等重。令 $N_p(x)$ 为这些点中满足 $F_p$ 的个数，则
$$
\tau_p(x)=\frac{N_p(x)}{s_pt_p},\qquad
\mathbb E_\mu\tau_p=\omega_p,\qquad
\|\tau_p\|_\infty\le\frac1{L_p},\quad L_p=\max(s_p,t_p).
\tag{1}
$$
~~~~

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L116–123](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L116-L123)

~~~~text
给定共同的 $u=(a\bmod d_3,b\bmod d_5)$，令 $K_p(u)$ 为原始 $h_p\times g_p$ 环面上属于 $F_p$ 且投影为 $u$ 的点数。设 $b_p(u)=DK_p(u)/(h_pg_p)$。则
$$
\mathbb E_\mu[\tau_p\tau_q]=\frac1D\sum_u b_p(u)b_q(u)
=\frac{D}{h_pg_ph_qg_q}\sum_u K_p(u)K_q(u).
\tag{7}
$$

固定 $a\bmod d_3$ 后，每一对分别模 $m_p,m_q$ 的兼容 lift 唯一确定一个模其 lcm 的数。事实上，联立 $a=r_p+m_pj\equiv r_q\bmod m_q$，除以 $d_3$ 后 $m_p/d_3$ 在模 $m_q/d_3$ 可逆。这证明两套剩余低位给定共同部分后均匀且独立。第二指数同理，两条指数轴在 $\mu$ 下独立。两个 $\tau$ 的条件期望因而相乘。对单个 $p$，平均掉其余低位再平均新块，等于在 $u$ 的 $h_pg_p/D$ 个 lift 中计数 $F_p$ 的比例，正好为 $b_p(u)$。最后对均匀的 $u$ 求平均得 (7)。这一步仅在 Haar 测度下进行，(4) 已单独承担 distortion 的影响。
~~~~

对该步骤的加强。一般有限群版本。明确要求旧读数在新块更新下不变，且更新能遍历投影核。对实际 CRT 读数，Fits.trace_eq 用 Fits.replace 等证明这些条件。

实例见 `AC.Small.seven_trace`。

## F3 · `AC.two_samples`

[`A303656lean/Resampling.lean` L75](A303656lean/Resampling.lean#L75)

```lean
theorem two_samples (k : ι) (F F' : Point G → Prop) :
    avg (fun x => fracAt k F x * fracAt k F' x) =
      avg (fun z : Samples G k => bit (F (fresh G k true z)) * bit (F' (fresh G k false z)))
```

```text
@AC.two_samples : ∀ {ι : Type u_1} [inst : LinearOrder ι] {G : ι → Type u_2} [inst_1 : (i : ι) → AddCommGroup (G i)]
  [inst_2 : Fintype ι] [inst_3 : (i : ι) → Fintype (G i)] (k : ι) (F F' : AC.Point G → Prop),
  (AC.avg fun x => AC.fracAt k F x * AC.fracAt k F' x) =
    AC.avg fun z => AC.bit (F ((AC.fresh G k true) z)) * AC.bit (F' ((AC.fresh G k false) z))
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L95–103](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L95-L103)

~~~~text
\sum_{\substack{p,q\in R_k\\p\ne q}}I(J_p\cup J_q)\mathbb E_\mu[\tau_p\tau_q].
\tag{5}
$$
后一和是有序对。Haar 乘积是在同一低位状态处将两个**比例**相乘。原来两条 fibre 在同一个新点相交的概率是另一个量。点态并集界 $0\le\alpha_k\le\sum_{p\in R_k}\tau_p$，故平方展开只含非负项。对角线上
$$
\mathbb E_{P_{k-1}}\tau_p^2\le\|\tau_p\|_\infty\mathbb E_{P_{k-1}}\tau_p
\le\|\tau_p\|_\infty I(J_p)\omega_p\le\|\tau_p\|_\infty I(J_p)w_p.
$$
交叉项的乘积只依赖 $J_p\cup J_q$，用 (4) 即得 $\mathbb E_{P_{k-1}}\alpha_k^2\le\Phi_k$。共享坐标只乘一次，本轮新坐标也不付 inflation。代入 (3) 得
~~~~

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L116–123](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L116-L123)

~~~~text
给定共同的 $u=(a\bmod d_3,b\bmod d_5)$，令 $K_p(u)$ 为原始 $h_p\times g_p$ 环面上属于 $F_p$ 且投影为 $u$ 的点数。设 $b_p(u)=DK_p(u)/(h_pg_p)$。则
$$
\mathbb E_\mu[\tau_p\tau_q]=\frac1D\sum_u b_p(u)b_q(u)
=\frac{D}{h_pg_ph_qg_q}\sum_u K_p(u)K_q(u).
\tag{7}
$$

固定 $a\bmod d_3$ 后，每一对分别模 $m_p,m_q$ 的兼容 lift 唯一确定一个模其 lcm 的数。事实上，联立 $a=r_p+m_pj\equiv r_q\bmod m_q$，除以 $d_3$ 后 $m_p/d_3$ 在模 $m_q/d_3$ 可逆。这证明两套剩余低位给定共同部分后均匀且独立。第二指数同理，两条指数轴在 $\mu$ 下独立。两个 $\tau$ 的条件期望因而相乘。对单个 $p$，平均掉其余低位再平均新块，等于在 $u$ 的 $h_pg_p/D$ 个 lift 中计数 $F_p$ 的比例，正好为 $b_p(u)$。最后对均匀的 $u$ 求平均得 (7)。这一步仅在 Haar 测度下进行，(4) 已单独承担 distortion 的影响。
~~~~

与对应步骤等价。等价的两次抽样恒等式。在同一旧状态下给当前位置各取一个独立均匀值。两次覆盖比例的乘积通常与用同一新值的交集概率不同。

实例见 `AC.Lines.linesEquation`。

## F3 · `AC.Grid.Fits.replace`

[`A303656lean/Primary.lean` L118](A303656lean/Primary.lean#L118)

```lean
theorem Fits.replace (h : A.Fits M) {k : M.Ix} (x y : M.States)
    (he : (A.low_fits k.val).proj (h.read x) = (A.low_fits k.val).proj (h.read y)) :
    h.read (update x k (y k)) = h.read y
```

```text
@AC.Grid.Fits.replace : ∀ {A M : AC.Grid} (h : A.Fits M) {k : M.Ix} (x y : M.States),
  ⋯.proj (h.read x) = ⋯.proj (h.read y) → h.read (Function.update x k (y k)) = h.read y
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L30–45](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L30-L45)

~~~~text
对 $p\in R_k$ 分解
$$
h_p=m_ps_p,\quad g_p=n_pt_p,\qquad
s_p=\ell^{v_\ell(h_p)},\quad t_p=\ell^{v_\ell(g_p)} .
$$
给定低位 $x\in Q_{k-1}$，只需读取它给出的 $a_0\bmod m_p,b_0\bmod n_p$。新块在原环面上均匀走遍
$$
(a_0+m_pi,\ b_0+n_pj),\qquad 0\le i<s_p,\quad0\le j<t_p .
$$
这是因为 $m_p,n_p$ 分别与 $s_p,t_p$ 互素，且从环境的 $\ell$-坐标到该商的所有 lift 等重。令 $N_p(x)$ 为这些点中满足 $F_p$ 的个数，则
$$
\tau_p(x)=\frac{N_p(x)}{s_pt_p},\qquad
\mathbb E_\mu\tau_p=\omega_p,\qquad
\|\tau_p\|_\infty\le\frac1{L_p},\quad L_p=\max(s_p,t_p).
\tag{1}
$$
~~~~

与对应步骤等价。CRT 乘积上的逐点断言。若同一投影的低位相同，用后一状态的当前块替换前一状态的当前块，读数等于后一状态的全部读数。

实例见 `AC.Small.seven_trace`、`AC.Small.seven_lift`。

## F3 · `AC.Grid.Fits.trace_le`

[`A303656lean/Trace.lean` L44](A303656lean/Trace.lean#L44)

```lean
theorem Fits.trace_le (h : A.Fits M) (k : M.Ix) {F : A.Torus → Prop}
    (hf : Matching F) (x : M.States) :
    h.tau k F x ≤ 1 / ((A.primary k.val).H : ℝ)
```

```text
@AC.Grid.Fits.trace_le : ∀ {A M : AC.Grid} (h : A.Fits M) (k : M.Ix) {F : A.Torus → Prop},
  AC.Matching F → ∀ (x : M.States), h.tau k F x ≤ 1 / ↑(A.primary ↑k).H
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L39–46](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L39-L46)

~~~~text
这是因为 $m_p,n_p$ 分别与 $s_p,t_p$ 互素，且从环境的 $\ell$-坐标到该商的所有 lift 等重。令 $N_p(x)$ 为这些点中满足 $F_p$ 的个数，则
$$
\tau_p(x)=\frac{N_p(x)}{s_pt_p},\qquad
\mathbb E_\mu\tau_p=\omega_p,\qquad
\|\tau_p\|_\infty\le\frac1{L_p},\quad L_p=\max(s_p,t_p).
\tag{1}
$$
最后一式来自 $i\mapsto3^{c_1}9^{a_0+m_pi}$ 和 $j\mapsto5^{c_2}25^{b_0+n_pj}$ 分别单射。任给第一项，和方程对第二项至多有一解，交换两项同理。故 $N_p\le\min(s_p,t_p)$。此论证涵盖 $z_p=0$、单轴指数为零和不等深度。它允许 $s_p=t_p=M$ 时非空零目标含整条 $M$-点线。整个计数均在实际 slice 中进行。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L27–31](../../../analysis/persistent/n-tail-20261213/TARGET.md#L27-L31)

~~~~text
支撑即 $h_pg_p$ 的素因子集，$\ell=\operatorname{top}(p)$。同轮作 §2 式 (1) 分解
$$
 h_p=m_ps_p,\quad g_p=n_pt_p,\quad s_p=\ell^{v_\ell(h_p)},\quad t_p=\ell^{v_\ell(g_p)},\quad L_p=\max(s_p,t_p).
$$
给定 $x\in Q_{k-1}$，取其 $a_0\bmod m_p,b_0\bmod n_p$，实际新块 $(a_0+m_pi,b_0+n_pj)$ 取遍 $0\le i<s_p,0\le j<t_p$，解数 $N_p(x)$，$\tau_p(x)=N_p(x)/(s_pt_p)\le1/L_p$。轮并集在同一低位上的新块覆盖比例为 $\alpha_k$。§6 的 **schedule C** 及 §4 式 (4) 的 inflation 为
~~~~

对该步骤的加强。由原环面的行列单射性给出式 (1) 的逐点界。网格可以小于环境网格，且不要求两个轴的素数幂相等。

实例见 `AC.Small.seven_trace`。

## F3 · `AC.Grid.grid_hits_le`

[`A303656lean/Grid.lean` L177](A303656lean/Grid.lean#L177)

```lean
theorem grid_hits_le (h : d.Fits A) {F : A.Torus → Prop} (hf : Matching F) (u : d.Torus) :
    hits h.proj F u ≤ min (A.h / d.h) (A.g / d.g)
```

```text
@AC.Grid.grid_hits_le : ∀ {A d : AC.Grid} (h : d.Fits A) {F : A.Torus → Prop},
  AC.Matching F → ∀ (u : d.Torus), AC.hits (⇑h.proj) F u ≤ min (A.h / d.h) (A.g / d.g)
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L123–129](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L123-L129)

~~~~text
固定 $a\bmod d_3$ 后，每一对分别模 $m_p,m_q$ 的兼容 lift 唯一确定一个模其 lcm 的数。事实上，联立 $a=r_p+m_pj\equiv r_q\bmod m_q$，除以 $d_3$ 后 $m_p/d_3$ 在模 $m_q/d_3$ 可逆。这证明两套剩余低位给定共同部分后均匀且独立。第二指数同理，两条指数轴在 $\mu$ 下独立。两个 $\tau$ 的条件期望因而相乘。对单个 $p$，平均掉其余低位再平均新块，等于在 $u$ 的 $h_pg_p/D$ 个 lift 中计数 $F_p$ 的比例，正好为 $b_p(u)$。最后对均匀的 $u$ 求平均得 (7)。这一步仅在 Haar 测度下进行，(4) 已单独承担 distortion 的影响。

若 $\bar w_p\ge w_p$，则 $b_p(u)\le D\bar w_p$。原环面每行、每列各至多一个点，因此 $K_p(u)\le\min(h_p/d_3,g_p/d_5)$，给出 $b_p(u)\le1/H_{p|d}$。用 $\mathbb E_u b_p=\omega_p\le\bar w_p$ 得
$$
C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\}
\ \ge\ \mathbb E_\mu[\tau_p\tau_q].
\tag{8}
~~~~

与对应步骤等价。逐个共同低位 u 计算 K 的上界。除法在自然数中进行，由 d.Fits A 保证两轴均整除。

实例见 `AC.Small.seven_trace`、`AC.Lines.linesEquation`。

## F3 · `AC.Grid.shared_lift`

[`A303656lean/Trace.lean` L99](A303656lean/Trace.lean#L99)

```lean
theorem shared_lift (ha : A.Fits M) (hb : B.Fits M) (k : M.Ix) (s : A.Torus) (t : B.Torus)
    (he : (A.shared_left B k.val).proj s = (A.shared_right B k.val).proj t) :
    ∃ x y : M.States, AgreeOff k x y ∧ ha.read x = s ∧ hb.read y = t
```

```text
@AC.Grid.shared_lift : ∀ {A B M : AC.Grid} (ha : A.Fits M) (hb : B.Fits M) (k : M.Ix) (s : A.Torus) (t : B.Torus),
  ⋯.proj s = ⋯.proj t → ∃ x y, AC.AgreeOff k x y ∧ ha.read x = s ∧ hb.read y = t
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L111–123](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L111-L123)

~~~~text
**PROVED（共同低位的精确条件化）**　对同轮 $p\ne q$ 设
$$
d_3=\gcd(m_p,m_q),\quad d_5=\gcd(n_p,n_q),\quad D=d_3d_5,\qquad
H_{p|d}=\max(h_p/d_3,g_p/d_5).
$$
给定共同的 $u=(a\bmod d_3,b\bmod d_5)$，令 $K_p(u)$ 为原始 $h_p\times g_p$ 环面上属于 $F_p$ 且投影为 $u$ 的点数。设 $b_p(u)=DK_p(u)/(h_pg_p)$。则
$$
\mathbb E_\mu[\tau_p\tau_q]=\frac1D\sum_u b_p(u)b_q(u)
=\frac{D}{h_pg_ph_qg_q}\sum_u K_p(u)K_q(u).
\tag{7}
$$

固定 $a\bmod d_3$ 后，每一对分别模 $m_p,m_q$ 的兼容 lift 唯一确定一个模其 lcm 的数。事实上，联立 $a=r_p+m_pj\equiv r_q\bmod m_q$，除以 $d_3$ 后 $m_p/d_3$ 在模 $m_q/d_3$ 可逆。这证明两套剩余低位给定共同部分后均匀且独立。第二指数同理，两条指数轴在 $\mu$ 下独立。两个 $\tau$ 的条件期望因而相乘。对单个 $p$，平均掉其余低位再平均新块，等于在 $u$ 的 $h_pg_p/D$ 个 lift 中计数 $F_p$ 的比例，正好为 $b_p(u)$。最后对均匀的 $u$ 求平均得 (7)。这一步仅在 Haar 测度下进行，(4) 已单独承担 distortion 的影响。
~~~~

与对应步骤等价。原文 CRT 兼容性引理。给定在共同低位投影相等的两个原环面点，构造两份只在当前块可能不同的完整环境状态。均匀性另由商群平均证明。

实例见 `AC.Lines.linesEquation`。

## F3 · `AC.psi_onGrid`

[`A303656lean/Panel.lean` L80](A303656lean/Panel.lean#L80)

```lean
theorem psi_onGrid (hfit : ∀ p ∈ V, (A p).Fits M) (δ : ℕ → ℝ) (W : I → ℝ)
    (k : M.Ix) :
    psi (onGrid M δ) (roundAt A V k.val) (fun p => M.coords (A p) k) W
      (fun p => ((A p).primary k.val).H)
      (fun p q => (A p).C (A q) k.val (W p) (W q)) = Psi A V δ W k.val
```

```text
@AC.psi_onGrid : ∀ {I : Type u_1} [inst : DecidableEq I] {A : I → AC.Grid} {V : Finset I} {M : AC.Grid},
  (∀ p ∈ V, (A p).Fits M) →
    ∀ (δ : ℕ → ℝ) (W : I → ℝ) (k : M.Ix),
      (AC.psi (AC.onGrid M δ) (AC.roundAt A V ↑k) (fun p => M.coords (A p) k) W (fun p => ↑((A p).primary ↑k).H)
          fun p q => (A p).C (A q) (↑k) (W p) (W q)) =
        AC.Psi A V δ W ↑k
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L131–137](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L131-L137)

~~~~text
当 $D=1$，精确值是 $\omega_p\omega_q$。对重叠周期，(8) 保留共同低位的代价。由 (1)、(5) 得
$$
\Psi_k=\sum_{p\in R_k}\frac{I(J_p)\bar w_p}{L_p}
+\sum_{\substack{p,q\in R_k\\p\ne q}}I(J_p\cup J_q) C_{pq}\ \ge\ \Phi_k .
\tag{9}
$$
原环面的行列计数给出 $w_p\le1/H_p$，因此 (9) 总有一个只用周期的版本。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L36–49](../../../analysis/persistent/n-tail-20261213/TARGET.md#L36-L49)

~~~~text
对同轮不同 $p,q$ 定义（§5 (7)–(9)）
$$
 d_3=\gcd(m_p,m_q),\quad d_5=\gcd(n_p,n_q),\quad D=d_3d_5,\quad
 H_{p|d}=\max(h_p/d_3,g_p/d_5),\quad H_{q|d}=\max(h_q/d_3,g_q/d_5).
$$
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
$$
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
~~~~

等价。将有限子类型中的轮索引换为其素数标号，inflation 乘积、支撑并集和 κ 之外的 Ψ 各项不变。

实例见 `AC.Lines.linesMoment`、`AC.Small.both_criterion`。

## F4 · `AC.IP.v2`

[`A303656lean/Inert.lean` L53](A303656lean/Inert.lean#L53)

```lean
theorem v2 : (p.val - 1).factorization 2 = 1
```

```text
AC.IP.v2 : ∀ (p : AC.IP), (↑p - 1).factorization 2 = 1
```

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L73–73](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L73-L73)

~~~~text
- **Inert prime:** a prime `p > 3` with `p ≡ 3 (mod 4)`; then `v₂(p − 1) = 1`.
~~~~

等价。Inert 是原文三个条件的合取，IP 是满足条件的自然数子类型，v₂ 直接用 Nat.factorization。

实例见 `AC.Small.inertExamples`。

## F4 · `AC.IP.periods`

[`A303656lean/Inert.lean` L113](A303656lean/Inert.lean#L113)

```lean
theorem periods :
    p.h = ordCompl[2] (orderOf (3 : ZMod p.val)) ∧
    p.g = ordCompl[2] (orderOf (5 : ZMod p.val)) ∧
    Odd p.h ∧ Odd p.g ∧ p.h ∣ (p.val - 1) / 2 ∧ p.g ∣ (p.val - 1) / 2
```

```text
AC.IP.periods : ∀ (p : AC.IP),
  p.h = orderOf 3 / 2 ^ (orderOf 3).factorization 2 ∧
    p.g = orderOf 5 / 2 ^ (orderOf 5).factorization 2 ∧ Odd p.h ∧ Odd p.g ∧ p.h ∣ (↑p - 1) / 2 ∧ p.g ∣ (↑p - 1) / 2
```

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L73–76](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L73-L76)

~~~~text
- **Inert prime:** a prime `p > 3` with `p ≡ 3 (mod 4)`; then `v₂(p − 1) = 1`.
- `h3(p) = ord_p 9 = oddpart(ord_p 3)` and `h5(p) = ord_p 25 = oddpart(ord_p 5)`.
  Both are **odd** and both divide `(p − 1)/2`. Put `H_p = max(h3, h5)`.
  `supp(p)` is the set of primes dividing `h3(p)·h5(p)`; all of them are odd.
~~~~

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L15–17](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L15-L17)

~~~~text
**PROVED（乘积表示）**　本文的统一条件为「固定 $c\in\{0,1\}^2$，$T$ 为有限个互异的素数 $p>3,\ p\equiv3\bmod4$，每个 $z_p\in\mathbb F_p$ 在所有行和低位状态中固定，按素数递增揭示完整 prime-primary 坐标，$0<\delta_k\le1/2$。」空 $T$ 的空并集有避点，以下取非空 $T$。

记 $h_p=\operatorname{ord}_p9,\ g_p=\operatorname{ord}_p25,\ H_p=\max(h_p,g_p)$，两周期均整除奇数 $(p-1)/2$。事实上，乘以非零域元素会置换全部非零剩余类，将它们相乘即得该元素的 $(p-1)$ 次幂为 1，再分别取底 3 和 5 即可。设 $N_3=\operatorname{lcm}_{p\in T}h_p,\ N_5=\operatorname{lcm}_{p\in T}g_p$。取 $\ell_1<\cdots<\ell_n$ 为 $N_3N_5$ 的不同素因子，写
~~~~

等价。周期逐字定义为 ZMod 上的 orderOf，奇数部分采用 ordCompl[2]。先在非零元素构成的有限群用群阶，再用平方的阶及 v₂(p−1)=1。

实例见 `AC.Small.inertExamples`。

## F4 · `AC.IP.support_nonempty`

[`A303656lean/Inert.lean` L134](A303656lean/Inert.lean#L134)

```lean
theorem support_nonempty : p.grid.primes.Nonempty
```

```text
AC.IP.support_nonempty : ∀ (p : AC.IP), p.grid.primes.Nonempty
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L25–28](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L25-L28)

~~~~text
F_p=\{(a,b):3^{c_1}9^a+5^{c_2}25^b=z_p\bmod p\},\quad
\omega_p=\mu(F_p),\qquad w_p=w_p^c=\max_{v\in\mathbb F_p}\mu(F_p^c(v)).
$$
权重在原 $h_p\times g_p$ 环面和在 $G$ 中相同，因为每个原点的 lift 数相等。支撑非空，因为 $h_p=1$ 将要求 $p\mid8$。将 $p$ 分配给其支撑中最大素因子 $\ell=\ell_k$ 所在的轮 $R_k$。记 $J_p=\{j<k:\ell_j\mid h_pg_p\}$。整块揭示保留 dossier §4 的 $\operatorname{top}(p)$ 分组，也使每次计算都对应一个真实完整的 slice。
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L73–76](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L73-L76)

~~~~text
- **Inert prime:** a prime `p > 3` with `p ≡ 3 (mod 4)`; then `v₂(p − 1) = 1`.
- `h3(p) = ord_p 9 = oddpart(ord_p 3)` and `h5(p) = ord_p 25 = oddpart(ord_p 5)`.
  Both are **odd** and both divide `(p − 1)/2`. Put `H_p = max(h3, h5)`.
  `supp(p)` is the set of primes dividing `h3(p)·h5(p)`; all of them are odd.
~~~~

等价。支撑定义为周期乘积的不同素因子集，证明 h=1 会给出 p∣2。support_odd 另证每个支撑素数为奇数。

实例见 `AC.Small.inertExamples`。

## F4 · `AC.value_exp`

[`A303656lean/Inert.lean` L25](A303656lean/Inert.lean#L25)

```lean
theorem value_exp (n : ℕ) (c : Parity) (a b : ℕ) :
    value n c a b = 3 ^ (c.1.val + 2 * a) + 5 ^ (c.2.val + 2 * b)
```

```text
AC.value_exp : ∀ (n : ℕ) (c : AC.Parity) (a b : ℕ), AC.value n c a b = 3 ^ (↑c.1 + 2 * a) + 5 ^ (↑c.2 + 2 * b)
```

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L77–81](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L77-L81)

~~~~text
- **Parity class** `c = (c1, c2) ∈ {0,1}²`: the exponents are `α = c1 + 2a` and
  `β = c2 + 2b`.
- **Fibre:** `F_p^c(z) = {(a, b) ∈ Z/h3 × Z/h5 : 3^{c1}·9^a + 5^{c2}·25^b ≡ z (mod p)}`,
  read as a periodic subset of `Z²` (or of `Ẑ²`). For fixed `p` and `c`, the
  fibres over `z ∈ F_p` partition the class.
~~~~

更强。对每个自然数模数以及两非负坐标成立。在惰性素数上专门给出 parity class 的指数等式。

实例见 `AC.Small.inertExamples`。

## F4 · `AC.IP.fibre_nat`

[`A303656lean/Fibre.lean` L38](A303656lean/Fibre.lean#L38)

```lean
theorem fibre_nat (a b : ℕ) :
    p.fibre c z (a, b) ↔ value p.val c a b = z
```

```text
AC.IP.fibre_nat : ∀ (p : AC.IP) (c : AC.Parity) (z : ZMod ↑p) (a b : ℕ), p.fibre c z (↑a, ↑b) ↔ AC.value (↑p) c a b = z
```

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L77–81](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L77-L81)

~~~~text
- **Parity class** `c = (c1, c2) ∈ {0,1}²`: the exponents are `α = c1 + 2a` and
  `β = c2 + 2b`.
- **Fibre:** `F_p^c(z) = {(a, b) ∈ Z/h3 × Z/h5 : 3^{c1}·9^a + 5^{c2}·25^b ≡ z (mod p)}`,
  read as a periodic subset of `Z²` (or of `Ẑ²`). For fixed `p` and `c`, the
  fibres over `z ∈ F_p` partition the class.
~~~~

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L24–26](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L24-L26)

~~~~text
$$
F_p=\{(a,b):3^{c_1}9^a+5^{c_2}25^b=z_p\bmod p\},\quad
\omega_p=\mu(F_p),\qquad w_p=w_p^c=\max_{v\in\mathbb F_p}\mu(F_p^c(v)).
~~~~

等价。fibre 是 ZMod h × ZMod g 上的谓词，fibre_nat 证明从任意自然数代表取模后所得的值不变。每个环面点都有自然数代表。

实例见 `AC.Small.seven_line`。

## F4 · `AC.IP.partition`

[`A303656lean/Fibre.lean` L35](A303656lean/Fibre.lean#L35)

```lean
theorem partition (x : p.grid.Torus) : ∃! y, p.fibre c y x
```

```text
AC.IP.partition : ∀ (p : AC.IP) (c : AC.Parity) (x : p.grid.Torus), ∃! y, p.fibre c y x
```

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L79–81](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L79-L81)

~~~~text
- **Fibre:** `F_p^c(z) = {(a, b) ∈ Z/h3 × Z/h5 : 3^{c1}·9^a + 5^{c2}·25^b ≡ z (mod p)}`,
  read as a periodic subset of `Z²` (or of `Ẑ²`). For fixed `p` and `c`, the
  fibres over `z ∈ F_p` partition the class.
~~~~

等价。给定一对周期坐标，存在唯一的域元素 z 使其属于对应纤维。

实例见 `AC.Small.seven_line`。

## F4 · `AC.IP.row_formula`

[`A303656lean/Fibre.lean` L46](A303656lean/Fibre.lean#L46)

```lean
theorem row_formula (a : ZMod p.grid.h) (b : ZMod p.grid.g) :
    p.fibre c z (a,b) ↔
      (25 : ZMod p.val) ^ b.val = (z - 3 ^ c.1.val * 9 ^ a.val) / 5 ^ c.2.val
```

```text
AC.IP.row_formula : ∀ (p : AC.IP) (c : AC.Parity) (z : ZMod ↑p) (a : ZMod p.grid.h) (b : ZMod p.grid.g),
  p.fibre c z (a, b) ↔ 25 ^ b.val = (z - 3 ^ ↑c.1 * 9 ^ a.val) / 5 ^ ↑c.2
```

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L83–86](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L83-L86)

~~~~text
- **Row structure.** In row `a`, the fibre is either empty or exactly one
  residue class `b ≡ β_p(a) (mod h5(p))`, where
  `25^{β_p(a)} ≡ (z − 3^{c1}9^a)/5^{c2}`. Symmetrically, each column holds at
  most one class mod `h3(p)`.
~~~~

等价。分母 5^c₂ 在惰性素域中非零，直接在 ZMod p 上表述商。

实例见 `AC.Small.seven_line`。

## F4 · `AC.IP.fibre_matching`

[`A303656lean/Fibre.lean` L64](A303656lean/Fibre.lean#L64)

```lean
theorem fibre_matching : Matching (p.fibre c z)
```

```text
AC.IP.fibre_matching : ∀ (p : AC.IP) (c : AC.Parity) (z : ZMod ↑p), AC.Matching (p.fibre c z)
```

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L83–86](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L83-L86)

~~~~text
- **Row structure.** In row `a`, the fibre is either empty or exactly one
  residue class `b ≡ β_p(a) (mod h5(p))`, where
  `25^{β_p(a)} ≡ (z − 3^{c1}9^a)/5^{c2}`. Symmetrically, each column holds at
  most one class mod `h3(p)`.
~~~~

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L46–46](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L46-L46)

~~~~text
最后一式来自 $i\mapsto3^{c_1}9^{a_0+m_pi}$ 和 $j\mapsto5^{c_2}25^{b_0+n_pj}$ 分别单射。任给第一项，和方程对第二项至多有一解，交换两项同理。故 $N_p\le\min(s_p,t_p)$。此论证涵盖 $z_p=0$、单轴指数为零和不等深度。它允许 $s_p=t_p=M$ 时非空零目标含整条 $M$-点线。整个计数均在实际 slice 中进行。
~~~~

等价。Matching 的两个合取项分别要求在固定行、固定列上至多一解，包含零目标。

实例见 `AC.Small.seven_line`。

## F4 · `AC.IP.row_class`

[`A303656lean/Fibre.lean` L75](A303656lean/Fibre.lean#L75)

```lean
theorem row_class (a : ℕ) :
    (∀ b : ℕ, value p.val c a b ≠ z) ∨
    ∃ b₀ : ZMod p.grid.g, ∀ b : ℕ, value p.val c a b = z ↔ (b : ZMod p.grid.g) = b₀
```

```text
AC.IP.row_class : ∀ (p : AC.IP) (c : AC.Parity) (z : ZMod ↑p) (a : ℕ),
  (∀ (b : ℕ), AC.value (↑p) c a b ≠ z) ∨ ∃ b₀, ∀ (b : ℕ), AC.value (↑p) c a b = z ↔ ↑b = b₀
```

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L83–86](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L83-L86)

~~~~text
- **Row structure.** In row `a`, the fibre is either empty or exactly one
  residue class `b ≡ β_p(a) (mod h5(p))`, where
  `25^{β_p(a)} ≡ (z − 3^{c1}9^a)/5^{c2}`. Symmetrically, each column holds at
  most one class mod `h3(p)`.
~~~~

等价。完整周期上的行经取逆像给出自然数上的空行或单一同余类。每个同余类都有自然数代表，列的唯一性由 fibre_matching 的右半给出。

实例见 `AC.Small.seven_line`。

## F4 · `AC.IP.weight_eq`

[`A303656lean/Fibre.lean` L100](A303656lean/Fibre.lean#L100)

```lean
theorem weight_eq :
    p.weight c = (largest p.grid p.val c : ℝ) / (p.grid.size : ℝ)
```

```text
AC.IP.weight_eq : ∀ (p : AC.IP) (c : AC.Parity), p.weight c = ↑(AC.largest p.grid (↑p) c) / ↑p.grid.size
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L24–28](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L24-L28)

~~~~text
$$
F_p=\{(a,b):3^{c_1}9^a+5^{c_2}25^b=z_p\bmod p\},\quad
\omega_p=\mu(F_p),\qquad w_p=w_p^c=\max_{v\in\mathbb F_p}\mu(F_p^c(v)).
$$
权重在原 $h_p\times g_p$ 环面和在 $G$ 中相同，因为每个原点的 lift 数相等。支撑非空，因为 $h_p=1$ 将要求 $p\mid8$。将 $p$ 分配给其支撑中最大素因子 $\ell=\ell_k$ 所在的轮 $R_k$。记 $J_p=\{j<k:\ell_j\mid h_pg_p\}$。整块揭示保留 dossier §4 的 $\operatorname{top}(p)$ 分组，也使每次计算都对应一个真实完整的 slice。
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L82–82](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L82-L82)

~~~~text
- **Weight:** `w_p^c = max_z |F_p^c(z)| / (h3·h5) ≤ 1/H_p`.
~~~~

等价。左边是均匀测度对 z 的最大值，右边是可计算整数最大纤维基数除以原环面大小。

实例见 `AC.Small.seven_weight`。

## F4 · `AC.IP.weight_bound`

[`A303656lean/Fibre.lean` L112](A303656lean/Fibre.lean#L112)

```lean
theorem weight_bound : p.weight c ≤ 1 / (p.grid.H : ℝ)
```

```text
AC.IP.weight_bound : ∀ (p : AC.IP) (c : AC.Parity), p.weight c ≤ 1 / ↑p.grid.H
```

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L81–86](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L81-L86)

~~~~text
  fibres over `z ∈ F_p` partition the class.
- **Weight:** `w_p^c = max_z |F_p^c(z)| / (h3·h5) ≤ 1/H_p`.
- **Row structure.** In row `a`, the fibre is either empty or exactly one
  residue class `b ≡ β_p(a) (mod h5(p))`, where
  `25^{β_p(a)} ≡ (z − 3^{c1}9^a)/5^{c2}`. Symmetrically, each column holds at
  most one class mod `h3(p)`.
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L23–23](../../../analysis/persistent/n-tail-20261213/TARGET.md#L23-L23)

~~~~text
$\ell_1<\cdots<\ell_n$ 遍历 $N_3N_5$ 的不同素因子，$Q_0$ 单点。$F_p=\{(a,b):3^{c_1}9^a+5^{c_2}25^b=z_p\bmod p\}$。均匀概率 $\mu$ 下 $w_p^c=\max_{v\in\mathbb F_p}\mu(F_p^c(v))\le1/H_p$，来自完整环面逐行、逐列至多一解，含零目标。
~~~~

等价。H 按两周期最大值定义，分母转换为实数。使用行列两边计数，无对目标的排除假设。

实例见 `AC.Small.seven_weight`。

## F4 · `AC.IP.lifted_density`

[`A303656lean/Fibre.lean` L115](A303656lean/Fibre.lean#L115)

```lean
theorem lifted_density {M : Grid} (h : p.grid.Fits M) :
    avg (fun x => bit (h.event (p.fibre c z) x)) = p.omega c z
```

```text
AC.IP.lifted_density : ∀ (p : AC.IP) (c : AC.Parity) (z : ZMod ↑p) {M : AC.Grid} (h : p.grid.Fits M),
  (AC.avg fun x => AC.bit (h.event (p.fibre c z) x)) = p.omega c z
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L24–28](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L24-L28)

~~~~text
$$
F_p=\{(a,b):3^{c_1}9^a+5^{c_2}25^b=z_p\bmod p\},\quad
\omega_p=\mu(F_p),\qquad w_p=w_p^c=\max_{v\in\mathbb F_p}\mu(F_p^c(v)).
$$
权重在原 $h_p\times g_p$ 环面和在 $G$ 中相同，因为每个原点的 lift 数相等。支撑非空，因为 $h_p=1$ 将要求 $p\mid8$。将 $p$ 分配给其支撑中最大素因子 $\ell=\ell_k$ 所在的轮 $R_k$。记 $J_p=\{j<k:\ell_j\mid h_pg_p\}$。整块揭示保留 dossier §4 的 $\operatorname{top}(p)$ 分组，也使每次计算都对应一个真实完整的 slice。
~~~~

更强。对任意两轴分别被周期整除的正模数环境成立，也就适用于最小公倍数环境。

实例见 `AC.Small.seven_lift`。

## F4 · `AC.Grid.sliceCard_eq`

[`A303656lean/Slice.lean` L57](A303656lean/Slice.lean#L57)

```lean
theorem sliceCard_eq {A d B : Grid} (hd : d.Fits A)
    (eh : B.h * d.h = A.h) (eg : B.g * d.g = A.g)
    (u : d.Torus) (F : A.Torus → Prop) [DecidablePred F] :
    sliceCard A d B u F = hits hd.proj F u
```

```text
@AC.Grid.sliceCard_eq : ∀ {A d B : AC.Grid} (hd : d.Fits A),
  B.h * d.h = A.h →
    B.g * d.g = A.g →
      ∀ (u : d.Torus) (F : A.Torus → Prop) [inst : DecidablePred F], A.sliceCard d B u F = AC.hits (⇑hd.proj) F u
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L30–39](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L30-L39)

~~~~text
对 $p\in R_k$ 分解
$$
h_p=m_ps_p,\quad g_p=n_pt_p,\qquad
s_p=\ell^{v_\ell(h_p)},\quad t_p=\ell^{v_\ell(g_p)} .
$$
给定低位 $x\in Q_{k-1}$，只需读取它给出的 $a_0\bmod m_p,b_0\bmod n_p$。新块在原环面上均匀走遍
$$
(a_0+m_pi,\ b_0+n_pj),\qquad 0\le i<s_p,\quad0\le j<t_p .
$$
这是因为 $m_p,n_p$ 分别与 $s_p,t_p$ 互素，且从环境的 $\ell$-坐标到该商的所有 lift 等重。令 $N_p(x)$ 为这些点中满足 $F_p$ 的个数，则
~~~~

更强。只要求两条轴的模数各为相应低位模数与枚举长度的乘积，对任意谓词成立。slicePoint 按 a₀+mi、b₀+nj 逐点枚举，沿轴用商和余数证明双射。

实例见 `AC.Small.seven_trace`、`AC.Small.seven_count`。

## F4 · `AC.IP.count_bound`

[`A303656lean/Slice.lean` L100](A303656lean/Slice.lean#L100)

```lean
theorem count_bound (k : ℕ) (u : (p.grid.low k).Torus) :
    p.N c z k u ≤ min (p.grid.primary k).h (p.grid.primary k).g
```

```text
AC.IP.count_bound : ∀ (p : AC.IP) (c : AC.Parity) (z : ZMod ↑p) (k : ℕ) (u : (p.grid.low k).Torus),
  p.N c z k u ≤ min (p.grid.primary k).h (p.grid.primary k).g
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L30–46](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L30-L46)

~~~~text
对 $p\in R_k$ 分解
$$
h_p=m_ps_p,\quad g_p=n_pt_p,\qquad
s_p=\ell^{v_\ell(h_p)},\quad t_p=\ell^{v_\ell(g_p)} .
$$
给定低位 $x\in Q_{k-1}$，只需读取它给出的 $a_0\bmod m_p,b_0\bmod n_p$。新块在原环面上均匀走遍
$$
(a_0+m_pi,\ b_0+n_pj),\qquad 0\le i<s_p,\quad0\le j<t_p .
$$
这是因为 $m_p,n_p$ 分别与 $s_p,t_p$ 互素，且从环境的 $\ell$-坐标到该商的所有 lift 等重。令 $N_p(x)$ 为这些点中满足 $F_p$ 的个数，则
$$
\tau_p(x)=\frac{N_p(x)}{s_pt_p},\qquad
\mathbb E_\mu\tau_p=\omega_p,\qquad
\|\tau_p\|_\infty\le\frac1{L_p},\quad L_p=\max(s_p,t_p).
\tag{1}
$$
最后一式来自 $i\mapsto3^{c_1}9^{a_0+m_pi}$ 和 $j\mapsto5^{c_2}25^{b_0+n_pj}$ 分别单射。任给第一项，和方程对第二项至多有一解，交换两项同理。故 $N_p\le\min(s_p,t_p)$。此论证涵盖 $z_p=0$、单轴指数为零和不等深度。它允许 $s_p=t_p=M$ 时非空零目标含整条 $M$-点线。整个计数均在实际 slice 中进行。
~~~~

更强。N 就是以 Fin s × Fin t 枚举的 sliceCard。对任意 k 和低位余数成立，特别适用于 top 轮。

实例见 `AC.Small.seven_trace`、`AC.Small.seven_count`。

## F4 · `AC.IP.trace_one`

[`A303656lean/Slice.lean` L104](A303656lean/Slice.lean#L104)

```lean
theorem trace_one {M : Grid} (h : p.grid.Fits M) (k : M.Ix) :
    (∀ x, h.tau k (p.fibre c z) x =
        (p.N c z k.val ((p.grid.low_fits k.val).proj (h.read x)) : ℝ) /
          (p.grid.primary k.val).size) ∧
    avg (h.tau k (p.fibre c z)) = p.omega c z ∧
    (∀ x, h.tau k (p.fibre c z) x ≤ 1 / ((p.grid.primary k.val).H : ℝ))
```

```text
AC.IP.trace_one : ∀ (p : AC.IP) (c : AC.Parity) (z : ZMod ↑p) {M : AC.Grid} (h : p.grid.Fits M) (k : M.Ix),
  (∀ (x : M.States), h.tau k (p.fibre c z) x = ↑(p.N c z (↑k) (⋯.proj (h.read x))) / ↑(p.grid.primary ↑k).size) ∧
    AC.avg (h.tau k (p.fibre c z)) = p.omega c z ∧
      ∀ (x : M.States), h.tau k (p.fibre c z) x ≤ 1 / ↑(p.grid.primary ↑k).H
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L35–46](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L35-L46)

~~~~text
给定低位 $x\in Q_{k-1}$，只需读取它给出的 $a_0\bmod m_p,b_0\bmod n_p$。新块在原环面上均匀走遍
$$
(a_0+m_pi,\ b_0+n_pj),\qquad 0\le i<s_p,\quad0\le j<t_p .
$$
这是因为 $m_p,n_p$ 分别与 $s_p,t_p$ 互素，且从环境的 $\ell$-坐标到该商的所有 lift 等重。令 $N_p(x)$ 为这些点中满足 $F_p$ 的个数，则
$$
\tau_p(x)=\frac{N_p(x)}{s_pt_p},\qquad
\mathbb E_\mu\tau_p=\omega_p,\qquad
\|\tau_p\|_\infty\le\frac1{L_p},\quad L_p=\max(s_p,t_p).
\tag{1}
$$
最后一式来自 $i\mapsto3^{c_1}9^{a_0+m_pi}$ 和 $j\mapsto5^{c_2}25^{b_0+n_pj}$ 分别单射。任给第一项，和方程对第二项至多有一解，交换两项同理。故 $N_p\le\min(s_p,t_p)$。此论证涵盖 $z_p=0$、单轴指数为零和不等深度。它允许 $s_p=t_p=M$ 时非空零目标含整条 $M$-点线。整个计数均在实际 slice 中进行。
~~~~

更强。式 (1) 的逐点等式、Haar 平均和逐点上界合并成一个合取式，对任何容纳本周期的环境和任意实际轮成立。前缀用全空间的 lift 表示，在 top 轮由 Fits.trace_dep 保证只读低位。

实例见 `AC.Small.seven_trace`、`AC.Small.seven_count`。

## F5 · `AC.avoids_iff`

[`A303656lean/Criterion.lean` L54](A303656lean/Criterion.lean#L54)

```lean
theorem avoids_iff (c : Parity) (V : Panel) (z : Targets) :
    Avoids c V z ↔ ∃ a b : ℕ, ∀ p ∈ V, value p.val c a b ≠ z p
```

```text
AC.avoids_iff : ∀ (c : AC.Parity) (V : AC.Panel) (z : AC.Targets),
  AC.Avoids c V z ↔ ∃ a b, ∀ p ∈ V, AC.value (↑p) c a b ≠ z p
```

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L90–99](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L90-L99)

~~~~text
**ACP_c(T, z).** Fix a class `c`, a finite set `T` of distinct inert primes,
and targets `z = (z_p)_{p∈T}` with `z_p ∈ F_p`. Put `N3 = lcm h3(p)` and
`N5 = lcm h5(p)`. Is `⋃_{p∈T} F_p^c(z_p) = Z/N3 × Z/N5`?

**(N).** For every `c ∈ {0,1}²`, every `T` and every `z`, the answer is no.
Equivalently:

```
∀c ∀T ∀(z_p)_{p∈T} ∃(u, v) ∈ Z/N3 × Z/N5 ∀p ∈ T :  3^{c1}·9^u + 5^{c2}·25^v ≢ z_p (mod p).
```
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L105–108](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L105-L108)

~~~~text
Points to keep exact:

1. Each `z_p` is fixed once. It is the same in every lower fibre and every
   row, and the avoider `(u, v)` must work for all primes simultaneously.
~~~~

等价。左侧 Avoids 用 ZMod 的 lcm 环面，右侧是非负整数代表。Targets 取所有惰性素数上的依赖函数，extendTarget 以 0 延拓只在给定面板定义的目标，extendTarget_apply 证明面板内不变。

实例见 `AC.Small.both_criterion`。

## F5 · `AC.bill_eq`

[`A303656lean/Criterion.lean` L114](A303656lean/Criterion.lean#L114)

```lean
theorem bill_eq {M : Grid} {V : Panel} (h : (ambient V).Fits M) (δ : ℕ → ℝ) (W : IP → ℝ) :
    bill V δ W = ∑ k : M.Ix, κ (δ k.val) * Psi IP.grid V δ W k.val
```

```text
@AC.bill_eq : ∀ {M : AC.Grid} {V : AC.Panel},
  (AC.ambient V).Fits M → ∀ (δ : ℕ → ℝ) (W : AC.IP → ℝ), AC.bill V δ W = ∑ k, AC.κ (δ ↑k) * AC.Psi AC.IP.grid V δ W ↑k
```

[`analysis/persistent/n-tail-20261213/TARGET.md` L46–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L46-L54)

~~~~text
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

更强。同一个有限 V 的费用可以在任意包含各个周期的环境中对所有素因子求和。未占用的轮为零，所以既可只取 tops V，也可放进旧面板的环境。

实例见 `AC.Small.both_bill`、`AC.Small.both_history`。

## F5 · `AC.second_le_Phi`

[`A303656lean/Phi.lean` L18](A303656lean/Phi.lean#L18)

```lean
theorem second_le_Phi {M : Grid} {V : Panel} (hf : (ambient V).Fits M)
    (c : Parity) (z : Targets) {δ : ℕ → ℝ} (hd : Schedule (onGrid M δ))
    {B : M.Ix → M.States → Prop} (hb : Adapted B) (k : M.Ix) :
    E B (onGrid M δ) (past k) (fun x => alpha (rounds M c V z) k x ^ 2) ≤
      Phi M c V z δ k
```

```text
@AC.second_le_Phi : ∀ {M : AC.Grid} {V : AC.Panel},
  (AC.ambient V).Fits M →
    ∀ (c : AC.Parity) (z : AC.Targets) {δ : ℕ → ℝ},
      AC.Schedule (AC.onGrid M δ) →
        ∀ {B : M.Ix → M.States → Prop},
          AC.Adapted B →
            ∀ (k : M.Ix),
              (AC.E B (AC.onGrid M δ) (AC.past k) fun x => AC.alpha (AC.rounds M c V z) k x ^ 2) ≤ AC.Phi M c V z δ k
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L92–103](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L92-L103)

~~~~text
**PROVED（含有序 pair 的判据）**　定义
$$
\Phi_k=\sum_{p\in R_k}I(J_p)\|\tau_p\|_\infty w_p+
\sum_{\substack{p,q\in R_k\\p\ne q}}I(J_p\cup J_q)\mathbb E_\mu[\tau_p\tau_q].
\tag{5}
$$
后一和是有序对。Haar 乘积是在同一低位状态处将两个**比例**相乘。原来两条 fibre 在同一个新点相交的概率是另一个量。点态并集界 $0\le\alpha_k\le\sum_{p\in R_k}\tau_p$，故平方展开只含非负项。对角线上
$$
\mathbb E_{P_{k-1}}\tau_p^2\le\|\tau_p\|_\infty\mathbb E_{P_{k-1}}\tau_p
\le\|\tau_p\|_\infty I(J_p)\omega_p\le\|\tau_p\|_\infty I(J_p)w_p.
$$
交叉项的乘积只依赖 $J_p\cup J_q$，用 (4) 即得 $\mathbb E_{P_{k-1}}\alpha_k^2\le\Phi_k$。共享坐标只乘一次，本轮新坐标也不付 inflation。代入 (3) 得
~~~~

更强。Phi 用所有实际低位上的最大 trace 与同一低位下两比例的 Haar 乘积，权重取真正的 w。历史 B 可由任意更大适应族给出。

实例见 `AC.Small.both_history`。

## F5 · `AC.Phi_le_Psi`

[`A303656lean/Phi.lean` L35](A303656lean/Phi.lean#L35)

```lean
theorem Phi_le_Psi {M : Grid} {V : Panel} (hf : (ambient V).Fits M)
    (c : Parity) (z : Targets) {δ : ℕ → ℝ} (hd : Schedule (onGrid M δ))
    {W : IP → ℝ} (hw : ∀ p ∈ V, p.weight c ≤ W p) (k : M.Ix) :
    Phi M c V z δ k ≤ Psi IP.grid V δ W k.val
```

```text
@AC.Phi_le_Psi : ∀ {M : AC.Grid} {V : AC.Panel},
  (AC.ambient V).Fits M →
    ∀ (c : AC.Parity) (z : AC.Targets) {δ : ℕ → ℝ},
      AC.Schedule (AC.onGrid M δ) →
        ∀ {W : AC.IP → ℝ}, (∀ p ∈ V, p.weight c ≤ W p) → ∀ (k : M.Ix), AC.Phi M c V z δ k ≤ AC.Psi AC.IP.grid V δ W ↑k
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L125–137](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L125-L137)

~~~~text
若 $\bar w_p\ge w_p$，则 $b_p(u)\le D\bar w_p$。原环面每行、每列各至多一个点，因此 $K_p(u)\le\min(h_p/d_3,g_p/d_5)$，给出 $b_p(u)\le1/H_{p|d}$。用 $\mathbb E_u b_p=\omega_p\le\bar w_p$ 得
$$
C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\}
\ \ge\ \mathbb E_\mu[\tau_p\tau_q].
\tag{8}
$$
当 $D=1$，精确值是 $\omega_p\omega_q$。对重叠周期，(8) 保留共同低位的代价。由 (1)、(5) 得
$$
\Psi_k=\sum_{p\in R_k}\frac{I(J_p)\bar w_p}{L_p}
+\sum_{\substack{p,q\in R_k\\p\ne q}}I(J_p\cup J_q) C_{pq}\ \ge\ \Phi_k .
\tag{9}
$$
原环面的行列计数给出 $w_p\le1/H_p$，因此 (9) 总有一个只用周期的版本。
~~~~

等价。具体化到真实素数、固定 targets 及任意认证权重上界。支撑并集只付一次 inflation。

实例见 `AC.Small.both_phi`。

## F5 · `AC.dcrit_phi`

[`A303656lean/Phi.lean` L56](A303656lean/Phi.lean#L56)

```lean
theorem dcrit_phi (c : Parity) (V : Panel) (z : Targets) (δ : ℕ → ℝ)
    (hd : Schedule (onGrid (ambient V) δ))
    (h : (∑ k : (ambient V).Ix,
      Phi (ambient V) c V z δ k / (4 * δ k.val * (1 - δ k.val))) < 1) :
    Avoids c V z
```

```text
AC.dcrit_phi : ∀ (c : AC.Parity) (V : AC.Panel) (z : AC.Targets) (δ : ℕ → ℝ),
  AC.Schedule (AC.onGrid (AC.ambient V) δ) →
    ∑ k, AC.Phi (AC.ambient V) c V z δ k / (4 * δ ↑k * (1 - δ ↑k)) < 1 → AC.Avoids c V z
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L92–107](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L92-L107)

~~~~text
**PROVED（含有序 pair 的判据）**　定义
$$
\Phi_k=\sum_{p\in R_k}I(J_p)\|\tau_p\|_\infty w_p+
\sum_{\substack{p,q\in R_k\\p\ne q}}I(J_p\cup J_q)\mathbb E_\mu[\tau_p\tau_q].
\tag{5}
$$
后一和是有序对。Haar 乘积是在同一低位状态处将两个**比例**相乘。原来两条 fibre 在同一个新点相交的概率是另一个量。点态并集界 $0\le\alpha_k\le\sum_{p\in R_k}\tau_p$，故平方展开只含非负项。对角线上
$$
\mathbb E_{P_{k-1}}\tau_p^2\le\|\tau_p\|_\infty\mathbb E_{P_{k-1}}\tau_p
\le\|\tau_p\|_\infty I(J_p)\omega_p\le\|\tau_p\|_\infty I(J_p)w_p.
$$
交叉项的乘积只依赖 $J_p\cup J_q$，用 (4) 即得 $\mathbb E_{P_{k-1}}\alpha_k^2\le\Phi_k$。共享坐标只乘一次，本轮新坐标也不付 inflation。代入 (3) 得
$$
\boxed{\ \sum_{k=1}^n\frac{\Phi_k}{4\delta_k(1-\delta_k)}<1\quad\Longrightarrow\quad U\ne\varnothing.\ }
\tag{6}
$$
~~~~

等价。Phi 保存原版 (5) 的权重和精确 Haar 乘积，结论在原两轴 lcm 环面上给出同一避点。

实例见 `AC.Small.both_phi`。

## F5 · `AC.subpanel_bound`

[`A303656lean/Criterion.lean` L123](A303656lean/Criterion.lean#L123)

```lean
theorem subpanel_bound {M : Grid} {V : Panel} (h : (ambient V).Fits M)
    (c : Parity) (z : Targets) {δ : ℕ → ℝ} (hd : Schedule (onGrid M δ))
    {W : IP → ℝ} (hw : ∀ p ∈ V, p.weight c ≤ W p)
    {B : M.Ix → M.States → Prop} (hb : Adapted B) :
    (∑ k, E B (onGrid M δ) (past k) (fun x => alpha (rounds M c V z) k x ^ 2) /
      (4 * δ k.val * (1 - δ k.val))) ≤ bill V δ W
```

```text
@AC.subpanel_bound : ∀ {M : AC.Grid} {V : AC.Panel},
  (AC.ambient V).Fits M →
    ∀ (c : AC.Parity) (z : AC.Targets) {δ : ℕ → ℝ},
      AC.Schedule (AC.onGrid M δ) →
        ∀ {W : AC.IP → ℝ},
          (∀ p ∈ V, p.weight c ≤ W p) →
            ∀ {B : M.Ix → M.States → Prop},
              AC.Adapted B →
                ∑ k,
                    (AC.E B (AC.onGrid M δ) (AC.past k) fun x => AC.alpha (AC.rounds M c V z) k x ^ 2) /
                      (4 * δ ↑k * (1 - δ ↑k)) ≤
                  AC.bill V δ W
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L395–395](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L395-L395)

~~~~text
**PROVED（同一 distorted measure 上的分组）**　把每轮的素数分为旧集 $O$ 与新集 $V$。令 $\alpha_{O,k},\alpha_{V,k}$ 分别为两子族在同一个低位状态上的覆盖比例。全轮的比例最多为两者之和。无论哪些低位 targets 已经揭示，(4) 和 (5) 都分别给出 $\mathbb E_{P_{k-1}}\alpha_{O,k}^2\le\Phi_{O,k}$、$\mathbb E_{P_{k-1}}\alpha_{V,k}^2\le\Phi_{V,k}$；两者均在**全体新旧先前 targets 共同决定的** $P_{k-1}$ 下成立。把每个子族自身的 (5) 或 (9) 的已认证上界除以 $4\delta_k(1-\delta_k)$ 后求和，记作 $B_O,B_V$。先逐轮对交叉项使用 Cauchy–Schwarz，再对轮索引使用同一不等式，得
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L46–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L46-L54)

~~~~text
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

更强。按子面板自身的有序对和对角线计费。期望使用任意满足 Adapted 的全历史，环境只需容纳子面板。

实例见 `AC.Small.both_history`。

## F5 · `AC.dcrit`

[`A303656lean/Criterion.lean` L150](A303656lean/Criterion.lean#L150)

```lean
theorem dcrit (c : Parity) (V : Panel) (z : Targets) (δ : ℕ → ℝ)
    (hd : Schedule (onGrid (ambient V) δ)) (W : IP → ℝ)
    (hw : ∀ p ∈ V, p.weight c ≤ W p)
    (h : (∑ k : (ambient V).Ix, κ (δ k.val) * Psi IP.grid V δ W k.val) < 1) :
    ∃ x : (ambient V).Torus, ∀ p (hp : p ∈ V), ¬p.fibre c (z p) ((fits_ambient hp).proj x)
```

```text
AC.dcrit : ∀ (c : AC.Parity) (V : AC.Panel) (z : AC.Targets) (δ : ℕ → ℝ),
  AC.Schedule (AC.onGrid (AC.ambient V) δ) →
    ∀ (W : AC.IP → ℝ),
      (∀ p ∈ V, p.weight c ≤ W p) →
        ∑ k, AC.κ (δ ↑k) * AC.Psi AC.IP.grid V δ W ↑k < 1 → ∃ x, ∀ (p : AC.IP) (hp : p ∈ V), ¬p.fibre c (z p) (⋯.proj x)
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L15–21](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L15-L21)

~~~~text
**PROVED（乘积表示）**　本文的统一条件为「固定 $c\in\{0,1\}^2$，$T$ 为有限个互异的素数 $p>3,\ p\equiv3\bmod4$，每个 $z_p\in\mathbb F_p$ 在所有行和低位状态中固定，按素数递增揭示完整 prime-primary 坐标，$0<\delta_k\le1/2$。」空 $T$ 的空并集有避点，以下取非空 $T$。

记 $h_p=\operatorname{ord}_p9,\ g_p=\operatorname{ord}_p25,\ H_p=\max(h_p,g_p)$，两周期均整除奇数 $(p-1)/2$。事实上，乘以非零域元素会置换全部非零剩余类，将它们相乘即得该元素的 $(p-1)$ 次幂为 1，再分别取底 3 和 5 即可。设 $N_3=\operatorname{lcm}_{p\in T}h_p,\ N_5=\operatorname{lcm}_{p\in T}g_p$。取 $\ell_1<\cdots<\ell_n$ 为 $N_3N_5$ 的不同素因子，写
$$
G=\mathbb Z/N_3\times\mathbb Z/N_5=\prod_{k=1}^{n}G_k,\qquad
G_k=\mathbb Z/\ell_k^{v_{\ell_k}(N_3)}\times\mathbb Z/\ell_k^{v_{\ell_k}(N_5)},\qquad
Q_k=\prod_{j\le k}G_j .
~~~~

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L103–107](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L103-L107)

~~~~text
交叉项的乘积只依赖 $J_p\cup J_q$，用 (4) 即得 $\mathbb E_{P_{k-1}}\alpha_k^2\le\Phi_k$。共享坐标只乘一次，本轮新坐标也不付 inflation。代入 (3) 得
$$
\boxed{\ \sum_{k=1}^n\frac{\Phi_k}{4\delta_k(1-\delta_k)}<1\quad\Longrightarrow\quad U\ne\varnothing.\ }
\tag{6}
$$
~~~~

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L131–137](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L131-L137)

~~~~text
当 $D=1$，精确值是 $\omega_p\omega_q$。对重叠周期，(8) 保留共同低位的代价。由 (1)、(5) 得
$$
\Psi_k=\sum_{p\in R_k}\frac{I(J_p)\bar w_p}{L_p}
+\sum_{\substack{p,q\in R_k\\p\ne q}}I(J_p\cup J_q) C_{pq}\ \ge\ \Phi_k .
\tag{9}
$$
原环面的行列计数给出 $w_p\le1/H_p$，因此 (9) 总有一个只用周期的版本。
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L90–99](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L90-L99)

~~~~text
**ACP_c(T, z).** Fix a class `c`, a finite set `T` of distinct inert primes,
and targets `z = (z_p)_{p∈T}` with `z_p ∈ F_p`. Put `N3 = lcm h3(p)` and
`N5 = lcm h5(p)`. Is `⋃_{p∈T} F_p^c(z_p) = Z/N3 × Z/N5`?

**(N).** For every `c ∈ {0,1}²`, every `T` and every `z`, the answer is no.
Equivalently:

```
∀c ∀T ∀(z_p)_{p∈T} ∃(u, v) ∈ Z/N3 × Z/N5 ∀p ∈ T :  3^{c1}·9^u + 5^{c2}·25^v ≢ z_p (mod p).
```
~~~~

等价。δ 是自然数函数，只在 lcm 乘积的素因子处要求合法，每个有限 schedule 都可延拓。W 是显式的任意 w 上界。用升序素数子类型作轮索引。结论逐点展开 Avoids，空面板也成立。

实例见 `AC.Small.both_criterion`。

## F5 · `AC.dcrit_period`

[`A303656lean/Criterion.lean` L157](A303656lean/Criterion.lean#L157)

```lean
theorem dcrit_period (c : Parity) (V : Panel) (z : Targets) (δ : ℕ → ℝ)
    (hd : Schedule (onGrid (ambient V) δ))
    (h : (∑ k : (ambient V).Ix, κ (δ k.val) * Psi IP.grid V δ periodWeight k.val) < 1) :
    Avoids c V z
```

```text
AC.dcrit_period : ∀ (c : AC.Parity) (V : AC.Panel) (z : AC.Targets) (δ : ℕ → ℝ),
  AC.Schedule (AC.onGrid (AC.ambient V) δ) →
    ∑ k, AC.κ (δ ↑k) * AC.Psi AC.IP.grid V δ AC.periodWeight ↑k < 1 → AC.Avoids c V z
```

[`analysis/persistent/n-tail-20261213/TARGET.md` L41–49](../../../analysis/persistent/n-tail-20261213/TARGET.md#L41-L49)

~~~~text
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
$$
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
~~~~

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L131–137](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L131-L137)

~~~~text
当 $D=1$，精确值是 $\omega_p\omega_q$。对重叠周期，(8) 保留共同低位的代价。由 (1)、(5) 得
$$
\Psi_k=\sum_{p\in R_k}\frac{I(J_p)\bar w_p}{L_p}
+\sum_{\substack{p,q\in R_k\\p\ne q}}I(J_p\cup J_q) C_{pq}\ \ge\ \Phi_k .
\tag{9}
$$
原环面的行列计数给出 $w_p\le1/H_p$，因此 (9) 总有一个只用周期的版本。
~~~~

等价。取 W=1/H 后由 IP.weight_bound 解除权重前提，适用于任意合法 schedule。

实例见 `AC.Small.both_criterion`。

## F5 · `AC.finite_certificate`

[`A303656lean/ScheduleC.lean` L49](A303656lean/ScheduleC.lean#L49)

```lean
theorem finite_certificate (L : ℕ)
    (hc : tailBill (initial L) ≤ 892035 / 1000000)
    (c : Parity) (V : Panel) (hv : ∀ p ∈ V, p.val ≤ L) (z : Targets) :
    Avoids c V z
```

```text
AC.finite_certificate : ∀ (L : ℕ),
  AC.tailBill (AC.initial L) ≤ 892035 / 1000000 →
    ∀ (c : AC.Parity) (V : AC.Panel), (∀ p ∈ V, ↑p ≤ L) → ∀ (z : AC.Targets), AC.Avoids c V z
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L153–161](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L153-L161)

~~~~text
有限结论也覆盖样本的每个子集：将该子集上的固定 targets 任意延拓至整个样本，(6) 给出全样本环面上的一个共同避点，投回子集的周期环面仍然避开全部已给 targets。

严格有效上界指实际量小于等于所列数。每组 targets 的 $\Phi_k$ 均可能更小。计算中有理数比较和最终向上取整均发生在转为显示小数之前。仅模型列取最近小数。

**FINITE COMPUTATION（门槛落在哪里）**　C 在 $\ell>31$ 的费用上界依次为 $.028012,.037030,.037170,.036845$。四类最紧的 $10$，head 的费用约 $.662843$，而 dossier 的 head 一阶质量约 $1.250$。若把所有素数的权重都放宽为 $1/H_p$，则四类有同一个候选证书。A、B、C 的 $\sum\Psi_k$ 分别约为 $1.118197,0.676219,0.681552$，付费后上界向上取整分别为 $1.118197,0.901626,0.892035$。因此常数 $1/2$ 的 schedule 在粗权重下已经越过门槛；在实际小素数权重加入后，它对截断样本仍有余量。A 的粗上界越过 1 不能用来判断存在 covering。C 的粗权重费用的精确向上包络为
$$
\frac{26336861318087946002093}{29524500000000000000000}<\frac{892035}{10^6}<1 .
$$
这一项单独就足以认证整个有限样本，且复跑不需要计算任何 fibre 的 target 最大值。
~~~~

条件式更一般。L 可变，取 10^7 即得到论文的有限推论。0.892035 是显式上界前提，不在 Lean 中计算或断言大面板的数值。子集推广通过原共同避点的自然数代表投影实现。

实例见 `AC.Small.certificate7`。

## F5 · `AC.extension12`

[`A303656lean/Extension.lean` L46](A303656lean/Extension.lean#L46)

```lean
theorem extension12 (c : Parity) (z : Targets) (O V : Panel)
    (hd : Schedule (onGrid M δ)) {u v : ℝ}
    (ho : secondBill (rounds M c (O ∪ V) z) (onGrid M δ) (alpha (rounds M c O z)) ≤ u)
    (hn : secondBill (rounds M c (O ∪ V) z) (onGrid M δ) (alpha (rounds M c V z)) ≤ v) :
    secondBill (rounds M c (O ∪ V) z) (onGrid M δ) (alpha (rounds M c (O ∪ V) z)) ≤
      (√u + √v)^2
```

```text
@AC.extension12 : ∀ {M : AC.Grid} {δ : ℕ → ℝ} (c : AC.Parity) (z : AC.Targets) (O V : AC.Panel),
  AC.Schedule (AC.onGrid M δ) →
    ∀ {u v : ℝ},
      AC.secondBill (AC.rounds M c (O ∪ V) z) (AC.onGrid M δ) (AC.alpha (AC.rounds M c O z)) ≤ u →
        AC.secondBill (AC.rounds M c (O ∪ V) z) (AC.onGrid M δ) (AC.alpha (AC.rounds M c V z)) ≤ v →
          AC.secondBill (AC.rounds M c (O ∪ V) z) (AC.onGrid M δ) (AC.alpha (AC.rounds M c (O ∪ V) z)) ≤ (√u + √v) ^ 2
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L395–401](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L395-L401)

~~~~text
**PROVED（同一 distorted measure 上的分组）**　把每轮的素数分为旧集 $O$ 与新集 $V$。令 $\alpha_{O,k},\alpha_{V,k}$ 分别为两子族在同一个低位状态上的覆盖比例。全轮的比例最多为两者之和。无论哪些低位 targets 已经揭示，(4) 和 (5) 都分别给出 $\mathbb E_{P_{k-1}}\alpha_{O,k}^2\le\Phi_{O,k}$、$\mathbb E_{P_{k-1}}\alpha_{V,k}^2\le\Phi_{V,k}$；两者均在**全体新旧先前 targets 共同决定的** $P_{k-1}$ 下成立。把每个子族自身的 (5) 或 (9) 的已认证上界除以 $4\delta_k(1-\delta_k)$ 后求和，记作 $B_O,B_V$。先逐轮对交叉项使用 Cauchy–Schwarz，再对轮索引使用同一不等式，得
$$
\sum_k\frac{\mathbb E_{P_{k-1}}\alpha_k^2}{4\delta_k(1-\delta_k)}
\le (\sqrt{B_O}+\sqrt{B_V})^2 .
\tag{12}
$$
例如 C 的有限旧集按 §9.1 有 $B_O<0.64$。若能对只含 $p>10^7$ 的每个有限新集在同一 schedule 下证明 $B_V<0.04$，则右边 $<(0.8+0.2)^2=1$。该接口不需要估计旧新 pair。新集条件本身尚未证明。
~~~~

等价。secondBill 是按轮除以 4δ(1−δ) 后的二阶和。三处期望均由 rounds M c (O ∪ V) z 的同一历史产生。把轮和全样本合为一个有限索引后对带权向量应用 Cauchy–Schwarz，得到相同的界。

实例见 `AC.Small.demo12`。

## F5 · `AC.extension12_period`

[`A303656lean/Extension.lean` L54](A303656lean/Extension.lean#L54)

```lean
theorem extension12_period (c : Parity) (z : Targets) (h : (ambient (O ∪ V)).Fits M)
    (hd : Schedule (onGrid M δ)) :
    secondBill (rounds M c (O ∪ V) z) (onGrid M δ) (alpha (rounds M c (O ∪ V) z)) ≤
      (√(bill O δ periodWeight) + √(bill V δ periodWeight))^2
```

```text
@AC.extension12_period : ∀ {M : AC.Grid} {δ : ℕ → ℝ} {O V : AC.Panel} (c : AC.Parity) (z : AC.Targets),
  (AC.ambient (O ∪ V)).Fits M →
    AC.Schedule (AC.onGrid M δ) →
      AC.secondBill (AC.rounds M c (O ∪ V) z) (AC.onGrid M δ) (AC.alpha (AC.rounds M c (O ∪ V) z)) ≤
        (√(AC.bill O δ AC.periodWeight) + √(AC.bill V δ AC.periodWeight)) ^ 2
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L395–401](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L395-L401)

~~~~text
**PROVED（同一 distorted measure 上的分组）**　把每轮的素数分为旧集 $O$ 与新集 $V$。令 $\alpha_{O,k},\alpha_{V,k}$ 分别为两子族在同一个低位状态上的覆盖比例。全轮的比例最多为两者之和。无论哪些低位 targets 已经揭示，(4) 和 (5) 都分别给出 $\mathbb E_{P_{k-1}}\alpha_{O,k}^2\le\Phi_{O,k}$、$\mathbb E_{P_{k-1}}\alpha_{V,k}^2\le\Phi_{V,k}$；两者均在**全体新旧先前 targets 共同决定的** $P_{k-1}$ 下成立。把每个子族自身的 (5) 或 (9) 的已认证上界除以 $4\delta_k(1-\delta_k)$ 后求和，记作 $B_O,B_V$。先逐轮对交叉项使用 Cauchy–Schwarz，再对轮索引使用同一不等式，得
$$
\sum_k\frac{\mathbb E_{P_{k-1}}\alpha_k^2}{4\delta_k(1-\delta_k)}
\le (\sqrt{B_O}+\sqrt{B_V})^2 .
\tag{12}
$$
例如 C 的有限旧集按 §9.1 有 $B_O<0.64$。若能对只含 $p>10^7$ 的每个有限新集在同一 schedule 下证明 $B_V<0.04$，则右边 $<(0.8+0.2)^2=1$。该接口不需要估计旧新 pair。新集条件本身尚未证明。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L41–49](../../../analysis/persistent/n-tail-20261213/TARGET.md#L41-L49)

~~~~text
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
$$
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
~~~~

式 (12) 固定权重后的特例，适用范围较窄。两个输入取各自面板的 Ψ 费用，W=1/H。可在包含新旧两组的任意网格中使用。

实例见 `AC.Small.demo12`。

## F5 · `AC.pos_split`

[`A303656lean/Grouping.lean` L77](A303656lean/Grouping.lean#L77)

```lean
theorem pos_split {x a b d : ℝ} (h : x ≤ a + b) (l : ℝ) :
    max (x - d) 0 ≤ max (a - l*d) 0 + max (b - (1-l)*d) 0
```

```text
@AC.pos_split : ∀ {x a b d : ℝ}, x ≤ a + b → ∀ (l : ℝ), max (x - d) 0 ≤ max (a - l * d) 0 + max (b - (1 - l) * d) 0
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L407–413](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L407-L413)

~~~~text
(1) 及完整环面上 fibre 总点数的上界保证 $0\le\alpha_{O,k}\le A_k$。若旧集单独运行，$A_k\le\delta_k$ 的轮可在 (2) 中精确记零。更一般地，若有全轮的点态覆盖上界 $A_k$，核表给出每个子点的密度至多 $1/(1-\min(A_k,\delta_k))$，可在 (4) 中逐坐标替换原有因子。这个更细的因子随所控制的素数族改变。下述扩集证书始终使用与新 targets 无关的原始 $I$。加入未列举素数后，仍要处理该轮的新坏集。正确的联合估计可由
$$
(x+y-\delta)_+\le(x-\lambda\delta)_+
                  +(y-(1-\lambda)\delta)_+,\qquad 0<\lambda<1
\tag{13}
$$
得到。把新集的正部用二次包络处理。若 $K_O(\lambda)$ 是各轮 $\mathbb E_{P_{k-1}}[(\alpha_{O,k}-\lambda\delta_k)_+]/(1-\delta_k)$ 的**对任何先前新旧 targets 均有效**的总上界，则
~~~~

更强。先允许 x≤a+b，再分割正部。该代数不等式对任意实数 l 成立，二次包络另要求 l<1。

实例见 `AC.Small.demo14`。

## F5 · `AC.extension14`

[`A303656lean/Extension.lean` L74](A303656lean/Extension.lean#L74)

```lean
theorem extension14 (c : Parity) (z : Targets) (h : (ambient (O ∪ V)).Fits M)
    (hd : Schedule (onGrid M δ)) {l K v : ℝ} (hl : l < 1)
    (ho : oldCharge M c z O V δ l ≤ K)
    (hn : secondBill (rounds M c (O ∪ V) z) (onGrid M δ) (alpha (rounds M c V z)) ≤ v) :
    let B := rounds M c (O ∪ V) z
    ∑ k, mass B (onGrid M δ) (through k) (B k) ≤ K + v / (1-l)
```

```text
@AC.extension14 : ∀ {M : AC.Grid} {δ : ℕ → ℝ} {O V : AC.Panel} (c : AC.Parity) (z : AC.Targets),
  (AC.ambient (O ∪ V)).Fits M →
    AC.Schedule (AC.onGrid M δ) →
      ∀ {l K v : ℝ},
        l < 1 →
          AC.oldCharge M c z O V δ l ≤ K →
            AC.secondBill (AC.rounds M c (O ∪ V) z) (AC.onGrid M δ) (AC.alpha (AC.rounds M c V z)) ≤ v →
              have B := AC.rounds M c (O ∪ V) z;
              ∑ k, AC.mass B (AC.onGrid M δ) (AC.through k) (B k) ≤ K + v / (1 - l)
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L407–418](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L407-L418)

~~~~text
(1) 及完整环面上 fibre 总点数的上界保证 $0\le\alpha_{O,k}\le A_k$。若旧集单独运行，$A_k\le\delta_k$ 的轮可在 (2) 中精确记零。更一般地，若有全轮的点态覆盖上界 $A_k$，核表给出每个子点的密度至多 $1/(1-\min(A_k,\delta_k))$，可在 (4) 中逐坐标替换原有因子。这个更细的因子随所控制的素数族改变。下述扩集证书始终使用与新 targets 无关的原始 $I$。加入未列举素数后，仍要处理该轮的新坏集。正确的联合估计可由
$$
(x+y-\delta)_+\le(x-\lambda\delta)_+
                  +(y-(1-\lambda)\delta)_+,\qquad 0<\lambda<1
\tag{13}
$$
得到。把新集的正部用二次包络处理。若 $K_O(\lambda)$ 是各轮 $\mathbb E_{P_{k-1}}[(\alpha_{O,k}-\lambda\delta_k)_+]/(1-\delta_k)$ 的**对任何先前新旧 targets 均有效**的总上界，则
$$
\sum_kP_k(B_k)\le K_O(\lambda)+\frac{B_V}{1-\lambda}.
\tag{14}
$$
这是对坏集质量的界；原先 $\Phi$ 的数值本身无需满足 (14)。
~~~~

更强。逐一固定完整历史并要求 K 覆盖该历史下的旧轮正部。统一证书可以在每个历史上套用。没有替换历史分布中的 δ，只有正部阈值乘以 l。仅需 l<1。

实例见 `AC.Small.demo14`。

## F5 · `AC.extension44`

[`A303656lean/Extension.lean` L94](A303656lean/Extension.lean#L94)

```lean
theorem extension44 (c : Parity) (z : Targets) (O V : Panel)
    (ho : oldCharge (ambient (O ∪ V)) c z O V schedC (78/100) ≤ 798137/1000000)
    (hn : tailBill V < 44/1000) : Avoids c (O ∪ V) z
```

```text
AC.extension44 : ∀ (c : AC.Parity) (z : AC.Targets) (O V : AC.Panel),
  AC.oldCharge (AC.ambient (O ∪ V)) c z O V AC.schedC (78 / 100) ≤ 798137 / 1000000 →
    AC.tailBill V < 44 / 1000 → AC.Avoids c (O ∪ V) z
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L458–460](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L458-L460)

~~~~text
**FINITE COMPUTATION（用同一小素数的轨道收紧旧集）**　在 (14) 中，同样取 $\lambda=0.78$，把小面板各轮的二阶矩进一步用 §9.4 的逐轮证书控制，再用仅含二阶矩与 $A_k$ 的正部不等式。四个 $K_O$ 分别小于 $.388184,.691321,.798137,.570077$，最小余量大于 $.044409$。这些数是 refined_cap.py 的 orbit 参数和 reserve.py 的结果。因而上文的条件命题还有一个稍宽的版本。

**CONDITIONAL**　唯一的额外假设为「对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。」由 (14)，总坏质量小于 $.798137+.044/.22=.998137<1$，故 (N) 成立。证明对扩展族的所有早期 targets 同时有效。这条假设目前仍然缺失。
~~~~

加强了有限步的适用范围。对应 §10 条件命题的有限步。只要给定 O,V 的两个显式严格度相符的前提，便得扩集避点。旧上界可取非严格，适用范围包括其他截断。

实例见 `AC.Small.demo14`。

## F5 · `AC.from_tail`

[`A303656lean/Extension.lean` L114](A303656lean/Extension.lean#L114)

```lean
theorem from_tail (L : ℕ) (family : Panel → Prop)
    (old : ∀ U, family U → ∀ c z, let O := initial L; let V := afterCut L U
      oldCharge (ambient (O ∪ V)) c z O V schedC (78/100) ≤ 798137/1000000)
    (tail : ∀ U, family U → tailBill (afterCut L U) < 44/1000) :
    ∀ c U z, family U → Avoids c U z
```

```text
AC.from_tail : ∀ (L : ℕ) (family : AC.Panel → Prop),
  (∀ (U : AC.Panel),
      family U →
        ∀ (c : AC.Parity) (z : AC.Targets),
          have O := AC.initial L;
          have V := AC.afterCut L U;
          AC.oldCharge (AC.ambient (O ∪ V)) c z O V AC.schedC (78 / 100) ≤ 798137 / 1000000) →
    (∀ (U : AC.Panel), family U → AC.tailBill (AC.afterCut L U) < 44 / 1000) →
      ∀ (c : AC.Parity) (U : AC.Panel) (z : AC.Targets), family U → AC.Avoids c U z
```

[`analysis/persistent/n-tail-20261213/TARGET.md` L50–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L50-L54)

~~~~text
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L60–61](../../../analysis/persistent/n-tail-20261213/TARGET.md#L60-L61)

~~~~text
- §10 (12) 在全部历史下以同一测度两次用 Cauchy–Schwarz，总二阶费用至多 $(\sqrt{B_O}+\sqrt{B_V})^2$。若 §9.1 的 $B_O<0.64$ 成立，$B_V<0.04$ 足够。
- §10 (13)–(14) 以原始 $\delta$ 建立 inflation。$K_O(\lambda)$ 控制各轮 $\mathbb E_{P_{k-1}}(\alpha_{O,k}-\lambda\delta_k)_+/(1-\delta_k)$ 之和，对任何先前新旧 targets 均须有效。总坏质量 $\le K_O(\lambda)+B_V/(1-\lambda)$。$\lambda=0.78$ 时 §9.1 路线的 $0.803313$ 对应充分门槛 $0.043$，§9.4 路线的 $0.798137$ 对应 $0.044$。通过门槛后，对任意给定面板补齐旧素数 targets，再从全环面共同避点投回原面板。需分清旧数值重放和 T 的无穷证明。
~~~~

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L458–460](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L458-L460)

~~~~text
**FINITE COMPUTATION（用同一小素数的轨道收紧旧集）**　在 (14) 中，同样取 $\lambda=0.78$，把小面板各轮的二阶矩进一步用 §9.4 的逐轮证书控制，再用仅含二阶矩与 $A_k$ 的正部不等式。四个 $K_O$ 分别小于 $.388184,.691321,.798137,.570077$，最小余量大于 $.044409$。这些数是 refined_cap.py 的 orbit 参数和 reserve.py 的结果。因而上文的条件命题还有一个稍宽的版本。

**CONDITIONAL**　唯一的额外假设为「对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。」由 (14)，总坏质量小于 $.798137+.044/.22=.998137<1$，故 (N) 成立。证明对扩展族的所有早期 targets 同时有效。这条假设目前仍然缺失。
~~~~

更强。L 与所要求的面板族可自选。对每个面板先按素数大小截断、补全旧 targets，再投回。对全部有限面板取 L=10^7 即给出原条件推论。

实例见 `AC.Small.restricted_tail`。

## F5 · `AC.tail_implies_N`

[`A303656lean/Extension.lean` L126](A303656lean/Extension.lean#L126)

```lean
theorem tail_implies_N (old : OldCertificate) (tail : TailCondition) : NoCover
```

```text
AC.tail_implies_N : AC.OldCertificate → AC.TailCondition → AC.NoCover
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L458–460](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L458-L460)

~~~~text
**FINITE COMPUTATION（用同一小素数的轨道收紧旧集）**　在 (14) 中，同样取 $\lambda=0.78$，把小面板各轮的二阶矩进一步用 §9.4 的逐轮证书控制，再用仅含二阶矩与 $A_k$ 的正部不等式。四个 $K_O$ 分别小于 $.388184,.691321,.798137,.570077$，最小余量大于 $.044409$。这些数是 refined_cap.py 的 orbit 参数和 reserve.py 的结果。因而上文的条件命题还有一个稍宽的版本。

**CONDITIONAL**　唯一的额外假设为「对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。」由 (14)，总坏质量小于 $.798137+.044/.22=.998137<1$，故 (N) 成立。证明对扩展族的所有早期 targets 同时有效。这条假设目前仍然缺失。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L50–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L50-L54)

~~~~text
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

from_tail 的全称特化。等价于将原文旧证书与未决 T 都作为前提的推论。OldCertificate 明确要求对每个 V、c、z 的完整历史成立。未证明大面板证书或 T。

实例见 `AC.Small.restricted_tail`。

## F5 · `AC.first_fraction`

[`A303656lean/OneRound.lean` L27](A303656lean/OneRound.lean#L27)

```lean
theorem first_fraction {M : Grid} {U : Panel} (h : (ambient U).Fits M)
    (c : Parity) (z : Targets) (k : M.Ix) (hfirst : ∀ j : M.Ix, ¬j < k)
    (htop : ∀ p ∈ U, p.grid.top = k.val) (x : M.States) :
    alpha (rounds M c U z) k x = (blockedCard M U c z : ℝ) / M.size
```

```text
@AC.first_fraction : ∀ {M : AC.Grid} {U : AC.Panel},
  (AC.ambient U).Fits M →
    ∀ (c : AC.Parity) (z : AC.Targets) (k : M.Ix),
      (∀ (j : M.Ix), ¬j < k) →
        (∀ p ∈ U, p.grid.top = ↑k) →
          ∀ (x : M.States), AC.alpha (AC.rounds M c U z) k x = ↑(AC.blockedCard M U c z) / ↑M.size
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L163–163](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L163-L163)

~~~~text
**PROVED（第一轮可精确解释）**　当一轮中所有 $p$ 都没有低位支撑时，$\tau_p=\omega_p$ 是常数，(5) 的最大值恰为 $(\sum_p w_p)^2$。事实上它的对角线为 $\sum_p\omega_pw_p$，交叉项为 $\sum_{p\ne q}\omega_p\omega_q$，对每一真实质量均单调。各素数的最大质量可以分别由一个固定 target 实现。该结论针对名义 $\Phi_k$，本轮的实际并集覆盖量还可能因 fibre 交叠而更小。
~~~~

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L448–448](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L448-L448)

~~~~text
**FINITE COMPUTATION（为什么扩集后不能沿用两个单独的零费用）**　取 $c=00,\delta_3=1/4$，旧素数 $p=7,z_7=3$，新素数 $p=19,z_{19}=1$。在 $9\times9$ 完整平面上，旧、新、并集的比例分别为 $2/9,4/81,7/27$。旧费用为零。合并后的真实坏质量等于 $1/81$，大于只按新素数算出来的二阶费用 $64/19683$。这是 extension_control.py 对全部四类和这两个素数的 targets 逐一核查时得到的实例。该例解释 (12) 或 (13) 中的额外价格为什么必须记入。
~~~~

对该步骤的加强。适用于面板全部素数在环境首轮的情况，证明在完整 lcm 平面上计算的联合覆盖率等于逐状态的真实 α。其余各轮未作限制。

实例见 `AC.Small.fractions`。

## F5 · `AC.Small.fractions`

[`A303656lean/OneRound.lean` L84](A303656lean/OneRound.lean#L84)

```lean
theorem fractions (x : (ambient both).States) :
    alpha (demo old) k3 x = 2/9 ∧ alpha (demo fresh) k3 x = 4/81 ∧
      alpha (demo both) k3 x = 7/27
```

```text
AC.Small.fractions : ∀ (x : (AC.ambient AC.Small.both).States),
  AC.alpha (AC.Small.demo AC.Small.old) AC.Small.k3 x = 2 / 9 ∧
    AC.alpha (AC.Small.demo AC.Small.fresh) AC.Small.k3 x = 4 / 81 ∧
      AC.alpha (AC.Small.demo AC.Small.both) AC.Small.k3 x = 7 / 27
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L448–448](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L448-L448)

~~~~text
**FINITE COMPUTATION（为什么扩集后不能沿用两个单独的零费用）**　取 $c=00,\delta_3=1/4$，旧素数 $p=7,z_7=3$，新素数 $p=19,z_{19}=1$。在 $9\times9$ 完整平面上，旧、新、并集的比例分别为 $2/9,4/81,7/27$。旧费用为零。合并后的真实坏质量等于 $1/81$，大于只按新素数算出来的二阶费用 $64/19683$。这是 extension_control.py 对全部四类和这两个素数的 targets 逐一核查时得到的实例。该例解释 (12) 或 (13) 中的额外价格为什么必须记入。
~~~~

等价。以 p=7,z=3 和 p=19,z=1 在同一 9 × 9 平面上对全部状态证明三个覆盖率。

实例见 `AC.Small.adaptive_values`。

## F5 · `AC.Small.adaptive_values`

[`A303656lean/OneRound.lean` L98](A303656lean/OneRound.lean#L98)

```lean
theorem adaptive_values :
    mass (demo old) δ3 (through k3) (demo old k3) = 0 ∧
    mass (demo both) δ3 (through k3) (demo both k3) = 1/81 ∧
    secondBill (demo both) δ3 (alpha (demo fresh)) = 64/19683 ∧
    (64 : ℝ)/19683 < 1/81
```

```text
AC.Small.adaptive_values : AC.mass (AC.Small.demo AC.Small.old) AC.Small.δ3 (AC.through AC.Small.k3)
      (AC.Small.demo AC.Small.old AC.Small.k3) =
    0 ∧
  AC.mass (AC.Small.demo AC.Small.both) AC.Small.δ3 (AC.through AC.Small.k3) (AC.Small.demo AC.Small.both AC.Small.k3) =
      1 / 81 ∧
    AC.secondBill (AC.Small.demo AC.Small.both) AC.Small.δ3 (AC.alpha (AC.Small.demo AC.Small.fresh)) = 64 / 19683 ∧
      64 / 19683 < 1 / 81
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L448–448](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L448-L448)

~~~~text
**FINITE COMPUTATION（为什么扩集后不能沿用两个单独的零费用）**　取 $c=00,\delta_3=1/4$，旧素数 $p=7,z_7=3$，新素数 $p=19,z_{19}=1$。在 $9\times9$ 完整平面上，旧、新、并集的比例分别为 $2/9,4/81,7/27$。旧费用为零。合并后的真实坏质量等于 $1/81$，大于只按新素数算出来的二阶费用 $64/19683$。这是 extension_control.py 对全部四类和这两个素数的 targets 逐一核查时得到的实例。该例解释 (12) 或 (13) 中的额外价格为什么必须记入。
~~~~

等价。三个费用由实际自适应核与二阶期望定义计算，且把新组的二阶矩放在完整历史下。

实例见 `AC.Small.fractions`。

## F6 · `AC.Grid.C_eq_star`

[`A303656lean/Numerator.lean` L79](A303656lean/Numerator.lean#L79)

```lean
theorem C_eq_star :
    A.C B k (1 / A.H) (1 / B.H) = A.star B k
```

```text
AC.Grid.C_eq_star : ∀ (A B : AC.Grid) (k : ℕ), A.C B k (1 / ↑A.H) (1 / ↑B.H) = A.star B k
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L59–67](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L59-L67)

~~~~text
暂时在任意有限面板内计数，用其实际计数代替 $c$。同轮 $p,q$ 令 $u=\gcd(m_p,m_q),v=\gcd(n_p,n_q)$。按 [TARGET.md §2](TARGET.md)，乘上权重分母 $H_p H_q$ 后，(9) 的 pair 取最小值的三个候选变成
$$
 uv,\quad \min(uH_p/h_p,vH_p/g_p),\quad \min(uH_q/h_q,vH_q/g_q).
$$
后两个候选各自至多是对应较长轴的 $u$ 或 $v$，故 $uv$ 可省。**这一步只针对两端均取 $1/H$。** 当 $p=q$ 也按该公式算，得到 $H_p/L_p$，对应的原始费用恰为 $1/(H_p L_p)$。因而包括真实自配对在内，所有有序项可共用
$$
 C^*_{pq}=\frac1{H_pH_q}\min\{uH_p/h_p,vH_p/g_p,uH_q/h_q,vH_q/g_q\} .\tag{E4}
$$
同一 $(h,g)$ 有 $c$ 个素数就确实出现 $c^2$ 次，不能只用 $c(c-1)$。
~~~~

更强。对任意正整数双轴网格和任意轮标签成立。两侧明确取周期权重 1/H。star 由两端 relative 取最小再除以 H 乘积，relative 是每端的两轴最小值。

实例见 `AC.Small.price719`。

## F6 · `AC.Grid.star_diag`

[`A303656lean/Numerator.lean` L86](A303656lean/Numerator.lean#L86)

```lean
theorem star_diag : A.star A k = 1 / ((A.H : ℝ) * (A.primary k).H)
```

```text
AC.Grid.star_diag : ∀ (A : AC.Grid) (k : ℕ), A.star A k = 1 / (↑A.H * ↑(A.primary k).H)
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L63–67](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L63-L67)

~~~~text
后两个候选各自至多是对应较长轴的 $u$ 或 $v$，故 $uv$ 可省。**这一步只针对两端均取 $1/H$。** 当 $p=q$ 也按该公式算，得到 $H_p/L_p$，对应的原始费用恰为 $1/(H_p L_p)$。因而包括真实自配对在内，所有有序项可共用
$$
 C^*_{pq}=\frac1{H_pH_q}\min\{uH_p/h_p,vH_p/g_p,uH_q/h_q,vH_q/g_q\} .\tag{E4}
$$
同一 $(h,g)$ 有 $c$ 个素数就确实出现 $c^2$ 次，不能只用 $c(c-1)$。
~~~~

等价。自配对直接化成 1/(H L)，无需任何外加对角修正。

实例见 `AC.Small.price719`。

## F6 · `AC.Grid.D_decompose`

[`A303656lean/Support.lean` L105](A303656lean/Support.lean#L105)

```lean
theorem D_decompose {k : ℕ} (hk : k.Prime) :
    (A.primary k).H * A.remD k = A.D
```

```text
AC.Grid.D_decompose : ∀ (A : AC.Grid) {k : ℕ}, Nat.Prime k → (A.primary k).H * A.remD k = A.D
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L14–14](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L14-L14)

~~~~text
下文 $x=(h,g)$，置 $D=[h,g]=\operatorname{lcm}(h,g)>1$，$H=\max(h,g)$，$\ell=P^+(D)$，$s=\ell^{v_\ell(h)}, t=\ell^{v_\ell(g)}, m=h/s,n=g/t,L=\max(s,t),r=[m,n]=D/L$。每个符号也可带下标 $x$。$c(1,1)=0$，不用为 $D=1$ 定义 top。记
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L27–31](../../../analysis/persistent/n-tail-20261213/TARGET.md#L27-L31)

~~~~text
支撑即 $h_pg_p$ 的素因子集，$\ell=\operatorname{top}(p)$。同轮作 §2 式 (1) 分解
$$
 h_p=m_ps_p,\quad g_p=n_pt_p,\quad s_p=\ell^{v_\ell(h_p)},\quad t_p=\ell^{v_\ell(g_p)},\quad L_p=\max(s_p,t_p).
$$
给定 $x\in Q_{k-1}$，取其 $a_0\bmod m_p,b_0\bmod n_p$，实际新块 $(a_0+m_pi,b_0+n_pj)$ 取遍 $0\le i<s_p,0\le j<t_p$，解数 $N_p(x)$，$\tau_p(x)=N_p(x)/(s_pt_p)\le1/L_p$。轮并集在同一低位上的新块覆盖比例为 $\alpha_k$。§6 的 **schedule C** 及 §4 式 (4) 的 inflation 为
~~~~

更强。对任意素数 k，D 为两原周期的 lcm，remD 为两个低位周期的 lcm，primary.H 是 L。等式为 L·r=D。

实例见 `AC.Small.price719`。

## F6 · `AC.round_E4`

[`A303656lean/PairSum.lean` L64](A303656lean/PairSum.lean#L64)

```lean
theorem round_E4 (V : Panel) (k : ℕ) :
    Psi IP.grid V schedC periodWeight k =
      ∑ p ∈ roundAt IP.grid V k, ∑ q ∈ roundAt IP.grid V k, p.grid.core q.grid k
```

```text
AC.round_E4 : ∀ (V : AC.Panel) (k : ℕ),
  AC.Psi AC.IP.grid V AC.schedC AC.periodWeight k =
    ∑ p ∈ AC.roundAt AC.IP.grid V k, ∑ q ∈ AC.roundAt AC.IP.grid V k, p.grid.core q.grid k
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L59–67](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L59-L67)

~~~~text
暂时在任意有限面板内计数，用其实际计数代替 $c$。同轮 $p,q$ 令 $u=\gcd(m_p,m_q),v=\gcd(n_p,n_q)$。按 [TARGET.md §2](TARGET.md)，乘上权重分母 $H_p H_q$ 后，(9) 的 pair 取最小值的三个候选变成
$$
 uv,\quad \min(uH_p/h_p,vH_p/g_p),\quad \min(uH_q/h_q,vH_q/g_q).
$$
后两个候选各自至多是对应较长轴的 $u$ 或 $v$，故 $uv$ 可省。**这一步只针对两端均取 $1/H$。** 当 $p=q$ 也按该公式算，得到 $H_p/L_p$，对应的原始费用恰为 $1/(H_p L_p)$。因而包括真实自配对在内，所有有序项可共用
$$
 C^*_{pq}=\frac1{H_pH_q}\min\{uH_p/h_p,vH_p/g_p,uH_q/h_q,vH_q/g_q\} .\tag{E4}
$$
同一 $(h,g)$ 有 $c$ 个素数就确实出现 $c^2$ 次，不能只用 $c(c-1)$。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L41–49](../../../analysis/persistent/n-tail-20261213/TARGET.md#L41-L49)

~~~~text
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
$$
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
~~~~

等价。把每轮的对角线与有序异素数项还原成包含自配对的完整双和。Grid.core 以低位联合周期的 inflation 乘 (E4)。

实例见 `AC.Small.strict719`。

## F6 · `AC.tailBill_pairs`

[`A303656lean/PairSum.lean` L76](A303656lean/PairSum.lean#L76)

```lean
theorem tailBill_pairs (V : Panel) :
    tailBill V = ∑ p ∈ V, ∑ q ∈ V, p.grid.edge q.grid
```

```text
AC.tailBill_pairs : ∀ (V : AC.Panel), AC.tailBill V = ∑ p ∈ V, ∑ q ∈ V, p.grid.edge q.grid
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L59–67](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L59-L67)

~~~~text
暂时在任意有限面板内计数，用其实际计数代替 $c$。同轮 $p,q$ 令 $u=\gcd(m_p,m_q),v=\gcd(n_p,n_q)$。按 [TARGET.md §2](TARGET.md)，乘上权重分母 $H_p H_q$ 后，(9) 的 pair 取最小值的三个候选变成
$$
 uv,\quad \min(uH_p/h_p,vH_p/g_p),\quad \min(uH_q/h_q,vH_q/g_q).
$$
后两个候选各自至多是对应较长轴的 $u$ 或 $v$，故 $uv$ 可省。**这一步只针对两端均取 $1/H$。** 当 $p=q$ 也按该公式算，得到 $H_p/L_p$，对应的原始费用恰为 $1/(H_p L_p)$。因而包括真实自配对在内，所有有序项可共用
$$
 C^*_{pq}=\frac1{H_pH_q}\min\{uH_p/h_p,vH_p/g_p,uH_q/h_q,vH_q/g_q\} .\tag{E4}
$$
同一 $(h,g)$ 有 $c$ 个素数就确实出现 $c^2$ 次，不能只用 $c(c-1)$。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L46–49](../../../analysis/persistent/n-tail-20261213/TARGET.md#L46-L49)

~~~~text
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
~~~~

等价。edge 的异轮项为零，同轮项含 κ。逐轮双和重排成有限 V 上的所有有序对，不对无穷和重排。

实例见 `AC.Small.strict719`。

## F6 · `AC.group_cells`

[`A303656lean/Cells.lean` L91](A303656lean/Cells.lean#L91)

```lean
theorem group_cells {M : ℕ} {V : Panel} (hv : ∀ p ∈ V, p.grid.D ≤ M) :
    tailBill V = cellBill (cells M) (multiplicity V)
```

```text
@AC.group_cells : ∀ {M : ℕ} {V : AC.Panel},
  (∀ p ∈ V, p.grid.D ≤ M) → AC.tailBill V = AC.cellBill (AC.cells M) (AC.multiplicity V)
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L14–20](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L14-L20)

~~~~text
下文 $x=(h,g)$，置 $D=[h,g]=\operatorname{lcm}(h,g)>1$，$H=\max(h,g)$，$\ell=P^+(D)$，$s=\ell^{v_\ell(h)}, t=\ell^{v_\ell(g)}, m=h/s,n=g/t,L=\max(s,t),r=[m,n]=D/L$。每个符号也可带下标 $x$。$c(1,1)=0$，不用为 $D=1$ 定义 top。记
$$
 \delta_q=\begin{cases}1/4&q\le31,\\1/2&q>31,\end{cases}
 \quad I(v)=\prod_{q\mid v}(1-\delta_q)^{-1},\quad
 \kappa_\ell=\frac1{4\delta_\ell(1-\delta_\ell)} ,
$$
乘积一律只取不同素数，$I(1)=1$。对整数 $M\ge1$ 令 $X_M=\{x:1<D_x\le M,\ h,g\ \text{奇正整数}\}$。每个 $X_M$ 只读有限多个整数 gcd 和素因子计数，无素数大小上限。这是按 **共同阶** 的截断。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L63–67](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L63-L67)

~~~~text
后两个候选各自至多是对应较长轴的 $u$ 或 $v$，故 $uv$ 可省。**这一步只针对两端均取 $1/H$。** 当 $p=q$ 也按该公式算，得到 $H_p/L_p$，对应的原始费用恰为 $1/(H_p L_p)$。因而包括真实自配对在内，所有有序项可共用
$$
 C^*_{pq}=\frac1{H_pH_q}\min\{uH_p/h_p,vH_p/g_p,uH_q/h_q,vH_q/g_q\} .\tag{E4}
$$
同一 $(h,g)$ 有 $c$ 个素数就确实出现 $c^2$ 次，不能只用 $c(c-1)$。
~~~~

等价。以实际有限 V 在各奇阶格的重数计费，空格重数为零，M 只需容纳 V 的共同阶。

实例见 `AC.Small.strict719`。

## F6 · `AC.self_cell`

[`A303656lean/Cells.lean` L96](A303656lean/Cells.lean#L96)

```lean
theorem self_cell (A : Grid) (c : Grid → ℝ) :
    c A * c A * A.edge A =
      κ (schedC A.top) * I (A.remD A.top) * (c A)^2 /
        ((A.H : ℝ) * (A.primary A.top).H)
```

```text
AC.self_cell : ∀ (A : AC.Grid) (c : AC.Grid → ℝ),
  c A * c A * A.edge A = AC.κ (AC.schedC A.top) * AC.I (A.remD A.top) * c A ^ 2 / (↑A.H * ↑(A.primary A.top).H)
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L63–67](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L63-L67)

~~~~text
后两个候选各自至多是对应较长轴的 $u$ 或 $v$，故 $uv$ 可省。**这一步只针对两端均取 $1/H$。** 当 $p=q$ 也按该公式算，得到 $H_p/L_p$，对应的原始费用恰为 $1/(H_p L_p)$。因而包括真实自配对在内，所有有序项可共用
$$
 C^*_{pq}=\frac1{H_pH_q}\min\{uH_p/h_p,vH_p/g_p,uH_q/h_q,vH_q/g_q\} .\tag{E4}
$$
同一 $(h,g)$ 有 $c$ 个素数就确实出现 $c^2$ 次，不能只用 $c(c-1)$。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L112–116](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L112-L116)

~~~~text
只保留同一精确阶格的平方，得到 T 的必要条件
$$
 \sum_{h,g\ {\rm odd},\, [h,g]>1}
 \frac{\kappa_\ell I(r)c(h,g)^2}{H L}\le 11/250 .\tag{E5}
$$
~~~~

等价。单元格贡献是精确平方，适用于任意实数系数。

实例见 `AC.Small.duplicate_cell`。

## F6 · `AC.tailBill_strict`

[`A303656lean/PairSum.lean` L99](A303656lean/PairSum.lean#L99)

```lean
theorem tailBill_strict {U V : Panel} (hs : U ⊂ V) : tailBill U < tailBill V
```

```text
@AC.tailBill_strict : ∀ {U V : AC.Panel}, U ⊂ V → AC.tailBill U < AC.tailBill V
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L82–82](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L82-L82)

~~~~text
回到 (E1)。$D\le M$ 的面板有限，每个格子由有限整数的不同素因子组成，随 $M$ 增大包含任一指定有限面板。故 T 推出各 $\mathcal J_M<11/250$。反向，任意有限 $V$ 之外还可加一个 $p>10^7$ 的惰性素数，取 $4$ 乘所有已排除素数及 $p\le10^7$ 素数的积再减 1，必有 $3\bmod4$ 的新素因子。选 $M$ 容纳扩展面板，费用至少增加严格正的自配对。于是 $B_V<\mathcal J_M\le11/250$。这一论证也说明为什么不能把 T 的有限集严格界直接改写为无穷和严格小于阈值。
~~~~

更强。任何真包含均严格增加费用，至少增加一个正自项，不要求已在截断以上。

实例见 `AC.Small.strict719`。

## F6 · `AC.inert_above`

[`A303656lean/Fresh.lean` L31](A303656lean/Fresh.lean#L31)

```lean
theorem inert_above (L : ℕ) : ∃ p : IP, L < p.val
```

```text
AC.inert_above : ∀ (L : ℕ), ∃ p, L < ↑p
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L82–82](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L82-L82)

~~~~text
回到 (E1)。$D\le M$ 的面板有限，每个格子由有限整数的不同素因子组成，随 $M$ 增大包含任一指定有限面板。故 T 推出各 $\mathcal J_M<11/250$。反向，任意有限 $V$ 之外还可加一个 $p>10^7$ 的惰性素数，取 $4$ 乘所有已排除素数及 $p\le10^7$ 素数的积再减 1，必有 $3\bmod4$ 的新素因子。选 $M$ 容纳扩展面板，费用至少增加严格正的自配对。于是 $B_V<\mathcal J_M\le11/250$。这一论证也说明为什么不能把 T 的有限集严格界直接改写为无穷和严格小于阈值。
~~~~

等价。取 4(L+3)!−1 的模 4 余 3 素因子，用阶乘同时排除全部小素数，再用有限集合的上界排除指定面板。

实例见 `AC.Small.strict719`。

## F6 · `AC.strict_iff_weak`

[`A303656lean/Fresh.lean` L55](A303656lean/Fresh.lean#L55)

```lean
theorem strict_iff_weak (L : ℕ) (b : ℝ) :
    TailBound L b ↔ ∀ V, Beyond L V → tailBill V ≤ b
```

```text
AC.strict_iff_weak : ∀ (L : ℕ) (b : ℝ), AC.TailBound L b ↔ ∀ (V : AC.Panel), AC.Beyond L V → AC.tailBill V ≤ b
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L82–82](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L82-L82)

~~~~text
回到 (E1)。$D\le M$ 的面板有限，每个格子由有限整数的不同素因子组成，随 $M$ 增大包含任一指定有限面板。故 T 推出各 $\mathcal J_M<11/250$。反向，任意有限 $V$ 之外还可加一个 $p>10^7$ 的惰性素数，取 $4$ 乘所有已排除素数及 $p\le10^7$ 素数的积再减 1，必有 $3\bmod4$ 的新素因子。选 $M$ 容纳扩展面板，费用至少增加严格正的自配对。于是 $B_V<\mathcal J_M\le11/250$。这一论证也说明为什么不能把 T 的有限集严格界直接改写为无穷和严格小于阈值。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L50–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L50-L54)

~~~~text
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

更强。任意 L 与 b 下，对全部有限 V 的严格阈值和非严格阈值互推。没有推出上确界严格小于 b。

实例见 `AC.Small.cut_example`。

## F6 · `AC.mem_dividing`

[`A303656lean/JointCut.lean` L34](A303656lean/JointCut.lean#L34)

```lean
theorem mem_dividing {p : IP} {L a b : ℕ} (ha : 0 < a) :
    p ∈ dividing L a b ↔ L < p.val ∧ p.h ∣ a ∧ p.g ∣ b
```

```text
@AC.mem_dividing : ∀ {p : AC.IP} {L a b : ℕ}, 0 < a → (p ∈ AC.dividing L a b ↔ L < ↑p ∧ p.h ∣ a ∧ p.g ∣ b)
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L5–12](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L5-L12)

~~~~text
下述是归约的证明。命题 $S_=$ 和 $S_+$ 各自的真值仍 UNRESOLVED。记 $P=10^7$，$\omega^-_{>P}(n)$ 只计 $n$ 的不同素因子中 $p>P,\ p\equiv3\bmod4$ 的个数。对每一对奇正整数 $h,g$ 计算
$$
 \begin{aligned}
 W(a,b)&=\omega^-_{>P}(\gcd(9^a-1,25^b-1)),\\
 c(h,g)&=\sum_{a\mid h,\ b\mid g}\mu(h/a)\mu(g/b)W(a,b).
 \end{aligned}\tag{E1}
$$
$\mu$ 在本文指 Möbius 函数。两个底数的阶分别整除 $a,b$ 正是计入 $W(a,b)$ 的条件。展开 $\sum_{d\mid n}\mu(d)=\mathbf1_{n=1}$ 可知 $c(h,g)$ 是阶**恰为** $(h,g)$ 的原生计数。等价算法是对 $\gcd(\Phi_h(9),\Phi_g(25))$ 去尽与 $hg$ 有共同素因子的部分，再取 $\omega^-_{>P}$。事实上 $p\nmid hg$ 时 $X^h-1$ 和 $X^g-1$ 在模 $p$ 下分别无重根，由各自的 cyclotomic 分解及整除格自小向大归纳，得到精确阶判别。若阶准确，$p\nmid hg$ 自动满足。
~~~~

等价。dividing 从底数幂减一的整数 gcd 的不同素因子中筛选 p>L 的惰性素数。其成员恰对应两阶整除。

实例见 `AC.Small.cut_example`。

## F6 · `AC.mem_jointCut`

[`A303656lean/JointCut.lean` L54](A303656lean/JointCut.lean#L54)

```lean
theorem mem_jointCut {p : IP} {L M : ℕ} :
    p ∈ jointCut L M ↔ L < p.val ∧ p.grid.D ≤ M
```

```text
@AC.mem_jointCut : ∀ {p : AC.IP} {L M : ℕ}, p ∈ AC.jointCut L M ↔ L < ↑p ∧ p.grid.D ≤ M
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L14–20](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L14-L20)

~~~~text
下文 $x=(h,g)$，置 $D=[h,g]=\operatorname{lcm}(h,g)>1$，$H=\max(h,g)$，$\ell=P^+(D)$，$s=\ell^{v_\ell(h)}, t=\ell^{v_\ell(g)}, m=h/s,n=g/t,L=\max(s,t),r=[m,n]=D/L$。每个符号也可带下标 $x$。$c(1,1)=0$，不用为 $D=1$ 定义 top。记
$$
 \delta_q=\begin{cases}1/4&q\le31,\\1/2&q>31,\end{cases}
 \quad I(v)=\prod_{q\mid v}(1-\delta_q)^{-1},\quad
 \kappa_\ell=\frac1{4\delta_\ell(1-\delta_\ell)} ,
$$
乘积一律只取不同素数，$I(1)=1$。对整数 $M\ge1$ 令 $X_M=\{x:1<D_x\le M,\ h,g\ \text{奇正整数}\}$。每个 $X_M$ 只读有限多个整数 gcd 和素因子计数，无素数大小上限。这是按 **共同阶** 的截断。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L82–82](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L82-L82)

~~~~text
回到 (E1)。$D\le M$ 的面板有限，每个格子由有限整数的不同素因子组成，随 $M$ 增大包含任一指定有限面板。故 T 推出各 $\mathcal J_M<11/250$。反向，任意有限 $V$ 之外还可加一个 $p>10^7$ 的惰性素数，取 $4$ 乘所有已排除素数及 $p\le10^7$ 素数的积再减 1，必有 $3\bmod4$ 的新素因子。选 $M$ 容纳扩展面板，费用至少增加严格正的自配对。于是 $B_V<\mathcal J_M\le11/250$。这一论证也说明为什么不能把 T 的有限集严格界直接改写为无穷和严格小于阈值。
~~~~

等价。jointCut 由各格实际有限素因子集的并构造，证明成员条件中仅有下截断 L 与共同阶上限 M。

实例见 `AC.Small.cut_example`。

## F6 · `AC.jointCut_bill`

[`A303656lean/JointCut.lean` L75](A303656lean/JointCut.lean#L75)

```lean
theorem jointCut_bill (L M : ℕ) :
    tailBill (jointCut L M) = cellBill (cells M) (nativeCount L)
```

```text
AC.jointCut_bill : ∀ (L M : ℕ), AC.tailBill (AC.jointCut L M) = AC.cellBill (AC.cells M) (AC.nativeCount L)
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L59–67](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L59-L67)

~~~~text
暂时在任意有限面板内计数，用其实际计数代替 $c$。同轮 $p,q$ 令 $u=\gcd(m_p,m_q),v=\gcd(n_p,n_q)$。按 [TARGET.md §2](TARGET.md)，乘上权重分母 $H_p H_q$ 后，(9) 的 pair 取最小值的三个候选变成
$$
 uv,\quad \min(uH_p/h_p,vH_p/g_p),\quad \min(uH_q/h_q,vH_q/g_q).
$$
后两个候选各自至多是对应较长轴的 $u$ 或 $v$，故 $uv$ 可省。**这一步只针对两端均取 $1/H$。** 当 $p=q$ 也按该公式算，得到 $H_p/L_p$，对应的原始费用恰为 $1/(H_p L_p)$。因而包括真实自配对在内，所有有序项可共用
$$
 C^*_{pq}=\frac1{H_pH_q}\min\{uH_p/h_p,vH_p/g_p,uH_q/h_q,vH_q/g_q\} .\tag{E4}
$$
同一 $(h,g)$ 有 $c$ 个素数就确实出现 $c^2$ 次，不能只用 $c(c-1)$。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L82–82](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L82-L82)

~~~~text
回到 (E1)。$D\le M$ 的面板有限，每个格子由有限整数的不同素因子组成，随 $M$ 增大包含任一指定有限面板。故 T 推出各 $\mathcal J_M<11/250$。反向，任意有限 $V$ 之外还可加一个 $p>10^7$ 的惰性素数，取 $4$ 乘所有已排除素数及 $p\le10^7$ 素数的积再减 1，必有 $3\bmod4$ 的新素因子。选 $M$ 容纳扩展面板，费用至少增加严格正的自配对。于是 $B_V<\mathcal J_M\le11/250$。这一论证也说明为什么不能把 T 的有限集严格界直接改写为无穷和严格小于阈值。
~~~~

等价。nativeCount 在实际 gcd 中再筛精确阶。对整个共同阶截断计费等于对精确阶重数的二次式计费。

实例见 `AC.Small.cut_example`。

## F6 · `AC.tail_iff_joint`

[`A303656lean/JointCut.lean` L87](A303656lean/JointCut.lean#L87)

```lean
theorem tail_iff_joint (L : ℕ) (b : ℝ) :
    TailBound L b ↔ ∀ M : ℕ, 1 ≤ M → cellBill (cells M) (nativeCount L) ≤ b
```

```text
AC.tail_iff_joint : ∀ (L : ℕ) (b : ℝ),
  AC.TailBound L b ↔ ∀ (M : ℕ), 1 ≤ M → AC.cellBill (AC.cells M) (AC.nativeCount L) ≤ b
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L55–59](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L55-L59)

~~~~text
**归约定理。** $S_=\iff\mathrm T$，且 $S_+\Rightarrow S_=$。$S_+$ 限于 $h=g$ 的子阵时，(E3) 的几何平均与 inflation 两步都没有损失。$S_=$ 只需非严格不等式。

## 2. 为什么是等价（P-NTAIL-05 证明）

暂时在任意有限面板内计数，用其实际计数代替 $c$。同轮 $p,q$ 令 $u=\gcd(m_p,m_q),v=\gcd(n_p,n_q)$。按 [TARGET.md §2](TARGET.md)，乘上权重分母 $H_p H_q$ 后，(9) 的 pair 取最小值的三个候选变成
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L82–82](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L82-L82)

~~~~text
回到 (E1)。$D\le M$ 的面板有限，每个格子由有限整数的不同素因子组成，随 $M$ 增大包含任一指定有限面板。故 T 推出各 $\mathcal J_M<11/250$。反向，任意有限 $V$ 之外还可加一个 $p>10^7$ 的惰性素数，取 $4$ 乘所有已排除素数及 $p\le10^7$ 素数的积再减 1，必有 $3\bmod4$ 的新素因子。选 $M$ 容纳扩展面板，费用至少增加严格正的自配对。于是 $B_V<\mathcal J_M\le11/250$。这一论证也说明为什么不能把 T 的有限集严格界直接改写为无穷和严格小于阈值。
~~~~

等价归约的中间步骤，对任意素数下限 L 和阈值 b 成立。右侧尚采用完整阶格双和。每个 V 由某个共同阶截断容纳，再通过严格单调性恢复严格号。

实例见 `AC.Small.cut_example`。

## F6 · `AC.sum_orders`

[`A303656lean/NativeCounts.lean` L35](A303656lean/NativeCounts.lean#L35)

```lean
theorem sum_orders (L : ℕ) (m n : ℕ) (hm : 0 < m) (hn : 0 < n) :
    ∑ a ∈ m.divisors, ∑ b ∈ n.divisors, countOrders L a b = Wcount L m n
```

```text
AC.sum_orders : ∀ (L m n : ℕ),
  0 < m → 0 < n → ∑ a ∈ m.divisors, ∑ b ∈ n.divisors, AC.countOrders L a b = AC.Wcount L m n
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L5–12](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L5-L12)

~~~~text
下述是归约的证明。命题 $S_=$ 和 $S_+$ 各自的真值仍 UNRESOLVED。记 $P=10^7$，$\omega^-_{>P}(n)$ 只计 $n$ 的不同素因子中 $p>P,\ p\equiv3\bmod4$ 的个数。对每一对奇正整数 $h,g$ 计算
$$
 \begin{aligned}
 W(a,b)&=\omega^-_{>P}(\gcd(9^a-1,25^b-1)),\\
 c(h,g)&=\sum_{a\mid h,\ b\mid g}\mu(h/a)\mu(g/b)W(a,b).
 \end{aligned}\tag{E1}
$$
$\mu$ 在本文指 Möbius 函数。两个底数的阶分别整除 $a,b$ 正是计入 $W(a,b)$ 的条件。展开 $\sum_{d\mid n}\mu(d)=\mathbf1_{n=1}$ 可知 $c(h,g)$ 是阶**恰为** $(h,g)$ 的原生计数。等价算法是对 $\gcd(\Phi_h(9),\Phi_g(25))$ 去尽与 $hg$ 有共同素因子的部分，再取 $\omega^-_{>P}$。事实上 $p\nmid hg$ 时 $X^h-1$ 和 $X^g-1$ 在模 $p$ 下分别无重根，由各自的 cyclotomic 分解及整除格自小向大归纳，得到精确阶判别。若阶准确，$p\nmid hg$ 自动满足。
~~~~

等价。先对 h|a、g|b 的各精确阶格求和，反演前恰还原 W。以素数的精确阶二元组分组，重数按不同素数计。

实例见 `AC.Small.inversion9`。

## F6 · `AC.E1_exact`

[`A303656lean/NativeCounts.lean` L60](A303656lean/NativeCounts.lean#L60)

```lean
theorem E1_exact (L : ℕ) (A : Grid) :
    (∑ a ∈ A.h.divisors, ∑ b ∈ A.g.divisors,
      mu (A.h/a) * mu (A.g/b) * Wcount L a b) = nativeCount L A
```

```text
AC.E1_exact : ∀ (L : ℕ) (A : AC.Grid),
  ∑ a ∈ A.h.divisors, ∑ b ∈ A.g.divisors, AC.mu (A.h / a) * AC.mu (A.g / b) * AC.Wcount L a b = AC.nativeCount L A
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L5–12](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L5-L12)

~~~~text
下述是归约的证明。命题 $S_=$ 和 $S_+$ 各自的真值仍 UNRESOLVED。记 $P=10^7$，$\omega^-_{>P}(n)$ 只计 $n$ 的不同素因子中 $p>P,\ p\equiv3\bmod4$ 的个数。对每一对奇正整数 $h,g$ 计算
$$
 \begin{aligned}
 W(a,b)&=\omega^-_{>P}(\gcd(9^a-1,25^b-1)),\\
 c(h,g)&=\sum_{a\mid h,\ b\mid g}\mu(h/a)\mu(g/b)W(a,b).
 \end{aligned}\tag{E1}
$$
$\mu$ 在本文指 Möbius 函数。两个底数的阶分别整除 $a,b$ 正是计入 $W(a,b)$ 的条件。展开 $\sum_{d\mid n}\mu(d)=\mathbf1_{n=1}$ 可知 $c(h,g)$ 是阶**恰为** $(h,g)$ 的原生计数。等价算法是对 $\gcd(\Phi_h(9),\Phi_g(25))$ 去尽与 $hg$ 有共同素因子的部分，再取 $\omega^-_{>P}$。事实上 $p\nmid hg$ 时 $X^h-1$ 和 $X^g-1$ 在模 $p$ 下分别无重根，由各自的 cyclotomic 分解及整除格自小向大归纳，得到精确阶判别。若阶准确，$p\nmid hg$ 自动满足。
~~~~

更强。逐字展开 μ(h/a)μ(g/b)，用实数中的整数嵌入表达符号和。对任意正 h,g 与下限 L 成立。

实例见 `AC.Small.inversion9`。

## F6 · `AC.dvd_cyclo_iff`

[`A303656lean/CycloCounts.lean` L24](A303656lean/CycloCounts.lean#L24)

```lean
theorem dvd_cyclo_iff (p : IP) {n : ℕ} (hn : ¬p.val ∣ n) (a : ℕ) :
    p.val ∣ cycloAbs n a ↔ orderOf (a : ZMod p.val) = n
```

```text
AC.dvd_cyclo_iff : ∀ (p : AC.IP) {n : ℕ}, ¬↑p ∣ n → ∀ (a : ℕ), ↑p ∣ AC.cycloAbs n a ↔ orderOf ↑a = n
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L12–12](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L12-L12)

~~~~text
$\mu$ 在本文指 Möbius 函数。两个底数的阶分别整除 $a,b$ 正是计入 $W(a,b)$ 的条件。展开 $\sum_{d\mid n}\mu(d)=\mathbf1_{n=1}$ 可知 $c(h,g)$ 是阶**恰为** $(h,g)$ 的原生计数。等价算法是对 $\gcd(\Phi_h(9),\Phi_g(25))$ 去尽与 $hg$ 有共同素因子的部分，再取 $\omega^-_{>P}$。事实上 $p\nmid hg$ 时 $X^h-1$ 和 $X^g-1$ 在模 $p$ 下分别无重根，由各自的 cyclotomic 分解及整除格自小向大归纳，得到精确阶判别。若阶准确，$p\nmid hg$ 自动满足。
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L8–10](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L8-L10)

~~~~text
$$
 C_\sigma(n)=\#\{p>10^7:p\text{ 为素数},\ p\equiv3\bmod4,\ p\nmid abn,\
                   p\mid\gcd(\Phi_{bn}(9),\Phi_{an}(25))\}.        \tag{Y1}
~~~~

等价。在 p∤n 的显式条件下，整数 cyclotomic 值模 p 为零当且仅当阶恰为 n。对整数值取 natAbs 不改变素因子。

实例见 `AC.Small.inversion9`。

## F6 · `AC.E1_cyclo`

[`A303656lean/CycloCounts.lean` L66](A303656lean/CycloCounts.lean#L66)

```lean
theorem E1_cyclo (L : ℕ) (A : Grid) :
    E1 L A = ((cycloCell L A.h A.g).card : ℝ)
```

```text
AC.E1_cyclo : ∀ (L : ℕ) (A : AC.Grid), AC.E1 L A = ↑(AC.cycloCell L A.h A.g).card
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L5–12](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L5-L12)

~~~~text
下述是归约的证明。命题 $S_=$ 和 $S_+$ 各自的真值仍 UNRESOLVED。记 $P=10^7$，$\omega^-_{>P}(n)$ 只计 $n$ 的不同素因子中 $p>P,\ p\equiv3\bmod4$ 的个数。对每一对奇正整数 $h,g$ 计算
$$
 \begin{aligned}
 W(a,b)&=\omega^-_{>P}(\gcd(9^a-1,25^b-1)),\\
 c(h,g)&=\sum_{a\mid h,\ b\mid g}\mu(h/a)\mu(g/b)W(a,b).
 \end{aligned}\tag{E1}
$$
$\mu$ 在本文指 Möbius 函数。两个底数的阶分别整除 $a,b$ 正是计入 $W(a,b)$ 的条件。展开 $\sum_{d\mid n}\mu(d)=\mathbf1_{n=1}$ 可知 $c(h,g)$ 是阶**恰为** $(h,g)$ 的原生计数。等价算法是对 $\gcd(\Phi_h(9),\Phi_g(25))$ 去尽与 $hg$ 有共同素因子的部分，再取 $\omega^-_{>P}$。事实上 $p\nmid hg$ 时 $X^h-1$ 和 $X^g-1$ 在模 $p$ 下分别无重根，由各自的 cyclotomic 分解及整除格自小向大归纳，得到精确阶判别。若阶准确，$p\nmid hg$ 自动满足。
~~~~

等价。cycloCell 是相应两个整数 cyclotomic 值绝对值之 gcd 的不同惰性素因子，按 p>L、p∤hg 过滤。精确阶时排除条件自动成立。

实例见 `AC.Small.inversion9`。

## F6 · `AC.stair_square`

[`A303656lean/Stair.lean` L71](A303656lean/Stair.lean#L71)

```lean
theorem stair_square {ι : Type*} (S : Finset ι) (a w : ι → ℝ)
    (ha : ∀ i ∈ S, 0 ≤ a i) :
    stepIntegral (S.image a) (fun z => (∑ i ∈ S, w i * bit (z ≤ a i))^2) =
      ∑ i ∈ S, ∑ j ∈ S, w i * w j * min (a i) (a j)
```

```text
@AC.stair_square : ∀ {ι : Type u_1} (S : Finset ι) (a w : ι → ℝ),
  (∀ i ∈ S, 0 ≤ a i) →
    (AC.stepIntegral (Finset.image a S) fun z => (∑ i ∈ S, w i * AC.bit (z ≤ a i)) ^ 2) =
      ∑ i ∈ S, ∑ j ∈ S, w i * w j * min (a i) (a j)
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L22–38](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L22-L38)

~~~~text
**等价命题 $S_=$（UNRESOLVED）。** 对每个整数 $M\ge1$，下列有理数 $\mathcal J_M$ 不超过 $11/250$。用非负实变量 $z$，令
$$
 U_{\ell,d,e,a,b,f}(z)=
 \sum_{\substack{x\in X_M,\ \ell_x=\ell\\ ad\mid m_x,\ be\mid n_x,\ f\mid r_x\\
 z h_x\le d H_x,\ z g_x\le e H_x}}
 \frac{I(r_x)c(h_x,g_x)}{H_x}.
$$
对正整数 $d,e,a,b,f\le M$ 取和，$\ell$ 遍历不超过 $M$ 的奇素数，
$$
 \mathcal J_M=
 \sum_\ell\kappa_\ell
 \sum_{d,e}\frac1{I(de)}
 \sum_{\substack{a,b,f\\ (f,de)=1}}
 \mu(a)\mu(b)\mu(f)\left(\prod_{q\mid f}\delta_q\right)
 \int_0^\infty U_{\ell,d,e,a,b,f}(z)^2\,dz .\tag{E2}
$$
每个积分是按有理断点排序后的有限阶梯和。必须在有限 $M$ 内合计带符号的项。本文不对任何无穷级数作有符号重排。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L80–80](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L80-L80)

~~~~text
两端原有的 $I(r_p)I(r_q)$ 所以正好变成 $I([r_p,r_q])$。最后，对 $z$ 的四个上界取交集，长度恰为 (E4) 分子。这证明 (E2) 为该有限面板的原始费用，连同全部有序 pair 和对角。
~~~~

等价实现原文的有限阶梯积分。stepIntegral 对不同断点 z 逐一取 z 减去前一断点的宽度，首段从 0 开始，乘以右端函数值。各阶梯右闭，最大断点之外函数为零。用实数包含全部有理断点。允许重复断点与任意实数权重。

实例见 `AC.Small.stair_example`。

## F6 · `AC.cancel_axis`

[`A303656lean/Cancel.lean` L28](A303656lean/Cancel.lean#L28)

```lean
theorem cancel_axis {u M : ℕ} (hu : 0 < u) (hm : u ≤ M) (d : ℕ) :
    (∑ a ∈ upto M, if a*d ∣ u then mu a else 0) = if d = u then 1 else 0
```

```text
@AC.cancel_axis : ∀ {u M : ℕ},
  0 < u → u ≤ M → ∀ (d : ℕ), (∑ a ∈ AC.upto M, if a * d ∣ u then AC.mu a else 0) = if d = u then 1 else 0
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L69–74](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L69-L74)

~~~~text
固定有序项，在 (E2) 展开平方。先对 $a,b$ 用 Möbius 相消，得到
$$
 \mathbf1_{d\mid u}\sum_{a\mid u/d}\mu(a)=\mathbf1_{d=u},\qquad
 \mathbf1_{e\mid v}\sum_{b\mid v/e}\mu(b)=\mathbf1_{e=v},
$$
其中不整除时左式约定为零。此时 $d,e$ 的每个素因子都整除 $\gcd(r_p,r_q)$，故
~~~~

等价。以 1..M 上的条件求和表达除法不整除时的零值，两轴复用，证明只在 d=u 时为 1。

实例见 `AC.Small.cancellation_example`。

## F6 · `AC.cancel_shared`

[`A303656lean/Cancel.lean` L81](A303656lean/Cancel.lean#L81)

```lean
theorem cancel_shared {r m M : ℕ} (hr : 0 < r) (hM : r ≤ M)
    (hm : 0 < m) (hs : m.primeFactors ⊆ r.primeFactors) :
    (1 / I m) * (∑ f ∈ upto M,
      if f ∣ r then (if f.Coprime m then mu f * deltaProd f else 0) else 0) = 1 / I r
```

```text
@AC.cancel_shared : ∀ {r m M : ℕ},
  0 < r →
    r ≤ M →
      0 < m →
        m.primeFactors ⊆ r.primeFactors →
          (1 / AC.I m * ∑ f ∈ AC.upto M, if f ∣ r then if f.Coprime m then AC.mu f * AC.deltaProd f else 0 else 0) =
            1 / AC.I r
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L74–80](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L74-L80)

~~~~text
其中不整除时左式约定为零。此时 $d,e$ 的每个素因子都整除 $\gcd(r_p,r_q)$，故
$$
 \frac1{I(de)}
 \sum_{\substack{f\mid\gcd(r_p,r_q)\\(f,de)=1}}
 \mu(f)\prod_{q'\mid f}\delta_{q'}=\frac1{I(\gcd(r_p,r_q))}.
$$
两端原有的 $I(r_p)I(r_q)$ 所以正好变成 $I([r_p,r_q])$。最后，对 $z$ 的四个上界取交集，长度恰为 (E4) 分子。这证明 (E2) 为该有限面板的原始费用，连同全部有序 pair 和对角。
~~~~

等价。r 为低位共同周期的 gcd，m=de。仅需不同素因子集合的包含，保留 f 与 m 互素条件。

实例见 `AC.Small.cancellation_example`。

## F6 · `AC.Energy.collapse`

[`A303656lean/FiveSum.lean` L54](A303656lean/FiveSum.lean#L54)

```lean
theorem collapse {M u v r : ℕ} (hu : u ∈ upto M) (hv : v ∈ upto M)
    (hr : r ∈ upto M) (hs : (u*v).primeFactors ⊆ r.primeFactors) (P : ℕ → ℕ → ℝ) :
    sum5 M (fun d e a b f =>
      coeff d e a b f * (P d e * bit (a*d ∣ u) * bit (b*e ∣ v) * bit (f ∣ r))) =
      P u v / I r
```

```text
@AC.Energy.collapse : ∀ {M u v r : ℕ},
  u ∈ AC.upto M →
    v ∈ AC.upto M →
      r ∈ AC.upto M →
        (u * v).primeFactors ⊆ r.primeFactors →
          ∀ (P : ℕ → ℕ → ℝ),
            (AC.Energy.sum5 M fun d e a b f =>
                AC.Energy.coeff d e a b f * (P d e * AC.bit (a * d ∣ u) * AC.bit (b * e ∣ v) * AC.bit (f ∣ r))) =
              P u v / AC.I r
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L69–80](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L69-L80)

~~~~text
固定有序项，在 (E2) 展开平方。先对 $a,b$ 用 Möbius 相消，得到
$$
 \mathbf1_{d\mid u}\sum_{a\mid u/d}\mu(a)=\mathbf1_{d=u},\qquad
 \mathbf1_{e\mid v}\sum_{b\mid v/e}\mu(b)=\mathbf1_{e=v},
$$
其中不整除时左式约定为零。此时 $d,e$ 的每个素因子都整除 $\gcd(r_p,r_q)$，故
$$
 \frac1{I(de)}
 \sum_{\substack{f\mid\gcd(r_p,r_q)\\(f,de)=1}}
 \mu(f)\prod_{q'\mid f}\delta_{q'}=\frac1{I(\gcd(r_p,r_q))}.
$$
两端原有的 $I(r_p)I(r_q)$ 所以正好变成 $I([r_p,r_q])$。最后，对 $z$ 的四个上界取交集，长度恰为 (E4) 分子。这证明 (E2) 为该有限面板的原始费用，连同全部有序 pair 和对角。
~~~~

更强。将三组相消合在同一个有限五重和中，保留任意与 a,b,f 无关的函数 P(d,e)。coeff 用互素过滤指标，sum5 的各指标均为 1..M。

实例见 `AC.Small.opposite_axes`。

## F6 · `AC.Energy.signed_pair`

[`A303656lean/EnergyPair.lean` L60](A303656lean/EnergyPair.lean#L60)

```lean
theorem signed_pair {A B : Grid} {M : ℕ} (ha : A.D ≤ M) (c : Grid → ℝ) (k : ℕ) :
    sum5 M (packet A B c k) = c A * c B * A.core B k
```

```text
@AC.Energy.signed_pair : ∀ {A B : AC.Grid} {M : ℕ},
  A.D ≤ M → ∀ (c : AC.Grid → ℝ) (k : ℕ), AC.Energy.sum5 M (AC.Energy.packet A B c k) = c A * c B * A.core B k
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L22–38](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L22-L38)

~~~~text
**等价命题 $S_=$（UNRESOLVED）。** 对每个整数 $M\ge1$，下列有理数 $\mathcal J_M$ 不超过 $11/250$。用非负实变量 $z$，令
$$
 U_{\ell,d,e,a,b,f}(z)=
 \sum_{\substack{x\in X_M,\ \ell_x=\ell\\ ad\mid m_x,\ be\mid n_x,\ f\mid r_x\\
 z h_x\le d H_x,\ z g_x\le e H_x}}
 \frac{I(r_x)c(h_x,g_x)}{H_x}.
$$
对正整数 $d,e,a,b,f\le M$ 取和，$\ell$ 遍历不超过 $M$ 的奇素数，
$$
 \mathcal J_M=
 \sum_\ell\kappa_\ell
 \sum_{d,e}\frac1{I(de)}
 \sum_{\substack{a,b,f\\ (f,de)=1}}
 \mu(a)\mu(b)\mu(f)\left(\prod_{q\mid f}\delta_q\right)
 \int_0^\infty U_{\ell,d,e,a,b,f}(z)^2\,dz .\tag{E2}
$$
每个积分是按有理断点排序后的有限阶梯和。必须在有限 $M$ 内合计带符号的项。本文不对任何无穷级数作有符号重排。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L63–80](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L63-L80)

~~~~text
后两个候选各自至多是对应较长轴的 $u$ 或 $v$，故 $uv$ 可省。**这一步只针对两端均取 $1/H$。** 当 $p=q$ 也按该公式算，得到 $H_p/L_p$，对应的原始费用恰为 $1/(H_p L_p)$。因而包括真实自配对在内，所有有序项可共用
$$
 C^*_{pq}=\frac1{H_pH_q}\min\{uH_p/h_p,vH_p/g_p,uH_q/h_q,vH_q/g_q\} .\tag{E4}
$$
同一 $(h,g)$ 有 $c$ 个素数就确实出现 $c^2$ 次，不能只用 $c(c-1)$。

固定有序项，在 (E2) 展开平方。先对 $a,b$ 用 Möbius 相消，得到
$$
 \mathbf1_{d\mid u}\sum_{a\mid u/d}\mu(a)=\mathbf1_{d=u},\qquad
 \mathbf1_{e\mid v}\sum_{b\mid v/e}\mu(b)=\mathbf1_{e=v},
$$
其中不整除时左式约定为零。此时 $d,e$ 的每个素因子都整除 $\gcd(r_p,r_q)$，故
$$
 \frac1{I(de)}
 \sum_{\substack{f\mid\gcd(r_p,r_q)\\(f,de)=1}}
 \mu(f)\prod_{q'\mid f}\delta_{q'}=\frac1{I(\gcd(r_p,r_q))}.
$$
两端原有的 $I(r_p)I(r_q)$ 所以正好变成 $I([r_p,r_q])$。最后，对 $z$ 的四个上界取交集，长度恰为 (E4) 分子。这证明 (E2) 为该有限面板的原始费用，连同全部有序 pair 和对角。
~~~~

等价。对一个有序项展开 (E2)，计入两个权重和重叠长度。没有省略 de=1、f 非平凡或同一格重复的情况。

实例见 `AC.Small.opposite_axes`。

## F6 · `AC.Energy.integral_square`

[`A303656lean/Energy.lean` L65](A303656lean/Energy.lean#L65)

```lean
theorem integral_square (S : Finset Grid) (c : Grid → ℝ) (k d e a b f : ℕ) :
    integral S c k d e a b f = ∑ A ∈ S, ∑ B ∈ S,
      cost A c k d e a b f * cost B c k d e a b f * overlap A B d e
```

```text
AC.Energy.integral_square : ∀ (S : Finset AC.Grid) (c : AC.Grid → ℝ) (k d e a b f : ℕ),
  AC.Energy.integral S c k d e a b f =
    ∑ A ∈ S, ∑ B ∈ S, AC.Energy.cost A c k d e a b f * AC.Energy.cost B c k d e a b f * AC.Energy.overlap A B d e
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L22–38](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L22-L38)

~~~~text
**等价命题 $S_=$（UNRESOLVED）。** 对每个整数 $M\ge1$，下列有理数 $\mathcal J_M$ 不超过 $11/250$。用非负实变量 $z$，令
$$
 U_{\ell,d,e,a,b,f}(z)=
 \sum_{\substack{x\in X_M,\ \ell_x=\ell\\ ad\mid m_x,\ be\mid n_x,\ f\mid r_x\\
 z h_x\le d H_x,\ z g_x\le e H_x}}
 \frac{I(r_x)c(h_x,g_x)}{H_x}.
$$
对正整数 $d,e,a,b,f\le M$ 取和，$\ell$ 遍历不超过 $M$ 的奇素数，
$$
 \mathcal J_M=
 \sum_\ell\kappa_\ell
 \sum_{d,e}\frac1{I(de)}
 \sum_{\substack{a,b,f\\ (f,de)=1}}
 \mu(a)\mu(b)\mu(f)\left(\prod_{q\mid f}\delta_q\right)
 \int_0^\infty U_{\ell,d,e,a,b,f}(z)^2\,dz .\tag{E2}
$$
每个积分是按有理断点排序后的有限阶梯和。必须在有限 $M$ 内合计带符号的项。本文不对任何无穷级数作有符号重排。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L80–80](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L80-L80)

~~~~text
两端原有的 $I(r_p)I(r_q)$ 所以正好变成 $I([r_p,r_q])$。最后，对 $z$ 的四个上界取交集，长度恰为 (E4) 分子。这证明 (E2) 为该有限面板的原始费用，连同全部有序 pair 和对角。
~~~~

等价。U 使用原文的三项整除与两项实不等式，row 已负责筛选相同 top。额外的零权断点不改变分段积分。

实例见 `AC.Small.stair_example`、`AC.Small.E2_example`。

## F6 · `AC.Energy.J_eq`

[`A303656lean/Energy.lean` L92](A303656lean/Energy.lean#L92)

```lean
theorem J_eq (M : ℕ) (c : Grid → ℝ) :
    J M c = cellBill (cells M) c
```

```text
AC.Energy.J_eq : ∀ (M : ℕ) (c : AC.Grid → ℝ), AC.Energy.J M c = AC.cellBill (AC.cells M) c
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L22–38](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L22-L38)

~~~~text
**等价命题 $S_=$（UNRESOLVED）。** 对每个整数 $M\ge1$，下列有理数 $\mathcal J_M$ 不超过 $11/250$。用非负实变量 $z$，令
$$
 U_{\ell,d,e,a,b,f}(z)=
 \sum_{\substack{x\in X_M,\ \ell_x=\ell\\ ad\mid m_x,\ be\mid n_x,\ f\mid r_x\\
 z h_x\le d H_x,\ z g_x\le e H_x}}
 \frac{I(r_x)c(h_x,g_x)}{H_x}.
$$
对正整数 $d,e,a,b,f\le M$ 取和，$\ell$ 遍历不超过 $M$ 的奇素数，
$$
 \mathcal J_M=
 \sum_\ell\kappa_\ell
 \sum_{d,e}\frac1{I(de)}
 \sum_{\substack{a,b,f\\ (f,de)=1}}
 \mu(a)\mu(b)\mu(f)\left(\prod_{q\mid f}\delta_q\right)
 \int_0^\infty U_{\ell,d,e,a,b,f}(z)^2\,dz .\tag{E2}
$$
每个积分是按有理断点排序后的有限阶梯和。必须在有限 $M$ 内合计带符号的项。本文不对任何无穷级数作有符号重排。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L69–80](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L69-L80)

~~~~text
固定有序项，在 (E2) 展开平方。先对 $a,b$ 用 Möbius 相消，得到
$$
 \mathbf1_{d\mid u}\sum_{a\mid u/d}\mu(a)=\mathbf1_{d=u},\qquad
 \mathbf1_{e\mid v}\sum_{b\mid v/e}\mu(b)=\mathbf1_{e=v},
$$
其中不整除时左式约定为零。此时 $d,e$ 的每个素因子都整除 $\gcd(r_p,r_q)$，故
$$
 \frac1{I(de)}
 \sum_{\substack{f\mid\gcd(r_p,r_q)\\(f,de)=1}}
 \mu(f)\prod_{q'\mid f}\delta_{q'}=\frac1{I(\gcd(r_p,r_q))}.
$$
两端原有的 $I(r_p)I(r_q)$ 所以正好变成 $I([r_p,r_q])$。最后，对 $z$ 的四个上界取交集，长度恰为 (E4) 分子。这证明 (E2) 为该有限面板的原始费用，连同全部有序 pair 和对角。
~~~~

更强。任意实数阶格系数皆可，完整 X_M 筛掉 D≤1、D>M 或偶数轴，heads 是所有不超过 M 的奇素数。coeff 把 1/I(de) 按分配律移入有限和，互素条件外系数为零。

实例见 `AC.Small.E2_example`。

## F6 · `AC.Energy.E2_finite`

[`A303656lean/Energy.lean` L99](A303656lean/Energy.lean#L99)

```lean
theorem E2_finite {M : ℕ} {V : Panel} (hv : ∀ p ∈ V, p.grid.D ≤ M) :
    J M (multiplicity V) = tailBill V
```

```text
@AC.Energy.E2_finite : ∀ {M : ℕ} {V : AC.Panel},
  (∀ p ∈ V, p.grid.D ≤ M) → AC.Energy.J M (AC.multiplicity V) = AC.tailBill V
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L55–59](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L55-L59)

~~~~text
**归约定理。** $S_=\iff\mathrm T$，且 $S_+\Rightarrow S_=$。$S_+$ 限于 $h=g$ 的子阵时，(E3) 的几何平均与 inflation 两步都没有损失。$S_=$ 只需非严格不等式。

## 2. 为什么是等价（P-NTAIL-05 证明）

暂时在任意有限面板内计数，用其实际计数代替 $c$。同轮 $p,q$ 令 $u=\gcd(m_p,m_q),v=\gcd(n_p,n_q)$。按 [TARGET.md §2](TARGET.md)，乘上权重分母 $H_p H_q$ 后，(9) 的 pair 取最小值的三个候选变成
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L69–82](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L69-L82)

~~~~text
固定有序项，在 (E2) 展开平方。先对 $a,b$ 用 Möbius 相消，得到
$$
 \mathbf1_{d\mid u}\sum_{a\mid u/d}\mu(a)=\mathbf1_{d=u},\qquad
 \mathbf1_{e\mid v}\sum_{b\mid v/e}\mu(b)=\mathbf1_{e=v},
$$
其中不整除时左式约定为零。此时 $d,e$ 的每个素因子都整除 $\gcd(r_p,r_q)$，故
$$
 \frac1{I(de)}
 \sum_{\substack{f\mid\gcd(r_p,r_q)\\(f,de)=1}}
 \mu(f)\prod_{q'\mid f}\delta_{q'}=\frac1{I(\gcd(r_p,r_q))}.
$$
两端原有的 $I(r_p)I(r_q)$ 所以正好变成 $I([r_p,r_q])$。最后，对 $z$ 的四个上界取交集，长度恰为 (E4) 分子。这证明 (E2) 为该有限面板的原始费用，连同全部有序 pair 和对角。

回到 (E1)。$D\le M$ 的面板有限，每个格子由有限整数的不同素因子组成，随 $M$ 增大包含任一指定有限面板。故 T 推出各 $\mathcal J_M<11/250$。反向，任意有限 $V$ 之外还可加一个 $p>10^7$ 的惰性素数，取 $4$ 乘所有已排除素数及 $p\le10^7$ 素数的积再减 1，必有 $3\bmod4$ 的新素因子。选 $M$ 容纳扩展面板，费用至少增加严格正的自配对。于是 $B_V<\mathcal J_M\le11/250$。这一论证也说明为什么不能把 T 的有限集严格界直接改写为无穷和严格小于阈值。
~~~~

等价。有限 V 中精确阶重数替代 c，有符号的重排全在给定有限 M 内。无需对 p 值预设上限。

实例见 `AC.Small.E2_example`、`AC.Small.actual_tail_nonempty`。

## F6 · `AC.Energy.P05`

[`A303656lean/Energy.lean` L105](A303656lean/Energy.lean#L105)

```lean
theorem P05 (L : ℕ) (b : ℝ) : TailBound L b ↔ EqualCondition L b
```

```text
AC.Energy.P05 : ∀ (L : ℕ) (b : ℝ), AC.TailBound L b ↔ AC.Energy.EqualCondition L b
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L22–38](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L22-L38)

~~~~text
**等价命题 $S_=$（UNRESOLVED）。** 对每个整数 $M\ge1$，下列有理数 $\mathcal J_M$ 不超过 $11/250$。用非负实变量 $z$，令
$$
 U_{\ell,d,e,a,b,f}(z)=
 \sum_{\substack{x\in X_M,\ \ell_x=\ell\\ ad\mid m_x,\ be\mid n_x,\ f\mid r_x\\
 z h_x\le d H_x,\ z g_x\le e H_x}}
 \frac{I(r_x)c(h_x,g_x)}{H_x}.
$$
对正整数 $d,e,a,b,f\le M$ 取和，$\ell$ 遍历不超过 $M$ 的奇素数，
$$
 \mathcal J_M=
 \sum_\ell\kappa_\ell
 \sum_{d,e}\frac1{I(de)}
 \sum_{\substack{a,b,f\\ (f,de)=1}}
 \mu(a)\mu(b)\mu(f)\left(\prod_{q\mid f}\delta_q\right)
 \int_0^\infty U_{\ell,d,e,a,b,f}(z)^2\,dz .\tag{E2}
$$
每个积分是按有理断点排序后的有限阶梯和。必须在有限 $M$ 内合计带符号的项。本文不对任何无穷级数作有符号重排。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L55–59](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L55-L59)

~~~~text
**归约定理。** $S_=\iff\mathrm T$，且 $S_+\Rightarrow S_=$。$S_+$ 限于 $h=g$ 的子阵时，(E3) 的几何平均与 inflation 两步都没有损失。$S_=$ 只需非严格不等式。

## 2. 为什么是等价（P-NTAIL-05 证明）

暂时在任意有限面板内计数，用其实际计数代替 $c$。同轮 $p,q$ 令 $u=\gcd(m_p,m_q),v=\gcd(n_p,n_q)$。按 [TARGET.md §2](TARGET.md)，乘上权重分母 $H_p H_q$ 后，(9) 的 pair 取最小值的三个候选变成
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L82–82](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L82-L82)

~~~~text
回到 (E1)。$D\le M$ 的面板有限，每个格子由有限整数的不同素因子组成，随 $M$ 增大包含任一指定有限面板。故 T 推出各 $\mathcal J_M<11/250$。反向，任意有限 $V$ 之外还可加一个 $p>10^7$ 的惰性素数，取 $4$ 乘所有已排除素数及 $p\le10^7$ 素数的积再减 1，必有 $3\bmod4$ 的新素因子。选 $M$ 容纳扩展面板，费用至少增加严格正的自配对。于是 $B_V<\mathcal J_M\le11/250$。这一论证也说明为什么不能把 T 的有限集严格界直接改写为无穷和严格小于阈值。
~~~~

更强。在任意下截断 L 和实阈值 b，左侧逐有限面板严格，右侧逐 M 非严格。使用 E1 的 Möbius 公式。

实例见 `AC.Small.E2_example`。

## F6 · `AC.Energy.T_iff_equal`

[`A303656lean/Energy.lean` L109](A303656lean/Energy.lean#L109)

```lean
theorem T_iff_equal : TailCondition ↔ EqualCondition (10^7) (11 / 250)
```

```text
AC.Energy.T_iff_equal : AC.TailCondition ↔ AC.Energy.EqualCondition (10 ^ 7) (11 / 250)
```

[`analysis/persistent/n-tail-20261213/TARGET.md` L41–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L41-L54)

~~~~text
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
$$
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L22–38](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L22-L38)

~~~~text
**等价命题 $S_=$（UNRESOLVED）。** 对每个整数 $M\ge1$，下列有理数 $\mathcal J_M$ 不超过 $11/250$。用非负实变量 $z$，令
$$
 U_{\ell,d,e,a,b,f}(z)=
 \sum_{\substack{x\in X_M,\ \ell_x=\ell\\ ad\mid m_x,\ be\mid n_x,\ f\mid r_x\\
 z h_x\le d H_x,\ z g_x\le e H_x}}
 \frac{I(r_x)c(h_x,g_x)}{H_x}.
$$
对正整数 $d,e,a,b,f\le M$ 取和，$\ell$ 遍历不超过 $M$ 的奇素数，
$$
 \mathcal J_M=
 \sum_\ell\kappa_\ell
 \sum_{d,e}\frac1{I(de)}
 \sum_{\substack{a,b,f\\ (f,de)=1}}
 \mu(a)\mu(b)\mu(f)\left(\prod_{q\mid f}\delta_q\right)
 \int_0^\infty U_{\ell,d,e,a,b,f}(z)^2\,dz .\tag{E2}
$$
每个积分是按有理断点排序后的有限阶梯和。必须在有限 $M$ 内合计带符号的项。本文不对任何无穷级数作有符号重排。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L55–59](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L55-L59)

~~~~text
**归约定理。** $S_=\iff\mathrm T$，且 $S_+\Rightarrow S_=$。$S_+$ 限于 $h=g$ 的子阵时，(E3) 的几何平均与 inflation 两步都没有损失。$S_=$ 只需非严格不等式。

## 2. 为什么是等价（P-NTAIL-05 证明）

暂时在任意有限面板内计数，用其实际计数代替 $c$。同轮 $p,q$ 令 $u=\gcd(m_p,m_q),v=\gcd(n_p,n_q)$。按 [TARGET.md §2](TARGET.md)，乘上权重分母 $H_p H_q$ 后，(9) 的 pair 取最小值的三个候选变成
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L82–82](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L82-L82)

~~~~text
回到 (E1)。$D\le M$ 的面板有限，每个格子由有限整数的不同素因子组成，随 $M$ 增大包含任一指定有限面板。故 T 推出各 $\mathcal J_M<11/250$。反向，任意有限 $V$ 之外还可加一个 $p>10^7$ 的惰性素数，取 $4$ 乘所有已排除素数及 $p\le10^7$ 素数的积再减 1，必有 $3\bmod4$ 的新素因子。选 $M$ 容纳扩展面板，费用至少增加严格正的自配对。于是 $B_V<\mathcal J_M\le11/250$。这一论证也说明为什么不能把 T 的有限集严格界直接改写为无穷和严格小于阈值。
~~~~

原文等价式的直接特化。0.044=11/250 在 Lean 中精确化简。仅证两命题等价，未断言其中任一个成立。

实例见 `AC.Small.E2_example`、`AC.Small.actual_tail_nonempty`。

## F6 · `AC.Positive.b_pos`

[`A303656lean/LocalPositive.lean` L134](A303656lean/LocalPositive.lean#L134)

```lean
theorem b_pos {d e : ℕ} (hd : 0 < d) (he : 0 < e) :
    0 < ∑ a ∈ d.divisors, ∑ t ∈ e.divisors, mu (d/a) * mu (e/t) * (√((a*t : ℕ) : ℝ) / I (a*t))
```

```text
@AC.Positive.b_pos : ∀ {d e : ℕ},
  0 < d → 0 < e → 0 < ∑ a ∈ d.divisors, ∑ t ∈ e.divisors, AC.mu (d / a) * AC.mu (e / t) * (√↑(a * t) / AC.I (a * t))
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L40–46](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L40-L46)

~~~~text
**充分命题 $S_+$（UNRESOLVED）。** 定义只用两个整除参数的非负量
$$
 \begin{aligned}
 b(d,e)&=\sum_{a\mid d,\ b'\mid e}\mu(d/a)\mu(e/b')\frac{\sqrt{ab'}}{I(ab')},\\
 Z_{\ell,d,e}(M)&=\sum_{\substack{x\in X_M,\ \ell_x=\ell\\d\mid m_x,\ e\mid n_x}}
 \frac{I(r_x)c(h_x,g_x)}{(H_x^2 h_x g_x)^{1/4}} .
 \end{aligned}
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L96–106](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L96-L106)

~~~~text
对 $F(d,e)=\sqrt{de}/I(de)$ 作二维整除反演，$F(u,v)=\sum_{d\mid u,e\mid v}b(d,e)$。证明 $b>0$ 只需看各奇素数 $q$。记 $B=\sqrt q,\ \gamma=1-\delta_q$。局部函数为 $F(1,1)=1$，其余 $F(q^i,q^j)=\gamma B^{i+j}$。故局部 $b$ 为
$$
 \begin{cases}
 1 &(i,j)=(0,0),\\
 \gamma B-1 &(i,j)=(1,0),(0,1),\\
 \gamma B^{i+j-1}(B-1)& ij=0,\ i+j\ge2,\\
 \delta_q+\gamma(B-1)^2 &(i,j)=(1,1),\\
 \gamma B^{i+j-2}(B-1)^2 & i,j\ge1,\ i+j\ge3 .
 \end{cases}
$$
$\gamma B>1$ 因小素数最小为 3 且 $\gamma=3/4$，大素数至少为 37 且 $\gamma=1/2$。乘性来自两变量逐素数的独立相消。将正系数代回并对有序项求和，正是 (E3) 的有限截断，故 $S_+$ 充分。与 R01 §7 (11) 的不同点在于同时保留两个低位约数、对称处理两条轴、并使同一权重包括对角。这里给的是新的充分输入，未声称它逐项优于单轴式。
~~~~

对该步骤的加强。原式的二元 Möbius 和，实数根号。证明对全部正 d,e 成立，含未进入奇阶格求和的偶数。依赖 mixed_mult 和素数幂差分，未把正性设为输入。

实例见 `AC.Small.coeff_example`。

## F6 · `AC.Positive.cap_bound`

[`A303656lean/Geometric.lean` L55](A303656lean/Geometric.lean#L55)

```lean
theorem cap_bound (A B : Grid) (k : ℕ) : A.core B k ≤ cap A B k
```

```text
AC.Positive.cap_bound : ∀ (A B : AC.Grid) (k : ℕ), A.core B k ≤ AC.Positive.cap A B k
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L84–94](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L84-L94)

~~~~text
## 3. 全正的两轴输入（P-NTAIL-05 证明）

(E4) 的四数最小值不超过几何平均，故
$$
 C^*_{pq}\le\frac{\sqrt{uv}}{(H_p^2 h_p g_p)^{1/4}(H_q^2 h_q g_q)^{1/4}}.
$$
同时 $\operatorname{rad}(uv)\mid\gcd(r_p,r_q)$，其中 $\operatorname{rad}$ 是不同素因子之积。于是
$$
 I([r_p,r_q])\le I(r_p) I(r_q)/I(uv).
$$
这一放宽只在某个低位素因子同时存在于两端、但不在任何同轴 gcd 中时多付。若两端各自等阶，$u=v=\gcd(r_p,r_q)$，两步都等号。
~~~~

等价的逐对乘积界。core 是 I([r,s]) C*，cap 是两份单格权重乘 √(uv)/I(uv)。证明不要求同 top，可先用任意给定 k 去掉两端的 k 份。

实例见 `AC.Small.nonSquare31`。

## F6 · `AC.Positive.cap_exact`

[`A303656lean/Geometric.lean` L76](A303656lean/Geometric.lean#L76)

```lean
theorem cap_exact {A B : Grid} (ha : A.h = A.g) (hb : B.h = B.g) (k : ℕ) :
    A.core B k = cap A B k
```

```text
@AC.Positive.cap_exact : ∀ {A B : AC.Grid}, A.h = A.g → B.h = B.g → ∀ (k : ℕ), A.core B k = AC.Positive.cap A B k
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L86–94](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L86-L94)

~~~~text
(E4) 的四数最小值不超过几何平均，故
$$
 C^*_{pq}\le\frac{\sqrt{uv}}{(H_p^2 h_p g_p)^{1/4}(H_q^2 h_q g_q)^{1/4}}.
$$
同时 $\operatorname{rad}(uv)\mid\gcd(r_p,r_q)$，其中 $\operatorname{rad}$ 是不同素因子之积。于是
$$
 I([r_p,r_q])\le I(r_p) I(r_q)/I(uv).
$$
这一放宽只在某个低位素因子同时存在于两端、但不在任何同轴 gcd 中时多付。若两端各自等阶，$u=v=\gcd(r_p,r_q)$，两步都等号。
~~~~

对该步骤的加强。在 h=g、h′=g′ 时 core 和 cap 相等，允许两端不同阶。一般 k 的结论包含原文同 top 取值。

实例见 `AC.Small.E3_example`。

## F6 · `AC.Positive.Z_zero`

[`A303656lean/PositiveForm.lean` L52](A303656lean/PositiveForm.lean#L52)

```lean
theorem Z_zero {S : Finset Grid} {M : ℕ} (hs : S ⊆ cells M)
    (c : Grid → ℝ) (k d e : ℕ) (he : ¬ (d ∈ odds M ∧ e ∈ odds M)) :
    Z S c k d e = 0
```

```text
@AC.Positive.Z_zero : ∀ {S : Finset AC.Grid} {M : ℕ},
  S ⊆ AC.cells M → ∀ (c : AC.Grid → ℝ) (k d e : ℕ), ¬(d ∈ AC.odds M ∧ e ∈ AC.odds M) → AC.Positive.Z S c k d e = 0
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L40–53](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L40-L53)

~~~~text
**充分命题 $S_+$（UNRESOLVED）。** 定义只用两个整除参数的非负量
$$
 \begin{aligned}
 b(d,e)&=\sum_{a\mid d,\ b'\mid e}\mu(d/a)\mu(e/b')\frac{\sqrt{ab'}}{I(ab')},\\
 Z_{\ell,d,e}(M)&=\sum_{\substack{x\in X_M,\ \ell_x=\ell\\d\mid m_x,\ e\mid n_x}}
 \frac{I(r_x)c(h_x,g_x)}{(H_x^2 h_x g_x)^{1/4}} .
 \end{aligned}
$$
命题是**一个**关于 (E1) 的平方和估计
$$
 \mathcal T:=\lim_{M\to\infty}\sum_{\ell}\kappa_\ell\sum_{d,e\ge1}
 b(d,e)\, Z_{\ell,d,e}(M)^2\ \le\ 11/250 .\tag{E3}
$$
每个系数正，故可把极限理解为所有有限截断的上确界，允许其为无穷。没有 prime pair、目标、行、低位分布或揭示过程出现在输入中。用单个 $Z$ 同时统计所有不同阶比，代价是下文的几何平均放宽。
~~~~

对该步骤的加强。证明 (E3) 只须取 d,e 为 M 以内奇数，其余 Z 自动为零。S 可为 X_M 的任意子集，代入指定 top 的 row 即原文。

实例见 `AC.Small.nonSquare31`。

## F6 · `AC.Positive.E3_bound`

[`A303656lean/Plus.lean` L73](A303656lean/Plus.lean#L73)

```lean
theorem E3_bound {c : Grid → ℝ} (hc : ∀ A, 0 ≤ c A) (M : ℕ) :
    cellBill (cells M) c ≤ Tplus M c
```

```text
@AC.Positive.E3_bound : ∀ {c : AC.Grid → ℝ},
  (∀ (A : AC.Grid), 0 ≤ c A) → ∀ (M : ℕ), AC.cellBill (AC.cells M) c ≤ AC.Positive.Tplus M c
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L40–55](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L40-L55)

~~~~text
**充分命题 $S_+$（UNRESOLVED）。** 定义只用两个整除参数的非负量
$$
 \begin{aligned}
 b(d,e)&=\sum_{a\mid d,\ b'\mid e}\mu(d/a)\mu(e/b')\frac{\sqrt{ab'}}{I(ab')},\\
 Z_{\ell,d,e}(M)&=\sum_{\substack{x\in X_M,\ \ell_x=\ell\\d\mid m_x,\ e\mid n_x}}
 \frac{I(r_x)c(h_x,g_x)}{(H_x^2 h_x g_x)^{1/4}} .
 \end{aligned}
$$
命题是**一个**关于 (E1) 的平方和估计
$$
 \mathcal T:=\lim_{M\to\infty}\sum_{\ell}\kappa_\ell\sum_{d,e\ge1}
 b(d,e)\, Z_{\ell,d,e}(M)^2\ \le\ 11/250 .\tag{E3}
$$
每个系数正，故可把极限理解为所有有限截断的上确界，允许其为无穷。没有 prime pair、目标、行、低位分布或揭示过程出现在输入中。用单个 $Z$ 同时统计所有不同阶比，代价是下文的几何平均放宽。

**归约定理。** $S_=\iff\mathrm T$，且 $S_+\Rightarrow S_=$。$S_+$ 限于 $h=g$ 的子阵时，(E3) 的几何平均与 inflation 两步都没有损失。$S_=$ 只需非严格不等式。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L106–106](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L106-L106)

~~~~text
$\gamma B>1$ 因小素数最小为 3 且 $\gamma=3/4$，大素数至少为 37 且 $\gamma=1/2$。乘性来自两变量逐素数的独立相消。将正系数代回并对有序项求和，正是 (E3) 的有限截断，故 $S_+$ 充分。与 R01 §7 (11) 的不同点在于同时保留两个低位约数、对称处理两条轴、并使同一权重包括对角。这里给的是新的充分输入，未声称它逐项优于单轴式。
~~~~

对该步骤的加强。(E3) 有限截断充分界，适用于任意非负实计数 c。Tplus 用显式双重约数和及平方。c 取 E1 时得到原文，对有限面板则取实际格子数。

实例见 `AC.Small.nonSquare31`、`AC.Small.positive_cut_example`。

## F6 · `AC.Positive.E3_panel`

[`A303656lean/PlusPanel.lean` L18](A303656lean/PlusPanel.lean#L18)

```lean
theorem Positive.E3_panel {M : ℕ} {V : Panel} (hv : ∀ p ∈ V, p.grid.D ≤ M) :
    tailBill V ≤ Tplus M (multiplicity V)
```

```text
@AC.Positive.E3_panel : ∀ {M : ℕ} {V : AC.Panel},
  (∀ p ∈ V, p.grid.D ≤ M) → AC.tailBill V ≤ AC.Positive.Tplus M (AC.multiplicity V)
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L40–53](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L40-L53)

~~~~text
**充分命题 $S_+$（UNRESOLVED）。** 定义只用两个整除参数的非负量
$$
 \begin{aligned}
 b(d,e)&=\sum_{a\mid d,\ b'\mid e}\mu(d/a)\mu(e/b')\frac{\sqrt{ab'}}{I(ab')},\\
 Z_{\ell,d,e}(M)&=\sum_{\substack{x\in X_M,\ \ell_x=\ell\\d\mid m_x,\ e\mid n_x}}
 \frac{I(r_x)c(h_x,g_x)}{(H_x^2 h_x g_x)^{1/4}} .
 \end{aligned}
$$
命题是**一个**关于 (E1) 的平方和估计
$$
 \mathcal T:=\lim_{M\to\infty}\sum_{\ell}\kappa_\ell\sum_{d,e\ge1}
 b(d,e)\, Z_{\ell,d,e}(M)^2\ \le\ 11/250 .\tag{E3}
$$
每个系数正，故可把极限理解为所有有限截断的上确界，允许其为无穷。没有 prime pair、目标、行、低位分布或揭示过程出现在输入中。用单个 $Z$ 同时统计所有不同阶比，代价是下文的几何平均放宽。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L59–59](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L59-L59)

~~~~text
暂时在任意有限面板内计数，用其实际计数代替 $c$。同轮 $p,q$ 令 $u=\gcd(m_p,m_q),v=\gcd(n_p,n_q)$。按 [TARGET.md §2](TARGET.md)，乘上权重分母 $H_p H_q$ 后，(9) 的 pair 取最小值的三个候选变成
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L106–106](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L106-L106)

~~~~text
$\gamma B>1$ 因小素数最小为 3 且 $\gamma=3/4$，大素数至少为 37 且 $\gamma=1/2$。乘性来自两变量逐素数的独立相消。将正系数代回并对有序项求和，正是 (E3) 的有限截断，故 $S_+$ 充分。与 R01 §7 (11) 的不同点在于同时保留两个低位约数、对称处理两条轴、并使同一权重包括对角。这里给的是新的充分输入，未声称它逐项优于单轴式。
~~~~

与有限面板上的相应结论等价。对任意有限 V 及足够大的 M，保留原式最大权重的 (9) 费用。通过 group_cells 和 E3_bound 化成 (E3) 上界。

实例见 `AC.Small.nonSquare31`。

## F6 · `AC.Positive.E3_equal_panel`

[`A303656lean/PlusPanel.lean` L23](A303656lean/PlusPanel.lean#L23)

```lean
theorem Positive.E3_equal_panel {M : ℕ} {V : Panel} (hv : ∀ p ∈ V, p.grid.D ≤ M)
    (he : ∀ p ∈ V, p.h = p.g) : tailBill V = Tplus M (multiplicity V)
```

```text
@AC.Positive.E3_equal_panel : ∀ {M : ℕ} {V : AC.Panel},
  (∀ p ∈ V, p.grid.D ≤ M) → (∀ p ∈ V, p.h = p.g) → AC.tailBill V = AC.Positive.Tplus M (AC.multiplicity V)
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L55–55](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L55-L55)

~~~~text
**归约定理。** $S_=\iff\mathrm T$，且 $S_+\Rightarrow S_=$。$S_+$ 限于 $h=g$ 的子阵时，(E3) 的几何平均与 inflation 两步都没有损失。$S_=$ 只需非严格不等式。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L94–94](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L94-L94)

~~~~text
这一放宽只在某个低位素因子同时存在于两端、但不在任何同轴 gcd 中时多付。若两端各自等阶，$u=v=\gcd(r_p,r_q)$，两步都等号。
~~~~

等价的有限面板版本。每个素数自身两阶相等，不要求不同素数之间同阶。两端逐对用 cap_exact。

实例见 `AC.Small.E3_example`。

## F6 · `AC.Positive.E3_mono`

[`A303656lean/Plus.lean` L92](A303656lean/Plus.lean#L92)

```lean
theorem E3_mono {c : Grid → ℝ} (hc : ∀ A, 0 ≤ c A) : Monotone (fun M => Tplus M c)
```

```text
@AC.Positive.E3_mono : ∀ {c : AC.Grid → ℝ}, (∀ (A : AC.Grid), 0 ≤ c A) → Monotone fun M => AC.Positive.Tplus M c
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L48–53](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L48-L53)

~~~~text
命题是**一个**关于 (E1) 的平方和估计
$$
 \mathcal T:=\lim_{M\to\infty}\sum_{\ell}\kappa_\ell\sum_{d,e\ge1}
 b(d,e)\, Z_{\ell,d,e}(M)^2\ \le\ 11/250 .\tag{E3}
$$
每个系数正，故可把极限理解为所有有限截断的上确界，允许其为无穷。没有 prime pair、目标、行、低位分布或揭示过程出现在输入中。用单个 $Z$ 同时统计所有不同阶比，代价是下文的几何平均放宽。
~~~~

对该步骤的加强。把极限解释为全体截断上确界的依据。对每个固定非负计数函数证明 M 递增时 Tplus 不减，包含所有 E1。

实例见 `AC.Small.E3_example`。

## F6 · `AC.Positive.plus_implies_equal`

[`A303656lean/Plus.lean` L103](A303656lean/Plus.lean#L103)

```lean
theorem plus_implies_equal {L : ℕ} {t : ℝ} (h : PlusCondition L t) :
    Energy.EqualCondition L t
```

```text
@AC.Positive.plus_implies_equal : ∀ {L : ℕ} {t : ℝ}, AC.Positive.PlusCondition L t → AC.Energy.EqualCondition L t
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L40–55](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L40-L55)

~~~~text
**充分命题 $S_+$（UNRESOLVED）。** 定义只用两个整除参数的非负量
$$
 \begin{aligned}
 b(d,e)&=\sum_{a\mid d,\ b'\mid e}\mu(d/a)\mu(e/b')\frac{\sqrt{ab'}}{I(ab')},\\
 Z_{\ell,d,e}(M)&=\sum_{\substack{x\in X_M,\ \ell_x=\ell\\d\mid m_x,\ e\mid n_x}}
 \frac{I(r_x)c(h_x,g_x)}{(H_x^2 h_x g_x)^{1/4}} .
 \end{aligned}
$$
命题是**一个**关于 (E1) 的平方和估计
$$
 \mathcal T:=\lim_{M\to\infty}\sum_{\ell}\kappa_\ell\sum_{d,e\ge1}
 b(d,e)\, Z_{\ell,d,e}(M)^2\ \le\ 11/250 .\tag{E3}
$$
每个系数正，故可把极限理解为所有有限截断的上确界，允许其为无穷。没有 prime pair、目标、行、低位分布或揭示过程出现在输入中。用单个 $Z$ 同时统计所有不同阶比，代价是下文的几何平均放宽。

**归约定理。** $S_=\iff\mathrm T$，且 $S_+\Rightarrow S_=$。$S_+$ 限于 $h=g$ 的子阵时，(E3) 的几何平均与 inflation 两步都没有损失。$S_=$ 只需非严格不等式。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L106–106](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L106-L106)

~~~~text
$\gamma B>1$ 因小素数最小为 3 且 $\gamma=3/4$，大素数至少为 37 且 $\gamma=1/2$。乘性来自两变量逐素数的独立相消。将正系数代回并对有序项求和，正是 (E3) 的有限截断，故 $S_+$ 充分。与 R01 §7 (11) 的不同点在于同时保留两个低位约数、对称处理两条轴、并使同一权重包括对角。这里给的是新的充分输入，未声称它逐项优于单轴式。
~~~~

等价，参数化下限 L 和实数阈值 t。PlusCondition 指所有 M≥1 的上界，按原文允许上确界为无穷，逐个有限 M 推出 EqualCondition。

实例见 `AC.Small.E3_example`、`AC.Small.positive_cut_example`。

## F6 · `AC.Positive.plus_implies_T`

[`A303656lean/Plus.lean` L109](A303656lean/Plus.lean#L109)

```lean
theorem plus_implies_T (h : PlusCondition (10^7) (11/250)) : TailCondition
```

```text
AC.Positive.plus_implies_T : AC.Positive.PlusCondition (10 ^ 7) (11 / 250) → AC.TailCondition
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L48–55](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L48-L55)

~~~~text
命题是**一个**关于 (E1) 的平方和估计
$$
 \mathcal T:=\lim_{M\to\infty}\sum_{\ell}\kappa_\ell\sum_{d,e\ge1}
 b(d,e)\, Z_{\ell,d,e}(M)^2\ \le\ 11/250 .\tag{E3}
$$
每个系数正，故可把极限理解为所有有限截断的上确界，允许其为无穷。没有 prime pair、目标、行、低位分布或揭示过程出现在输入中。用单个 $Z$ 同时统计所有不同阶比，代价是下文的几何平均放宽。

**归约定理。** $S_=\iff\mathrm T$，且 $S_+\Rightarrow S_=$。$S_+$ 限于 $h=g$ 的子阵时，(E3) 的几何平均与 inflation 两步都没有损失。$S_=$ 只需非严格不等式。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L41–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L41-L54)

~~~~text
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
$$
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

等价的原阈值推论，11/250=44/1000。用 plus_implies_equal 和 T_iff_equal，不假设严格上确界。

实例见 `AC.Small.positive_cut_example`、`AC.Small.E3_example`。

## F6 · `AC.Energy.E5_finite`

[`A303656lean/Diagonal.lean` L35](A303656lean/Diagonal.lean#L35)

```lean
theorem E5_finite (S : Finset Grid) {c : Grid → ℝ} (hc : ∀ A, 0 ≤ c A) :
    ∑ A ∈ S, selfCost A c ≤ cellBill S c
```

```text
AC.Energy.E5_finite : ∀ (S : Finset AC.Grid) {c : AC.Grid → ℝ},
  (∀ (A : AC.Grid), 0 ≤ c A) → ∑ A ∈ S, AC.Energy.selfCost A c ≤ AC.cellBill S c
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L110–117](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L110-L117)

~~~~text
## 4. 必要条件、前缀和直接反驳方法（P-NTAIL-05 证明）

只保留同一精确阶格的平方，得到 T 的必要条件
$$
 \sum_{h,g\ {\rm odd},\, [h,g]>1}
 \frac{\kappa_\ell I(r)c(h,g)^2}{H L}\le 11/250 .\tag{E5}
$$
不同格子的 pair 仍为正，故不能反用。对 $h=g=N$ 写 $N=\ell^a r$，其中 $a\ge1,\ P^+(r)<\ell$（$r=1$ 也准）。把同 $r$ 的所有 $a$ 先合并，T 必须控制
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L63–67](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L63-L67)

~~~~text
后两个候选各自至多是对应较长轴的 $u$ 或 $v$，故 $uv$ 可省。**这一步只针对两端均取 $1/H$。** 当 $p=q$ 也按该公式算，得到 $H_p/L_p$，对应的原始费用恰为 $1/(H_p L_p)$。因而包括真实自配对在内，所有有序项可共用
$$
 C^*_{pq}=\frac1{H_pH_q}\min\{uH_p/h_p,vH_p/g_p,uH_q/h_q,vH_q/g_q\} .\tag{E4}
$$
同一 $(h,g)$ 有 $c$ 个素数就确实出现 $c^2$ 次，不能只用 $c(c-1)$。
~~~~

对该步骤的加强。任意有限格子集、非负实计数。selfCost 的 c² 保留整个相同阶格的有序项，用其在 cellBill 中的对角子和作下界。

实例见 `AC.Small.E5_example`。

## F6 · `AC.Energy.E5`

[`A303656lean/Diagonal.lean` L43](A303656lean/Diagonal.lean#L43)

```lean
theorem E5 {L : ℕ} {b : ℝ} (ht : TailBound L b)
    {S : Finset Grid} (hs : ∀ A ∈ S, validCell A) :
    ∑ A ∈ S, κ (schedC A.top) * I (A.remD A.top) * (E1 L A)^2 /
        ((A.H : ℝ) * (A.primary A.top).H) < b
```

```text
@AC.Energy.E5 : ∀ {L : ℕ} {b : ℝ},
  AC.TailBound L b →
    ∀ {S : Finset AC.Grid},
      (∀ A ∈ S, AC.validCell A) →
        ∑ A ∈ S, AC.κ (AC.schedC A.top) * AC.I (A.remD A.top) * AC.E1 L A ^ 2 / (↑A.H * ↑(A.primary A.top).H) < b
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L110–117](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L110-L117)

~~~~text
## 4. 必要条件、前缀和直接反驳方法（P-NTAIL-05 证明）

只保留同一精确阶格的平方，得到 T 的必要条件
$$
 \sum_{h,g\ {\rm odd},\, [h,g]>1}
 \frac{\kappa_\ell I(r)c(h,g)^2}{H L}\le 11/250 .\tag{E5}
$$
不同格子的 pair 仍为正，故不能反用。对 $h=g=N$ 写 $N=\ell^a r$，其中 $a\ge1,\ P^+(r)<\ell$（$r=1$ 也准）。把同 $r$ 的所有 $a$ 先合并，T 必须控制
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L82–82](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L82-L82)

~~~~text
回到 (E1)。$D\le M$ 的面板有限，每个格子由有限整数的不同素因子组成，随 $M$ 增大包含任一指定有限面板。故 T 推出各 $\mathcal J_M<11/250$。反向，任意有限 $V$ 之外还可加一个 $p>10^7$ 的惰性素数，取 $4$ 乘所有已排除素数及 $p\le10^7$ 素数的积再减 1，必有 $3\bmod4$ 的新素因子。选 $M$ 容纳扩展面板，费用至少增加严格正的自配对。于是 $B_V<\mathcal J_M\le11/250$。这一论证也说明为什么不能把 T 的有限集严格界直接改写为无穷和严格小于阈值。
~~~~

更强的有限子和形式。每个有限 S 的费用严格小于 b，故取所有有限子和的上确界至多 b。未断言上确界严格小于 b。代入 L=10⁷、b=11/250 即原命题。

实例见 `AC.Small.E5_example`、`AC.Small.E7_example`。

## F6 · `AC.Energy.square35_lt`

[`A303656lean/Diagonal.lean` L88](A303656lean/Diagonal.lean#L88)

```lean
theorem square35_lt {c : Grid → ℝ} {k : ℕ} {b : ℝ} (hk : 0 < k)
    (hc : 0 ≤ c (square35 k)) (hb : selfCost (square35 k) c < b) :
    c (square35 k) < √(b * ((5 * 3^k : ℕ) : ℝ) * 5 / (κ (schedC 5) * I 3))
```

```text
@AC.Energy.square35_lt : ∀ {c : AC.Grid → ℝ} {k : ℕ} {b : ℝ},
  0 < k →
    0 ≤ c (AC.Energy.square35 k) →
      AC.Energy.selfCost (AC.Energy.square35 k) c < b →
        c (AC.Energy.square35 k) < √(b * ↑(5 * 3 ^ k) * 5 / (AC.κ (AC.schedC 5) * AC.I 3))
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L124–126](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L124-L126)

~~~~text
这里 $r,s$ 是奇数，$P^+(1)=1$。等式核由 $\gcd(r,s)/(rs)=1/[r,s]$ 得出。特别是 $N=5\cdot3^k$ 的单格已有
$$ c(N,N)<\sqrt{(11/250)\,N\cdot5/(\kappa_5 I(3))}\quad(k\ge1). \tag{E7} $$
严格性由另加一个正项。这样的必要上限是 $\sqrt N$ 量级，单给一个 $\log\gcd=o(N)$ 的速率，直接除以 $\log N$ 时未必到这个量级。例子 $N/\log N$ 除后仍为 $N/\log^2 N$。这不是宣称真实计数达到该值。另一方面对 $N=3^k$，用 $p\mid Q_k$ 已能求和，见 [TOWER.md §3](TOWER.md)。
~~~~

对该步骤的加强。对任意非负计数和单格严格费用界推出同一根号式。保留 N=5·3^k 及 k≥1，独立核验 top=5、L=5 和 I(r)=I(3)。

实例见 `AC.Small.E7_example`。

## F6 · `AC.Energy.E7`

[`A303656lean/Diagonal.lean` L96](A303656lean/Diagonal.lean#L96)

```lean
theorem E7 (ht : TailCondition) {k : ℕ} (hk : 1 ≤ k) :
    E1 (10^7) (square35 k) <
      √((11/250 : ℝ) * ((5 * 3^k : ℕ) : ℝ) * 5 / (κ (schedC 5) * I 3))
```

```text
AC.Energy.E7 : AC.TailCondition →
  ∀ {k : ℕ},
    1 ≤ k → AC.E1 (10 ^ 7) (AC.Energy.square35 k) < √(11 / 250 * ↑(5 * 3 ^ k) * 5 / (AC.κ (AC.schedC 5) * AC.I 3))
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L124–126](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L124-L126)

~~~~text
这里 $r,s$ 是奇数，$P^+(1)=1$。等式核由 $\gcd(r,s)/(rs)=1/[r,s]$ 得出。特别是 $N=5\cdot3^k$ 的单格已有
$$ c(N,N)<\sqrt{(11/250)\,N\cdot5/(\kappa_5 I(3))}\quad(k\ge1). \tag{E7} $$
严格性由另加一个正项。这样的必要上限是 $\sqrt N$ 量级，单给一个 $\log\gcd=o(N)$ 的速率，直接除以 $\log N$ 时未必到这个量级。例子 $N/\log N$ 除后仍为 $N/\log^2 N$。这不是宣称真实计数达到该值。另一方面对 $N=3^k$，用 $p\mid Q_k$ 已能求和，见 [TOWER.md §3](TOWER.md)。
~~~~

与严格必要条件相同。square35 k 的两轴都是 5·3^k，E1 取 L=10⁷。只使用 T 作为显式前提。

实例见 `AC.Small.E7_example`。

## F6 · `AC.Positive.E8_finite`

[`A303656lean/Remainder.lean` L58](A303656lean/Remainder.lean#L58)

```lean
theorem E8_finite {M : ℕ} {c c' : Grid → ℝ} {β η ξ : ℝ}
    (hc : ∀ A, 0 ≤ c A) (hc' : ∀ A, 0 ≤ c' A)
    (hβ : cellBill (cells M) c ≤ β) (hη : Tplus M c ≤ η) (hξ : Tplus M c' ≤ ξ) :
    cellBill (cells M) (c+c') ≤ β + 2 * √(η * ξ) + ξ
```

```text
@AC.Positive.E8_finite : ∀ {M : ℕ} {c c' : AC.Grid → ℝ} {β η ξ : ℝ},
  (∀ (A : AC.Grid), 0 ≤ c A) →
    (∀ (A : AC.Grid), 0 ≤ c' A) →
      AC.cellBill (AC.cells M) c ≤ β →
        AC.Positive.Tplus M c ≤ η →
          AC.Positive.Tplus M c' ≤ ξ → AC.cellBill (AC.cells M) (c + c') ≤ β + 2 * √(η * ξ) + ξ
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L128–130](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L128-L130)

~~~~text
若已知有限部分 $\mathcal A$ 的真实 (9) 费用上界为 $\beta$，其 (E3) 费用上界为 $\eta$，其余部分 (E3) 上界为 $\xi$，则全族 (9) 费用至多
$$ \beta+2\sqrt{\eta\xi}+\xi .\tag{E8} $$
证明只在两部分的交叉项用 §3，再对 $(\sqrt{\kappa_\ell b(d,e)} Z_{\ell,d,e})$ 向量用 Cauchy。先做任意有限截断再取上确界，不遗漏两个方向。因而 (E3) 可以切掉已验证部分。即使 $\mathcal A$ 不是整阶格子，也只需在 (E1) 中减去已验证计数。这是一个只需证明一个剩余非负算术估计的接口。
~~~~

有限截断上的等价实数计数版本。用两个有序方向的 crossBill，相等性由核对称给出。form_dot 展开成 √(κ·b)Z 的内积，再用 Cauchy。允许在同格内拆分。

实例见 `AC.Small.E8_example`。

## F6 · `AC.Positive.E8_panels`

[`A303656lean/Remainder.lean` L79](A303656lean/Remainder.lean#L79)

```lean
theorem E8_panels {M : ℕ} {U V : Panel} {β η ξ : ℝ} (hd : Disjoint U V)
    (hv : ∀ p ∈ U ∪ V, p.grid.D ≤ M) (hβ : tailBill U ≤ β)
    (hη : Tplus M (multiplicity U) ≤ η) (hξ : Tplus M (multiplicity V) ≤ ξ) :
    tailBill (U ∪ V) ≤ β + 2 * √(η * ξ) + ξ
```

```text
@AC.Positive.E8_panels : ∀ {M : ℕ} {U V : AC.Panel} {β η ξ : ℝ},
  Disjoint U V →
    (∀ p ∈ U ∪ V, p.grid.D ≤ M) →
      AC.tailBill U ≤ β →
        AC.Positive.Tplus M (AC.multiplicity U) ≤ η →
          AC.Positive.Tplus M (AC.multiplicity V) ≤ ξ → AC.tailBill (U ∪ V) ≤ β + 2 * √(η * ξ) + ξ
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L128–130](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L128-L130)

~~~~text
若已知有限部分 $\mathcal A$ 的真实 (9) 费用上界为 $\beta$，其 (E3) 费用上界为 $\eta$，其余部分 (E3) 上界为 $\xi$，则全族 (9) 费用至多
$$ \beta+2\sqrt{\eta\xi}+\xi .\tag{E8} $$
证明只在两部分的交叉项用 §3，再对 $(\sqrt{\kappa_\ell b(d,e)} Z_{\ell,d,e})$ 向量用 Cauchy。先做任意有限截断再取上确界，不遗漏两个方向。因而 (E3) 可以切掉已验证部分。即使 $\mathcal A$ 不是整阶格子，也只需在 (E1) 中减去已验证计数。这是一个只需证明一个剩余非负算术估计的接口。
~~~~

等价的任意不交有限面板版本，M 同时容纳两部分即可。按素数分拆，不要求整格。

实例见 `AC.Small.E8_example`。

## F6 · `AC.Positive.E8`

[`A303656lean/Remainder.lean` L95](A303656lean/Remainder.lean#L95)

```lean
theorem E8 {L M₀ : ℕ} {V : Panel} {β η ξ : ℝ} (h : Beyond L V)
    (hv : ∀ p ∈ V, p.grid.D ≤ M₀) (hβ : tailBill V ≤ β)
    (hη : Tplus M₀ (multiplicity V) ≤ η)
    (hξ : ∀ M, 1 ≤ M → Tplus M (E1 L - multiplicity V) ≤ ξ) :
    TailBound L (β + 2 * √(η * ξ) + ξ)
```

```text
@AC.Positive.E8 : ∀ {L M₀ : ℕ} {V : AC.Panel} {β η ξ : ℝ},
  AC.Beyond L V →
    (∀ p ∈ V, p.grid.D ≤ M₀) →
      AC.tailBill V ≤ β →
        AC.Positive.Tplus M₀ (AC.multiplicity V) ≤ η →
          (∀ (M : ℕ), 1 ≤ M → AC.Positive.Tplus M (AC.E1 L - AC.multiplicity V) ≤ ξ) →
            AC.TailBound L (β + 2 * √(η * ξ) + ξ)
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L128–130](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L128-L130)

~~~~text
若已知有限部分 $\mathcal A$ 的真实 (9) 费用上界为 $\beta$，其 (E3) 费用上界为 $\eta$，其余部分 (E3) 上界为 $\xi$，则全族 (9) 费用至多
$$ \beta+2\sqrt{\eta\xi}+\xi .\tag{E8} $$
证明只在两部分的交叉项用 §3，再对 $(\sqrt{\kappa_\ell b(d,e)} Z_{\ell,d,e})$ 向量用 Cauchy。先做任意有限截断再取上确界，不遗漏两个方向。因而 (E3) 可以切掉已验证部分。即使 $\mathcal A$ 不是整阶格子，也只需在 (E1) 中减去已验证计数。这是一个只需证明一个剩余非负算术估计的接口。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L82–82](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L82-L82)

~~~~text
回到 (E1)。$D\le M$ 的面板有限，每个格子由有限整数的不同素因子组成，随 $M$ 增大包含任一指定有限面板。故 T 推出各 $\mathcal J_M<11/250$。反向，任意有限 $V$ 之外还可加一个 $p>10^7$ 的惰性素数，取 $4$ 乘所有已排除素数及 $p\le10^7$ 素数的积再减 1，必有 $3\bmod4$ 的新素因子。选 $M$ 容纳扩展面板，费用至少增加严格正的自配对。于是 $B_V<\mathcal J_M\le11/250$。这一论证也说明为什么不能把 T 的有限集严格界直接改写为无穷和严格小于阈值。
~~~~

余量用 E1 减去实际有限面板的逐格计数，非负性由 Beyond 证明。只需在足够大的一个 M₀ 验证前缀，余项用所有有限 M 的上界。结论 TailBound 为所有有限 V 的严格界，等价于非负总和的弱界。

实例见 `AC.Small.E8_example`。

## F6 · `AC.Grid.shape_unique`

[`A303656lean/Shape.lean` L80](A303656lean/Shape.lean#L80)

```lean
theorem Grid.shape_unique (A : Grid) {s : Shape} {n : ℕ}
    (hc : s.a.Coprime s.b) (hh : A.h = s.b*n) (hg : A.g = s.a*n) :
    A.shape = s ∧ A.n = n
```

```text
AC.Grid.shape_unique : ∀ (A : AC.Grid) {s : AC.Shape} {n : ℕ},
  s.a.Coprime s.b → A.h = s.b * n → A.g = s.a * n → A.shape = s ∧ A.n = n
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L7–11](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L7-L11)

~~~~text
沿用 [TARGET.md §2](TARGET.md) 的 schedule C，写 $q$ 为 top，$\kappa_q=1/[4\delta_q(1-\delta_q)]$，$I(r)=\prod_{l\mid r,\ l\ {\rm prime}}(1-\delta_l)^{-1}$。$q$ 总是奇素数。$\sigma=(a,b)$ 遍历奇正互素数对，$t=\max(a,b)$，$\alpha=a/q^{v_q(a)},\ \beta=b/q^{v_q(b)}$，$c=ab/(\alpha\beta)$。对奇 $n\ge1$，令
$$
 C_\sigma(n)=\#\{p>10^7:p\text{ 为素数},\ p\equiv3\bmod4,\ p\nmid abn,\
                   p\mid\gcd(\Phi_{bn}(9),\Phi_{an}(25))\}.        \tag{Y1}
$$
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L42–46](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L42-L46)

~~~~text
**证明。** [ENERGY.md (E1)](ENERGY.md) 的无重根判据给出 (Y1) 精确计数 $h=bn,g=an$。每个素数只归入一个 $\sigma$，$n=\gcd(h,g)$。此时 $D=[h,g]=abn$，写 $n=q^j x$，则
$$
 H=t q^j x,\quad L=c q^j,\quad h/q^{v_q(h)}=\beta x,\quad
 g/q^{v_q(g)}=\alpha x,\quad r=D/L=\alpha\beta x .
$$
~~~~

与唯一性等价。每个 Grid 用 n=gcd(h,g)、a=g/n、b=h/n 定义 shape。若任意互素数对满足两式，则只能取此值。存在性见 shape_mul_h、shape_mul_g、shape_cop，奇性由 validCell.reduced 证明。

实例见 `AC.Small.Y1_example`。

## F6 · `AC.Shape.Y1_mem`

[`A303656lean/Shape.lean` L132](A303656lean/Shape.lean#L132)

```lean
theorem Y1_mem (s : Shape) (L : ℕ) {n : ℕ} (hn : 0 < n) {p : IP} :
    p ∈ s.Y1set L n ↔ L < p.val ∧ p.h = s.b*n ∧ p.g = s.a*n
```

```text
AC.Shape.Y1_mem : ∀ (s : AC.Shape) (L : ℕ) {n : ℕ},
  0 < n → ∀ {p : AC.IP}, p ∈ s.Y1set L n ↔ L < ↑p ∧ p.h = s.b * n ∧ p.g = s.a * n
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L7–11](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L7-L11)

~~~~text
沿用 [TARGET.md §2](TARGET.md) 的 schedule C，写 $q$ 为 top，$\kappa_q=1/[4\delta_q(1-\delta_q)]$，$I(r)=\prod_{l\mid r,\ l\ {\rm prime}}(1-\delta_l)^{-1}$。$q$ 总是奇素数。$\sigma=(a,b)$ 遍历奇正互素数对，$t=\max(a,b)$，$\alpha=a/q^{v_q(a)},\ \beta=b/q^{v_q(b)}$，$c=ab/(\alpha\beta)$。对奇 $n\ge1$，令
$$
 C_\sigma(n)=\#\{p>10^7:p\text{ 为素数},\ p\equiv3\bmod4,\ p\nmid abn,\
                   p\mid\gcd(\Phi_{bn}(9),\Phi_{an}(25))\}.        \tag{Y1}
$$
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L42–42](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L42-L42)

~~~~text
**证明。** [ENERGY.md (E1)](ENERGY.md) 的无重根判据给出 (Y1) 精确计数 $h=bn,g=an$。每个素数只归入一个 $\sigma$，$n=\gcd(h,g)$。此时 $D=[h,g]=abn$，写 $n=q^j x$，则
~~~~

原文 cyclotomic gcd 过滤 p∤abn。与 p∤(bn)(an) 等价，复用 E1 的 cyclotomic 精确阶判别。任意 L 与正 a,b,n，实际用于奇正互素阶比。

实例见 `AC.Small.Y1_example`。

## F6 · `AC.Shape.Y1`

[`A303656lean/Shape.lean` L122](A303656lean/Shape.lean#L122)

```lean
theorem Y1 (s : Shape) (L : ℕ) {n : ℕ} (hn : 0 < n) :
    s.C L n = s.entries (E1 L) n
```

```text
AC.Shape.Y1 : ∀ (s : AC.Shape) (L : ℕ) {n : ℕ}, 0 < n → s.C L n = s.entries (AC.E1 L) n
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L7–11](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L7-L11)

~~~~text
沿用 [TARGET.md §2](TARGET.md) 的 schedule C，写 $q$ 为 top，$\kappa_q=1/[4\delta_q(1-\delta_q)]$，$I(r)=\prod_{l\mid r,\ l\ {\rm prime}}(1-\delta_l)^{-1}$。$q$ 总是奇素数。$\sigma=(a,b)$ 遍历奇正互素数对，$t=\max(a,b)$，$\alpha=a/q^{v_q(a)},\ \beta=b/q^{v_q(b)}$，$c=ab/(\alpha\beta)$。对奇 $n\ge1$，令
$$
 C_\sigma(n)=\#\{p>10^7:p\text{ 为素数},\ p\equiv3\bmod4,\ p\nmid abn,\
                   p\mid\gcd(\Phi_{bn}(9),\Phi_{an}(25))\}.        \tag{Y1}
$$
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L42–42](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L42-L42)

~~~~text
**证明。** [ENERGY.md (E1)](ENERGY.md) 的无重根判据给出 (Y1) 精确计数 $h=bn,g=an$。每个素数只归入一个 $\sigma$，$n=\gcd(h,g)$。此时 $D=[h,g]=abn$，写 $n=q^j x$，则
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L5–12](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L5-L12)

~~~~text
下述是归约的证明。命题 $S_=$ 和 $S_+$ 各自的真值仍 UNRESOLVED。记 $P=10^7$，$\omega^-_{>P}(n)$ 只计 $n$ 的不同素因子中 $p>P,\ p\equiv3\bmod4$ 的个数。对每一对奇正整数 $h,g$ 计算
$$
 \begin{aligned}
 W(a,b)&=\omega^-_{>P}(\gcd(9^a-1,25^b-1)),\\
 c(h,g)&=\sum_{a\mid h,\ b\mid g}\mu(h/a)\mu(g/b)W(a,b).
 \end{aligned}\tag{E1}
$$
$\mu$ 在本文指 Möbius 函数。两个底数的阶分别整除 $a,b$ 正是计入 $W(a,b)$ 的条件。展开 $\sum_{d\mid n}\mu(d)=\mathbf1_{n=1}$ 可知 $c(h,g)$ 是阶**恰为** $(h,g)$ 的原生计数。等价算法是对 $\gcd(\Phi_h(9),\Phi_g(25))$ 去尽与 $hg$ 有共同素因子的部分，再取 $\omega^-_{>P}$。事实上 $p\nmid hg$ 时 $X^h-1$ 和 $X^g-1$ 在模 $p$ 下分别无重根，由各自的 cyclotomic 分解及整除格自小向大归纳，得到精确阶判别。若阶准确，$p\nmid hg$ 自动满足。
~~~~

Y1set 的基数强制转换到 ℝ，与相应阶格的 E1 完全相同。L 参数化，正 n，不另需奇性、互素性。

实例见 `AC.Small.Y1_example`。

## F6 · `AC.Grid.shape_axes`

[`A303656lean/ShapeAxes.lean` L67](A303656lean/ShapeAxes.lean#L67)

```lean
theorem shape_axes {q : ℕ} (hq : q.Prime) :
    A.H = A.shape.t * q ^ A.exponent q * A.rest q ∧
    (A.primary q).H = A.shape.c q * q ^ A.exponent q ∧
    (A.low q).h = A.shape.beta q * A.rest q ∧
    (A.low q).g = A.shape.alpha q * A.rest q ∧
    A.remD q = A.shape.alpha q * A.shape.beta q * A.rest q
```

```text
AC.Grid.shape_axes : ∀ (A : AC.Grid) {q : ℕ},
  Nat.Prime q →
    A.H = A.shape.t * q ^ A.exponent q * A.rest q ∧
      (A.primary q).H = A.shape.c q * q ^ A.exponent q ∧
        (A.low q).h = A.shape.beta q * A.rest q ∧
          (A.low q).g = A.shape.alpha q * A.rest q ∧ A.remD q = A.shape.alpha q * A.shape.beta q * A.rest q
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L7–7](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L7-L7)

~~~~text
沿用 [TARGET.md §2](TARGET.md) 的 schedule C，写 $q$ 为 top，$\kappa_q=1/[4\delta_q(1-\delta_q)]$，$I(r)=\prod_{l\mid r,\ l\ {\rm prime}}(1-\delta_l)^{-1}$。$q$ 总是奇素数。$\sigma=(a,b)$ 遍历奇正互素数对，$t=\max(a,b)$，$\alpha=a/q^{v_q(a)},\ \beta=b/q^{v_q(b)}$，$c=ab/(\alpha\beta)$。对奇 $n\ge1$，令
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L42–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L42-L47)

~~~~text
**证明。** [ENERGY.md (E1)](ENERGY.md) 的无重根判据给出 (Y1) 精确计数 $h=bn,g=an$。每个素数只归入一个 $\sigma$，$n=\gcd(h,g)$。此时 $D=[h,g]=abn$，写 $n=q^j x$，则
$$
 H=t q^j x,\quad L=c q^j,\quad h/q^{v_q(h)}=\beta x,\quad
 g/q^{v_q(g)}=\alpha x,\quad r=D/L=\alpha\beta x .
$$
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

逐项等价。exponent 是 v_q(n)，rest 是 n/q^j，c 直接定义为 ab/(αβ)。D=abn 见 shape_D。对任意素数 q 成立，包含每个 top。

实例见 `AC.Small.shape31`。

## F6 · `AC.Ratio.Y2`

[`A303656lean/ShapeWeight.lean` L88](A303656lean/ShapeWeight.lean#L88)

```lean
theorem Y2 {M q x : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (hx : x ∈ lows M q) (c : Grid → ℝ) :
    W M q (count c) s x = ∑ A ∈ layer M q s x, atom q c A
```

```text
@AC.Ratio.Y2 : ∀ {M q x : ℕ} {s : AC.Shape},
  s.reduced →
    q ∈ AC.heads M →
      x ∈ AC.Ratio.lows M q →
        ∀ (c : AC.Grid → ℝ), AC.Ratio.W M q (AC.Ratio.count c) s x = ∑ A ∈ AC.Ratio.layer M q s x, AC.Ratio.atom q c A
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L12–18](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L12-L18)

~~~~text
取整数 $M\ge1$。对 $x$ 奇且 $q\nmid x$，定义
$$
 W_{\sigma,q}(x)=I(\alpha\beta x)
 \sum_{\substack{j\ge0,\ 1<ab q^j x\le M\\P^+(ab q^j x)=q}}
               \frac{C_\sigma(q^j x)}{t q^j x}.                   \tag{Y2}
$$
这里和以下均允许 $j=0$。第二个阶比 $\tau=(a',b')$ 的各量加撇。给定 $(\sigma,\tau,q)$，置 $S=\alpha\beta\alpha'\beta'$，
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L42–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L42-L47)

~~~~text
**证明。** [ENERGY.md (E1)](ENERGY.md) 的无重根判据给出 (Y1) 精确计数 $h=bn,g=an$。每个素数只归入一个 $\sigma$，$n=\gcd(h,g)$。此时 $D=[h,g]=abn$，写 $n=q^j x$，则
$$
 H=t q^j x,\quad L=c q^j,\quad h/q^{v_q(h)}=\beta x,\quad
 g/q^{v_q(g)}=\alpha x,\quad r=D/L=\alpha\beta x .
$$
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

有限 M 与逐格计数版本。js 用 0 至 M 枚举，mem_js 证明上下限与原式等价。exponent_mem、exponent_inj、exponent_surj 给出与对应格子层的双射，保留 j=0。

实例见 `AC.Small.Y2_example`。

## F6 · `AC.Ratio.Y2_native`

[`A303656lean/ShapeWeight.lean` L99](A303656lean/ShapeWeight.lean#L99)

```lean
theorem Y2_native {M q x : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (hx : x ∈ lows M q) (L : ℕ) :
    W M q (native L) s x = ∑ A ∈ layer M q s x, atom q (E1 L) A
```

```text
@AC.Ratio.Y2_native : ∀ {M q x : ℕ} {s : AC.Shape},
  s.reduced →
    q ∈ AC.heads M →
      x ∈ AC.Ratio.lows M q →
        ∀ (L : ℕ), AC.Ratio.W M q (AC.Ratio.native L) s x = ∑ A ∈ AC.Ratio.layer M q s x, AC.Ratio.atom q (AC.E1 L) A
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L9–18](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L9-L18)

~~~~text
 C_\sigma(n)=\#\{p>10^7:p\text{ 为素数},\ p\equiv3\bmod4,\ p\nmid abn,\
                   p\mid\gcd(\Phi_{bn}(9),\Phi_{an}(25))\}.        \tag{Y1}
$$
取整数 $M\ge1$。对 $x$ 奇且 $q\nmid x$，定义
$$
 W_{\sigma,q}(x)=I(\alpha\beta x)
 \sum_{\substack{j\ge0,\ 1<ab q^j x\le M\\P^+(ab q^j x)=q}}
               \frac{C_\sigma(q^j x)}{t q^j x}.                   \tag{Y2}
$$
这里和以下均允许 $j=0$。第二个阶比 $\tau=(a',b')$ 的各量加撇。给定 $(\sigma,\tau,q)$，置 $S=\alpha\beta\alpha'\beta'$，
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L42–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L42-L47)

~~~~text
**证明。** [ENERGY.md (E1)](ENERGY.md) 的无重根判据给出 (Y1) 精确计数 $h=bn,g=an$。每个素数只归入一个 $\sigma$，$n=\gcd(h,g)$。此时 $D=[h,g]=abn$，写 $n=q^j x$，则
$$
 H=t q^j x,\quad L=c q^j,\quad h/q^{v_q(h)}=\beta x,\quad
 g/q^{v_q(g)}=\alpha x,\quad r=D/L=\alpha\beta x .
$$
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

与对应步骤等价。Y2 代入 Y1 的原始计数，等于对相应层的 E1 乘 I(r)/H 后求和。允许任意 L，在 L=10⁷ 时为原文。

实例见 `AC.Small.Y1_example`、`AC.Small.Y2_example`。

## F6 · `AC.Ratio.numerator_shape`

[`A303656lean/RatioKernel.lean` L49](A303656lean/RatioKernel.lean#L49)

```lean
theorem numerator_shape (A B : Grid) (q : ℕ) :
    A.numerator B q = minGcd A.shape B.shape q (A.rest q) (B.rest q)
```

```text
AC.Ratio.numerator_shape : ∀ (A B : AC.Grid) (q : ℕ),
  A.numerator B q = AC.Ratio.minGcd A.shape B.shape q (A.rest q) (B.rest q)
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L18–24](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L18-L24)

~~~~text
这里和以下均允许 $j=0$。第二个阶比 $\tau=(a',b')$ 的各量加撇。给定 $(\sigma,\tau,q)$，置 $S=\alpha\beta\alpha'\beta'$，
$$
 A=\min(t/b,t'/b'),\quad B=\min(t/a,t'/a'),\qquad
 \Gamma(u,v)=
 \frac{\min\{A\gcd(\beta u,\beta'v),B\gcd(\alpha u,\alpha'v)\}}
      {I(\gcd(\alpha\beta u,\alpha'\beta'v))}.
$$
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L47–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L47-L47)

~~~~text
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L63–66](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L63-L66)

~~~~text
后两个候选各自至多是对应较长轴的 $u$ 或 $v$，故 $uv$ 可省。**这一步只针对两端均取 $1/H$。** 当 $p=q$ 也按该公式算，得到 $H_p/L_p$，对应的原始费用恰为 $1/(H_p L_p)$。因而包括真实自配对在内，所有有序项可共用
$$
 C^*_{pq}=\frac1{H_pH_q}\min\{uH_p/h_p,vH_p/g_p,uH_q/h_q,vH_q/g_q\} .\tag{E4}
$$
~~~~

等价的 (E4) 分子。先按共同轴重排四个最小值，保留 A、B 的方向，暂不分离 S 内外因子。

实例见 `AC.Small.shape31`、`AC.Small.E6_example`。

## F6 · `AC.Ratio.cellBill_shapes`

[`A303656lean/RatioKernel.lean` L104](A303656lean/RatioKernel.lean#L104)

```lean
theorem cellBill_shapes (M : ℕ) (c : Grid → ℝ) :
    cellBill (cells M) c = ∑ q ∈ heads M, κ (schedC q) *
      ∑ s ∈ shapes M, ∑ t ∈ shapes M, pairCost M q (count c) s t
```

```text
AC.Ratio.cellBill_shapes : ∀ (M : ℕ) (c : AC.Grid → ℝ),
  AC.cellBill (AC.cells M) c =
    ∑ q ∈ AC.heads M,
      AC.κ (AC.schedC q) * ∑ s ∈ AC.shapes M, ∑ t ∈ AC.shapes M, AC.Ratio.pairCost M q (AC.Ratio.count c) s t
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L12–24](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L12-L24)

~~~~text
取整数 $M\ge1$。对 $x$ 奇且 $q\nmid x$，定义
$$
 W_{\sigma,q}(x)=I(\alpha\beta x)
 \sum_{\substack{j\ge0,\ 1<ab q^j x\le M\\P^+(ab q^j x)=q}}
               \frac{C_\sigma(q^j x)}{t q^j x}.                   \tag{Y2}
$$
这里和以下均允许 $j=0$。第二个阶比 $\tau=(a',b')$ 的各量加撇。给定 $(\sigma,\tau,q)$，置 $S=\alpha\beta\alpha'\beta'$，
$$
 A=\min(t/b,t'/b'),\quad B=\min(t/a,t'/a'),\qquad
 \Gamma(u,v)=
 \frac{\min\{A\gcd(\beta u,\beta'v),B\gcd(\alpha u,\alpha'v)\}}
      {I(\gcd(\alpha\beta u,\alpha'\beta'v))}.
$$
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L42–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L42-L47)

~~~~text
**证明。** [ENERGY.md (E1)](ENERGY.md) 的无重根判据给出 (Y1) 精确计数 $h=bn,g=an$。每个素数只归入一个 $\sigma$，$n=\gcd(h,g)$。此时 $D=[h,g]=abn$，写 $n=q^j x$，则
$$
 H=t q^j x,\quad L=c q^j,\quad h/q^{v_q(h)}=\beta x,\quad
 g/q^{v_q(g)}=\alpha x,\quad r=D/L=\alpha\beta x .
$$
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

在 S 内外因子拆分前的等价重排。Gamma 此处代入完整 x,y，pairCost 计入全部同 top 有序项。对实数计数也成立，有限面板取 multiplicity。

实例见 `AC.Small.E6_example`。

## F6 · `AC.Ratio.E6_kernel`

[`A303656lean/EqualRatio.lean` L85](A303656lean/EqualRatio.lean#L85)

```lean
theorem E6_kernel {M q r s : ℕ} (hq : q.Prime) (hr : r ∈ rests M q)
    (hs : s ∈ rests M q) (C : Shape → ℕ → ℝ) :
    Gamma flat flat q r s * W M q C flat r * W M q C flat s =
      I (r.lcm s) / (r.lcm s : ℝ) * Acoef M q C r * Acoef M q C s
```

```text
@AC.Ratio.E6_kernel : ∀ {M q r s : ℕ},
  Nat.Prime q →
    r ∈ AC.Ratio.rests M q →
      s ∈ AC.Ratio.rests M q →
        ∀ (C : AC.Shape → ℕ → ℝ),
          AC.Ratio.Gamma AC.Ratio.flat AC.Ratio.flat q r s * AC.Ratio.W M q C AC.Ratio.flat r *
              AC.Ratio.W M q C AC.Ratio.flat s =
            AC.I (r.lcm s) / ↑(r.lcm s) * AC.Ratio.Acoef M q C r * AC.Ratio.Acoef M q C s
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L117–124](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L117-L124)

~~~~text
不同格子的 pair 仍为正，故不能反用。对 $h=g=N$ 写 $N=\ell^a r$，其中 $a\ge1,\ P^+(r)<\ell$（$r=1$ 也准）。把同 $r$ 的所有 $a$ 先合并，T 必须控制
$$
 \sum_{\ell}\kappa_\ell
 \sum_{r,s:\ P^+(rs)<\ell}
 \frac{I([r,s])}{[r,s]}\,A_{\ell,r} A_{\ell,s}\le11/250,\qquad
 A_{\ell,r}=\sum_{a\ge1}\frac{c(\ell^a r,\ell^a r)}{\ell^a}.\tag{E6}
$$
这里 $r,s$ 是奇数，$P^+(1)=1$。等式核由 $\gcd(r,s)/(rs)=1/[r,s]$ 得出。特别是 $N=5\cdot3^k$ 的单格已有
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L51–58](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L51-L58)

~~~~text
记 $I_S^*(l)$ 为 $I(l)$ 只乘 $S$ 外素数的部分。若 $\sigma=\tau$，可直接把整个 $(x,y)$ 的分子化为 $(t/c)\gcd(x,y)$，因为 $a,b$ 互素。将 $S$ 取为 $\alpha\beta$，得扣掉 $\kappa_q$ 后该格全费
$$
 \frac{t}{cI(S)}
 \sum_{\substack{d\ {\rm odd}\\q\nmid d}}
 J_S(d)\left(\sum_{d\mid x} W_{\sigma,q}(x)\right)^2,\qquad
 J_S(d)=\sum_{l\mid d}\mu(d/l)l/I_S^*(l)>0 .                    \tag{Y4}
$$
这里 $I(\gcd(r,r'))=I(S) I_S^*(\gcd(x,y))$，$J_S$ 在 $S$ 上改用普通 Euler $\varphi$ 局部因子。公式同时保留同阶比下不同 $j$ 的 pair。$\sigma=(1,1)$ 给出 (E6) 的正系数平方形式。
~~~~

等价的 (1,1) 阶比单项。flat_exps 证明余因子的素因子小于 q 且 j≥1。I 的 lcm 恒等式和 gcd·lcm=rs 给出原核。

实例见 `AC.Small.E6_example`。

## F6 · `AC.Ratio.E6_finite`

[`A303656lean/EqualRatio.lean` L123](A303656lean/EqualRatio.lean#L123)

```lean
theorem E6_finite (M : ℕ) (c : Grid → ℝ) :
    scalar M (count c) = cellBill (squareCells M) c
```

```text
AC.Ratio.E6_finite : ∀ (M : ℕ) (c : AC.Grid → ℝ),
  AC.Ratio.scalar M (AC.Ratio.count c) = AC.cellBill (AC.Ratio.squareCells M) c
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L117–124](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L117-L124)

~~~~text
不同格子的 pair 仍为正，故不能反用。对 $h=g=N$ 写 $N=\ell^a r$，其中 $a\ge1,\ P^+(r)<\ell$（$r=1$ 也准）。把同 $r$ 的所有 $a$ 先合并，T 必须控制
$$
 \sum_{\ell}\kappa_\ell
 \sum_{r,s:\ P^+(rs)<\ell}
 \frac{I([r,s])}{[r,s]}\,A_{\ell,r} A_{\ell,s}\le11/250,\qquad
 A_{\ell,r}=\sum_{a\ge1}\frac{c(\ell^a r,\ell^a r)}{\ell^a}.\tag{E6}
$$
这里 $r,s$ 是奇数，$P^+(1)=1$。等式核由 $\gcd(r,s)/(rs)=1/[r,s]$ 得出。特别是 $N=5\cdot3^k$ 的单格已有
~~~~

固定 D≤M 的等阶子阵等式。rests 取奇数 r 且 q∤r、P⁺(r)<q。内部 largest 1 的空集上确界取 0，与原文 1 在 q≥3 下等价。exps 取 1≤j≤M 且 qʲr≤M，覆盖原文所有有限截断。

实例见 `AC.Small.E6_example`。

## F6 · `AC.Ratio.E6_panel`

[`A303656lean/EqualRatio.lean` L134](A303656lean/EqualRatio.lean#L134)

```lean
theorem E6_panel {V : Panel} {M : ℕ} (hv : ∀ p ∈ V, p.grid.D ≤ M)
    (hs : ∀ p ∈ V, p.h = p.g) :
    scalar M (count (multiplicity V)) = tailBill V
```

```text
@AC.Ratio.E6_panel : ∀ {V : AC.Panel} {M : ℕ},
  (∀ p ∈ V, p.grid.D ≤ M) →
    (∀ p ∈ V, p.h = p.g) → AC.Ratio.scalar M (AC.Ratio.count (AC.multiplicity V)) = AC.tailBill V
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L117–124](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L117-L124)

~~~~text
不同格子的 pair 仍为正，故不能反用。对 $h=g=N$ 写 $N=\ell^a r$，其中 $a\ge1,\ P^+(r)<\ell$（$r=1$ 也准）。把同 $r$ 的所有 $a$ 先合并，T 必须控制
$$
 \sum_{\ell}\kappa_\ell
 \sum_{r,s:\ P^+(rs)<\ell}
 \frac{I([r,s])}{[r,s]}\,A_{\ell,r} A_{\ell,s}\le11/250,\qquad
 A_{\ell,r}=\sum_{a\ge1}\frac{c(\ell^a r,\ell^a r)}{\ell^a}.\tag{E6}
$$
这里 $r,s$ 是奇数，$P^+(1)=1$。等式核由 $\gcd(r,s)/(rs)=1/[r,s]$ 得出。特别是 $N=5\cdot3^k$ 的单格已有
~~~~

等价的等阶有限面板版本，直接连接未重排的 tailBill。

实例见 `AC.Small.E6_example`。

## F6 · `AC.Ratio.E6`

[`A303656lean/EqualRatio.lean` L142](A303656lean/EqualRatio.lean#L142)

```lean
theorem E6 {L : ℕ} {b : ℝ} (ht : TailBound L b) (M : ℕ) :
    scalar M (count (E1 L)) < b
```

```text
@AC.Ratio.E6 : ∀ {L : ℕ} {b : ℝ}, AC.TailBound L b → ∀ (M : ℕ), AC.Ratio.scalar M (AC.Ratio.count (AC.E1 L)) < b
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L117–124](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L117-L124)

~~~~text
不同格子的 pair 仍为正，故不能反用。对 $h=g=N$ 写 $N=\ell^a r$，其中 $a\ge1,\ P^+(r)<\ell$（$r=1$ 也准）。把同 $r$ 的所有 $a$ 先合并，T 必须控制
$$
 \sum_{\ell}\kappa_\ell
 \sum_{r,s:\ P^+(rs)<\ell}
 \frac{I([r,s])}{[r,s]}\,A_{\ell,r} A_{\ell,s}\le11/250,\qquad
 A_{\ell,r}=\sum_{a\ge1}\frac{c(\ell^a r,\ell^a r)}{\ell^a}.\tag{E6}
$$
这里 $r,s$ 是奇数，$P^+(1)=1$。等式核由 $\gcd(r,s)/(rs)=1/[r,s]$ 得出。特别是 $N=5\cdot3^k$ 的单格已有
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L82–82](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L82-L82)

~~~~text
回到 (E1)。$D\le M$ 的面板有限，每个格子由有限整数的不同素因子组成，随 $M$ 增大包含任一指定有限面板。故 T 推出各 $\mathcal J_M<11/250$。反向，任意有限 $V$ 之外还可加一个 $p>10^7$ 的惰性素数，取 $4$ 乘所有已排除素数及 $p\le10^7$ 素数的积再减 1，必有 $3\bmod4$ 的新素因子。选 $M$ 容纳扩展面板，费用至少增加严格正的自配对。于是 $B_V<\mathcal J_M\le11/250$。这一论证也说明为什么不能把 T 的有限集严格界直接改写为无穷和严格小于阈值。
~~~~

更强的逐截断结论。所有 D≤M 的有限和严格小于 b，故非负上确界至多 b。每个有限组的指数和阶格均可被某个 M 同时容纳，不主张极限严格小于。

实例见 `AC.Small.E6_example`。

## F6 · `AC.Ratio.split_low`

[`A303656lean/Smooth.lean` L61](A303656lean/Smooth.lean#L61)

```lean
theorem split_low {M S q x : ℕ} (hs : 0 < S) (hq : q.Prime) (hx : x ∈ lows M q) :
    ∃ u ∈ smooth M S, ∃ z ∈ clean M S q, u*z = x
```

```text
@AC.Ratio.split_low : ∀ {M S q x : ℕ},
  0 < S → Nat.Prime q → x ∈ AC.Ratio.lows M q → ∃ u ∈ AC.Ratio.smooth M S, ∃ z ∈ AC.Ratio.clean M S q, u * z = x
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L18–28](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L18-L28)

~~~~text
这里和以下均允许 $j=0$。第二个阶比 $\tau=(a',b')$ 的各量加撇。给定 $(\sigma,\tau,q)$，置 $S=\alpha\beta\alpha'\beta'$，
$$
 A=\min(t/b,t'/b'),\quad B=\min(t/a,t'/a'),\qquad
 \Gamma(u,v)=
 \frac{\min\{A\gcd(\beta u,\beta'v),B\gcd(\alpha u,\alpha'v)\}}
      {I(\gcd(\alpha\beta u,\alpha'\beta'v))}.
$$
$u,v$ 各自的全部素因子须整除 $S$，可取 1。令
$$
 X_{\sigma,u}(d)=\sum_{\substack{z\ {\rm odd},\ (z,Sq)=1\\d\mid z}}W_{\sigma,q}(uz),
 \qquad J(d)=\sum_{l\mid d}\mu(d/l)\,l/I(l).
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L47–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L47-L47)

~~~~text
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

等价的有限正整数分解。smooth 以素因子集包含关系定义，clean 条件为 z 与 Sq 互素，均显式要求奇正且不超过 M。

实例见 `AC.Small.split_example`。

## F6 · `AC.Ratio.split_unique`

[`A303656lean/Smooth.lean` L53](A303656lean/Smooth.lean#L53)

```lean
theorem split_unique {M S q u v z w : ℕ} (hu : u ∈ smooth M S) (hv : v ∈ smooth M S)
    (hz : z ∈ clean M S q) (hw : w ∈ clean M S q) (he : u*z = v*w) :
    u = v ∧ z = w
```

```text
@AC.Ratio.split_unique : ∀ {M S q u v z w : ℕ},
  u ∈ AC.Ratio.smooth M S →
    v ∈ AC.Ratio.smooth M S → z ∈ AC.Ratio.clean M S q → w ∈ AC.Ratio.clean M S q → u * z = v * w → u = v ∧ z = w
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L25–28](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L25-L28)

~~~~text
$u,v$ 各自的全部素因子须整除 $S$，可取 1。令
$$
 X_{\sigma,u}(d)=\sum_{\substack{z\ {\rm odd},\ (z,Sq)=1\\d\mid z}}W_{\sigma,q}(uz),
 \qquad J(d)=\sum_{l\mid d}\mu(d/l)\,l/I(l).
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L47–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L47-L47)

~~~~text
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

与对应步骤等价。给定任意两种满足支撑和互素条件的分解，因子逐一相等，故 u 含 S 内全部幂次。

实例见 `AC.Small.split_example`。

## F6 · `AC.Ratio.Gamma_split`

[`A303656lean/SplitKernel.lean` L48](A303656lean/SplitKernel.lean#L48)

```lean
theorem Gamma_split {M q u v z w : ℕ} {s t : Shape}
    (hu : u ∈ smooth M (joint s t q)) (hv : v ∈ smooth M (joint s t q))
    (hz : z ∈ clean M (joint s t q) q) (hw : w ∈ clean M (joint s t q) q) :
    Gamma s t q (u*z) (v*w) = Gamma s t q u v * ((z.gcd w : ℝ) / I (z.gcd w))
```

```text
@AC.Ratio.Gamma_split : ∀ {M q u v z w : ℕ} {s t : AC.Shape},
  u ∈ AC.Ratio.smooth M (AC.Ratio.joint s t q) →
    v ∈ AC.Ratio.smooth M (AC.Ratio.joint s t q) →
      z ∈ AC.Ratio.clean M (AC.Ratio.joint s t q) q →
        w ∈ AC.Ratio.clean M (AC.Ratio.joint s t q) q →
          AC.Ratio.Gamma s t q (u * z) (v * w) = AC.Ratio.Gamma s t q u v * (↑(z.gcd w) / AC.I (z.gcd w))
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L18–28](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L18-L28)

~~~~text
这里和以下均允许 $j=0$。第二个阶比 $\tau=(a',b')$ 的各量加撇。给定 $(\sigma,\tau,q)$，置 $S=\alpha\beta\alpha'\beta'$，
$$
 A=\min(t/b,t'/b'),\quad B=\min(t/a,t'/a'),\qquad
 \Gamma(u,v)=
 \frac{\min\{A\gcd(\beta u,\beta'v),B\gcd(\alpha u,\alpha'v)\}}
      {I(\gcd(\alpha\beta u,\alpha'\beta'v))}.
$$
$u,v$ 各自的全部素因子须整除 $S$，可取 1。令
$$
 X_{\sigma,u}(d)=\sum_{\substack{z\ {\rm odd},\ (z,Sq)=1\\d\mid z}}W_{\sigma,q}(uz),
 \qquad J(d)=\sum_{l\mid d}\mu(d/l)\,l/I(l).
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L47–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L47-L47)

~~~~text
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

逐项等价。左边把完整 x,y 代入 Γ 的公式，右边只有 S 内 u,v 以及 S 外的共同因子 e/I(e)。三个 gcd 与 inflation 在同一对上分离。

实例见 `AC.Small.split_example`、`AC.Small.skew_Gamma`。

## F6 · `AC.Ratio.J_local`

[`A303656lean/SingleCoeff.lean` L126](A303656lean/SingleCoeff.lean#L126)

```lean
theorem J_local {p : ℕ} (hp : p.Prime) {i : ℕ} (hi : 0 < i) :
    J 1 = 1 ∧ J p = (1-schedC p) * p - 1 ∧
      J (p^(i+1)) = (1-schedC p) * ((p:ℝ)^(i+1) - (p:ℝ)^i)
```

```text
@AC.Ratio.J_local : ∀ {p : ℕ},
  Nat.Prime p →
    ∀ {i : ℕ},
      0 < i →
        AC.Ratio.J 1 = 1 ∧
          AC.Ratio.J p = (1 - AC.schedC p) * ↑p - 1 ∧
            AC.Ratio.J (p ^ (i + 1)) = (1 - AC.schedC p) * (↑p ^ (i + 1) - ↑p ^ i)
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L27–32](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L27-L32)

~~~~text
 X_{\sigma,u}(d)=\sum_{\substack{z\ {\rm odd},\ (z,Sq)=1\\d\mid z}}W_{\sigma,q}(uz),
 \qquad J(d)=\sum_{l\mid d}\mu(d/l)\,l/I(l).
$$
$X$ 隐含 $q,S,M$。$J$ 在奇整数上乘性，$J(1)=1$，
$J(l)=(1-\delta_l)l-1>0$ 对奇素数 $l$ 成立，
$J(l^i)=(1-\delta_l)(l^i-l^{i-1})>0$ 对 $i\ge2$ 成立。
~~~~

对该步骤的加强。i 从 1 开始写 i+1 次幂，故覆盖原文全部 i≥2。J 1、J p 另列。对素数 2 同样成立。乘性由 J_mult 证明。

实例见 `AC.Small.coeff_single_example`。

## F6 · `AC.Ratio.J_pos`

[`A303656lean/SingleCoeff.lean` L131](A303656lean/SingleCoeff.lean#L131)

```lean
theorem J_pos {d : ℕ} (hd : 0 < d) :
    0 < ∑ l ∈ d.divisors, mu (d/l) * ((l:ℝ) / I l)
```

```text
@AC.Ratio.J_pos : ∀ {d : ℕ}, 0 < d → 0 < ∑ l ∈ d.divisors, AC.mu (d / l) * (↑l / AC.I l)
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L27–32](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L27-L32)

~~~~text
 X_{\sigma,u}(d)=\sum_{\substack{z\ {\rm odd},\ (z,Sq)=1\\d\mid z}}W_{\sigma,q}(uz),
 \qquad J(d)=\sum_{l\mid d}\mu(d/l)\,l/I(l).
$$
$X$ 隐含 $q,S,M$。$J$ 在奇整数上乘性，$J(1)=1$，
$J(l)=(1-\delta_l)l-1>0$ 对奇素数 $l$ 成立，
$J(l^i)=(1-\delta_l)(l^i-l^{i-1})>0$ 对 $i\ge2$ 成立。
~~~~

原式的严格正性，证明推广到所有正整数。使用素数幂差分和乘性。

实例见 `AC.Small.coeff_single_example`。

## F6 · `AC.Ratio.X_expansion`

[`A303656lean/DivisorPair.lean` L62](A303656lean/DivisorPair.lean#L62)

```lean
theorem X_expansion (M q : ℕ) (C : Shape → ℕ → ℝ) (s t : Shape) (S u v : ℕ) :
    (∑ d ∈ clean M S q, J d * X M q C s S u d * X M q C t S v d) =
      ∑ z ∈ clean M S q, ∑ w ∈ clean M S q,
        ((z.gcd w : ℝ) / I (z.gcd w)) * W M q C s (u*z) * W M q C t (v*w)
```

```text
AC.Ratio.X_expansion : ∀ (M q : ℕ) (C : AC.Shape → ℕ → ℝ) (s t : AC.Shape) (S u v : ℕ),
  ∑ d ∈ AC.Ratio.clean M S q, AC.Ratio.J d * AC.Ratio.X M q C s S u d * AC.Ratio.X M q C t S v d =
    ∑ z ∈ AC.Ratio.clean M S q,
      ∑ w ∈ AC.Ratio.clean M S q, ↑(z.gcd w) / AC.I (z.gcd w) * AC.Ratio.W M q C s (u * z) * AC.Ratio.W M q C t (v * w)
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L25–29](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L25-L29)

~~~~text
$u,v$ 各自的全部素因子须整除 $S$，可取 1。令
$$
 X_{\sigma,u}(d)=\sum_{\substack{z\ {\rm odd},\ (z,Sq)=1\\d\mid z}}W_{\sigma,q}(uz),
 \qquad J(d)=\sum_{l\mid d}\mu(d/l)\,l/I(l).
$$
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L47–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L47-L47)

~~~~text
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

与对应步骤等价。对 X 的乘积展开一元整除反演。clean M S q 取奇正、与 Sq 互素且 ≤M 的指标。Y2 中 W 在 x>M 时为零，故未漏项。

实例见 `AC.Small.ratio_cross`。

## F6 · `AC.Ratio.outer_nonneg`

[`A303656lean/Ratio.lean` L25](A303656lean/Ratio.lean#L25)

```lean
theorem outer_nonneg {M q u v : ℕ} {s t : Shape} (hs : s.reduced) (ht : t.reduced)
    (hq : q ∈ heads M) (hu : u ∈ smooth M (joint s t q)) (hv : v ∈ smooth M (joint s t q))
    {c : Grid → ℝ} (hc : ∀ A, 0 ≤ c A) :
    0 ≤ outer M q (count c) s t u v
```

```text
@AC.Ratio.outer_nonneg : ∀ {M q u v : ℕ} {s t : AC.Shape},
  s.reduced →
    t.reduced →
      q ∈ AC.heads M →
        u ∈ AC.Ratio.smooth M (AC.Ratio.joint s t q) →
          v ∈ AC.Ratio.smooth M (AC.Ratio.joint s t q) →
            ∀ {c : AC.Grid → ℝ}, (∀ (A : AC.Grid), 0 ≤ c A) → 0 ≤ AC.Ratio.outer M q (AC.Ratio.count c) s t u v
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L25–40](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L25-L40)

~~~~text
$u,v$ 各自的全部素因子须整除 $S$，可取 1。令
$$
 X_{\sigma,u}(d)=\sum_{\substack{z\ {\rm odd},\ (z,Sq)=1\\d\mid z}}W_{\sigma,q}(uz),
 \qquad J(d)=\sum_{l\mid d}\mu(d/l)\,l/I(l).
$$
$X$ 隐含 $q,S,M$。$J$ 在奇整数上乘性，$J(1)=1$，
$J(l)=(1-\delta_l)l-1>0$ 对奇素数 $l$ 成立，
$J(l^i)=(1-\delta_l)(l^i-l^{i-1})>0$ 对 $i\ge2$ 成立。

**$S_{\rm ratio}$** 要求对每个 $M$，
$$
 \sum_q\kappa_q\sum_{\sigma,\tau}\ \sum_{u,v}\Gamma(u,v)
          \sum_{\substack{d\ {\rm odd}\\(d,Sq)=1}}
          J(d) X_{\sigma,u}(d)X_{\tau,v}(d)\le\frac{11}{250}.     \tag{Y3}
$$
非零项所有指标 $q,a,b,a',b',u,v,d$ 均至多 $M$。也可先把 (Y2) 的截断删去，(Y3) 取无穷非负和，以有限截断上确界解释。
~~~~

对该步骤的加强。各 u,v 的非负性。Gamma_pos、J_pos、X_nonneg 分别给出正系数和非负权重。计数函数允许任意非负实数。

实例见 `AC.Small.ratio_cross`。

## F6 · `AC.Ratio.Y3pair_eq`

[`A303656lean/Ratio.lean` L50](A303656lean/Ratio.lean#L50)

```lean
theorem Y3pair_eq (M : ℕ) {q : ℕ} (hq : q.Prime) (C : Shape → ℕ → ℝ) (s t : Shape) :
    Y3pair M q C s t = pairCost M q C s t
```

```text
AC.Ratio.Y3pair_eq : ∀ (M : ℕ) {q : ℕ},
  Nat.Prime q → ∀ (C : AC.Shape → ℕ → ℝ) (s t : AC.Shape), AC.Ratio.Y3pair M q C s t = AC.Ratio.pairCost M q C s t
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L34–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L34-L47)

~~~~text
**$S_{\rm ratio}$** 要求对每个 $M$，
$$
 \sum_q\kappa_q\sum_{\sigma,\tau}\ \sum_{u,v}\Gamma(u,v)
          \sum_{\substack{d\ {\rm odd}\\(d,Sq)=1}}
          J(d) X_{\sigma,u}(d)X_{\tau,v}(d)\le\frac{11}{250}.     \tag{Y3}
$$
非零项所有指标 $q,a,b,a',b',u,v,d$ 均至多 $M$。也可先把 (Y2) 的截断删去，(Y3) 取无穷非负和，以有限截断上确界解释。

**证明。** [ENERGY.md (E1)](ENERGY.md) 的无重根判据给出 (Y1) 精确计数 $h=bn,g=an$。每个素数只归入一个 $\sigma$，$n=\gcd(h,g)$。此时 $D=[h,g]=abn$，写 $n=q^j x$，则
$$
 H=t q^j x,\quad L=c q^j,\quad h/q^{v_q(h)}=\beta x,\quad
 g/q^{v_q(g)}=\alpha x,\quad r=D/L=\alpha\beta x .
$$
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

相同的阶比对逐个保持费用。内层 d、z、w 用 clean，外层 u、v 用 smooth，q,S 的限制不变。W 从任意输入函数形成，包含原面板。

实例见 `AC.Small.ratio_cross`。

## F6 · `AC.Ratio.Y3_finite`

[`A303656lean/Ratio.lean` L62](A303656lean/Ratio.lean#L62)

```lean
theorem Y3_finite {M : ℕ} {V : Panel} (hv : ∀ p ∈ V, p.grid.D ≤ M) :
    Y3 M (count (multiplicity V)) = tailBill V
```

```text
@AC.Ratio.Y3_finite : ∀ {M : ℕ} {V : AC.Panel},
  (∀ p ∈ V, p.grid.D ≤ M) → AC.Ratio.Y3 M (AC.Ratio.count (AC.multiplicity V)) = AC.tailBill V
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L34–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L34-L47)

~~~~text
**$S_{\rm ratio}$** 要求对每个 $M$，
$$
 \sum_q\kappa_q\sum_{\sigma,\tau}\ \sum_{u,v}\Gamma(u,v)
          \sum_{\substack{d\ {\rm odd}\\(d,Sq)=1}}
          J(d) X_{\sigma,u}(d)X_{\tau,v}(d)\le\frac{11}{250}.     \tag{Y3}
$$
非零项所有指标 $q,a,b,a',b',u,v,d$ 均至多 $M$。也可先把 (Y2) 的截断删去，(Y3) 取无穷非负和，以有限截断上确界解释。

**证明。** [ENERGY.md (E1)](ENERGY.md) 的无重根判据给出 (Y1) 精确计数 $h=bn,g=an$。每个素数只归入一个 $\sigma$，$n=\gcd(h,g)$。此时 $D=[h,g]=abn$，写 $n=q^j x$，则
$$
 H=t q^j x,\quad L=c q^j,\quad h/q^{v_q(h)}=\beta x,\quad
 g/q^{v_q(g)}=\alpha x,\quad r=D/L=\alpha\beta x .
$$
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L41–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L41-L54)

~~~~text
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
$$
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

与有限面板上的相应结论等价。有限 V 的等式。以实际计数逐格代替 Y1，并要求共同阶截断容纳全部 V。左侧用完整 (Y3)，右侧为原 (9) 的 schedule C 费用。

实例见 `AC.Small.Y3_example`、`AC.Small.ratio_tail_nonempty`。

## F6 · `AC.Ratio.Y3_native`

[`A303656lean/Ratio.lean` L73](A303656lean/Ratio.lean#L73)

```lean
theorem Y3_native (L M : ℕ) :
    Y3 M (native L) = tailBill (jointCut L M)
```

```text
AC.Ratio.Y3_native : ∀ (L M : ℕ), AC.Ratio.Y3 M (AC.Ratio.native L) = AC.tailBill (AC.jointCut L M)
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L7–18](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L7-L18)

~~~~text
沿用 [TARGET.md §2](TARGET.md) 的 schedule C，写 $q$ 为 top，$\kappa_q=1/[4\delta_q(1-\delta_q)]$，$I(r)=\prod_{l\mid r,\ l\ {\rm prime}}(1-\delta_l)^{-1}$。$q$ 总是奇素数。$\sigma=(a,b)$ 遍历奇正互素数对，$t=\max(a,b)$，$\alpha=a/q^{v_q(a)},\ \beta=b/q^{v_q(b)}$，$c=ab/(\alpha\beta)$。对奇 $n\ge1$，令
$$
 C_\sigma(n)=\#\{p>10^7:p\text{ 为素数},\ p\equiv3\bmod4,\ p\nmid abn,\
                   p\mid\gcd(\Phi_{bn}(9),\Phi_{an}(25))\}.        \tag{Y1}
$$
取整数 $M\ge1$。对 $x$ 奇且 $q\nmid x$，定义
$$
 W_{\sigma,q}(x)=I(\alpha\beta x)
 \sum_{\substack{j\ge0,\ 1<ab q^j x\le M\\P^+(ab q^j x)=q}}
               \frac{C_\sigma(q^j x)}{t q^j x}.                   \tag{Y2}
$$
这里和以下均允许 $j=0$。第二个阶比 $\tau=(a',b')$ 的各量加撇。给定 $(\sigma,\tau,q)$，置 $S=\alpha\beta\alpha'\beta'$，
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L34–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L34-L47)

~~~~text
**$S_{\rm ratio}$** 要求对每个 $M$，
$$
 \sum_q\kappa_q\sum_{\sigma,\tau}\ \sum_{u,v}\Gamma(u,v)
          \sum_{\substack{d\ {\rm odd}\\(d,Sq)=1}}
          J(d) X_{\sigma,u}(d)X_{\tau,v}(d)\le\frac{11}{250}.     \tag{Y3}
$$
非零项所有指标 $q,a,b,a',b',u,v,d$ 均至多 $M$。也可先把 (Y2) 的截断删去，(Y3) 取无穷非负和，以有限截断上确界解释。

**证明。** [ENERGY.md (E1)](ENERGY.md) 的无重根判据给出 (Y1) 精确计数 $h=bn,g=an$。每个素数只归入一个 $\sigma$，$n=\gcd(h,g)$。此时 $D=[h,g]=abn$，写 $n=q^j x$，则
$$
 H=t q^j x,\quad L=c q^j,\quad h/q^{v_q(h)}=\beta x,\quad
 g/q^{v_q(g)}=\alpha x,\quad r=D/L=\alpha\beta x .
$$
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

与对应步骤等价。严格保留 Y1 的 cyclotomic gcd 输入。Y3 与原生完整截断 jointCut 的 (9) 费用相等。

实例见 `AC.Small.Y3_example`。

## F6 · `AC.Ratio.Y3_mono`

[`A303656lean/Ratio.lean` L77](A303656lean/Ratio.lean#L77)

```lean
theorem Y3_mono (L : ℕ) : Monotone (fun M => Y3 M (native L))
```

```text
AC.Ratio.Y3_mono : ∀ (L : ℕ), Monotone fun M => AC.Ratio.Y3 M (AC.Ratio.native L)
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L34–40](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L34-L40)

~~~~text
**$S_{\rm ratio}$** 要求对每个 $M$，
$$
 \sum_q\kappa_q\sum_{\sigma,\tau}\ \sum_{u,v}\Gamma(u,v)
          \sum_{\substack{d\ {\rm odd}\\(d,Sq)=1}}
          J(d) X_{\sigma,u}(d)X_{\tau,v}(d)\le\frac{11}{250}.     \tag{Y3}
$$
非零项所有指标 $q,a,b,a',b',u,v,d$ 均至多 $M$。也可先把 (Y2) 的截断删去，(Y3) 取无穷非负和，以有限截断上确界解释。
~~~~

对该步骤的加强。按共同阶截断增加的非负总费不减，适用于任意门槛 L。用 Y3_native 和有限面板包含关系证明。

实例见 `AC.Small.Y3_example`。

## F6 · `AC.Ratio.P113`

[`A303656lean/Ratio.lean` L87](A303656lean/Ratio.lean#L87)

```lean
theorem P113 (L : ℕ) (b : ℝ) : TailBound L b ↔ RatioCondition L b
```

```text
AC.Ratio.P113 : ∀ (L : ℕ) (b : ℝ), AC.TailBound L b ↔ AC.Ratio.RatioCondition L b
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L3–7](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L3-L7)

~~~~text
## 1. 精确命题（P-NTAIL-113 · PROVED）

下面证明 $\mathrm T\iff S_{\rm ratio}$。其中 $S_{\rm ratio}$ 的真值仍 **UNRESOLVED**。与 [ENERGY.md (E2)](ENERGY.md) 的等式相比，没有辅助积分或带符号的平方和。与 (E3) 相比，没有几何平均放宽。整个系统只需要每种约分阶比的一元 cyclotomic gcd 及普通一元约数和。不同阶比仍要做双线性配对。这一点不能用 Cauchy 免费去掉，见 [GRAM.md](GRAM.md)。

沿用 [TARGET.md §2](TARGET.md) 的 schedule C，写 $q$ 为 top，$\kappa_q=1/[4\delta_q(1-\delta_q)]$，$I(r)=\prod_{l\mid r,\ l\ {\rm prime}}(1-\delta_l)^{-1}$。$q$ 总是奇素数。$\sigma=(a,b)$ 遍历奇正互素数对，$t=\max(a,b)$，$\alpha=a/q^{v_q(a)},\ \beta=b/q^{v_q(b)}$，$c=ab/(\alpha\beta)$。对奇 $n\ge1$，令
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L34–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L34-L47)

~~~~text
**$S_{\rm ratio}$** 要求对每个 $M$，
$$
 \sum_q\kappa_q\sum_{\sigma,\tau}\ \sum_{u,v}\Gamma(u,v)
          \sum_{\substack{d\ {\rm odd}\\(d,Sq)=1}}
          J(d) X_{\sigma,u}(d)X_{\tau,v}(d)\le\frac{11}{250}.     \tag{Y3}
$$
非零项所有指标 $q,a,b,a',b',u,v,d$ 均至多 $M$。也可先把 (Y2) 的截断删去，(Y3) 取无穷非负和，以有限截断上确界解释。

**证明。** [ENERGY.md (E1)](ENERGY.md) 的无重根判据给出 (Y1) 精确计数 $h=bn,g=an$。每个素数只归入一个 $\sigma$，$n=\gcd(h,g)$。此时 $D=[h,g]=abn$，写 $n=q^j x$，则
$$
 H=t q^j x,\quad L=c q^j,\quad h/q^{v_q(h)}=\beta x,\quad
 g/q^{v_q(g)}=\alpha x,\quad r=D/L=\alpha\beta x .
$$
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L41–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L41-L54)

~~~~text
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
$$
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

等价的参数族。TailBound 量化所有有限 V，RatioCondition 量化所有 M≥1。严格/非严格转换调用 tail_iff_joint 的加素数引理。

实例见 `AC.Small.Y3_example`。

## F6 · `AC.Ratio.T_iff_ratio`

[`A303656lean/Ratio.lean` L91](A303656lean/Ratio.lean#L91)

```lean
theorem T_iff_ratio :
    TailCondition ↔ RatioCondition (10^7) (11/250)
```

```text
AC.Ratio.T_iff_ratio : AC.TailCondition ↔ AC.Ratio.RatioCondition (10 ^ 7) (11 / 250)
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L3–7](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L3-L7)

~~~~text
## 1. 精确命题（P-NTAIL-113 · PROVED）

下面证明 $\mathrm T\iff S_{\rm ratio}$。其中 $S_{\rm ratio}$ 的真值仍 **UNRESOLVED**。与 [ENERGY.md (E2)](ENERGY.md) 的等式相比，没有辅助积分或带符号的平方和。与 (E3) 相比，没有几何平均放宽。整个系统只需要每种约分阶比的一元 cyclotomic gcd 及普通一元约数和。不同阶比仍要做双线性配对。这一点不能用 Cauchy 免费去掉，见 [GRAM.md](GRAM.md)。

沿用 [TARGET.md §2](TARGET.md) 的 schedule C，写 $q$ 为 top，$\kappa_q=1/[4\delta_q(1-\delta_q)]$，$I(r)=\prod_{l\mid r,\ l\ {\rm prime}}(1-\delta_l)^{-1}$。$q$ 总是奇素数。$\sigma=(a,b)$ 遍历奇正互素数对，$t=\max(a,b)$，$\alpha=a/q^{v_q(a)},\ \beta=b/q^{v_q(b)}$，$c=ab/(\alpha\beta)$。对奇 $n\ge1$，令
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L34–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L34-L47)

~~~~text
**$S_{\rm ratio}$** 要求对每个 $M$，
$$
 \sum_q\kappa_q\sum_{\sigma,\tau}\ \sum_{u,v}\Gamma(u,v)
          \sum_{\substack{d\ {\rm odd}\\(d,Sq)=1}}
          J(d) X_{\sigma,u}(d)X_{\tau,v}(d)\le\frac{11}{250}.     \tag{Y3}
$$
非零项所有指标 $q,a,b,a',b',u,v,d$ 均至多 $M$。也可先把 (Y2) 的截断删去，(Y3) 取无穷非负和，以有限截断上确界解释。

**证明。** [ENERGY.md (E1)](ENERGY.md) 的无重根判据给出 (Y1) 精确计数 $h=bn,g=an$。每个素数只归入一个 $\sigma$，$n=\gcd(h,g)$。此时 $D=[h,g]=abn$，写 $n=q^j x$，则
$$
 H=t q^j x,\quad L=c q^j,\quad h/q^{v_q(h)}=\beta x,\quad
 g/q^{v_q(g)}=\alpha x,\quad r=D/L=\alpha\beta x .
$$
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L41–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L41-L54)

~~~~text
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
$$
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

原门槛及阈值，44/1000=11/250。与 S_ratio 的有限 M 定义等价。未断言任一侧成立。

实例见 `AC.Small.ratio_tail_nonempty`、`AC.Small.Y3_example`。

## F6 · `AC.Ratio.JS_pos`

[`A303656lean/SingleCoeff.lean` L99](A303656lean/SingleCoeff.lean#L99)

```lean
theorem JS_pos (S : ℕ) {d : ℕ} (hd : 0 < d) : 0 < JS S d
```

```text
AC.Ratio.JS_pos : ∀ (S : ℕ) {d : ℕ}, 0 < d → 0 < AC.Ratio.JS S d
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L51–58](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L51-L58)

~~~~text
记 $I_S^*(l)$ 为 $I(l)$ 只乘 $S$ 外素数的部分。若 $\sigma=\tau$，可直接把整个 $(x,y)$ 的分子化为 $(t/c)\gcd(x,y)$，因为 $a,b$ 互素。将 $S$ 取为 $\alpha\beta$，得扣掉 $\kappa_q$ 后该格全费
$$
 \frac{t}{cI(S)}
 \sum_{\substack{d\ {\rm odd}\\q\nmid d}}
 J_S(d)\left(\sum_{d\mid x} W_{\sigma,q}(x)\right)^2,\qquad
 J_S(d)=\sum_{l\mid d}\mu(d/l)l/I_S^*(l)>0 .                    \tag{Y4}
$$
这里 $I(\gcd(r,r'))=I(S) I_S^*(\gcd(x,y))$，$J_S$ 在 $S$ 上改用普通 Euler $\varphi$ 局部因子。公式同时保留同阶比下不同 $j$ 的 pair。$\sigma=(1,1)$ 给出 (E6) 的正系数平方形式。
~~~~

对该步骤的加强。严格正性。outsideI S 只乘 S 外素数，JS 是 baseS 的一元 Möbius 反演。证明对任意正 d 成立，不需要奇性。

实例见 `AC.Small.coeff_single_example`。

## F6 · `AC.Ratio.JS_euler`

[`A303656lean/SingleCoeff.lean` L87](A303656lean/SingleCoeff.lean#L87)

```lean
theorem JS_euler {p S : ℕ} (hp : p ∈ S.primeFactors) (i : ℕ) :
    JS S (p^(i+1)) = ((p^(i+1)).totient : ℝ)
```

```text
@AC.Ratio.JS_euler : ∀ {p S : ℕ}, p ∈ S.primeFactors → ∀ (i : ℕ), AC.Ratio.JS S (p ^ (i + 1)) = ↑(p ^ (i + 1)).totient
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L51–58](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L51-L58)

~~~~text
记 $I_S^*(l)$ 为 $I(l)$ 只乘 $S$ 外素数的部分。若 $\sigma=\tau$，可直接把整个 $(x,y)$ 的分子化为 $(t/c)\gcd(x,y)$，因为 $a,b$ 互素。将 $S$ 取为 $\alpha\beta$，得扣掉 $\kappa_q$ 后该格全费
$$
 \frac{t}{cI(S)}
 \sum_{\substack{d\ {\rm odd}\\q\nmid d}}
 J_S(d)\left(\sum_{d\mid x} W_{\sigma,q}(x)\right)^2,\qquad
 J_S(d)=\sum_{l\mid d}\mu(d/l)l/I_S^*(l)>0 .                    \tag{Y4}
$$
这里 $I(\gcd(r,r'))=I(S) I_S^*(\gcd(x,y))$，$J_S$ 在 $S$ 上改用普通 Euler $\varphi$ 局部因子。公式同时保留同阶比下不同 $j$ 的 pair。$\sigma=(1,1)$ 给出 (E6) 的正系数平方形式。
~~~~

与 S 内的 Euler φ 局部修正相同。指数 i+1 覆盖全部正指数。

实例见 `AC.Small.coeff_single_example`。

## F6 · `AC.Ratio.same_Gamma`

[`A303656lean/Same.lean` L41](A303656lean/Same.lean#L41)

```lean
theorem same_Gamma {s : Shape} {q : ℕ} (hs : s.a.Coprime s.b) (hq : q.Prime)
    {x : ℕ} (hx : 0 < x) (y : ℕ) :
    Gamma s s q x y =
      (s.t:ℝ) / (s.c q * I (s.ablow q)) * baseS (s.ablow q) (x.gcd y)
```

```text
@AC.Ratio.same_Gamma : ∀ {s : AC.Shape} {q : ℕ},
  s.a.Coprime s.b →
    Nat.Prime q →
      ∀ {x : ℕ},
        0 < x →
          ∀ (y : ℕ),
            AC.Ratio.Gamma s s q x y = ↑s.t / (↑(s.c q) * AC.I (s.ablow q)) * AC.Ratio.baseS (s.ablow q) (x.gcd y)
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L49–58](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L49-L58)

~~~~text
### 1.1 相同阶比时的精确平方

记 $I_S^*(l)$ 为 $I(l)$ 只乘 $S$ 外素数的部分。若 $\sigma=\tau$，可直接把整个 $(x,y)$ 的分子化为 $(t/c)\gcd(x,y)$，因为 $a,b$ 互素。将 $S$ 取为 $\alpha\beta$，得扣掉 $\kappa_q$ 后该格全费
$$
 \frac{t}{cI(S)}
 \sum_{\substack{d\ {\rm odd}\\q\nmid d}}
 J_S(d)\left(\sum_{d\mid x} W_{\sigma,q}(x)\right)^2,\qquad
 J_S(d)=\sum_{l\mid d}\mu(d/l)l/I_S^*(l)>0 .                    \tag{Y4}
$$
这里 $I(\gcd(r,r'))=I(S) I_S^*(\gcd(x,y))$，$J_S$ 在 $S$ 上改用普通 Euler $\varphi$ 局部因子。公式同时保留同阶比下不同 $j$ 的 pair。$\sigma=(1,1)$ 给出 (E6) 的正系数平方形式。
~~~~

等价的核恒等式。分子为 (t/c)·gcd(x,y)，分母分成 I(S) 与 outsideI S。仅需互素阶比、正 x 和素数 q。

实例见 `AC.Small.Y4_example`。

## F6 · `AC.Ratio.Y4_finite`

[`A303656lean/Same.lean` L64](A303656lean/Same.lean#L64)

```lean
theorem Y4_finite {M q : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (c : Grid → ℝ) :
    Y4 M q (count c) s =
      ∑ A ∈ band M q s, ∑ B ∈ band M q s, c A * c B * A.core B q
```

```text
@AC.Ratio.Y4_finite : ∀ {M q : ℕ} {s : AC.Shape},
  s.reduced →
    q ∈ AC.heads M →
      ∀ (c : AC.Grid → ℝ),
        AC.Ratio.Y4 M q (AC.Ratio.count c) s =
          ∑ A ∈ AC.Ratio.band M q s, ∑ B ∈ AC.Ratio.band M q s, c A * c B * A.core B q
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L49–58](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L49-L58)

~~~~text
### 1.1 相同阶比时的精确平方

记 $I_S^*(l)$ 为 $I(l)$ 只乘 $S$ 外素数的部分。若 $\sigma=\tau$，可直接把整个 $(x,y)$ 的分子化为 $(t/c)\gcd(x,y)$，因为 $a,b$ 互素。将 $S$ 取为 $\alpha\beta$，得扣掉 $\kappa_q$ 后该格全费
$$
 \frac{t}{cI(S)}
 \sum_{\substack{d\ {\rm odd}\\q\nmid d}}
 J_S(d)\left(\sum_{d\mid x} W_{\sigma,q}(x)\right)^2,\qquad
 J_S(d)=\sum_{l\mid d}\mu(d/l)l/I_S^*(l)>0 .                    \tag{Y4}
$$
这里 $I(\gcd(r,r'))=I(S) I_S^*(\gcd(x,y))$，$J_S$ 在 $S$ 上改用普通 Euler $\varphi$ 局部因子。公式同时保留同阶比下不同 $j$ 的 pair。$\sigma=(1,1)$ 给出 (E6) 的正系数平方形式。
~~~~

比原文具体计数的形式更强。(Y4) 的正平方和恰等于相同阶比和 top 的全部有序项，未乘 κ。W 合并所有 j，不删除不同指数的交叉项。对任意实际计数或实数权重成立。

实例见 `AC.Small.Y4_example`。

## F6 · `AC.Ratio.Y4_native`

[`A303656lean/Same.lean` L70](A303656lean/Same.lean#L70)

```lean
theorem Y4_native {M q : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (L : ℕ) :
    Y4 M q (native L) s =
      ∑ A ∈ band M q s, ∑ B ∈ band M q s, E1 L A * E1 L B * A.core B q
```

```text
@AC.Ratio.Y4_native : ∀ {M q : ℕ} {s : AC.Shape},
  s.reduced →
    q ∈ AC.heads M →
      ∀ (L : ℕ),
        AC.Ratio.Y4 M q (AC.Ratio.native L) s =
          ∑ A ∈ AC.Ratio.band M q s, ∑ B ∈ AC.Ratio.band M q s, AC.E1 L A * AC.E1 L B * A.core B q
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L49–58](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L49-L58)

~~~~text
### 1.1 相同阶比时的精确平方

记 $I_S^*(l)$ 为 $I(l)$ 只乘 $S$ 外素数的部分。若 $\sigma=\tau$，可直接把整个 $(x,y)$ 的分子化为 $(t/c)\gcd(x,y)$，因为 $a,b$ 互素。将 $S$ 取为 $\alpha\beta$，得扣掉 $\kappa_q$ 后该格全费
$$
 \frac{t}{cI(S)}
 \sum_{\substack{d\ {\rm odd}\\q\nmid d}}
 J_S(d)\left(\sum_{d\mid x} W_{\sigma,q}(x)\right)^2,\qquad
 J_S(d)=\sum_{l\mid d}\mu(d/l)l/I_S^*(l)>0 .                    \tag{Y4}
$$
这里 $I(\gcd(r,r'))=I(S) I_S^*(\gcd(x,y))$，$J_S$ 在 $S$ 上改用普通 Euler $\varphi$ 局部因子。公式同时保留同阶比下不同 $j$ 的 pair。$\sigma=(1,1)$ 给出 (E6) 的正系数平方形式。
~~~~

原始 Y1 输入的相同阶比等式，下限参数化，L=10⁷ 恢复原文。

实例见 `AC.Small.Y4_cut`。

## F6 · `AC.Ratio.E6_square`

[`A303656lean/SameExample.lean` L12](A303656lean/SameExample.lean#L12)

```lean
theorem Ratio.E6_square (M : ℕ) (C : Shape → ℕ → ℝ) :
    scalar M C = ∑ q ∈ heads M, κ (schedC q) * Y4 M q C flat
```

```text
AC.Ratio.E6_square : ∀ (M : ℕ) (C : AC.Shape → ℕ → ℝ),
  AC.Ratio.scalar M C = ∑ q ∈ AC.heads M, AC.κ (AC.schedC q) * AC.Ratio.Y4 M q C AC.Ratio.flat
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L58–58](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L58-L58)

~~~~text
这里 $I(\gcd(r,r'))=I(S) I_S^*(\gcd(x,y))$，$J_S$ 在 $S$ 上改用普通 Euler $\varphi$ 局部因子。公式同时保留同阶比下不同 $j$ 的 pair。$\sigma=(1,1)$ 给出 (E6) 的正系数平方形式。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L117–124](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L117-L124)

~~~~text
不同格子的 pair 仍为正，故不能反用。对 $h=g=N$ 写 $N=\ell^a r$，其中 $a\ge1,\ P^+(r)<\ell$（$r=1$ 也准）。把同 $r$ 的所有 $a$ 先合并，T 必须控制
$$
 \sum_{\ell}\kappa_\ell
 \sum_{r,s:\ P^+(rs)<\ell}
 \frac{I([r,s])}{[r,s]}\,A_{\ell,r} A_{\ell,s}\le11/250,\qquad
 A_{\ell,r}=\sum_{a\ge1}\frac{c(\ell^a r,\ell^a r)}{\ell^a}.\tag{E6}
$$
这里 $r,s$ 是奇数，$P^+(1)=1$。等式核由 $\gcd(r,s)/(rs)=1/[r,s]$ 得出。特别是 $N=5\cdot3^k$ 的单格已有
~~~~

与对应步骤等价。(1,1) 阶比的 (Y4) 加权逐轮求和恰为 (E6)。C 包含任意有限面板及原生两种输入。

实例见 `AC.Small.Y4_example`。

## F6 · `AC.Ratio.bucket_gcd`

[`A303656lean/Bucket.lean` L41](A303656lean/Bucket.lean#L41)

```lean
theorem bucket_gcd (A : Grid) (s : Shape) (q y : ℕ) :
    u A s q (y.gcd (A.remD q)) = u A s q y ∧
    v A s q (y.gcd (A.remD q)) = v A s q y ∧
    den A s q (y.gcd (A.remD q)) = den A s q y
```

```text
AC.Ratio.bucket_gcd : ∀ (A : AC.Grid) (s : AC.Shape) (q y : ℕ),
  AC.Ratio.u A s q (y.gcd (A.remD q)) = AC.Ratio.u A s q y ∧
    AC.Ratio.v A s q (y.gcd (A.remD q)) = AC.Ratio.v A s q y ∧
      AC.Ratio.den A s q (y.gcd (A.remD q)) = AC.Ratio.den A s q y
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L62–72](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L62-L72)

~~~~text
固定轮、第二个阶比 $\tau$。记 $Z(e)=\sum_{e\mid y}W_{\tau,q}(y)$。第一个素数用 $h,g,H,m=h/q^{v_q(h)},n'=g/q^{v_q(g)},r=[m,n']$ 表示。令
$$
 Y_r(l)=\sum_{(y,r)=l}W_{\tau,q}(y),\qquad l\mid r.
$$
从按 $l\mid r$ 索引的数组 $Z(l)$ 出发，每个素数 $s\mid r$ 做一趟。按 $s$ 的指数**递增**，若 $sl\mid r$，将当前 $l$ 项减去当前 $sl$ 项。每一趟恰将该素数的“至少”条件换成准确指数，最高指数仍为“至少”。其它条件保持不变，每次运算的真结果非负，最终为 $Y_r(l)$。该操作也可用于每个标签单独向下取整后的整数质量，最后按同样计算出的个数向上补。直接对区间两端各自相减一般不能得出区间包围。

若 $(y,r)=l$，置
$$
 u_l=(m,\beta'l),\quad v_l=(n',\alpha'l),\quad d_l=(r,\alpha'\beta'l).
$$
三者正是把 $l$ 换成 $y$ 的结果。局部若 $v_s(y)<v_s(r)$，则 $v_s(l)=v_s(y)$，反之三种 gcd 的第一个参数的 $s$ 部都已饱和。故这一端对整个第二阶比贡献恰为
~~~~

对该步骤的加强。依靠两条低位轴都整除 r，分别将三个 gcd 中的 y 换为 gcd(y,r)。比原式更一般，不需先固定具体阶比对。

实例见 `AC.Small.Y5_example`。

## F6 · `AC.Ratio.Y5_finite`

[`A303656lean/Endpoint.lean` L33](A303656lean/Endpoint.lean#L33)

```lean
theorem Y5_finite {M q : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (A : Grid) (c : Grid → ℝ) :
    Y5 M q (count c) A s = κ (schedC q) * ∑ B ∈ band M q s, c B * A.core B q
```

```text
@AC.Ratio.Y5_finite : ∀ {M q : ℕ} {s : AC.Shape},
  s.reduced →
    q ∈ AC.heads M →
      ∀ (A : AC.Grid) (c : AC.Grid → ℝ),
        AC.Ratio.Y5 M q (AC.Ratio.count c) A s = AC.κ (AC.schedC q) * ∑ B ∈ AC.Ratio.band M q s, c B * A.core B q
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L62–77](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L62-L77)

~~~~text
固定轮、第二个阶比 $\tau$。记 $Z(e)=\sum_{e\mid y}W_{\tau,q}(y)$。第一个素数用 $h,g,H,m=h/q^{v_q(h)},n'=g/q^{v_q(g)},r=[m,n']$ 表示。令
$$
 Y_r(l)=\sum_{(y,r)=l}W_{\tau,q}(y),\qquad l\mid r.
$$
从按 $l\mid r$ 索引的数组 $Z(l)$ 出发，每个素数 $s\mid r$ 做一趟。按 $s$ 的指数**递增**，若 $sl\mid r$，将当前 $l$ 项减去当前 $sl$ 项。每一趟恰将该素数的“至少”条件换成准确指数，最高指数仍为“至少”。其它条件保持不变，每次运算的真结果非负，最终为 $Y_r(l)$。该操作也可用于每个标签单独向下取整后的整数质量，最后按同样计算出的个数向上补。直接对区间两端各自相减一般不能得出区间包围。

若 $(y,r)=l$，置
$$
 u_l=(m,\beta'l),\quad v_l=(n',\alpha'l),\quad d_l=(r,\alpha'\beta'l).
$$
三者正是把 $l$ 换成 $y$ 的结果。局部若 $v_s(y)<v_s(r)$，则 $v_s(l)=v_s(y)$，反之三种 gcd 的第一个参数的 $s$ 部都已饱和。故这一端对整个第二阶比贡献恰为
$$
 \kappa_q\frac{I(r)}{H}\sum_{l\mid r}
  \frac{Y_r(l)}{I(d_l)}\min\{u_l H/h,u_l t'/b',v_l H/g,v_l t'/a'\}.   \tag{Y5}
$$
只计算两阶比中的一个方向时对异阶比乘 2，对同阶比不乘，前者覆盖有序计费，后者已包括全部方向。
~~~~

比原文具体计数的形式更强。逐格版本，第一端 A 固定，第二阶比所有格子的 c 计数可取任意实数。显式 κ、I(r)/H、Y、四数最小值和 I(d_l)，未乘第一端计数。

实例见 `AC.Small.Y5_example`。

## F6 · `AC.Ratio.Y5_panel`

[`A303656lean/Endpoint.lean` L47](A303656lean/Endpoint.lean#L47)

```lean
theorem Y5_panel {M q : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (p : IP) (hp : p.grid.top = q) {V : Panel} (hv : ∀ t ∈ V, t.grid.D ≤ M) :
    Y5 M q (count (multiplicity V)) p.grid s =
      ∑ t ∈ V with t.grid.top = q ∧ t.grid.shape = s, p.grid.edge t.grid
```

```text
@AC.Ratio.Y5_panel : ∀ {M q : ℕ} {s : AC.Shape},
  s.reduced →
    q ∈ AC.heads M →
      ∀ (p : AC.IP),
        p.grid.top = q →
          ∀ {V : AC.Panel},
            (∀ t ∈ V, t.grid.D ≤ M) →
              AC.Ratio.Y5 M q (AC.Ratio.count (AC.multiplicity V)) p.grid s =
                ∑ t ∈ V with t.grid.top = q ∧ t.grid.shape = s, p.grid.edge t.grid
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L62–77](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L62-L77)

~~~~text
固定轮、第二个阶比 $\tau$。记 $Z(e)=\sum_{e\mid y}W_{\tau,q}(y)$。第一个素数用 $h,g,H,m=h/q^{v_q(h)},n'=g/q^{v_q(g)},r=[m,n']$ 表示。令
$$
 Y_r(l)=\sum_{(y,r)=l}W_{\tau,q}(y),\qquad l\mid r.
$$
从按 $l\mid r$ 索引的数组 $Z(l)$ 出发，每个素数 $s\mid r$ 做一趟。按 $s$ 的指数**递增**，若 $sl\mid r$，将当前 $l$ 项减去当前 $sl$ 项。每一趟恰将该素数的“至少”条件换成准确指数，最高指数仍为“至少”。其它条件保持不变，每次运算的真结果非负，最终为 $Y_r(l)$。该操作也可用于每个标签单独向下取整后的整数质量，最后按同样计算出的个数向上补。直接对区间两端各自相减一般不能得出区间包围。

若 $(y,r)=l$，置
$$
 u_l=(m,\beta'l),\quad v_l=(n',\alpha'l),\quad d_l=(r,\alpha'\beta'l).
$$
三者正是把 $l$ 换成 $y$ 的结果。局部若 $v_s(y)<v_s(r)$，则 $v_s(l)=v_s(y)$，反之三种 gcd 的第一个参数的 $s$ 部都已饱和。故这一端对整个第二阶比贡献恰为
$$
 \kappa_q\frac{I(r)}{H}\sum_{l\mid r}
  \frac{Y_r(l)}{I(d_l)}\min\{u_l H/h,u_l t'/b',v_l H/g,v_l t'/a'\}.   \tag{Y5}
$$
只计算两阶比中的一个方向时对异阶比乘 2，对同阶比不乘，前者覆盖有序计费，后者已包括全部方向。
~~~~

等价的任意有限面板版本。p 是固定第一端素数，原始 edge 已含 κ，按实际素数取和而非按格子。

实例见 `AC.Small.Y5_example`。

## F6 · `AC.Ratio.Y5_native`

[`A303656lean/Endpoint.lean` L69](A303656lean/Endpoint.lean#L69)

```lean
theorem Y5_native {M q : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (A : Grid) (L : ℕ) :
    Y5 M q (native L) A s = κ (schedC q) * ∑ B ∈ band M q s, E1 L B * A.core B q
```

```text
@AC.Ratio.Y5_native : ∀ {M q : ℕ} {s : AC.Shape},
  s.reduced →
    q ∈ AC.heads M →
      ∀ (A : AC.Grid) (L : ℕ),
        AC.Ratio.Y5 M q (AC.Ratio.native L) A s = AC.κ (AC.schedC q) * ∑ B ∈ AC.Ratio.band M q s, AC.E1 L B * A.core B q
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L62–77](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L62-L77)

~~~~text
固定轮、第二个阶比 $\tau$。记 $Z(e)=\sum_{e\mid y}W_{\tau,q}(y)$。第一个素数用 $h,g,H,m=h/q^{v_q(h)},n'=g/q^{v_q(g)},r=[m,n']$ 表示。令
$$
 Y_r(l)=\sum_{(y,r)=l}W_{\tau,q}(y),\qquad l\mid r.
$$
从按 $l\mid r$ 索引的数组 $Z(l)$ 出发，每个素数 $s\mid r$ 做一趟。按 $s$ 的指数**递增**，若 $sl\mid r$，将当前 $l$ 项减去当前 $sl$ 项。每一趟恰将该素数的“至少”条件换成准确指数，最高指数仍为“至少”。其它条件保持不变，每次运算的真结果非负，最终为 $Y_r(l)$。该操作也可用于每个标签单独向下取整后的整数质量，最后按同样计算出的个数向上补。直接对区间两端各自相减一般不能得出区间包围。

若 $(y,r)=l$，置
$$
 u_l=(m,\beta'l),\quad v_l=(n',\alpha'l),\quad d_l=(r,\alpha'\beta'l).
$$
三者正是把 $l$ 换成 $y$ 的结果。局部若 $v_s(y)<v_s(r)$，则 $v_s(l)=v_s(y)$，反之三种 gcd 的第一个参数的 $s$ 部都已饱和。故这一端对整个第二阶比贡献恰为
$$
 \kappa_q\frac{I(r)}{H}\sum_{l\mid r}
  \frac{Y_r(l)}{I(d_l)}\min\{u_l H/h,u_l t'/b',v_l H/g,v_l t'/a'\}.   \tag{Y5}
$$
只计算两阶比中的一个方向时对异阶比乘 2，对同阶比不乘，前者覆盖有序计费，后者已包括全部方向。
~~~~

与对应步骤等价。用 Y1 cyclotomic 计数的原式。右侧将同格合并为 E1 乘原核。

实例见 `AC.Small.Y5_example`。

## F6 · `AC.Sieve.pass_partial`

[`A303656lean/SievePass.lean` L86](A303656lean/SievePass.lean#L86)

```lean
theorem pass_partial (D : Finset ℕ) (w : ℕ → R) {r q : ℕ} {P : Finset ℕ}
    (hp : P ⊆ r.primeFactors) (hq : q.Prime) (hn : q ∉ P)
    {x : ℕ → R} (hx : ∀ l ∈ r.divisors, x l = batch D w r P l)
    (i : ℕ) {l : ℕ} (hl : l ∈ r.divisors) :
    sweep r q ((order r q).take i) x l =
      if l ∈ (order r q).take i then batch D w r (insert q P) l else batch D w r P l
```

```text
@AC.Sieve.pass_partial : ∀ {R : Type u_1} [inst : AddCommGroup R] (D : Finset ℕ) (w : ℕ → R) {r q : ℕ} {P : Finset ℕ},
  P ⊆ r.primeFactors →
    Nat.Prime q →
      q ∉ P →
        ∀ {x : ℕ → R},
          (∀ l ∈ r.divisors, x l = AC.Sieve.batch D w r P l) →
            ∀ (i : ℕ) {l : ℕ},
              l ∈ r.divisors →
                AC.Sieve.sweep r q (List.take i (AC.Sieve.order r q)) x l =
                  if l ∈ List.take i (AC.Sieve.order r q) then AC.Sieve.batch D w r (insert q P) l
                  else AC.Sieve.batch D w r P l
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L62–66](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L62-L66)

~~~~text
固定轮、第二个阶比 $\tau$。记 $Z(e)=\sum_{e\mid y}W_{\tau,q}(y)$。第一个素数用 $h,g,H,m=h/q^{v_q(h)},n'=g/q^{v_q(g)},r=[m,n']$ 表示。令
$$
 Y_r(l)=\sum_{(y,r)=l}W_{\tau,q}(y),\qquad l\mid r.
$$
从按 $l\mid r$ 索引的数组 $Z(l)$ 出发，每个素数 $s\mid r$ 做一趟。按 $s$ 的指数**递增**，若 $sl\mid r$，将当前 $l$ 项减去当前 $sl$ 项。每一趟恰将该素数的“至少”条件换成准确指数，最高指数仍为“至少”。其它条件保持不变，每次运算的真结果非负，最终为 $Y_r(l)$。该操作也可用于每个标签单独向下取整后的整数质量，最后按同样计算出的个数向上补。直接对区间两端各自相减一般不能得出区间包围。
~~~~

对该步骤的加强。对按素因子 q 的指数递增排序的除数表，就地 foldl 更新任意前 i 项。已更新的索引达到新精度，其余保持旧精度，证明覆盖每一步。

实例见 `AC.Small.integer_sieve`。

## F6 · `AC.Sieve.intermediate_nonneg`

[`A303656lean/SieveResult.lean` L48](A303656lean/SieveResult.lean#L48)

```lean
theorem intermediate_nonneg [PartialOrder R] [IsOrderedAddMonoid R]
    {D : Finset ℕ} {w : ℕ → R} (hw : ∀ y ∈ D, 0 ≤ w y)
    {r q l : ℕ} {ps : List ℕ} (hn : (q :: ps).Nodup)
    (hp : (q :: ps).toFinset ⊆ r.primeFactors) (i : ℕ) (hl : l ∈ r.divisors) :
    0 ≤ sweep r q ((order r q).take i) (run r (initialArray D w) ps) l
```

```text
@AC.Sieve.intermediate_nonneg : ∀ {R : Type u_1} [inst : AddCommGroup R] [inst_1 : PartialOrder R]
  [IsOrderedAddMonoid R] {D : Finset ℕ} {w : ℕ → R},
  (∀ y ∈ D, 0 ≤ w y) →
    ∀ {r q l : ℕ} {ps : List ℕ},
      (q :: ps).Nodup →
        (q :: ps).toFinset ⊆ r.primeFactors →
          ∀ (i : ℕ),
            l ∈ r.divisors →
              0 ≤
                AC.Sieve.sweep r q (List.take i (AC.Sieve.order r q)) (AC.Sieve.run r (AC.Sieve.initialArray D w) ps) l
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L66–66](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L66-L66)

~~~~text
从按 $l\mid r$ 索引的数组 $Z(l)$ 出发，每个素数 $s\mid r$ 做一趟。按 $s$ 的指数**递增**，若 $sl\mid r$，将当前 $l$ 项减去当前 $sl$ 项。每一趟恰将该素数的“至少”条件换成准确指数，最高指数仍为“至少”。其它条件保持不变，每次运算的真结果非负，最终为 $Y_r(l)$。该操作也可用于每个标签单独向下取整后的整数质量，最后按同样计算出的个数向上补。直接对区间两端各自相减一般不能得出区间包围。
~~~~

对该步骤的加强。任意已完成的无重素数列表、任意当前趟前缀、任意有效格子均非负。非负性要求权重非负，适用于 ℤ 与 ℝ。

实例见 `AC.Small.integer_sieve`。

## F6 · `AC.Sieve.compute_eq`

[`A303656lean/SieveResult.lean` L42](A303656lean/SieveResult.lean#L42)

```lean
theorem compute_eq (D : Finset ℕ) (w : ℕ → R) {r l : ℕ} (hl : l ∈ r.divisors) :
    compute r (initialArray D w) l = ∑ y ∈ D with y.gcd r = l, w y
```

```text
@AC.Sieve.compute_eq : ∀ {R : Type u_1} [inst : AddCommGroup R] (D : Finset ℕ) (w : ℕ → R) {r l : ℕ},
  l ∈ r.divisors → AC.Sieve.compute r (AC.Sieve.initialArray D w) l = ∑ y ∈ D with y.gcd r = l, w y
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L62–66](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L62-L66)

~~~~text
固定轮、第二个阶比 $\tau$。记 $Z(e)=\sum_{e\mid y}W_{\tau,q}(y)$。第一个素数用 $h,g,H,m=h/q^{v_q(h)},n'=g/q^{v_q(g)},r=[m,n']$ 表示。令
$$
 Y_r(l)=\sum_{(y,r)=l}W_{\tau,q}(y),\qquad l\mid r.
$$
从按 $l\mid r$ 索引的数组 $Z(l)$ 出发，每个素数 $s\mid r$ 做一趟。按 $s$ 的指数**递增**，若 $sl\mid r$，将当前 $l$ 项减去当前 $sl$ 项。每一趟恰将该素数的“至少”条件换成准确指数，最高指数仍为“至少”。其它条件保持不变，每次运算的真结果非负，最终为 $Y_r(l)$。该操作也可用于每个标签单独向下取整后的整数质量，最后按同样计算出的个数向上补。直接对区间两端各自相减一般不能得出区间包围。
~~~~

对该步骤的加强。整张数组的 gcd 还原定理。initialArray 是原 Z，经每个素数一趟更新得到直接按 gcd 分桶的值。可用任意加法交换群。

实例见 `AC.Small.integer_sieve`。

## F6 · `AC.Sieve.round_bounds`

[`A303656lean/Rounding.lean` L42](A303656lean/Rounding.lean#L42)

```lean
theorem round_bounds (S : Finset α) (y : α → ℕ) (w : α → ℝ) (K : ℝ)
    {r l : ℕ} (hl : l ∈ r.divisors) :
    let a := compute r (byLabel S y (fun i => ⌊K * w i⌋)) l
    let n := compute r (byLabel S y (fun _ => (1:ℤ))) l
    (a:ℝ) ≤ K * (∑ i ∈ S with (y i).gcd r = l, w i) ∧
      K * (∑ i ∈ S with (y i).gcd r = l, w i) ≤ (a:ℝ) + n
```

```text
@AC.Sieve.round_bounds : ∀ {α : Type u_1} (S : Finset α) (y : α → ℕ) (w : α → ℝ) (K : ℝ) {r l : ℕ},
  l ∈ r.divisors →
    have a := AC.Sieve.compute r (AC.Sieve.byLabel S y fun i => ⌊K * w i⌋) l;
    have n := AC.Sieve.compute r (AC.Sieve.byLabel S y fun x => 1) l;
    ↑a ≤ K * ∑ i ∈ S with (y i).gcd r = l, w i ∧ K * ∑ i ∈ S with (y i).gcd r = l, w i ≤ ↑a + ↑n
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L66–66](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L66-L66)

~~~~text
从按 $l\mid r$ 索引的数组 $Z(l)$ 出发，每个素数 $s\mid r$ 做一趟。按 $s$ 的指数**递增**，若 $sl\mid r$，将当前 $l$ 项减去当前 $sl$ 项。每一趟恰将该素数的“至少”条件换成准确指数，最高指数仍为“至少”。其它条件保持不变，每次运算的真结果非负，最终为 $Y_r(l)$。该操作也可用于每个标签单独向下取整后的整数质量，最后按同样计算出的个数向上补。直接对区间两端各自相减一般不能得出区间包围。
~~~~

与对应步骤等价。对标签先逐个向下取整再合并。分桶后的整数下界加上同一算法的标签个数给出上界。保留放大系数 K，结论针对放大后的质量。

实例见 `AC.Small.duplicate_labels`。

## F6 · `AC.Ratio.array_panel`

[`A303656lean/SieveResult.lean` L78](A303656lean/SieveResult.lean#L78)

```lean
theorem array_panel {M q : ℕ} {s : Shape} (hs : s.reduced) (hq : q ∈ heads M)
    (p : IP) (hp : p.grid.top = q) {V : Panel} (hv : ∀ t ∈ V, t.grid.D ≤ M) :
    Y5array M q (count (multiplicity V)) p.grid s =
      ∑ t ∈ V with t.grid.top = q ∧ t.grid.shape = s, p.grid.edge t.grid
```

```text
@AC.Ratio.array_panel : ∀ {M q : ℕ} {s : AC.Shape},
  s.reduced →
    q ∈ AC.heads M →
      ∀ (p : AC.IP),
        p.grid.top = q →
          ∀ {V : AC.Panel},
            (∀ t ∈ V, t.grid.D ≤ M) →
              AC.Ratio.Y5array M q (AC.Ratio.count (AC.multiplicity V)) p.grid s =
                ∑ t ∈ V with t.grid.top = q ∧ t.grid.shape = s, p.grid.edge t.grid
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L62–77](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L62-L77)

~~~~text
固定轮、第二个阶比 $\tau$。记 $Z(e)=\sum_{e\mid y}W_{\tau,q}(y)$。第一个素数用 $h,g,H,m=h/q^{v_q(h)},n'=g/q^{v_q(g)},r=[m,n']$ 表示。令
$$
 Y_r(l)=\sum_{(y,r)=l}W_{\tau,q}(y),\qquad l\mid r.
$$
从按 $l\mid r$ 索引的数组 $Z(l)$ 出发，每个素数 $s\mid r$ 做一趟。按 $s$ 的指数**递增**，若 $sl\mid r$，将当前 $l$ 项减去当前 $sl$ 项。每一趟恰将该素数的“至少”条件换成准确指数，最高指数仍为“至少”。其它条件保持不变，每次运算的真结果非负，最终为 $Y_r(l)$。该操作也可用于每个标签单独向下取整后的整数质量，最后按同样计算出的个数向上补。直接对区间两端各自相减一般不能得出区间包围。

若 $(y,r)=l$，置
$$
 u_l=(m,\beta'l),\quad v_l=(n',\alpha'l),\quad d_l=(r,\alpha'\beta'l).
$$
三者正是把 $l$ 换成 $y$ 的结果。局部若 $v_s(y)<v_s(r)$，则 $v_s(l)=v_s(y)$，反之三种 gcd 的第一个参数的 $s$ 部都已饱和。故这一端对整个第二阶比贡献恰为
$$
 \kappa_q\frac{I(r)}{H}\sum_{l\mid r}
  \frac{Y_r(l)}{I(d_l)}\min\{u_l H/h,u_l t'/b',v_l H/g,v_l t'/a'\}.   \tag{Y5}
$$
只计算两阶比中的一个方向时对异阶比乘 2，对同阶比不乘，前者覆盖有序计费，后者已包括全部方向。
~~~~

与对应步骤等价。将 Y5_panel 左侧替换为实际排序更新后的数组，右侧仍是 (9) 的实素数费用。

实例见 `AC.Small.Y5_example`。

## F6 · `AC.Ratio.directions`

[`A303656lean/Directions.lean` L33](A303656lean/Directions.lean#L33)

```lean
theorem directions {M q : ℕ} {s t : Shape} (hs : s.reduced) (ht : t.reduced)
    (hq : q ∈ heads M) (c : Grid → ℝ) :
    (∑ ij ∈ ({(s,t),(t,s)} : Finset (Shape × Shape)), direction M q c ij.1 ij.2) =
      (if s = t then 1 else 2) * direction M q c s t
```

```text
@AC.Ratio.directions : ∀ {M q : ℕ} {s t : AC.Shape},
  s.reduced →
    t.reduced →
      q ∈ AC.heads M →
        ∀ (c : AC.Grid → ℝ),
          ∑ ij ∈ {(s, t), (t, s)}, AC.Ratio.direction M q c ij.1 ij.2 =
            (if s = t then 1 else 2) * AC.Ratio.direction M q c s t
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L72–77](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L72-L77)

~~~~text
三者正是把 $l$ 换成 $y$ 的结果。局部若 $v_s(y)<v_s(r)$，则 $v_s(l)=v_s(y)$，反之三种 gcd 的第一个参数的 $s$ 部都已饱和。故这一端对整个第二阶比贡献恰为
$$
 \kappa_q\frac{I(r)}{H}\sum_{l\mid r}
  \frac{Y_r(l)}{I(d_l)}\min\{u_l H/h,u_l t'/b',v_l H/g,v_l t'/a'\}.   \tag{Y5}
$$
只计算两阶比中的一个方向时对异阶比乘 2，对同阶比不乘，前者覆盖有序计费，后者已包括全部方向。
~~~~

与对应步骤等价。两种方向以有序形状对的 Finset 表示，同阶比时自动去重，不同阶比才乘二。

实例见 `AC.Small.directions_example`。

## F6 · `AC.Ratio.via_array`

[`A303656lean/Directions.lean` L43](A303656lean/Directions.lean#L43)

```lean
theorem via_array (M : ℕ) (c : Grid → ℝ) :
    (∑ q ∈ heads M, ∑ s ∈ shapes M, ∑ t ∈ shapes M, direction M q c s t) =
      cellBill (cells M) c
```

```text
AC.Ratio.via_array : ∀ (M : ℕ) (c : AC.Grid → ℝ),
  ∑ q ∈ AC.heads M, ∑ s ∈ AC.shapes M, ∑ t ∈ AC.shapes M, AC.Ratio.direction M q c s t = AC.cellBill (AC.cells M) c
```

[`analysis/persistent/n-tail-20261213/SHAPES.md` L62–79](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L62-L79)

~~~~text
固定轮、第二个阶比 $\tau$。记 $Z(e)=\sum_{e\mid y}W_{\tau,q}(y)$。第一个素数用 $h,g,H,m=h/q^{v_q(h)},n'=g/q^{v_q(g)},r=[m,n']$ 表示。令
$$
 Y_r(l)=\sum_{(y,r)=l}W_{\tau,q}(y),\qquad l\mid r.
$$
从按 $l\mid r$ 索引的数组 $Z(l)$ 出发，每个素数 $s\mid r$ 做一趟。按 $s$ 的指数**递增**，若 $sl\mid r$，将当前 $l$ 项减去当前 $sl$ 项。每一趟恰将该素数的“至少”条件换成准确指数，最高指数仍为“至少”。其它条件保持不变，每次运算的真结果非负，最终为 $Y_r(l)$。该操作也可用于每个标签单独向下取整后的整数质量，最后按同样计算出的个数向上补。直接对区间两端各自相减一般不能得出区间包围。

若 $(y,r)=l$，置
$$
 u_l=(m,\beta'l),\quad v_l=(n',\alpha'l),\quad d_l=(r,\alpha'\beta'l).
$$
三者正是把 $l$ 换成 $y$ 的结果。局部若 $v_s(y)<v_s(r)$，则 $v_s(l)=v_s(y)$，反之三种 gcd 的第一个参数的 $s$ 部都已饱和。故这一端对整个第二阶比贡献恰为
$$
 \kappa_q\frac{I(r)}{H}\sum_{l\mid r}
  \frac{Y_r(l)}{I(d_l)}\min\{u_l H/h,u_l t'/b',v_l H/g,v_l t'/a'\}.   \tag{Y5}
$$
只计算两阶比中的一个方向时对异阶比乘 2，对同阶比不乘，前者覆盖有序计费，后者已包括全部方向。

**检验。** `python3 -I -B code/shape.py` 用 Fraction 将 (Y3)、(Y5) 与原始三项最小值的 (9) 逐面板比较，另在每个相同阶比内核对 (Y4)，逐格对照 gcd 分桶。$p\le500,4000,14000$ 三个参考面板分别有 49、279、832 个惰性素数，151、1537、6844 个有序项。另用含 448 种阶格的形式面板检验 567262 个带重数有序项，含 $q=3,5,7,37$、$j=0$、两轴方向互换及重复阶。全部精确相等。
~~~~

与对应步骤等价。所有轮和有序阶比汇总的正确性推论。用实际计算出的 Z→Y 数组恢复逐格费用。

实例见 `AC.Small.Y5_example`。

## F6 · `AC.interval_price`

[`A303656lean/Lebesgue.lean` L17](A303656lean/Lebesgue.lean#L17)

```lean
theorem interval_price (t w : ℝ) (ht : 0 ≤ t) :
    IntegrableOn (fun z => w * bit (z ≤ t)) (Set.Ici (0 : ℝ)) ∧
    (∫ z in Set.Ici (0 : ℝ), w * bit (z ≤ t)) = w * t
```

```text
AC.interval_price : ∀ (t w : ℝ),
  0 ≤ t →
    MeasureTheory.IntegrableOn (fun z => w * AC.bit (z ≤ t)) (Set.Ici 0) MeasureTheory.volume ∧
      ∫ (z : ℝ) in Set.Ici 0, w * AC.bit (z ≤ t) = w * t
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L22–38](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L22-L38)

~~~~text
**等价命题 $S_=$（UNRESOLVED）。** 对每个整数 $M\ge1$，下列有理数 $\mathcal J_M$ 不超过 $11/250$。用非负实变量 $z$，令
$$
 U_{\ell,d,e,a,b,f}(z)=
 \sum_{\substack{x\in X_M,\ \ell_x=\ell\\ ad\mid m_x,\ be\mid n_x,\ f\mid r_x\\
 z h_x\le d H_x,\ z g_x\le e H_x}}
 \frac{I(r_x)c(h_x,g_x)}{H_x}.
$$
对正整数 $d,e,a,b,f\le M$ 取和，$\ell$ 遍历不超过 $M$ 的奇素数，
$$
 \mathcal J_M=
 \sum_\ell\kappa_\ell
 \sum_{d,e}\frac1{I(de)}
 \sum_{\substack{a,b,f\\ (f,de)=1}}
 \mu(a)\mu(b)\mu(f)\left(\prod_{q\mid f}\delta_q\right)
 \int_0^\infty U_{\ell,d,e,a,b,f}(z)^2\,dz .\tag{E2}
$$
每个积分是按有理断点排序后的有限阶梯和。必须在有限 $M$ 内合计带符号的项。本文不对任何无穷级数作有符号重排。
~~~~

对该步骤的加强。阶梯和与实积分对照的单个区间。对任意非负端点 t 和任意实权重 w，证明可积及积分 wt，含 t=0。

实例见 `AC.Small.leb_example`、`AC.Small.actual_tail_nonempty`。

## F6 · `AC.stair_lebesgue`

[`A303656lean/Lebesgue.lean` L32](A303656lean/Lebesgue.lean#L32)

```lean
theorem stair_lebesgue {ι : Type*} (S : Finset ι) (a w : ι → ℝ)
    (ha : ∀ i ∈ S, 0 ≤ a i) :
    let g := fun z => (∑ i ∈ S, w i * bit (z ≤ a i))^2
    IntegrableOn g (Set.Ici 0) ∧
    (∫ z in Set.Ici (0 : ℝ), g z) = stepIntegral (S.image a) g
```

```text
@AC.stair_lebesgue : ∀ {ι : Type u_1} (S : Finset ι) (a w : ι → ℝ),
  (∀ i ∈ S, 0 ≤ a i) →
    have g := fun z => (∑ i ∈ S, w i * AC.bit (z ≤ a i)) ^ 2;
    MeasureTheory.IntegrableOn g (Set.Ici 0) MeasureTheory.volume ∧
      ∫ (z : ℝ) in Set.Ici 0, g z = AC.stepIntegral (Finset.image a S) g
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L22–38](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L22-L38)

~~~~text
**等价命题 $S_=$（UNRESOLVED）。** 对每个整数 $M\ge1$，下列有理数 $\mathcal J_M$ 不超过 $11/250$。用非负实变量 $z$，令
$$
 U_{\ell,d,e,a,b,f}(z)=
 \sum_{\substack{x\in X_M,\ \ell_x=\ell\\ ad\mid m_x,\ be\mid n_x,\ f\mid r_x\\
 z h_x\le d H_x,\ z g_x\le e H_x}}
 \frac{I(r_x)c(h_x,g_x)}{H_x}.
$$
对正整数 $d,e,a,b,f\le M$ 取和，$\ell$ 遍历不超过 $M$ 的奇素数，
$$
 \mathcal J_M=
 \sum_\ell\kappa_\ell
 \sum_{d,e}\frac1{I(de)}
 \sum_{\substack{a,b,f\\ (f,de)=1}}
 \mu(a)\mu(b)\mu(f)\left(\prod_{q\mid f}\delta_q\right)
 \int_0^\infty U_{\ell,d,e,a,b,f}(z)^2\,dz .\tag{E2}
$$
每个积分是按有理断点排序后的有限阶梯和。必须在有限 $M$ 内合计带符号的项。本文不对任何无穷级数作有符号重排。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L63–80](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L63-L80)

~~~~text
后两个候选各自至多是对应较长轴的 $u$ 或 $v$，故 $uv$ 可省。**这一步只针对两端均取 $1/H$。** 当 $p=q$ 也按该公式算，得到 $H_p/L_p$，对应的原始费用恰为 $1/(H_p L_p)$。因而包括真实自配对在内，所有有序项可共用
$$
 C^*_{pq}=\frac1{H_pH_q}\min\{uH_p/h_p,vH_p/g_p,uH_q/h_q,vH_q/g_q\} .\tag{E4}
$$
同一 $(h,g)$ 有 $c$ 个素数就确实出现 $c^2$ 次，不能只用 $c(c-1)$。

固定有序项，在 (E2) 展开平方。先对 $a,b$ 用 Möbius 相消，得到
$$
 \mathbf1_{d\mid u}\sum_{a\mid u/d}\mu(a)=\mathbf1_{d=u},\qquad
 \mathbf1_{e\mid v}\sum_{b\mid v/e}\mu(b)=\mathbf1_{e=v},
$$
其中不整除时左式约定为零。此时 $d,e$ 的每个素因子都整除 $\gcd(r_p,r_q)$，故
$$
 \frac1{I(de)}
 \sum_{\substack{f\mid\gcd(r_p,r_q)\\(f,de)=1}}
 \mu(f)\prod_{q'\mid f}\delta_{q'}=\frac1{I(\gcd(r_p,r_q))}.
$$
两端原有的 $I(r_p)I(r_q)$ 所以正好变成 $I([r_p,r_q])$。最后，对 $z$ 的四个上界取交集，长度恰为 (E4) 分子。这证明 (E2) 为该有限面板的原始费用，连同全部有序 pair 和对角。
~~~~

等价。对任意非负端点和实权重，先证明平方在 [0,∞) 上 Lebesgue 可积，再用有限和展开证明积分等于原文指定的有理断点阶梯和。允许重复断点。

实例见 `AC.Small.leb_example`、`AC.Small.actual_tail_nonempty`。

## F6 · `AC.Energy.U_integral`

[`A303656lean/Lebesgue.lean` L63](A303656lean/Lebesgue.lean#L63)

```lean
theorem U_integral (S : Finset Grid) (c : Grid → ℝ) (k d e a b f : ℕ) :
    IntegrableOn (fun z => (U S c k d e a b f z)^2) (Set.Ici 0) ∧
    (∫ z in Set.Ici (0 : ℝ), (U S c k d e a b f z)^2) = integral S c k d e a b f
```

```text
AC.Energy.U_integral : ∀ (S : Finset AC.Grid) (c : AC.Grid → ℝ) (k d e a b f : ℕ),
  MeasureTheory.IntegrableOn (fun z => AC.Energy.U S c k d e a b f z ^ 2) (Set.Ici 0) MeasureTheory.volume ∧
    ∫ (z : ℝ) in Set.Ici 0, AC.Energy.U S c k d e a b f z ^ 2 = AC.Energy.integral S c k d e a b f
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L22–38](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L22-L38)

~~~~text
**等价命题 $S_=$（UNRESOLVED）。** 对每个整数 $M\ge1$，下列有理数 $\mathcal J_M$ 不超过 $11/250$。用非负实变量 $z$，令
$$
 U_{\ell,d,e,a,b,f}(z)=
 \sum_{\substack{x\in X_M,\ \ell_x=\ell\\ ad\mid m_x,\ be\mid n_x,\ f\mid r_x\\
 z h_x\le d H_x,\ z g_x\le e H_x}}
 \frac{I(r_x)c(h_x,g_x)}{H_x}.
$$
对正整数 $d,e,a,b,f\le M$ 取和，$\ell$ 遍历不超过 $M$ 的奇素数，
$$
 \mathcal J_M=
 \sum_\ell\kappa_\ell
 \sum_{d,e}\frac1{I(de)}
 \sum_{\substack{a,b,f\\ (f,de)=1}}
 \mu(a)\mu(b)\mu(f)\left(\prod_{q\mid f}\delta_q\right)
 \int_0^\infty U_{\ell,d,e,a,b,f}(z)^2\,dz .\tag{E2}
$$
每个积分是按有理断点排序后的有限阶梯和。必须在有限 $M$ 内合计带符号的项。本文不对任何无穷级数作有符号重排。
~~~~

与对应步骤等价。逐个求和指标证明原文 U² 的 Lebesgue 积分等于 AC.Energy.integral。允许零重数和额外的有限阶格，无积分换序前提。

实例见 `AC.Small.leb_example`、`AC.Small.actual_tail_nonempty`。

## F6 · `AC.Energy.Jreal_eq`

[`A303656lean/Lebesgue.lean` L74](A303656lean/Lebesgue.lean#L74)

```lean
theorem Jreal_eq (M : ℕ) (c : Grid → ℝ) : Jreal M c = J M c
```

```text
AC.Energy.Jreal_eq : ∀ (M : ℕ) (c : AC.Grid → ℝ), AC.Energy.Jreal M c = AC.Energy.J M c
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L22–38](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L22-L38)

~~~~text
**等价命题 $S_=$（UNRESOLVED）。** 对每个整数 $M\ge1$，下列有理数 $\mathcal J_M$ 不超过 $11/250$。用非负实变量 $z$，令
$$
 U_{\ell,d,e,a,b,f}(z)=
 \sum_{\substack{x\in X_M,\ \ell_x=\ell\\ ad\mid m_x,\ be\mid n_x,\ f\mid r_x\\
 z h_x\le d H_x,\ z g_x\le e H_x}}
 \frac{I(r_x)c(h_x,g_x)}{H_x}.
$$
对正整数 $d,e,a,b,f\le M$ 取和，$\ell$ 遍历不超过 $M$ 的奇素数，
$$
 \mathcal J_M=
 \sum_\ell\kappa_\ell
 \sum_{d,e}\frac1{I(de)}
 \sum_{\substack{a,b,f\\ (f,de)=1}}
 \mu(a)\mu(b)\mu(f)\left(\prod_{q\mid f}\delta_q\right)
 \int_0^\infty U_{\ell,d,e,a,b,f}(z)^2\,dz .\tag{E2}
$$
每个积分是按有理断点排序后的有限阶梯和。必须在有限 $M$ 内合计带符号的项。本文不对任何无穷级数作有符号重排。
~~~~

与对应步骤等价。在固定 M 内，使用实积分的 Jreal 与采用原文有限阶梯和的 J 逐项相等。此处未对无穷带符号的和作任何交换。

实例见 `AC.Small.leb_example`、`AC.Small.actual_tail_nonempty`。

## F6 · `AC.Energy.E2_lebesgue`

[`A303656lean/Lebesgue.lean` L77](A303656lean/Lebesgue.lean#L77)

```lean
theorem E2_lebesgue {M : ℕ} {V : Panel} (hv : ∀ p ∈ V, p.grid.D ≤ M) :
    Jreal M (multiplicity V) = tailBill V
```

```text
@AC.Energy.E2_lebesgue : ∀ {M : ℕ} {V : AC.Panel},
  (∀ p ∈ V, p.grid.D ≤ M) → AC.Energy.Jreal M (AC.multiplicity V) = AC.tailBill V
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L22–38](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L22-L38)

~~~~text
**等价命题 $S_=$（UNRESOLVED）。** 对每个整数 $M\ge1$，下列有理数 $\mathcal J_M$ 不超过 $11/250$。用非负实变量 $z$，令
$$
 U_{\ell,d,e,a,b,f}(z)=
 \sum_{\substack{x\in X_M,\ \ell_x=\ell\\ ad\mid m_x,\ be\mid n_x,\ f\mid r_x\\
 z h_x\le d H_x,\ z g_x\le e H_x}}
 \frac{I(r_x)c(h_x,g_x)}{H_x}.
$$
对正整数 $d,e,a,b,f\le M$ 取和，$\ell$ 遍历不超过 $M$ 的奇素数，
$$
 \mathcal J_M=
 \sum_\ell\kappa_\ell
 \sum_{d,e}\frac1{I(de)}
 \sum_{\substack{a,b,f\\ (f,de)=1}}
 \mu(a)\mu(b)\mu(f)\left(\prod_{q\mid f}\delta_q\right)
 \int_0^\infty U_{\ell,d,e,a,b,f}(z)^2\,dz .\tag{E2}
$$
每个积分是按有理断点排序后的有限阶梯和。必须在有限 $M$ 内合计带符号的项。本文不对任何无穷级数作有符号重排。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L59–82](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L59-L82)

~~~~text
暂时在任意有限面板内计数，用其实际计数代替 $c$。同轮 $p,q$ 令 $u=\gcd(m_p,m_q),v=\gcd(n_p,n_q)$。按 [TARGET.md §2](TARGET.md)，乘上权重分母 $H_p H_q$ 后，(9) 的 pair 取最小值的三个候选变成
$$
 uv,\quad \min(uH_p/h_p,vH_p/g_p),\quad \min(uH_q/h_q,vH_q/g_q).
$$
后两个候选各自至多是对应较长轴的 $u$ 或 $v$，故 $uv$ 可省。**这一步只针对两端均取 $1/H$。** 当 $p=q$ 也按该公式算，得到 $H_p/L_p$，对应的原始费用恰为 $1/(H_p L_p)$。因而包括真实自配对在内，所有有序项可共用
$$
 C^*_{pq}=\frac1{H_pH_q}\min\{uH_p/h_p,vH_p/g_p,uH_q/h_q,vH_q/g_q\} .\tag{E4}
$$
同一 $(h,g)$ 有 $c$ 个素数就确实出现 $c^2$ 次，不能只用 $c(c-1)$。

固定有序项，在 (E2) 展开平方。先对 $a,b$ 用 Möbius 相消，得到
$$
 \mathbf1_{d\mid u}\sum_{a\mid u/d}\mu(a)=\mathbf1_{d=u},\qquad
 \mathbf1_{e\mid v}\sum_{b\mid v/e}\mu(b)=\mathbf1_{e=v},
$$
其中不整除时左式约定为零。此时 $d,e$ 的每个素因子都整除 $\gcd(r_p,r_q)$，故
$$
 \frac1{I(de)}
 \sum_{\substack{f\mid\gcd(r_p,r_q)\\(f,de)=1}}
 \mu(f)\prod_{q'\mid f}\delta_{q'}=\frac1{I(\gcd(r_p,r_q))}.
$$
两端原有的 $I(r_p)I(r_q)$ 所以正好变成 $I([r_p,r_q])$。最后，对 $z$ 的四个上界取交集，长度恰为 (E4) 分子。这证明 (E2) 为该有限面板的原始费用，连同全部有序 pair 和对角。

回到 (E1)。$D\le M$ 的面板有限，每个格子由有限整数的不同素因子组成，随 $M$ 增大包含任一指定有限面板。故 T 推出各 $\mathcal J_M<11/250$。反向，任意有限 $V$ 之外还可加一个 $p>10^7$ 的惰性素数，取 $4$ 乘所有已排除素数及 $p\le10^7$ 素数的积再减 1，必有 $3\bmod4$ 的新素因子。选 $M$ 容纳扩展面板，费用至少增加严格正的自配对。于是 $B_V<\mathcal J_M\le11/250$。这一论证也说明为什么不能把 T 的有限集严格界直接改写为无穷和严格小于阈值。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L41–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L41-L54)

~~~~text
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
$$
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

与有限面板上的相应结论等价。逐面板的 (E2) 实积分版本。M 只须容纳 V，重数取该面板的实际阶格计数，结论为原始 schedule C 全费用。

实例见 `AC.Small.leb_example`、`AC.Small.actual_tail_nonempty`。

## F6 · `AC.Energy.T_iff_integral`

[`A303656lean/Lebesgue.lean` L81](A303656lean/Lebesgue.lean#L81)

```lean
theorem T_iff_integral : TailCondition ↔
    ∀ M : ℕ, 1 ≤ M → Jreal M (E1 (10^7)) ≤ 11/250
```

```text
AC.Energy.T_iff_integral : AC.TailCondition ↔ ∀ (M : ℕ), 1 ≤ M → AC.Energy.Jreal M (AC.E1 (10 ^ 7)) ≤ 11 / 250
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L22–38](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L22-L38)

~~~~text
**等价命题 $S_=$（UNRESOLVED）。** 对每个整数 $M\ge1$，下列有理数 $\mathcal J_M$ 不超过 $11/250$。用非负实变量 $z$，令
$$
 U_{\ell,d,e,a,b,f}(z)=
 \sum_{\substack{x\in X_M,\ \ell_x=\ell\\ ad\mid m_x,\ be\mid n_x,\ f\mid r_x\\
 z h_x\le d H_x,\ z g_x\le e H_x}}
 \frac{I(r_x)c(h_x,g_x)}{H_x}.
$$
对正整数 $d,e,a,b,f\le M$ 取和，$\ell$ 遍历不超过 $M$ 的奇素数，
$$
 \mathcal J_M=
 \sum_\ell\kappa_\ell
 \sum_{d,e}\frac1{I(de)}
 \sum_{\substack{a,b,f\\ (f,de)=1}}
 \mu(a)\mu(b)\mu(f)\left(\prod_{q\mid f}\delta_q\right)
 \int_0^\infty U_{\ell,d,e,a,b,f}(z)^2\,dz .\tag{E2}
$$
每个积分是按有理断点排序后的有限阶梯和。必须在有限 $M$ 内合计带符号的项。本文不对任何无穷级数作有符号重排。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L55–55](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L55-L55)

~~~~text
**归约定理。** $S_=\iff\mathrm T$，且 $S_+\Rightarrow S_=$。$S_+$ 限于 $h=g$ 的子阵时，(E3) 的几何平均与 inflation 两步都没有损失。$S_=$ 只需非严格不等式。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L41–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L41-L54)

~~~~text
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
$$
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

等价。使用真实 Lebesgue 积分的全部有限 M 非严格界与 T 的逐个有限面板严格界双向等价。没有把上确界改成严格界。

实例见 `AC.Small.leb_example`、`AC.Small.actual_tail_nonempty`。

## F6 · `AC.cutoff_iff_limit`

[`A303656lean/CutLimit.lean` L16](A303656lean/CutLimit.lean#L16)

```lean
theorem cutoff_iff_limit {t : ℕ → ℝ} (ht : Monotone t) (b : ℝ) :
    (∀ M, 1 ≤ M → t M ≤ b) ↔ ∃ l ≤ b, Tendsto t atTop (𝓝 l)
```

```text
@AC.cutoff_iff_limit : ∀ {t : ℕ → ℝ},
  Monotone t → ∀ (b : ℝ), (∀ (M : ℕ), 1 ≤ M → t M ≤ b) ↔ ∃ l ≤ b, Filter.Tendsto t Filter.atTop (nhds l)
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L50–55](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L50-L55)

~~~~text
 \mathcal T:=\lim_{M\to\infty}\sum_{\ell}\kappa_\ell\sum_{d,e\ge1}
 b(d,e)\, Z_{\ell,d,e}(M)^2\ \le\ 11/250 .\tag{E3}
$$
每个系数正，故可把极限理解为所有有限截断的上确界，允许其为无穷。没有 prime pair、目标、行、低位分布或揭示过程出现在输入中。用单个 $Z$ 同时统计所有不同阶比，代价是下文的几何平均放宽。

**归约定理。** $S_=\iff\mathrm T$，且 $S_+\Rightarrow S_=$。$S_+$ 限于 $h=g$ 的子阵时，(E3) 的几何平均与 inflation 两步都没有损失。$S_=$ 只需非严格不等式。
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L34–40](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L34-L40)

~~~~text
**$S_{\rm ratio}$** 要求对每个 $M$，
$$
 \sum_q\kappa_q\sum_{\sigma,\tau}\ \sum_{u,v}\Gamma(u,v)
          \sum_{\substack{d\ {\rm odd}\\(d,Sq)=1}}
          J(d) X_{\sigma,u}(d)X_{\tau,v}(d)\le\frac{11}{250}.     \tag{Y3}
$$
非零项所有指标 $q,a,b,a',b',u,v,d$ 均至多 $M$。也可先把 (Y2) 的截断删去，(Y3) 取无穷非负和，以有限截断上确界解释。
~~~~

通用实分析步骤。对单调实序列，全部 M≥1 的弱上界等价于存在满足该界的有限实极限。若上确界为无穷大，两侧均为假。

实例见 `AC.Small.limit_both`、`AC.Small.leb_example`。

## F6 · `AC.Positive.E3_limit`

[`A303656lean/CutLimit.lean` L28](A303656lean/CutLimit.lean#L28)

```lean
theorem E3_limit (L : ℕ) (b : ℝ) :
    PlusCondition L b ↔ ∃ l ≤ b, Tendsto (fun M => Tplus M (E1 L)) atTop (𝓝 l)
```

```text
AC.Positive.E3_limit : ∀ (L : ℕ) (b : ℝ),
  AC.Positive.PlusCondition L b ↔ ∃ l ≤ b, Filter.Tendsto (fun M => AC.Positive.Tplus M (AC.E1 L)) Filter.atTop (nhds l)
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L40–55](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L40-L55)

~~~~text
**充分命题 $S_+$（UNRESOLVED）。** 定义只用两个整除参数的非负量
$$
 \begin{aligned}
 b(d,e)&=\sum_{a\mid d,\ b'\mid e}\mu(d/a)\mu(e/b')\frac{\sqrt{ab'}}{I(ab')},\\
 Z_{\ell,d,e}(M)&=\sum_{\substack{x\in X_M,\ \ell_x=\ell\\d\mid m_x,\ e\mid n_x}}
 \frac{I(r_x)c(h_x,g_x)}{(H_x^2 h_x g_x)^{1/4}} .
 \end{aligned}
$$
命题是**一个**关于 (E1) 的平方和估计
$$
 \mathcal T:=\lim_{M\to\infty}\sum_{\ell}\kappa_\ell\sum_{d,e\ge1}
 b(d,e)\, Z_{\ell,d,e}(M)^2\ \le\ 11/250 .\tag{E3}
$$
每个系数正，故可把极限理解为所有有限截断的上确界，允许其为无穷。没有 prime pair、目标、行、低位分布或揭示过程出现在输入中。用单个 $Z$ 同时统计所有不同阶比，代价是下文的几何平均放宽。

**归约定理。** $S_=\iff\mathrm T$，且 $S_+\Rightarrow S_=$。$S_+$ 限于 $h=g$ 的子阵时，(E3) 的几何平均与 inflation 两步都没有损失。$S_=$ 只需非严格不等式。
~~~~

等价。将有限截断的界写为原文的实极限形式，存在量词是为了排除无穷上确界。证明使用已证的 E3_mono 与 E1_nonneg。

实例见 `AC.Small.limit_both`、`AC.Small.leb_example`。

## F6 · `AC.Positive.E3_limit_panel`

[`A303656lean/CutLimit.lean` L32](A303656lean/CutLimit.lean#L32)

```lean
theorem E3_limit_panel (V : Panel) :
    Tendsto (fun M => Tplus M (multiplicity V)) atTop
      (𝓝 (∑ p ∈ V, ∑ q ∈ V, price p.grid q.grid))
```

```text
AC.Positive.E3_limit_panel : ∀ (V : AC.Panel),
  Filter.Tendsto (fun M => AC.Positive.Tplus M (AC.multiplicity V)) Filter.atTop
    (nhds (∑ p ∈ V, ∑ q ∈ V, AC.Positive.price p.grid q.grid))
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L40–55](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L40-L55)

~~~~text
**充分命题 $S_+$（UNRESOLVED）。** 定义只用两个整除参数的非负量
$$
 \begin{aligned}
 b(d,e)&=\sum_{a\mid d,\ b'\mid e}\mu(d/a)\mu(e/b')\frac{\sqrt{ab'}}{I(ab')},\\
 Z_{\ell,d,e}(M)&=\sum_{\substack{x\in X_M,\ \ell_x=\ell\\d\mid m_x,\ e\mid n_x}}
 \frac{I(r_x)c(h_x,g_x)}{(H_x^2 h_x g_x)^{1/4}} .
 \end{aligned}
$$
命题是**一个**关于 (E1) 的平方和估计
$$
 \mathcal T:=\lim_{M\to\infty}\sum_{\ell}\kappa_\ell\sum_{d,e\ge1}
 b(d,e)\, Z_{\ell,d,e}(M)^2\ \le\ 11/250 .\tag{E3}
$$
每个系数正，故可把极限理解为所有有限截断的上确界，允许其为无穷。没有 prime pair、目标、行、低位分布或揭示过程出现在输入中。用单个 $Z$ 同时统计所有不同阶比，代价是下文的几何平均放宽。

**归约定理。** $S_=\iff\mathrm T$，且 $S_+\Rightarrow S_=$。$S_+$ 限于 $h=g$ 的子阵时，(E3) 的几何平均与 inflation 两步都没有损失。$S_=$ 只需非严格不等式。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L84–106](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L84-L106)

~~~~text
## 3. 全正的两轴输入（P-NTAIL-05 证明）

(E4) 的四数最小值不超过几何平均，故
$$
 C^*_{pq}\le\frac{\sqrt{uv}}{(H_p^2 h_p g_p)^{1/4}(H_q^2 h_q g_q)^{1/4}}.
$$
同时 $\operatorname{rad}(uv)\mid\gcd(r_p,r_q)$，其中 $\operatorname{rad}$ 是不同素因子之积。于是
$$
 I([r_p,r_q])\le I(r_p) I(r_q)/I(uv).
$$
这一放宽只在某个低位素因子同时存在于两端、但不在任何同轴 gcd 中时多付。若两端各自等阶，$u=v=\gcd(r_p,r_q)$，两步都等号。

对 $F(d,e)=\sqrt{de}/I(de)$ 作二维整除反演，$F(u,v)=\sum_{d\mid u,e\mid v}b(d,e)$。证明 $b>0$ 只需看各奇素数 $q$。记 $B=\sqrt q,\ \gamma=1-\delta_q$。局部函数为 $F(1,1)=1$，其余 $F(q^i,q^j)=\gamma B^{i+j}$。故局部 $b$ 为
$$
 \begin{cases}
 1 &(i,j)=(0,0),\\
 \gamma B-1 &(i,j)=(1,0),(0,1),\\
 \gamma B^{i+j-1}(B-1)& ij=0,\ i+j\ge2,\\
 \delta_q+\gamma(B-1)^2 &(i,j)=(1,1),\\
 \gamma B^{i+j-2}(B-1)^2 & i,j\ge1,\ i+j\ge3 .
 \end{cases}
$$
$\gamma B>1$ 因小素数最小为 3 且 $\gamma=3/4$，大素数至少为 37 且 $\gamma=1/2$。乘性来自两变量逐素数的独立相消。将正系数代回并对有序项求和，正是 (E3) 的有限截断，故 $S_+$ 充分。与 R01 §7 (11) 的不同点在于同时保留两个低位约数、对称处理两条轴、并使同一权重包括对角。这里给的是新的充分输入，未声称它逐项优于单轴式。
~~~~

与有限面板上的相应结论等价。有限版本。任意面板的正系数截断从某处起恒等于所有有序对上的几何平均包络。没有在异阶情形将包络误当作原始费用。

实例见 `AC.Small.limit_both`、`AC.Small.leb_example`。

## F6 · `AC.E2_Y3`

[`A303656lean/CutLimit.lean` L41](A303656lean/CutLimit.lean#L41)

```lean
theorem E2_Y3 (L M : ℕ) :
    Energy.Jreal M (E1 L) = Ratio.Y3 M (Ratio.native L)
```

```text
AC.E2_Y3 : ∀ (L M : ℕ), AC.Energy.Jreal M (AC.E1 L) = AC.Ratio.Y3 M (AC.Ratio.native L)
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L22–38](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L22-L38)

~~~~text
**等价命题 $S_=$（UNRESOLVED）。** 对每个整数 $M\ge1$，下列有理数 $\mathcal J_M$ 不超过 $11/250$。用非负实变量 $z$，令
$$
 U_{\ell,d,e,a,b,f}(z)=
 \sum_{\substack{x\in X_M,\ \ell_x=\ell\\ ad\mid m_x,\ be\mid n_x,\ f\mid r_x\\
 z h_x\le d H_x,\ z g_x\le e H_x}}
 \frac{I(r_x)c(h_x,g_x)}{H_x}.
$$
对正整数 $d,e,a,b,f\le M$ 取和，$\ell$ 遍历不超过 $M$ 的奇素数，
$$
 \mathcal J_M=
 \sum_\ell\kappa_\ell
 \sum_{d,e}\frac1{I(de)}
 \sum_{\substack{a,b,f\\ (f,de)=1}}
 \mu(a)\mu(b)\mu(f)\left(\prod_{q\mid f}\delta_q\right)
 \int_0^\infty U_{\ell,d,e,a,b,f}(z)^2\,dz .\tag{E2}
$$
每个积分是按有理断点排序后的有限阶梯和。必须在有限 $M$ 内合计带符号的项。本文不对任何无穷级数作有符号重排。
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L34–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L34-L47)

~~~~text
**$S_{\rm ratio}$** 要求对每个 $M$，
$$
 \sum_q\kappa_q\sum_{\sigma,\tau}\ \sum_{u,v}\Gamma(u,v)
          \sum_{\substack{d\ {\rm odd}\\(d,Sq)=1}}
          J(d) X_{\sigma,u}(d)X_{\tau,v}(d)\le\frac{11}{250}.     \tag{Y3}
$$
非零项所有指标 $q,a,b,a',b',u,v,d$ 均至多 $M$。也可先把 (Y2) 的截断删去，(Y3) 取无穷非负和，以有限截断上确界解释。

**证明。** [ENERGY.md (E1)](ENERGY.md) 的无重根判据给出 (Y1) 精确计数 $h=bn,g=an$。每个素数只归入一个 $\sigma$，$n=\gcd(h,g)$。此时 $D=[h,g]=abn$，写 $n=q^j x$，则
$$
 H=t q^j x,\quad L=c q^j,\quad h/q^{v_q(h)}=\beta x,\quad
 g/q^{v_q(g)}=\alpha x,\quad r=D/L=\alpha\beta x .
$$
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

以任意下限 L 和共同阶截断 M 逐个比较原生 (E2)、(Y3)，证明两者相同。没有另加假设。

实例见 `AC.Small.limit_both`、`AC.Small.leb_example`。

## F6 · `AC.E2_Y3_panel`

[`A303656lean/CutLimit.lean` L45](A303656lean/CutLimit.lean#L45)

```lean
theorem E2_Y3_panel (V : Panel) :
    Tendsto (fun M => Energy.Jreal M (multiplicity V)) atTop (𝓝 (tailBill V)) ∧
    Tendsto (fun M => Ratio.Y3 M (Ratio.count (multiplicity V))) atTop (𝓝 (tailBill V))
```

```text
AC.E2_Y3_panel : ∀ (V : AC.Panel),
  Filter.Tendsto (fun M => AC.Energy.Jreal M (AC.multiplicity V)) Filter.atTop (nhds (AC.tailBill V)) ∧
    Filter.Tendsto (fun M => AC.Ratio.Y3 M (AC.Ratio.count (AC.multiplicity V))) Filter.atTop (nhds (AC.tailBill V))
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L22–38](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L22-L38)

~~~~text
**等价命题 $S_=$（UNRESOLVED）。** 对每个整数 $M\ge1$，下列有理数 $\mathcal J_M$ 不超过 $11/250$。用非负实变量 $z$，令
$$
 U_{\ell,d,e,a,b,f}(z)=
 \sum_{\substack{x\in X_M,\ \ell_x=\ell\\ ad\mid m_x,\ be\mid n_x,\ f\mid r_x\\
 z h_x\le d H_x,\ z g_x\le e H_x}}
 \frac{I(r_x)c(h_x,g_x)}{H_x}.
$$
对正整数 $d,e,a,b,f\le M$ 取和，$\ell$ 遍历不超过 $M$ 的奇素数，
$$
 \mathcal J_M=
 \sum_\ell\kappa_\ell
 \sum_{d,e}\frac1{I(de)}
 \sum_{\substack{a,b,f\\ (f,de)=1}}
 \mu(a)\mu(b)\mu(f)\left(\prod_{q\mid f}\delta_q\right)
 \int_0^\infty U_{\ell,d,e,a,b,f}(z)^2\,dz .\tag{E2}
$$
每个积分是按有理断点排序后的有限阶梯和。必须在有限 $M$ 内合计带符号的项。本文不对任何无穷级数作有符号重排。
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L34–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L34-L47)

~~~~text
**$S_{\rm ratio}$** 要求对每个 $M$，
$$
 \sum_q\kappa_q\sum_{\sigma,\tau}\ \sum_{u,v}\Gamma(u,v)
          \sum_{\substack{d\ {\rm odd}\\(d,Sq)=1}}
          J(d) X_{\sigma,u}(d)X_{\tau,v}(d)\le\frac{11}{250}.     \tag{Y3}
$$
非零项所有指标 $q,a,b,a',b',u,v,d$ 均至多 $M$。也可先把 (Y2) 的截断删去，(Y3) 取无穷非负和，以有限截断上确界解释。

**证明。** [ENERGY.md (E1)](ENERGY.md) 的无重根判据给出 (Y1) 精确计数 $h=bn,g=an$。每个素数只归入一个 $\sigma$，$n=\gcd(h,g)$。此时 $D=[h,g]=abn$，写 $n=q^j x$，则
$$
 H=t q^j x,\quad L=c q^j,\quad h/q^{v_q(h)}=\beta x,\quad
 g/q^{v_q(g)}=\alpha x,\quad r=D/L=\alpha\beta x .
$$
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L41–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L41-L54)

~~~~text
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
$$
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

与有限面板上的相应结论等价。任意固定有限面板用自己的实际重数，(E2) 的实积分和 (Y3) 的正系数配对在 M 足够大后均恒等于原 (9) 费用。

实例见 `AC.Small.limit_both`、`AC.Small.leb_example`。

## F6 · `AC.T_iff_limits`

[`A303656lean/CutLimit.lean` L53](A303656lean/CutLimit.lean#L53)

```lean
theorem T_iff_limits : TailCondition ↔
    ∃ l ≤ (11:ℝ)/250,
      Tendsto (fun M => Energy.Jreal M (E1 (10^7))) atTop (𝓝 l) ∧
      Tendsto (fun M => Ratio.Y3 M (Ratio.native (10^7))) atTop (𝓝 l)
```

```text
AC.T_iff_limits : AC.TailCondition ↔
  ∃ l ≤ 11 / 250,
    Filter.Tendsto (fun M => AC.Energy.Jreal M (AC.E1 (10 ^ 7))) Filter.atTop (nhds l) ∧
      Filter.Tendsto (fun M => AC.Ratio.Y3 M (AC.Ratio.native (10 ^ 7))) Filter.atTop (nhds l)
```

[`analysis/persistent/n-tail-20261213/ENERGY.md` L22–38](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L22-L38)

~~~~text
**等价命题 $S_=$（UNRESOLVED）。** 对每个整数 $M\ge1$，下列有理数 $\mathcal J_M$ 不超过 $11/250$。用非负实变量 $z$，令
$$
 U_{\ell,d,e,a,b,f}(z)=
 \sum_{\substack{x\in X_M,\ \ell_x=\ell\\ ad\mid m_x,\ be\mid n_x,\ f\mid r_x\\
 z h_x\le d H_x,\ z g_x\le e H_x}}
 \frac{I(r_x)c(h_x,g_x)}{H_x}.
$$
对正整数 $d,e,a,b,f\le M$ 取和，$\ell$ 遍历不超过 $M$ 的奇素数，
$$
 \mathcal J_M=
 \sum_\ell\kappa_\ell
 \sum_{d,e}\frac1{I(de)}
 \sum_{\substack{a,b,f\\ (f,de)=1}}
 \mu(a)\mu(b)\mu(f)\left(\prod_{q\mid f}\delta_q\right)
 \int_0^\infty U_{\ell,d,e,a,b,f}(z)^2\,dz .\tag{E2}
$$
每个积分是按有理断点排序后的有限阶梯和。必须在有限 $M$ 内合计带符号的项。本文不对任何无穷级数作有符号重排。
~~~~

[`analysis/persistent/n-tail-20261213/ENERGY.md` L55–55](../../../analysis/persistent/n-tail-20261213/ENERGY.md#L55-L55)

~~~~text
**归约定理。** $S_=\iff\mathrm T$，且 $S_+\Rightarrow S_=$。$S_+$ 限于 $h=g$ 的子阵时，(E3) 的几何平均与 inflation 两步都没有损失。$S_=$ 只需非严格不等式。
~~~~

[`analysis/persistent/n-tail-20261213/SHAPES.md` L34–47](../../../analysis/persistent/n-tail-20261213/SHAPES.md#L34-L47)

~~~~text
**$S_{\rm ratio}$** 要求对每个 $M$，
$$
 \sum_q\kappa_q\sum_{\sigma,\tau}\ \sum_{u,v}\Gamma(u,v)
          \sum_{\substack{d\ {\rm odd}\\(d,Sq)=1}}
          J(d) X_{\sigma,u}(d)X_{\tau,v}(d)\le\frac{11}{250}.     \tag{Y3}
$$
非零项所有指标 $q,a,b,a',b',u,v,d$ 均至多 $M$。也可先把 (Y2) 的截断删去，(Y3) 取无穷非负和，以有限截断上确界解释。

**证明。** [ENERGY.md (E1)](ENERGY.md) 的无重根判据给出 (Y1) 精确计数 $h=bn,g=an$。每个素数只归入一个 $\sigma$，$n=\gcd(h,g)$。此时 $D=[h,g]=abn$，写 $n=q^j x$，则
$$
 H=t q^j x,\quad L=c q^j,\quad h/q^{v_q(h)}=\beta x,\quad
 g/q^{v_q(g)}=\alpha x,\quad r=D/L=\alpha\beta x .
$$
按 (E4)，同轮有序项的分子为 $\min\{A\gcd(\beta x,\beta' y), B\gcd(\alpha x,\alpha'y)\}$，含自配对。把两个 $I$ 分配到 (Y2) 后须除以 $I(\gcd(r,r'))$。唯一分解 $x=uz,y=vz'$，其中 $u,v$ 为支撑在 $S$ 上的最大因子。于是三个 gcd 在 $S$ 外的部分都为 $e=\gcd(z,z')$，$S$ 内的部分恰在 $\Gamma$ 中。余因子 $e/I(e)=\sum_{d\mid z,\ d\mid z'}J(d)$，代回即为 (Y3)。有序配对数在同一个阶格是 $C_\sigma(n)^2$。任意有限集由某个 $M$ 容纳，非严格界推严格界用 (E2) 的再添一颗惰性素数论证。反向对每个 $M$ 用 T 即可。全式不指定 parity 或 targets，不改 distortion，不删 P-z0 的整线，不取 P-proj 禁止的 lift。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L41–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L41-L54)

~~~~text
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
$$
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

等价。存在同一个 l≤11/250，使两种完整有限截断均收敛至 l。利用 (Y3) 的单调性和逐 M 的恒等式，保留所有自配对及严格的逐面板 T。

实例见 `AC.Small.limit_both`、`AC.Small.leb_example`。

## F7 · `AC.Local.beta_pos_iff`

[`A303656lean/Beta.lean` L33](A303656lean/Beta.lean#L33)

```lean
theorem beta_pos_iff (a : ZMod n) : 0 < beta a ↔ represents a
```

```text
@AC.Local.beta_pos_iff : ∀ {n : ℕ} [NeZero n] (a : ZMod n), 0 < AC.Local.beta a ↔ AC.Local.represents a
```

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L4–7](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L4-L7)

~~~~text
  beta_{p^k}(y) = #{(u,v) mod p^k : u^2+v^2 = y} / p^k            (mean 1)
  T_b(alpha)_p  = b^alpha (p != b),  0 (p == b)                    (eventual powers)
  F_q(a)        = E_{(alpha,beta)} prod_{p^k || q} beta_{p^k}(a - T_b1(alpha) - T_b2(beta)),
  f_q(a)        = pi * F_q(a).
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L22–33](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L22-L33)

~~~~text
@lru_cache(maxsize=None)
def beta_table(pk):
    """List of beta_{pk}(y), y = 0..pk-1, as integer counts (divide by pk)."""
    sq = [0] * pk
    for u in range(pk):
        sq[u * u % pk] += 1
    out = [0] * pk
    nz = [(t, c) for t, c in enumerate(sq) if c]
    for t1, c1 in nz:
        for t2, c2 in nz:
            out[(t1 + t2) % pk] += c1 * c2
    return out
~~~~

[`analysis/wave3/R4/card.md` L10–11](../../../analysis/wave3/R4/card.md#L10-L11)

~~~~text
| **L1 · 共同 cell 的恢复** | 若固定 \(\alpha=c_1+2(a+N_3U),\ \beta=c_2+2(b+N_5V)\)，其中 \(N_i\) 含所有相关 tame 周期，则在 inert \(p>3\) 的球心是实际幂和 \(s_{p,0}=3^{c_1+2a}+5^{c_2+2b}\)。有效精度为 \(d_p=\min\{k,v_p(9^{N_3}-1),v_p(25^{N_5}-1)\}\)。该 cell 的条件 norm mass 恰为 \(\beta_{p^{d_p}}(A-s_{p,0})\)，其中 \(\beta_{p^d}\) 为两平方解数除以 \(p^d\)。提高精度时必须同步更新球心。 |
| **L2 · ACCEPT** | 写 \(r_{00},r_{01},r_{10},r_{11}=2,6,4,0\)。固定 parity \(c\)，在 \(2^k,\ k\ge3\) 处有正支撑恰为 \(d=(A-r_c)\bmod8\notin\{3,6,7\}\)；按 \(d=0,\ldots,7\) 排列的条件 norm mass 为 \((1,2,2,0,1,2,0,0)\)。\(k=2\) 仅排除 \(A-r_c\equiv3\bmod4\)，\(k\le1\) 全部存活。在 \(3^k,\ k\ge1\) 处，\(3\mid A\) 或 \(\beta\)-parity 不匹配时全存活、mass 为 \(4/3\)。匹配时取 \(5^{\beta_0}\equiv A\bmod3^k\)，坏点恰为 \(v_3(\beta-\beta_0)\) 偶且 \(\le k-2\)。该 parity 内的坏比例为 \(\tfrac34(1-9^{-\lfloor k/2\rfloor})\)，条件 norm mass 为 \(1/3\)。 |
~~~~

等价。β 完全由有序两平方解数除以正模数定义。此处允许任意正整数模数，正性等价于存在解。

实例见 `AC.Small.two_counts`。

## F7 · `AC.Local.coset_beta`

[`A303656lean/Coset.lean` L52](A303656lean/Coset.lean#L52)

```lean
theorem coset_beta (h : d ∣ n) {a : ZMod d} {f : T → ZMod n}
    (hf : Injective f) (he : ∀ t, red h (f t) = a) (hn : d * Fintype.card T = n) :
    avg (fun t => beta (f t)) = beta a
```

```text
@AC.Local.coset_beta : ∀ {n d : ℕ} [NeZero n] [NeZero d] {T : Type u_1} [inst : Fintype T] (h : d ∣ n) {a : ZMod d}
  {f : T → ZMod n},
  Function.Injective f →
    (∀ (t : T), (AC.Grid.red h) (f t) = a) →
      d * Fintype.card T = n → (AC.avg fun t => AC.Local.beta (f t)) = AC.Local.beta a
```

[`analysis/wave3/R4/card.md` L10–11](../../../analysis/wave3/R4/card.md#L10-L11)

~~~~text
| **L1 · 共同 cell 的恢复** | 若固定 \(\alpha=c_1+2(a+N_3U),\ \beta=c_2+2(b+N_5V)\)，其中 \(N_i\) 含所有相关 tame 周期，则在 inert \(p>3\) 的球心是实际幂和 \(s_{p,0}=3^{c_1+2a}+5^{c_2+2b}\)。有效精度为 \(d_p=\min\{k,v_p(9^{N_3}-1),v_p(25^{N_5}-1)\}\)。该 cell 的条件 norm mass 恰为 \(\beta_{p^{d_p}}(A-s_{p,0})\)，其中 \(\beta_{p^d}\) 为两平方解数除以 \(p^d\)。提高精度时必须同步更新球心。 |
| **L2 · ACCEPT** | 写 \(r_{00},r_{01},r_{10},r_{11}=2,6,4,0\)。固定 parity \(c\)，在 \(2^k,\ k\ge3\) 处有正支撑恰为 \(d=(A-r_c)\bmod8\notin\{3,6,7\}\)；按 \(d=0,\ldots,7\) 排列的条件 norm mass 为 \((1,2,2,0,1,2,0,0)\)。\(k=2\) 仅排除 \(A-r_c\equiv3\bmod4\)，\(k\le1\) 全部存活。在 \(3^k,\ k\ge1\) 处，\(3\mid A\) 或 \(\beta\)-parity 不匹配时全存活、mass 为 \(4/3\)。匹配时取 \(5^{\beta_0}\equiv A\bmod3^k\)，坏点恰为 \(v_3(\beta-\beta_0)\) 偶且 \(\le k-2\)。该 parity 内的坏比例为 \(\tfrac34(1-9^{-\lfloor k/2\rfloor})\)，条件 norm mass 为 \(1/3\)。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L4–4](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L4-L4)

~~~~text
  beta_{p^k}(y) = #{(u,v) mod p^k : u^2+v^2 = y} / p^k            (mean 1)
~~~~

对该步骤的加强。有限模数上的一般计数引理。任一小模 d 的单个同余类经过等权双射取样，模 n 的 β 平均恰为模 d 的 β。R4 使用的是其素数幂特例，这里不假设所需的幂轨道均匀性。

实例见 `AC.Small.two_coset`。

## F7 · `AC.Local.period9`

[`A303656lean/Orbits.lean` L43](A303656lean/Orbits.lean#L43)

```lean
theorem period9 : OrbitPeriod 2 9 3
```

```text
AC.Local.period9 : AC.Local.OrbitPeriod 2 9 3
```

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L49–49](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L49-L49)

~~~~text
- 2-adic：class `c` 上 `s` 在 `r_c + 8Z_2` 上 Haar，`r_{(0,0)} = 2`，`r_{(1,0)} = 4`，`r_{(0,1)} = 6`，`r_{(1,1)} = 0`（`9` 与 `25` 各自生成 `1 + 8Z_2`）。class `c` 被 2-norm 完全杀死 ⟺ `(a − r_c) mod 8 ∈ {3, 6, 7}`（`k ≥ 3`）。于是 `a` 为奇数时杀死一个 `α`-parity（两个 classes），`a` 为偶数时恰好杀死一个 class。未被完全杀死的 class 保留一个与 odd 坐标独立的正测度 2-primary cylinder。
~~~~

等价的各有限层表述。由幂差的 2-adic 赋值得到精确周期 2^(k−3)，自然数减法在零截断。

实例见 `AC.Small.two_periods`。

## F7 · `AC.Local.period25_two`

[`A303656lean/Orbits.lean` L46](A303656lean/Orbits.lean#L46)

```lean
theorem period25_two : OrbitPeriod 2 25 3
```

```text
AC.Local.period25_two : AC.Local.OrbitPeriod 2 25 3
```

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L49–49](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L49-L49)

~~~~text
- 2-adic：class `c` 上 `s` 在 `r_c + 8Z_2` 上 Haar，`r_{(0,0)} = 2`，`r_{(1,0)} = 4`，`r_{(0,1)} = 6`，`r_{(1,1)} = 0`（`9` 与 `25` 各自生成 `1 + 8Z_2`）。class `c` 被 2-norm 完全杀死 ⟺ `(a − r_c) mod 8 ∈ {3, 6, 7}`（`k ≥ 3`）。于是 `a` 为奇数时杀死一个 `α`-parity（两个 classes），`a` 为偶数时恰好杀死一个 class。未被完全杀死的 class 保留一个与 odd 坐标独立的正测度 2-primary cylinder。
~~~~

等价的各有限层表述。用 25 的精确周期给出所有层上的生成性。

实例见 `AC.Small.two_periods`。

## F7 · `AC.Local.two_uniform`

[`A303656lean/TwoPhase.lean` L43](A303656lean/TwoPhase.lean#L43)

```lean
theorem two_uniform {k : ℕ} (hk : 3 ≤ k) (c : Parity) (a : ℕ) (z : ZMod (2^k)) :
    ((2^k:ℕ):ℝ) * avg (fun b : ZMod (2^(k-3)) => bit (value (2^k) c a b.val = z)) =
      ((2^3:ℕ):ℝ) * bit (red (Nat.pow_dvd_pow 2 hk) z = center 8 c)
```

```text
@AC.Local.two_uniform : ∀ {k : ℕ} (hk : 3 ≤ k) (c : AC.Parity) (a : ℕ) (z : ZMod (2 ^ k)),
  (↑(2 ^ k) * AC.avg fun b => AC.bit (AC.value (2 ^ k) c a b.val = z)) =
    ↑(2 ^ 3) * AC.bit ((AC.Grid.red ⋯) z = AC.Local.center 8 c)
```

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L154–154](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L154-L154)

~~~~text
| L2 (2 and 3) | 2-adic: on class `c`, `s` is Haar on `r_c + 8Z₂` with `r_00 = 2, r_10 = 4, r_01 = 6, r_11 = 0`. Class `c` is killed by the 2-norm iff `(a − r_c) mod 8 ∈ {3, 6, 7}` (`k ≥ 3`). Prime 3: `s ≡ 5^β (mod 3^k)`; if `3 ∣ a` there is no zero from 3; otherwise the bad set depends only on the parity and 3-adic coordinate of `β`. | PROVED + brute force, ACP §1.3 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L49–49](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L49-L49)

~~~~text
- 2-adic：class `c` 上 `s` 在 `r_c + 8Z_2` 上 Haar，`r_{(0,0)} = 2`，`r_{(1,0)} = 4`，`r_{(0,1)} = 6`，`r_{(1,1)} = 0`（`9` 与 `25` 各自生成 `1 + 8Z_2`）。class `c` 被 2-norm 完全杀死 ⟺ `(a − r_c) mod 8 ∈ {3, 6, 7}`（`k ≥ 3`）。于是 `a` 为奇数时杀死一个 `α`-parity（两个 classes），`a` 为偶数时恰好杀死一个 class。未被完全杀死的 class 保留一个与 odd 坐标独立的正测度 2-primary cylinder。
~~~~

逐个有限投影的均匀分布公式，比两个半指数同时平均更强。固定 a，只平均 b，每个符合模 8 中心的 z 恰取概率 8/2^k，其余为零。原文的 Haar 语句只使用这些有限投影。

实例见 `AC.Small.two_coset`。

## F7 · `AC.Local.mass2_fixed`

[`A303656lean/TwoMass.lean` L53](A303656lean/TwoMass.lean#L53)

```lean
theorem mass2_fixed (k : ℕ) (A : ℤ) (c : Parity) (a : ℕ) :
    avg (fun b : ZMod (2^(k-3)) => beta ((A : ZMod (2^k)) - value (2^k) c a b.val)) =
      beta ((A : ZMod (2^min k 3)) - center (2^min k 3) c)
```

```text
AC.Local.mass2_fixed : ∀ (k : ℕ) (A : ℤ) (c : AC.Parity) (a : ℕ),
  (AC.avg fun b => AC.Local.beta (↑A - AC.value (2 ^ k) c a b.val)) =
    AC.Local.beta (↑A - AC.Local.center (2 ^ min k 3) c)
```

[`analysis/wave3/R4/card.md` L11–11](../../../analysis/wave3/R4/card.md#L11-L11)

~~~~text
| **L2 · ACCEPT** | 写 \(r_{00},r_{01},r_{10},r_{11}=2,6,4,0\)。固定 parity \(c\)，在 \(2^k,\ k\ge3\) 处有正支撑恰为 \(d=(A-r_c)\bmod8\notin\{3,6,7\}\)；按 \(d=0,\ldots,7\) 排列的条件 norm mass 为 \((1,2,2,0,1,2,0,0)\)。\(k=2\) 仅排除 \(A-r_c\equiv3\bmod4\)，\(k\le1\) 全部存活。在 \(3^k,\ k\ge1\) 处，\(3\mid A\) 或 \(\beta\)-parity 不匹配时全存活、mass 为 \(4/3\)。匹配时取 \(5^{\beta_0}\equiv A\bmod3^k\)，坏点恰为 \(v_3(\beta-\beta_0)\) 偶且 \(\le k-2\)。该 parity 内的坏比例为 \(\tfrac34(1-9^{-\lfloor k/2\rfloor})\)，条件 norm mass 为 \(1/3\)。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L49–49](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L49-L49)

~~~~text
- 2-adic：class `c` 上 `s` 在 `r_c + 8Z_2` 上 Haar，`r_{(0,0)} = 2`，`r_{(1,0)} = 4`，`r_{(0,1)} = 6`，`r_{(1,1)} = 0`（`9` 与 `25` 各自生成 `1 + 8Z_2`）。class `c` 被 2-norm 完全杀死 ⟺ `(a − r_c) mod 8 ∈ {3, 6, 7}`（`k ≥ 3`）。于是 `a` 为奇数时杀死一个 `α`-parity（两个 classes），`a` 为偶数时恰好杀死一个 class。未被完全杀死的 class 保留一个与 odd 坐标独立的正测度 2-primary cylinder。
~~~~

更强。对每个固定的半指数 a 都成立，浅层 k=0,1,2 也适用。

实例见 `AC.Small.two_coset`。

## F7 · `AC.Local.L2_two`

[`A303656lean/TwoMass.lean` L89](A303656lean/TwoMass.lean#L89)

```lean
theorem L2_two {k : ℕ} (hk : 3 ≤ k) (A : ℤ) (c : Parity) :
    mass2 k A c = (table8 (A - center 8 c) : ℝ) ∧
    (Supports2 k A c ↔ (A - center 8 c).val ∉ ({3,6,7} : Finset ℕ))
```

```text
@AC.Local.L2_two : ∀ {k : ℕ},
  3 ≤ k →
    ∀ (A : ℤ) (c : AC.Parity),
      AC.Local.mass2 k A c = ↑(AC.Local.table8 (↑A - AC.Local.center 8 c)) ∧
        (AC.Local.Supports2 k A c ↔ (↑A - AC.Local.center 8 c).val ∉ {3, 6, 7})
```

[`analysis/wave3/R4/card.md` L11–11](../../../analysis/wave3/R4/card.md#L11-L11)

~~~~text
| **L2 · ACCEPT** | 写 \(r_{00},r_{01},r_{10},r_{11}=2,6,4,0\)。固定 parity \(c\)，在 \(2^k,\ k\ge3\) 处有正支撑恰为 \(d=(A-r_c)\bmod8\notin\{3,6,7\}\)；按 \(d=0,\ldots,7\) 排列的条件 norm mass 为 \((1,2,2,0,1,2,0,0)\)。\(k=2\) 仅排除 \(A-r_c\equiv3\bmod4\)，\(k\le1\) 全部存活。在 \(3^k,\ k\ge1\) 处，\(3\mid A\) 或 \(\beta\)-parity 不匹配时全存活、mass 为 \(4/3\)。匹配时取 \(5^{\beta_0}\equiv A\bmod3^k\)，坏点恰为 \(v_3(\beta-\beta_0)\) 偶且 \(\le k-2\)。该 parity 内的坏比例为 \(\tfrac34(1-9^{-\lfloor k/2\rfloor})\)，条件 norm mass 为 \(1/3\)。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L49–49](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L49-L49)

~~~~text
- 2-adic：class `c` 上 `s` 在 `r_c + 8Z_2` 上 Haar，`r_{(0,0)} = 2`，`r_{(1,0)} = 4`，`r_{(0,1)} = 6`，`r_{(1,1)} = 0`（`9` 与 `25` 各自生成 `1 + 8Z_2`）。class `c` 被 2-norm 完全杀死 ⟺ `(a − r_c) mod 8 ∈ {3, 6, 7}`（`k ≥ 3`）。于是 `a` 为奇数时杀死一个 `α`-parity（两个 classes），`a` 为偶数时恰好杀死一个 class。未被完全杀死的 class 保留一个与 odd 坐标独立的正测度 2-primary cylinder。
~~~~

等价。mass2 为两个精确半周期上的均匀均值，Supports2 直接量化非负半指数上的 β 正性。centers 与 table_eight 分别核对四个中心及质量表的全部项。

实例见 `AC.Local.centers`、`AC.Local.table_eight`、`AC.Small.two_high`。

## F7 · `AC.Local.L2_two_low`

[`A303656lean/TwoMass.lean` L95](A303656lean/TwoMass.lean#L95)

```lean
theorem L2_two_low (A : ℤ) (c : Parity) :
    mass2 2 A c = (table4 (A - center 4 c) : ℝ) ∧
    (Supports2 2 A c ↔ (A - center 4 c).val ≠ 3) ∧
    ∀ k : ℕ, k ≤ 1 → mass2 k A c = 1 ∧ Supports2 k A c
```

```text
AC.Local.L2_two_low : ∀ (A : ℤ) (c : AC.Parity),
  AC.Local.mass2 2 A c = ↑(AC.Local.table4 (↑A - AC.Local.center 4 c)) ∧
    (AC.Local.Supports2 2 A c ↔ (↑A - AC.Local.center 4 c).val ≠ 3) ∧
      ∀ k ≤ 1, AC.Local.mass2 k A c = 1 ∧ AC.Local.Supports2 k A c
```

[`analysis/wave3/R4/card.md` L11–11](../../../analysis/wave3/R4/card.md#L11-L11)

~~~~text
| **L2 · ACCEPT** | 写 \(r_{00},r_{01},r_{10},r_{11}=2,6,4,0\)。固定 parity \(c\)，在 \(2^k,\ k\ge3\) 处有正支撑恰为 \(d=(A-r_c)\bmod8\notin\{3,6,7\}\)；按 \(d=0,\ldots,7\) 排列的条件 norm mass 为 \((1,2,2,0,1,2,0,0)\)。\(k=2\) 仅排除 \(A-r_c\equiv3\bmod4\)，\(k\le1\) 全部存活。在 \(3^k,\ k\ge1\) 处，\(3\mid A\) 或 \(\beta\)-parity 不匹配时全存活、mass 为 \(4/3\)。匹配时取 \(5^{\beta_0}\equiv A\bmod3^k\)，坏点恰为 \(v_3(\beta-\beta_0)\) 偶且 \(\le k-2\)。该 parity 内的坏比例为 \(\tfrac34(1-9^{-\lfloor k/2\rfloor})\)，条件 norm mass 为 \(1/3\)。 |
~~~~

对该步骤的加强。包含原文的低精度全部支撑条件，还计算了 k≤2 的质量。k=0 表示模 1。

实例见 `AC.Small.two_shallow`、`AC.Local.table_eight`。

## F7 · `AC.Local.two_pattern`

[`A303656lean/TwoPhase.lean` L57](A303656lean/TwoPhase.lean#L57)

```lean
theorem two_pattern (x : ZMod 8) :
    (x.val % 2 = 1 → ∃ i : Fin 2, ∀ c : Parity, ¬good8 (x - center 8 c) ↔ c.1 = i) ∧
    (x.val % 2 = 0 → ∃! c : Parity, ¬good8 (x - center 8 c))
```

```text
AC.Local.two_pattern : ∀ (x : ZMod 8),
  (x.val % 2 = 1 → ∃ i, ∀ (c : AC.Parity), ¬AC.Local.good8 (x - AC.Local.center 8 c) ↔ c.1 = i) ∧
    (x.val % 2 = 0 → ∃! c, ¬AC.Local.good8 (x - AC.Local.center 8 c))
```

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L49–49](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L49-L49)

~~~~text
- 2-adic：class `c` 上 `s` 在 `r_c + 8Z_2` 上 Haar，`r_{(0,0)} = 2`，`r_{(1,0)} = 4`，`r_{(0,1)} = 6`，`r_{(1,1)} = 0`（`9` 与 `25` 各自生成 `1 + 8Z_2`）。class `c` 被 2-norm 完全杀死 ⟺ `(a − r_c) mod 8 ∈ {3, 6, 7}`（`k ≥ 3`）。于是 `a` 为奇数时杀死一个 `α`-parity（两个 classes），`a` 为偶数时恰好杀死一个 class。未被完全杀死的 class 保留一个与 odd 坐标独立的正测度 2-primary cylinder。
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L155–155](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L155-L155)

~~~~text
| P1 | `f_q(a) = 0` ⇒ a parity class unaffected by 2 and 3 is covered by inert fibres (`a` odd: two classes remain and 3 affects at most one `β`-parity; `a` even: three remain). | Forward direction ACCEPTED (W3 R4); converse see §2.4 |
~~~~

等价。只依赖 A 模 8，奇偶用其标准代表元的余数表达。x 奇时恰杀掉指定 i 一整行，偶时恰杀一个 class。

实例见 `AC.Small.two_rows`。

## F7 · `AC.Local.choose_two`

[`A303656lean/TwoPhase.lean` L64](A303656lean/TwoPhase.lean#L64)

```lean
theorem choose_two (A : ℤ) (j : Fin 2) : ∃ i : Fin 2, ∀ k : ℕ, Supports2 k A (i,j)
```

```text
AC.Local.choose_two : ∀ (A : ℤ) (j : Fin 2), ∃ i, ∀ (k : ℕ), AC.Local.Supports2 k A (i, j)
```

[`analysis/wave3/R4/card.md` L13–13](../../../analysis/wave3/R4/card.md#L13-L13)

~~~~text
| **P1 · ACCEPT 正向及有条件逆向** | 真实 \(f_q(A)=0\) 强制至少一个完整 parity class 被普通 fibres 覆盖。取 \(T=\{p>3:p\equiv3\bmod4,\ p^2\mid q\}\)，每个 target 固定为 \(A\bmod p\)。选择在 3 处整条安全的 \(\beta\)-parity，再选在 2 处有正支撑的 class。若有共同 ACP avoider，其奇数周期数据可与 \(2\)-primary 好相位经 CRT 拼成**同一对指数**，从而 \(f_q(A)>0\)。故 \((N)\Rightarrow\mathrm{LP}\) 无需 H1/H2。反向已证条件要求**同一组 targets 覆盖同一 \(\alpha\)-parity 的两个 classes**；模 4 选行并逐 prime 选坏 lift，得到 pretend zero。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L49–49](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L49-L49)

~~~~text
- 2-adic：class `c` 上 `s` 在 `r_c + 8Z_2` 上 Haar，`r_{(0,0)} = 2`，`r_{(1,0)} = 4`，`r_{(0,1)} = 6`，`r_{(1,1)} = 0`（`9` 与 `25` 各自生成 `1 + 8Z_2`）。class `c` 被 2-norm 完全杀死 ⟺ `(a − r_c) mod 8 ∈ {3, 6, 7}`（`k ≥ 3`）。于是 `a` 为奇数时杀死一个 `α`-parity（两个 classes），`a` 为偶数时恰好杀死一个 class。未被完全杀死的 class 保留一个与 odd 坐标独立的正测度 2-primary cylinder。
~~~~

更强。给定任意第二个 parity，可选同一个第一 parity，使所有精度分别有正支撑，允许各精度的见证相位不同。

实例见 `AC.Small.two_rows`。

## F7 · `AC.Local.support2_cylinder`

[`A303656lean/TwoPhase.lean` L37](A303656lean/TwoPhase.lean#L37)

```lean
theorem support2_cylinder {k : ℕ} {A : ℤ} {c : Parity} (h : Supports2 k A c) :
    ∃ a₀ b₀ : ℕ, ∀ a b : ℕ, a ≡ a₀ [MOD 2^(k-3)] → b ≡ b₀ [MOD 2^(k-3)] →
      0 < beta ((A : ZMod (2^k)) - value (2^k) c a b)
```

```text
@AC.Local.support2_cylinder : ∀ {k : ℕ} {A : ℤ} {c : AC.Parity},
  AC.Local.Supports2 k A c →
    ∃ a₀ b₀,
      ∀ (a b : ℕ), a ≡ a₀ [MOD 2 ^ (k - 3)] → b ≡ b₀ [MOD 2 ^ (k - 3)] → 0 < AC.Local.beta (↑A - AC.value (2 ^ k) c a b)
```

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L49–49](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L49-L49)

~~~~text
- 2-adic：class `c` 上 `s` 在 `r_c + 8Z_2` 上 Haar，`r_{(0,0)} = 2`，`r_{(1,0)} = 4`，`r_{(0,1)} = 6`，`r_{(1,1)} = 0`（`9` 与 `25` 各自生成 `1 + 8Z_2`）。class `c` 被 2-norm 完全杀死 ⟺ `(a − r_c) mod 8 ∈ {3, 6, 7}`（`k ≥ 3`）。于是 `a` 为奇数时杀死一个 `α`-parity（两个 classes），`a` 为偶数时恰好杀死一个 class。未被完全杀死的 class 保留一个与 odd 坐标独立的正测度 2-primary cylinder。
~~~~

[`analysis/wave3/R4/card.md` L13–13](../../../analysis/wave3/R4/card.md#L13-L13)

~~~~text
| **P1 · ACCEPT 正向及有条件逆向** | 真实 \(f_q(A)=0\) 强制至少一个完整 parity class 被普通 fibres 覆盖。取 \(T=\{p>3:p\equiv3\bmod4,\ p^2\mid q\}\)，每个 target 固定为 \(A\bmod p\)。选择在 3 处整条安全的 \(\beta\)-parity，再选在 2 处有正支撑的 class。若有共同 ACP avoider，其奇数周期数据可与 \(2\)-primary 好相位经 CRT 拼成**同一对指数**，从而 \(f_q(A)>0\)。故 \((N)\Rightarrow\mathrm{LP}\) 无需 H1/H2。反向已证条件要求**同一组 targets 覆盖同一 \(\alpha\)-parity 的两个 classes**；模 4 选行并逐 prime 选坏 lift，得到 pretend zero。 |
~~~~

等价的有限圆柱陈述。两个半指数各自只需指定模 2^(k−3) 的一个剩余类，均为正密度。与奇周期的同步由后续 CRT 证明。

实例见 `AC.Small.two_cylinder`。

## F7 · `AC.Local.beta_unit`

[`A303656lean/OddLift.lean` L70](A303656lean/OddLift.lean#L70)

```lean
theorem beta_unit (ho : p ≠ 2) {a : ℤ} (ha : (a : ZMod p) ≠ 0) (k : ℕ) :
    0 < beta (a : ZMod (p^k))
```

```text
@AC.Local.beta_unit : ∀ {p : ℕ} [hp : Fact (Nat.Prime p)], p ≠ 2 → ∀ {a : ℤ}, ↑a ≠ 0 → ∀ (k : ℕ), 0 < AC.Local.beta ↑a
```

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L36–48](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L36-L48)

~~~~text
def beta_zero_rule(p, k, y):
    """Closed-form zero rule (checked against beta_table in validate.py)."""
    y %= p ** k
    if y == 0:
        return False
    v = 0
    while y % p == 0:
        y //= p; v += 1
    if p == 2:
        return y % 4 == 3 and v + 2 <= k
    if p % 4 == 3:
        return v % 2 == 1 and v < k
    return False
~~~~

对该步骤的加强。P1 用到的局部充分条件。每个奇素数处，残差模 p 非零时所有精度均有正支撑。由模 p 的两平方表示逐位提升。

实例见 `AC.Small.odd_lifts`。

## F7 · `AC.Local.beta_split`

[`A303656lean/OddLift.lean` L80](A303656lean/OddLift.lean#L80)

```lean
theorem beta_split (ho : p ≠ 2) (hs : p % 4 ≠ 3) (a : ℤ) (k : ℕ) :
    0 < beta (a : ZMod (p^k))
```

```text
@AC.Local.beta_split : ∀ {p : ℕ} [hp : Fact (Nat.Prime p)], p ≠ 2 → p % 4 ≠ 3 → ∀ (a : ℤ) (k : ℕ), 0 < AC.Local.beta ↑a
```

[`analysis/wave3/R4/card.md` L13–13](../../../analysis/wave3/R4/card.md#L13-L13)

~~~~text
| **P1 · ACCEPT 正向及有条件逆向** | 真实 \(f_q(A)=0\) 强制至少一个完整 parity class 被普通 fibres 覆盖。取 \(T=\{p>3:p\equiv3\bmod4,\ p^2\mid q\}\)，每个 target 固定为 \(A\bmod p\)。选择在 3 处整条安全的 \(\beta\)-parity，再选在 2 处有正支撑的 class。若有共同 ACP avoider，其奇数周期数据可与 \(2\)-primary 好相位经 CRT 拼成**同一对指数**，从而 \(f_q(A)>0\)。故 \((N)\Rightarrow\mathrm{LP}\) 无需 H1/H2。反向已证条件要求**同一组 targets 覆盖同一 \(\alpha\)-parity 的两个 classes**；模 4 选行并逐 prime 选坏 lift，得到 pretend zero。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L36–48](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L36-L48)

~~~~text
def beta_zero_rule(p, k, y):
    """Closed-form zero rule (checked against beta_table in validate.py)."""
    y %= p ** k
    if y == 0:
        return False
    v = 0
    while y % p == 0:
        y //= p; v += 1
    if p == 2:
        return y % 4 == 3 and v + 2 <= k
    if p % 4 == 3:
        return v % 2 == 1 and v < k
    return False
~~~~

与 P1 所用的分裂素数正性等价。直接证明 P1 省略的分裂奇素数情形。p≡1 mod 4 时每个残差都可表示，含 p=5 以及模 p 为零的残差。

实例见 `AC.Small.odd_lifts`。

## F7 · `AC.Local.beta_inert`

[`A303656lean/OddNorm.lean` L93](A303656lean/OddNorm.lean#L93)

```lean
theorem beta_inert (hi : p % 4 = 3) (a : ℤ) (k : ℕ) :
    beta (a : ZMod (p^k)) = 0 ↔ OddBelow p k a
```

```text
@AC.Local.beta_inert : ∀ {p : ℕ} [hp : Fact (Nat.Prime p)],
  p % 4 = 3 → ∀ (a : ℤ) (k : ℕ), AC.Local.beta ↑a = 0 ↔ AC.Local.OddBelow p k a
```

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L36–48](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L36-L48)

~~~~text
def beta_zero_rule(p, k, y):
    """Closed-form zero rule (checked against beta_table in validate.py)."""
    y %= p ** k
    if y == 0:
        return False
    v = 0
    while y % p == 0:
        y //= p; v += 1
    if p == 2:
        return y % 4 == 3 and v + 2 <= k
    if p % 4 == 3:
        return v % 2 == 1 and v < k
    return False
~~~~

点态零判据等价，另含 p=3 与模 1。Exact p t a 表示 p^t 整除 a 且 p^(t+1) 不整除 a，零残差没有有限精确赋值。未使用 tame class 失败的更强假设。

实例见 `AC.Small.odd_threshold`、`AC.Small.odd_lifts`。

## F7 · `AC.Local.bad_fibre`

[`A303656lean/Obstruction.lean` L38](A303656lean/Obstruction.lean#L38)

```lean
theorem bad_fibre (p : IP) (k : ℕ) (A : ℤ) (c : Parity) (a b : ℕ)
    (hz : beta ((A : ZMod (p.val^k)) - value (p.val^k) c a b) = 0) :
    2 ≤ k ∧ p.fibre c A (a,b)
```

```text
AC.Local.bad_fibre : ∀ (p : AC.IP) (k : ℕ) (A : ℤ) (c : AC.Parity) (a b : ℕ),
  AC.Local.beta (↑A - AC.value (↑p ^ k) c a b) = 0 → 2 ≤ k ∧ p.fibre c ↑A (↑a, ↑b)
```

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L153–153](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L153-L153)

~~~~text
| L1 (lift) | The bad set of every inert prime, regular or not, lies in a fibre `F_p(a mod p)`. For a pretend joint-nonregular prime, a suitable lift `a mod p²` makes the whole fibre bad. | PROVED, ACP §1.2 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L45–45](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L45-L45)

~~~~text
**结论。** 对固定的 `(q, a)`，真正的 zero condition 严格强于 “unit-avoidance 处处失败”：`s ≡ a (mod p²)` 的 class 是 good；深度 `≥ w` 处不再 rigid，bad 部分依赖 `p`-primary 坐标。但作为**存在性**命题两者等价：bad sets ⊆ fibres（⇒），而任何 fibre covering 都能通过选 lift 变成真正的 zero（⇐）。regular prime `q` 的 bad set `{v_q(a − s) 奇且 < k}` 同样 ⊆ `F_q(a mod q)`。所以在 pretend model 里可以把所有 inert primes 都放进 `T`，搜索时用 fibre 是 exact 的。
~~~~

对该步骤的加强。L1 中 P1 所需的包含关系，加上失败必有 k≥2。只推出属于固定 A 的 fibre，未声称给定 lift 时逆命题成立。

实例见 `AC.Small.seven_point`。

## F7 · `AC.Local.period25_three`

[`A303656lean/Orbits.lean` L49](A303656lean/Orbits.lean#L49)

```lean
theorem period25_three : OrbitPeriod 3 25 1
```

```text
AC.Local.period25_three : AC.Local.OrbitPeriod 3 25 1
```

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L50–50](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L50-L50)

~~~~text
- prime 3：`s ≡ 5^β (mod 3^k)`。`3 | a` 时无 zero；否则 bad set = `{β ≡ b0 (mod 2), v_3(β − b0) 为偶数且 ≤ k − 2}`，只依赖 `β` 的 parity 与 3-primary 坐标，在该 `β`-parity 内测度 `< 3/4`。
~~~~

[`analysis/wave3/R4/card.md` L11–11](../../../analysis/wave3/R4/card.md#L11-L11)

~~~~text
| **L2 · ACCEPT** | 写 \(r_{00},r_{01},r_{10},r_{11}=2,6,4,0\)。固定 parity \(c\)，在 \(2^k,\ k\ge3\) 处有正支撑恰为 \(d=(A-r_c)\bmod8\notin\{3,6,7\}\)；按 \(d=0,\ldots,7\) 排列的条件 norm mass 为 \((1,2,2,0,1,2,0,0)\)。\(k=2\) 仅排除 \(A-r_c\equiv3\bmod4\)，\(k\le1\) 全部存活。在 \(3^k,\ k\ge1\) 处，\(3\mid A\) 或 \(\beta\)-parity 不匹配时全存活、mass 为 \(4/3\)。匹配时取 \(5^{\beta_0}\equiv A\bmod3^k\)，坏点恰为 \(v_3(\beta-\beta_0)\) 偶且 \(\le k-2\)。该 parity 内的坏比例为 \(\tfrac34(1-9^{-\lfloor k/2\rfloor})\)，条件 norm mass 为 \(1/3\)。 |
~~~~

与对应步骤等价。匹配 parity 对应半指数的精确周期，对所有 k 直接证明 25^a=1 当且仅当 3^(k−1) 整除 a。

实例见 `AC.Small.two_periods`。

## F7 · `AC.Local.mass3_eq`

[`A303656lean/ThreeMass.lean` L35](A303656lean/ThreeMass.lean#L35)

```lean
theorem mass3_eq {k : ℕ} (hk : 1 ≤ k) (A : ℤ) (j : Fin 2) :
    mass3 k A j = if Matches A j then 1/3 else 4/3
```

```text
@AC.Local.mass3_eq : ∀ {k : ℕ},
  1 ≤ k → ∀ (A : ℤ) (j : Fin 2), AC.Local.mass3 k A j = if AC.Local.Matches A j then 1 / 3 else 4 / 3
```

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L50–50](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L50-L50)

~~~~text
- prime 3：`s ≡ 5^β (mod 3^k)`。`3 | a` 时无 zero；否则 bad set = `{β ≡ b0 (mod 2), v_3(β − b0) 为偶数且 ≤ k − 2}`，只依赖 `β` 的 parity 与 3-primary 坐标，在该 `β`-parity 内测度 `< 3/4`。
~~~~

[`analysis/wave3/R4/card.md` L11–11](../../../analysis/wave3/R4/card.md#L11-L11)

~~~~text
| **L2 · ACCEPT** | 写 \(r_{00},r_{01},r_{10},r_{11}=2,6,4,0\)。固定 parity \(c\)，在 \(2^k,\ k\ge3\) 处有正支撑恰为 \(d=(A-r_c)\bmod8\notin\{3,6,7\}\)；按 \(d=0,\ldots,7\) 排列的条件 norm mass 为 \((1,2,2,0,1,2,0,0)\)。\(k=2\) 仅排除 \(A-r_c\equiv3\bmod4\)，\(k\le1\) 全部存活。在 \(3^k,\ k\ge1\) 处，\(3\mid A\) 或 \(\beta\)-parity 不匹配时全存活、mass 为 \(4/3\)。匹配时取 \(5^{\beta_0}\equiv A\bmod3^k\)，坏点恰为 \(v_3(\beta-\beta_0)\) 偶且 \(\le k-2\)。该 parity 内的坏比例为 \(\tfrac34(1-9^{-\lfloor k/2\rfloor})\)，条件 norm mass 为 \(1/3\)。 |
~~~~

等价。Matches A j 即 A 模 3 等于 5^j，三整除 A 时两个 parity 都不匹配。均值定义取半指数的精确周期。

实例见 `AC.Small.three_safe_examples`、`AC.Small.three_deep`。

## F7 · `AC.Local.L2_three_safe`

[`A303656lean/ThreeMass.lean` L54](A303656lean/ThreeMass.lean#L54)

```lean
theorem L2_three_safe {k : ℕ} (hk : 1 ≤ k) {A : ℤ} {j : Fin 2}
    (h : (3:ℤ) ∣ A ∨ ¬ Matches A j) :
    (∀ b : ℕ, 0 < threeBeta k A j b) ∧ mass3 k A j = 4/3
```

```text
@AC.Local.L2_three_safe : ∀ {k : ℕ},
  1 ≤ k →
    ∀ {A : ℤ} {j : Fin 2},
      3 ∣ A ∨ ¬AC.Local.Matches A j → (∀ (b : ℕ), 0 < AC.Local.threeBeta k A j b) ∧ AC.Local.mass3 k A j = 4 / 3
```

[`analysis/wave3/R4/card.md` L11–11](../../../analysis/wave3/R4/card.md#L11-L11)

~~~~text
| **L2 · ACCEPT** | 写 \(r_{00},r_{01},r_{10},r_{11}=2,6,4,0\)。固定 parity \(c\)，在 \(2^k,\ k\ge3\) 处有正支撑恰为 \(d=(A-r_c)\bmod8\notin\{3,6,7\}\)；按 \(d=0,\ldots,7\) 排列的条件 norm mass 为 \((1,2,2,0,1,2,0,0)\)。\(k=2\) 仅排除 \(A-r_c\equiv3\bmod4\)，\(k\le1\) 全部存活。在 \(3^k,\ k\ge1\) 处，\(3\mid A\) 或 \(\beta\)-parity 不匹配时全存活、mass 为 \(4/3\)。匹配时取 \(5^{\beta_0}\equiv A\bmod3^k\)，坏点恰为 \(v_3(\beta-\beta_0)\) 偶且 \(\le k-2\)。该 parity 内的坏比例为 \(\tfrac34(1-9^{-\lfloor k/2\rfloor})\)，条件 norm mass 为 \(1/3\)。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L50–50](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L50-L50)

~~~~text
- prime 3：`s ≡ 5^β (mod 3^k)`。`3 | a` 时无 zero；否则 bad set = `{β ≡ b0 (mod 2), v_3(β − b0) 为偶数且 ≤ k − 2}`，只依赖 `β` 的 parity 与 3-primary 坐标，在该 `β`-parity 内测度 `< 3/4`。
~~~~

等价。逐个非负半指数的正性与精确均值同时陈述。

实例见 `AC.Small.three_safe_examples`。

## F7 · `AC.Local.three_point`

[`A303656lean/ThreePoint.lean` L64](A303656lean/ThreePoint.lean#L64)

```lean
theorem three_point (he : (power5 j b₀ : ZMod (3^k)) = A) (b : ℕ) :
    threeBeta k A j b = 0 ↔
      ∃ t : ℕ, t+2 ≤ k ∧ Even t ∧ Exact 3 t (diff5 j b b₀)
```

```text
@AC.Local.three_point : ∀ {k : ℕ} {A : ℤ} {j : Fin 2} {b₀ : ℕ},
  ↑(AC.Local.power5 j b₀) = ↑A →
    ∀ (b : ℕ), AC.Local.threeBeta k A j b = 0 ↔ ∃ t, t + 2 ≤ k ∧ Even t ∧ AC.Local.Exact 3 t (AC.Local.diff5 j b b₀)
```

[`analysis/wave3/R4/card.md` L11–11](../../../analysis/wave3/R4/card.md#L11-L11)

~~~~text
| **L2 · ACCEPT** | 写 \(r_{00},r_{01},r_{10},r_{11}=2,6,4,0\)。固定 parity \(c\)，在 \(2^k,\ k\ge3\) 处有正支撑恰为 \(d=(A-r_c)\bmod8\notin\{3,6,7\}\)；按 \(d=0,\ldots,7\) 排列的条件 norm mass 为 \((1,2,2,0,1,2,0,0)\)。\(k=2\) 仅排除 \(A-r_c\equiv3\bmod4\)，\(k\le1\) 全部存活。在 \(3^k,\ k\ge1\) 处，\(3\mid A\) 或 \(\beta\)-parity 不匹配时全存活、mass 为 \(4/3\)。匹配时取 \(5^{\beta_0}\equiv A\bmod3^k\)，坏点恰为 \(v_3(\beta-\beta_0)\) 偶且 \(\le k-2\)。该 parity 内的坏比例为 \(\tfrac34(1-9^{-\lfloor k/2\rfloor})\)，条件 norm mass 为 \(1/3\)。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L50–50](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L50-L50)

~~~~text
- prime 3：`s ≡ 5^β (mod 3^k)`。`3 | a` 时无 zero；否则 bad set = `{β ≡ b0 (mod 2), v_3(β − b0) 为偶数且 ≤ k − 2}`，只依赖 `β` 的 parity 与 3-primary 坐标，在该 `β`-parity 内测度 `< 3/4`。
~~~~

等价。任取满足幂同余的非负半指数 b₀，diff5 是两个完整指数的整数差。零差不能有有限精确赋值。t+2≤k 用以表达整数意义下的 t≤k−2。

实例见 `AC.Small.three_deep`。

## F7 · `AC.Local.L2_three`

[`A303656lean/ThreeProportion.lean` L69](A303656lean/ThreeProportion.lean#L69)

```lean
theorem L2_three {k : ℕ} (hk : 1 ≤ k) {A : ℤ} {j : Fin 2} (h : Matches A j) :
    (∃ b₀ : ℕ, (power5 j b₀ : ZMod (3^k)) = A ∧ ∀ b : ℕ, threeBeta k A j b = 0 ↔
      ∃ t : ℕ, t+2 ≤ k ∧ Even t ∧ Exact 3 t (diff5 j b b₀)) ∧
    badFraction3 k A j = 3/4 * (1 - (1/9)^(k/2)) ∧
    badFraction3 k A j < 3/4 ∧ mass3 k A j = 1/3
```

```text
@AC.Local.L2_three : ∀ {k : ℕ},
  1 ≤ k →
    ∀ {A : ℤ} {j : Fin 2},
      AC.Local.Matches A j →
        (∃ b₀,
            ↑(AC.Local.power5 j b₀) = ↑A ∧
              ∀ (b : ℕ),
                AC.Local.threeBeta k A j b = 0 ↔ ∃ t, t + 2 ≤ k ∧ Even t ∧ AC.Local.Exact 3 t (AC.Local.diff5 j b b₀)) ∧
          AC.Local.badFraction3 k A j = 3 / 4 * (1 - (1 / 9) ^ (k / 2)) ∧
            AC.Local.badFraction3 k A j < 3 / 4 ∧ AC.Local.mass3 k A j = 1 / 3
```

[`analysis/wave3/R4/card.md` L11–11](../../../analysis/wave3/R4/card.md#L11-L11)

~~~~text
| **L2 · ACCEPT** | 写 \(r_{00},r_{01},r_{10},r_{11}=2,6,4,0\)。固定 parity \(c\)，在 \(2^k,\ k\ge3\) 处有正支撑恰为 \(d=(A-r_c)\bmod8\notin\{3,6,7\}\)；按 \(d=0,\ldots,7\) 排列的条件 norm mass 为 \((1,2,2,0,1,2,0,0)\)。\(k=2\) 仅排除 \(A-r_c\equiv3\bmod4\)，\(k\le1\) 全部存活。在 \(3^k,\ k\ge1\) 处，\(3\mid A\) 或 \(\beta\)-parity 不匹配时全存活、mass 为 \(4/3\)。匹配时取 \(5^{\beta_0}\equiv A\bmod3^k\)，坏点恰为 \(v_3(\beta-\beta_0)\) 偶且 \(\le k-2\)。该 parity 内的坏比例为 \(\tfrac34(1-9^{-\lfloor k/2\rfloor})\)，条件 norm mass 为 \(1/3\)。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L50–50](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L50-L50)

~~~~text
- prime 3：`s ≡ 5^β (mod 3^k)`。`3 | a` 时无 zero；否则 bad set = `{β ≡ b0 (mod 2), v_3(β − b0) 为偶数且 ≤ k − 2}`，只依赖 `β` 的 parity 与 3-primary 坐标，在该 `β`-parity 内测度 `< 3/4`。
~~~~

等价。给出匹配中心、坏点、坏比例及条件质量。badFraction3 直接平均失败指示函数。非负整数幂 (1/9)^(k/2) 等于 9 的负 floor(k/2) 次幂。证明先按精确赋值分割互斥圆柱，再求有限几何和。

实例见 `AC.Small.three_first`、`AC.Small.three_deep`。

## F7 · `AC.Local.f_congr`

[`A303656lean/Profile.lean` L71](A303656lean/Profile.lean#L71)

```lean
theorem f_congr {q : ℕ} {A B : ℤ} (h : (A : ZMod q) = B) :
    f q A = f q B
```

```text
@AC.Local.f_congr : ∀ {q : ℕ} {A B : ℤ}, ↑A = ↑B → AC.Local.f q A = AC.Local.f q B
```

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L4–7](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L4-L7)

~~~~text
  beta_{p^k}(y) = #{(u,v) mod p^k : u^2+v^2 = y} / p^k            (mean 1)
  T_b(alpha)_p  = b^alpha (p != b),  0 (p == b)                    (eventual powers)
  F_q(a)        = E_{(alpha,beta)} prod_{p^k || q} beta_{p^k}(a - T_b1(alpha) - T_b2(beta)),
  f_q(a)        = pi * F_q(a).
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L83–99](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L83-L99)

~~~~text
def F_q(q, a, b1=3, b2=5):
    """Exact F_q(a) = f_q(a)/pi as a Fraction."""
    N1, N2, res = s_residues(q, b1, b2)
    tabs = {pk: beta_table(pk) for pk in res}
    tot = 0
    den = 1
    for pk in res:
        den *= pk
    for al in range(N1):
        for be in range(N2):
            prod = 1
            for pk, (t1, t2) in res.items():
                prod *= tabs[pk][(a - t1[al] - t2[be]) % pk]
                if prod == 0:
                    break
            tot += prod
    return Fraction(tot, den * N1 * N2)
~~~~

等价的代表元无关性。f 使用整数 A 表达，投影到各 p^k 后再计算。h 是 A 与 B 在 ZMod q 相等。

实例见 `AC.Small.witness120`。

## F7 · `AC.Local.summand_mul`

[`A303656lean/ProfileProduct.lean` L43](A303656lean/ProfileProduct.lean#L43)

```lean
theorem summand_mul (hu : u ≠ 0) (hv : v ≠ 0) (hc : Nat.Coprime u v) (A : ℤ) (x y : ℕ) :
    summand (u*v) A x y = summand u A x y * summand v A x y
```

```text
@AC.Local.summand_mul : ∀ {u v : ℕ},
  u ≠ 0 →
    v ≠ 0 →
      u.Coprime v →
        ∀ (A : ℤ) (x y : ℕ), AC.Local.summand (u * v) A x y = AC.Local.summand u A x y * AC.Local.summand v A x y
```

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L6–7](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L6-L7)

~~~~text
  F_q(a)        = E_{(alpha,beta)} prod_{p^k || q} beta_{p^k}(a - T_b1(alpha) - T_b2(beta)),
  f_q(a)        = pi * F_q(a).
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L83–99](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L83-L99)

~~~~text
def F_q(q, a, b1=3, b2=5):
    """Exact F_q(a) = f_q(a)/pi as a Fraction."""
    N1, N2, res = s_residues(q, b1, b2)
    tabs = {pk: beta_table(pk) for pk in res}
    tot = 0
    den = 1
    for pk in res:
        den *= pk
    for al in range(N1):
        for be in range(N2):
            prod = 1
            for pk, (t1, t2) in res.items():
                prod *= tabs[pk][(a - t1[al] - t2[be]) % pk]
                if prod == 0:
                    break
            tot += prod
    return Fraction(tot, den * N1 * N2)
~~~~

与对应步骤等价。精确重写互素模数下的逐点局部因子乘积。两边使用同一对指数，没有分离相关的期望。

实例见 `AC.Small.witness120`、`AC.Small.periods120`。

## F7 · `AC.Local.f_pos_iff`

[`A303656lean/Profile.lean` L112](A303656lean/Profile.lean#L112)

```lean
theorem f_pos_iff (q : ℕ) (A : ℤ) :
    0 < f q A ↔ ∃ x y : ℕ, ∀ p ∈ q.primeFactors, 0 < factor p (q.factorization p) A x y
```

```text
AC.Local.f_pos_iff : ∀ (q : ℕ) (A : ℤ),
  0 < AC.Local.f q A ↔ ∃ x y, ∀ p ∈ q.primeFactors, 0 < AC.Local.factor p (q.factorization p) A x y
```

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L4–7](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L4-L7)

~~~~text
  beta_{p^k}(y) = #{(u,v) mod p^k : u^2+v^2 = y} / p^k            (mean 1)
  T_b(alpha)_p  = b^alpha (p != b),  0 (p == b)                    (eventual powers)
  F_q(a)        = E_{(alpha,beta)} prod_{p^k || q} beta_{p^k}(a - T_b1(alpha) - T_b2(beta)),
  f_q(a)        = pi * F_q(a).
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L59–80](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L59-L80)

~~~~text
def exponent_moduli(q, b1=3, b2=5):
    """Periods N1, N2 of the eventual sequences T_b1, T_b2 modulo q."""
    N1 = N2 = 1
    for p, k in factorint(q).items():
        pk = p ** k
        if p != b1 and gcd(b1, p) == 1:
            N1 = lcm(N1, order_mod(b1, pk))
        if p != b2 and gcd(b2, p) == 1:
            N2 = lcm(N2, order_mod(b2, pk))
    return N1, N2


def s_residues(q, b1=3, b2=5):
    """Dict pk -> (list over alpha of T_b1 mod pk, list over beta of T_b2 mod pk)."""
    N1, N2 = exponent_moduli(q, b1, b2)
    out = {}
    for p, k in factorint(q).items():
        pk = p ** k
        t1 = [0] * N1 if b1 % p == 0 else [pow(b1, al, pk) for al in range(N1)]
        t2 = [0] * N2 if b2 % p == 0 else [pow(b2, be, pk) for be in range(N2)]
        out[pk] = (t1, t2)
    return N1, N2, out
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L83–99](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L83-L99)

~~~~text
def F_q(q, a, b1=3, b2=5):
    """Exact F_q(a) = f_q(a)/pi as a Fraction."""
    N1, N2, res = s_residues(q, b1, b2)
    tabs = {pk: beta_table(pk) for pk in res}
    tot = 0
    den = 1
    for pk in res:
        den *= pk
    for al in range(N1):
        for be in range(N2):
            prod = 1
            for pk, (t1, t2) in res.items():
                prod *= tabs[pk][(a - t1[al] - t2[be]) % pk]
                if prod == 0:
                    break
            tot += prod
    return Fraction(tot, den * N1 * N2)
~~~~

[`analysis/wave3/R4/card.md` L13–13](../../../analysis/wave3/R4/card.md#L13-L13)

~~~~text
| **P1 · ACCEPT 正向及有条件逆向** | 真实 \(f_q(A)=0\) 强制至少一个完整 parity class 被普通 fibres 覆盖。取 \(T=\{p>3:p\equiv3\bmod4,\ p^2\mid q\}\)，每个 target 固定为 \(A\bmod p\)。选择在 3 处整条安全的 \(\beta\)-parity，再选在 2 处有正支撑的 class。若有共同 ACP avoider，其奇数周期数据可与 \(2\)-primary 好相位经 CRT 拼成**同一对指数**，从而 \(f_q(A)>0\)。故 \((N)\Rightarrow\mathrm{LP}\) 无需 H1/H2。反向已证条件要求**同一组 targets 覆盖同一 \(\alpha\)-parity 的两个 classes**；模 4 选行并逐 prime 选坏 lift，得到 pretend zero。 |
~~~~

正性等价。真实 f 是 π 乘以两个 lcm 周期上的有序两平方解密度乘积的均值。零掉 p 整除底数的项指 T 而非 β，含指数零。右侧要求同一对非负指数逐 prime 存活，由周期性可回到有限范围。

实例见 `AC.Small.witness120`、`AC.Small.positive120`。

## F7 · `AC.Local.LP_iff`

[`A303656lean/Profile.lean` L84](A303656lean/Profile.lean#L84)

```lean
theorem LP_iff : LP ↔ ∀ q : ℕ, 0 < q → ∀ A : ℤ, 0 < f q A
```

```text
AC.Local.LP_iff : AC.Local.LP ↔ ∀ (q : ℕ), 0 < q → ∀ (A : ℤ), 0 < AC.Local.f q A
```

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

等价。LP 对正模数和 ZMod q 量化，等价的整数表述方便在不同精度沿用同一 A。

实例见 `AC.Small.positive120`。

## F7 · `AC.Small.minimum120`

[`A303656lean/ModelExample.lean` L22](A303656lean/ModelExample.lean#L22)

```lean
theorem minimum120 (x : ZMod 120) :
    7/15 ≤ F 120 x.val ∧ (F 120 x.val = 7/15 ↔ x.val ∈ ({50,70,80,100} : Finset ℕ))
```

```text
AC.Small.minimum120 : ∀ (x : ZMod 120),
  7 / 15 ≤ AC.Local.F 120 ↑x.val ∧ (AC.Local.F 120 ↑x.val = 7 / 15 ↔ x.val ∈ {50, 70, 80, 100})
```

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L70–70](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L70-L70)

~~~~text
| V1 | 复现 A2 audit：`q = 120` 时 `min F = 7/15`，恰在 `50, 70, 80, 100`；`E F = 1`，`E F² = 107/96` |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L83–99](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L83-L99)

~~~~text
def F_q(q, a, b1=3, b2=5):
    """Exact F_q(a) = f_q(a)/pi as a Fraction."""
    N1, N2, res = s_residues(q, b1, b2)
    tabs = {pk: beta_table(pk) for pk in res}
    tot = 0
    den = 1
    for pk in res:
        den *= pk
    for al in range(N1):
        for be in range(N2):
            prod = 1
            for pk, (t1, t2) in res.items():
                prod *= tabs[pk][(a - t1[al] - t2[be]) % pk]
                if prod == 0:
                    break
            tot += prod
    return Fraction(tot, den * N1 * N2)
~~~~

等价。核验模型的整个最小值及取等集合。raw120 仅通过内核约化有限和求值，F120 将其连接到原始定义。

实例见 `AC.Small.witness120`。

## F7 · `AC.Small.moments120`

[`A303656lean/ModelExample.lean` L32](A303656lean/ModelExample.lean#L32)

```lean
theorem moments120 :
    avg (fun x : ZMod 120 => F 120 x.val) = 1 ∧
    avg (fun x : ZMod 120 => (F 120 x.val)^2) = 107/96
```

```text
AC.Small.moments120 : (AC.avg fun x => AC.Local.F 120 ↑x.val) = 1 ∧
  (AC.avg fun x => AC.Local.F 120 ↑x.val ^ 2) = 107 / 96
```

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L70–70](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L70-L70)

~~~~text
| V1 | 复现 A2 audit：`q = 120` 时 `min F = 7/15`，恰在 `50, 70, 80, 100`；`E F = 1`，`E F² = 107/96` |
~~~~

等价。期望按 ZMod 120 均匀平均，二阶矩对 F 求平方。

实例见 `AC.Small.raw120`。

## F7 · `AC.Local.InertMod.period_odd`

[`A303656lean/InertMod.lean` L59](A303656lean/InertMod.lean#L59)

```lean
theorem InertMod.period_odd (hm : InertMod m) : Odd (periodM m)
```

```text
@AC.Local.InertMod.period_odd : ∀ {m : ℕ}, AC.Local.InertMod m → Odd (AC.Local.periodM m)
```

[`analysis/wave3/R4/card.md` L12–12](../../../analysis/wave3/R4/card.md#L12-L12)

~~~~text
| **L2 · 固定输出截断** | 对 \(q=2^\lambda3^\kappa m\)，其中 \(m\) 只含 inert \(p>3\) 的幂，令 \(h=v_3(\operatorname{ord}_m25)\)，空积取 \(h=0\)。投影**同一目标 \(A\)**，精确 profile 数值保留到深度 \((\min(\lambda,3),\min(\kappa,h+1))\)；仅判 positivity 时可取 \((\min(\lambda,3),\min(\kappa,2\lceil h/2\rceil))\)。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L27–28](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L27-L28)

~~~~text
- inert prime：`p ≡ 3 (mod 4)`，`p > 3`。`h3(p) = oddpart(ord_p 3)`，`h5(p) = oddpart(ord_p 5)`，`H_p = max(h3, h5)`，`L_p = lcm(ord_p 3, ord_p 5)`，`supp(p)` = 整除 `h3·h5` 的 odd primes。因为 `v_2(p−1) = 1`，`ord_p b ∈ {h, 2h}`。
- parity class `c = (c1, c2) ∈ {0,1}²`：`α = c1 + 2a`，`β = c2 + 2b`，`(a, b) ∈ Ẑ²`。odd primes 的事件只依赖 `(a, b)` 的 odd-primary 坐标 `E_odd = ∏_{ℓ odd} Z_ℓ²`。
~~~~

与对应步骤等价。原文截断需要的周期事实。显式处理正的 m、任意惰性素数幂与空积。用 Euler 定理和逐素数幂投影证明 ord_m(25) 为奇数。

实例见 `AC.Small.depths`。

## F7 · `AC.Local.f_resample`

[`A303656lean/ProfileAverage.lean` L38](A303656lean/ProfileAverage.lean#L38)

```lean
theorem f_resample {q q' : ℕ} {A : ℤ} {S : Type*} [Fintype S] [Nonempty S]
    (r : S → ℕ)
    (h : ∀ x y : ℕ, avg (fun t => summand q A x (y + r t)) = summand q' A x y) :
    f q A = f q' A
```

```text
@AC.Local.f_resample : ∀ {q q' : ℕ} {A : ℤ} {S : Type u_1} [inst : Fintype S] [Nonempty S] (r : S → ℕ),
  (∀ (x y : ℕ), (AC.avg fun t => AC.Local.summand q A x (y + r t)) = AC.Local.summand q' A x y) →
    AC.Local.f q A = AC.Local.f q' A
```

[`analysis/wave3/R4/card.md` L12–12](../../../analysis/wave3/R4/card.md#L12-L12)

~~~~text
| **L2 · 固定输出截断** | 对 \(q=2^\lambda3^\kappa m\)，其中 \(m\) 只含 inert \(p>3\) 的幂，令 \(h=v_3(\operatorname{ord}_m25)\)，空积取 \(h=0\)。投影**同一目标 \(A\)**，精确 profile 数值保留到深度 \((\min(\lambda,3),\min(\kappa,h+1))\)；仅判 positivity 时可取 \((\min(\lambda,3),\min(\kappa,2\lceil h/2\rceil))\)。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L59–80](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L59-L80)

~~~~text
def exponent_moduli(q, b1=3, b2=5):
    """Periods N1, N2 of the eventual sequences T_b1, T_b2 modulo q."""
    N1 = N2 = 1
    for p, k in factorint(q).items():
        pk = p ** k
        if p != b1 and gcd(b1, p) == 1:
            N1 = lcm(N1, order_mod(b1, pk))
        if p != b2 and gcd(b2, p) == 1:
            N2 = lcm(N2, order_mod(b2, pk))
    return N1, N2


def s_residues(q, b1=3, b2=5):
    """Dict pk -> (list over alpha of T_b1 mod pk, list over beta of T_b2 mod pk)."""
    N1, N2 = exponent_moduli(q, b1, b2)
    out = {}
    for p, k in factorint(q).items():
        pk = p ** k
        t1 = [0] * N1 if b1 % p == 0 else [pow(b1, al, pk) for al in range(N1)]
        t2 = [0] * N2 if b2 % p == 0 else [pow(b2, be, pk) for be in range(N2)]
        out[pk] = (t1, t2)
    return N1, N2, out
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L83–99](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L83-L99)

~~~~text
def F_q(q, a, b1=3, b2=5):
    """Exact F_q(a) = f_q(a)/pi as a Fraction."""
    N1, N2, res = s_residues(q, b1, b2)
    tabs = {pk: beta_table(pk) for pk in res}
    tot = 0
    den = 1
    for pk in res:
        den *= pk
    for al in range(N1):
        for be in range(N2):
            prod = 1
            for pk, (t1, t2) in res.items():
                prod *= tabs[pk][(a - t1[al] - t2[be]) % pk]
                if prod == 0:
                    break
            tot += prod
    return Fraction(tot, den * N1 * N2)
~~~~

对该步骤的加强。固定同一目标的通用有限平均恒等式。若按任一有限非空等权步长族平移第二指数后逐点化为另一模数的 integrand，则真实 f 相等。截断中这条逐点等式分别由两个素数的轨道均匀性证明。

实例见 `AC.Small.trim_power`。

## F7 · `AC.Local.L2_truncate`

[`A303656lean/Truncate.lean` L30](A303656lean/Truncate.lean#L30)

```lean
theorem L2_truncate (hm : InertMod m) (l k : ℕ) (A : ℤ) :
    f (2^l * 3^k * m) A =
      f (2^min l 3 * 3^min k (depthM m+1) * m) A
```

```text
@AC.Local.L2_truncate : ∀ {m : ℕ},
  AC.Local.InertMod m →
    ∀ (l k : ℕ) (A : ℤ),
      AC.Local.f (2 ^ l * 3 ^ k * m) A = AC.Local.f (2 ^ min l 3 * 3 ^ min k (AC.Local.depthM m + 1) * m) A
```

[`analysis/wave3/R4/card.md` L12–12](../../../analysis/wave3/R4/card.md#L12-L12)

~~~~text
| **L2 · 固定输出截断** | 对 \(q=2^\lambda3^\kappa m\)，其中 \(m\) 只含 inert \(p>3\) 的幂，令 \(h=v_3(\operatorname{ord}_m25)\)，空积取 \(h=0\)。投影**同一目标 \(A\)**，精确 profile 数值保留到深度 \((\min(\lambda,3),\min(\kappa,h+1))\)；仅判 positivity 时可取 \((\min(\lambda,3),\min(\kappa,2\lceil h/2\rceil))\)。 |
~~~~

等价。InertMod m 要求 m 非零且每个素因子均为大于 3 的惰性素数。depthM 为 ord_m(25) 的 3-adic 赋值，m=1 时取 0。左右 f 按定义投影同一整数 A。

实例见 `AC.Small.trim_empty`、`AC.Small.trim_power`、`AC.Small.trim_both`。

## F7 · `AC.Local.L2_truncate_pos`

[`A303656lean/Trim.lean` L29](A303656lean/Trim.lean#L29)

```lean
theorem L2_truncate_pos (hm : InertMod m) (l k : ℕ) (A : ℤ) :
    0 < f (2^l * 3^k * m) A ↔
      0 < f (2^min l 3 * 3^min k (2*((depthM m+1)/2)) * m) A
```

```text
@AC.Local.L2_truncate_pos : ∀ {m : ℕ},
  AC.Local.InertMod m →
    ∀ (l k : ℕ) (A : ℤ),
      0 < AC.Local.f (2 ^ l * 3 ^ k * m) A ↔
        0 < AC.Local.f (2 ^ min l 3 * 3 ^ min k (2 * ((AC.Local.depthM m + 1) / 2)) * m) A
```

[`analysis/wave3/R4/card.md` L12–12](../../../analysis/wave3/R4/card.md#L12-L12)

~~~~text
| **L2 · 固定输出截断** | 对 \(q=2^\lambda3^\kappa m\)，其中 \(m\) 只含 inert \(p>3\) 的幂，令 \(h=v_3(\operatorname{ord}_m25)\)，空积取 \(h=0\)。投影**同一目标 \(A\)**，精确 profile 数值保留到深度 \((\min(\lambda,3),\min(\kappa,h+1))\)；仅判 positivity 时可取 \((\min(\lambda,3),\min(\kappa,2\lceil h/2\rceil))\)。 |
~~~~

等价。自然数除法 (h+1)/2 等于 ceil(h/2)。先做数值截断，再用点态奇赋值判据证明多一层奇精度无法增加失败。

实例见 `AC.Small.trim_empty`、`AC.Small.trim_both`、`AC.Small.trim_witness`。

## F7 · `AC.Local.mem_active`

[`A303656lean/Glue.lean` L17](A303656lean/Glue.lean#L17)

```lean
theorem mem_active {q : ℕ} (hq : q ≠ 0) {p : IP} :
    p ∈ active q ↔ p.val^2 ∣ q
```

```text
@AC.Local.mem_active : ∀ {q : ℕ}, q ≠ 0 → ∀ {p : AC.IP}, p ∈ AC.Local.active q ↔ ↑p ^ 2 ∣ q
```

[`analysis/wave3/R4/card.md` L13–13](../../../analysis/wave3/R4/card.md#L13-L13)

~~~~text
| **P1 · ACCEPT 正向及有条件逆向** | 真实 \(f_q(A)=0\) 强制至少一个完整 parity class 被普通 fibres 覆盖。取 \(T=\{p>3:p\equiv3\bmod4,\ p^2\mid q\}\)，每个 target 固定为 \(A\bmod p\)。选择在 3 处整条安全的 \(\beta\)-parity，再选在 2 处有正支撑的 class。若有共同 ACP avoider，其奇数周期数据可与 \(2\)-primary 好相位经 CRT 拼成**同一对指数**，从而 \(f_q(A)>0\)。故 \((N)\Rightarrow\mathrm{LP}\) 无需 H1/H2。反向已证条件要求**同一组 targets 覆盖同一 \(\alpha\)-parity 的两个 classes**；模 4 选行并逐 prime 选坏 lift，得到 pretend zero。 |
~~~~

等价。IP 已含 p>3、素性和惰性。正 q 的活跃集合只保留平方整除者。

实例见 `AC.Small.panelQ`。

## F7 · `AC.Local.glue`

[`A303656lean/Glue.lean` L38](A303656lean/Glue.lean#L38)

```lean
theorem glue {c : Parity} {V : Panel} {z : Targets} {k : ℕ} {A : ℤ}
    (ht : Supports2 k A c) (ha : Avoids c V z) :
    ∃ a b : ℕ, 0 < beta ((A:ZMod (2^k)) - value (2^k) c a b) ∧
      ∀ p ∈ V, value p.val c a b ≠ z p
```

```text
@AC.Local.glue : ∀ {c : AC.Parity} {V : AC.Panel} {z : AC.Targets} {k : ℕ} {A : ℤ},
  AC.Local.Supports2 k A c →
    AC.Avoids c V z → ∃ a b, 0 < AC.Local.beta (↑A - AC.value (2 ^ k) c a b) ∧ ∀ p ∈ V, AC.value (↑p) c a b ≠ z p
```

[`analysis/wave3/R4/card.md` L13–13](../../../analysis/wave3/R4/card.md#L13-L13)

~~~~text
| **P1 · ACCEPT 正向及有条件逆向** | 真实 \(f_q(A)=0\) 强制至少一个完整 parity class 被普通 fibres 覆盖。取 \(T=\{p>3:p\equiv3\bmod4,\ p^2\mid q\}\)，每个 target 固定为 \(A\bmod p\)。选择在 3 处整条安全的 \(\beta\)-parity，再选在 2 处有正支撑的 class。若有共同 ACP avoider，其奇数周期数据可与 \(2\)-primary 好相位经 CRT 拼成**同一对指数**，从而 \(f_q(A)>0\)。故 \((N)\Rightarrow\mathrm{LP}\) 无需 H1/H2。反向已证条件要求**同一组 targets 覆盖同一 \(\alpha\)-parity 的两个 classes**；模 4 选行并逐 prime 选坏 lift，得到 pretend zero。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L49–49](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L49-L49)

~~~~text
- 2-adic：class `c` 上 `s` 在 `r_c + 8Z_2` 上 Haar，`r_{(0,0)} = 2`，`r_{(1,0)} = 4`，`r_{(0,1)} = 6`，`r_{(1,1)} = 0`（`9` 与 `25` 各自生成 `1 + 8Z_2`）。class `c` 被 2-norm 完全杀死 ⟺ `(a − r_c) mod 8 ∈ {3, 6, 7}`（`k ≥ 3`）。于是 `a` 为奇数时杀死一个 `α`-parity（两个 classes），`a` 为偶数时恰好杀死一个 class。未被完全杀死的 class 保留一个与 odd 坐标独立的正测度 2-primary cylinder。
~~~~

稍强。量化任意有限 V 和任意 targets。分别对两个半指数拼接一个 2 幂同余类和所有奇周期，保留同一对相位。

实例见 `AC.Small.jointQ`。

## F7 · `AC.Local.synchronize`

[`A303656lean/Synchronize.lean` L57](A303656lean/Synchronize.lean#L57)

```lean
theorem synchronize (hq : 0 < q) (ht : Supports2 (q.factorization 2) A c)
    (hs : ¬ Matches A c.2) (ha : Avoids c (active q) (output A)) :
    ∃ a b : ℕ, ∀ p ∈ q.primeFactors,
      0 < factor p (q.factorization p) A (c.1.val+2*a) (c.2.val+2*b)
```

```text
@AC.Local.synchronize : ∀ {q : ℕ} {A : ℤ} {c : AC.Parity},
  0 < q →
    AC.Local.Supports2 (q.factorization 2) A c →
      ¬AC.Local.Matches A c.2 →
        AC.Avoids c (AC.Local.active q) (AC.Local.output A) →
          ∃ a b, ∀ p ∈ q.primeFactors, 0 < AC.Local.factor p (q.factorization p) A (↑c.1 + 2 * a) (↑c.2 + 2 * b)
```

[`analysis/wave3/R4/card.md` L13–13](../../../analysis/wave3/R4/card.md#L13-L13)

~~~~text
| **P1 · ACCEPT 正向及有条件逆向** | 真实 \(f_q(A)=0\) 强制至少一个完整 parity class 被普通 fibres 覆盖。取 \(T=\{p>3:p\equiv3\bmod4,\ p^2\mid q\}\)，每个 target 固定为 \(A\bmod p\)。选择在 3 处整条安全的 \(\beta\)-parity，再选在 2 处有正支撑的 class。若有共同 ACP avoider，其奇数周期数据可与 \(2\)-primary 好相位经 CRT 拼成**同一对指数**，从而 \(f_q(A)>0\)。故 \((N)\Rightarrow\mathrm{LP}\) 无需 H1/H2。反向已证条件要求**同一组 targets 覆盖同一 \(\alpha\)-parity 的两个 classes**；模 4 选行并逐 prime 选坏 lift，得到 pretend zero。 |
~~~~

等价于 P1 的构造步骤。只要求在 q 对应的 2 处深度有支撑，3 处选不匹配的整条 parity。所得同一对真实非负指数同时满足所有素数幂。

实例见 `AC.Small.jointQ`。

## F7 · `AC.Local.P1_positive`

[`A303656lean/Synchronize.lean` L77](A303656lean/Synchronize.lean#L77)

```lean
theorem P1_positive (hq : 0 < q) (hc : Safe A c) (ha : Avoids c (active q) (output A)) :
    0 < f q A
```

```text
@AC.Local.P1_positive : ∀ {q : ℕ} {A : ℤ} {c : AC.Parity},
  0 < q → AC.Local.Safe A c → AC.Avoids c (AC.Local.active q) (AC.Local.output A) → 0 < AC.Local.f q A
```

[`analysis/wave3/R4/card.md` L13–13](../../../analysis/wave3/R4/card.md#L13-L13)

~~~~text
| **P1 · ACCEPT 正向及有条件逆向** | 真实 \(f_q(A)=0\) 强制至少一个完整 parity class 被普通 fibres 覆盖。取 \(T=\{p>3:p\equiv3\bmod4,\ p^2\mid q\}\)，每个 target 固定为 \(A\bmod p\)。选择在 3 处整条安全的 \(\beta\)-parity，再选在 2 处有正支撑的 class。若有共同 ACP avoider，其奇数周期数据可与 \(2\)-primary 好相位经 CRT 拼成**同一对指数**，从而 \(f_q(A)>0\)。故 \((N)\Rightarrow\mathrm{LP}\) 无需 H1/H2。反向已证条件要求**同一组 targets 覆盖同一 \(\alpha\)-parity 的两个 classes**；模 4 选行并逐 prime 选坏 lift，得到 pretend zero。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L52–52](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L52-L52)

~~~~text
**Proposition P1 — PROVED。** `f_q(a) = 0` ⟹ 存在一个 parity class `c`，它不受 2 和 3 的影响，并被 inert primes `> 3` 的 fibres 完全覆盖。（`a` 奇：剩两个 class，3 至多影响其中一个 `β`-parity；`a` 偶：剩三个。）反向的充分条件：fibres 覆盖同一 `α`-parity 的两个 classes，就可取 `a` 为奇数、`3 | a` 得到 pretend zero。
~~~~

与对应步骤等价。原文的正向构造。Safe 要求同一 parity 在 2 处每个精度各有支撑，且在 3 处整条不匹配。safe_exists 无条件给出这样的类。

实例见 `AC.Small.jointQ`。

## F7 · `AC.Local.P1_alternative`

[`A303656lean/P1.lean` L23](A303656lean/P1.lean#L23)

```lean
theorem P1_alternative {q : ℕ} (hq : 0 < q) (A : ℤ) :
    ∃ c : Parity, Safe A c ∧ (0 < f q A ∨ Covered q A c)
```

```text
@AC.Local.P1_alternative : ∀ {q : ℕ},
  0 < q → ∀ (A : ℤ), ∃ c, AC.Local.Safe A c ∧ (0 < AC.Local.f q A ∨ AC.Local.Covered q A c)
```

[`analysis/wave3/R4/card.md` L13–13](../../../analysis/wave3/R4/card.md#L13-L13)

~~~~text
| **P1 · ACCEPT 正向及有条件逆向** | 真实 \(f_q(A)=0\) 强制至少一个完整 parity class 被普通 fibres 覆盖。取 \(T=\{p>3:p\equiv3\bmod4,\ p^2\mid q\}\)，每个 target 固定为 \(A\bmod p\)。选择在 3 处整条安全的 \(\beta\)-parity，再选在 2 处有正支撑的 class。若有共同 ACP avoider，其奇数周期数据可与 \(2\)-primary 好相位经 CRT 拼成**同一对指数**，从而 \(f_q(A)>0\)。故 \((N)\Rightarrow\mathrm{LP}\) 无需 H1/H2。反向已证条件要求**同一组 targets 覆盖同一 \(\alpha\)-parity 的两个 classes**；模 4 选行并逐 prime 选坏 lift，得到 pretend zero。 |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L155–155](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L155-L155)

~~~~text
| P1 | `f_q(a) = 0` ⇒ a parity class unaffected by 2 and 3 is covered by inert fibres (`a` odd: two classes remain and 3 affects at most one `β`-parity; `a` even: three remain). | Forward direction ACCEPTED (W3 R4); converse see §2.4 |
~~~~

等价的析取形式。任意目标先选一个全精度安全类，再得 f>0 或该类被覆盖。用 f 非负及安全类总存在可恢复零值版本。

实例见 `AC.Small.jointQ`、`AC.Small.composeQ`。

## F7 · `AC.Local.P1`

[`A303656lean/P1.lean` L31](A303656lean/P1.lean#L31)

```lean
theorem P1 {q : ℕ} (hq : 0 < q) {A : ℤ} (hz : f q A = 0) :
    ∃ c : Parity, (∀ k, Supports2 k A c) ∧ (∀ k b, 0 < threeBeta k A c.2 b) ∧
      ∀ a b : ℕ, ∃ p : IP, p.val^2 ∣ q ∧ value p.val c a b = (A:ZMod p.val)
```

```text
@AC.Local.P1 : ∀ {q : ℕ},
  0 < q →
    ∀ {A : ℤ},
      AC.Local.f q A = 0 →
        ∃ c,
          (∀ (k : ℕ), AC.Local.Supports2 k A c) ∧
            (∀ (k b : ℕ), 0 < AC.Local.threeBeta k A c.2 b) ∧ ∀ (a b : ℕ), ∃ p, ↑p ^ 2 ∣ q ∧ AC.value (↑p) c a b = ↑A
```

[`analysis/wave3/R4/card.md` L13–13](../../../analysis/wave3/R4/card.md#L13-L13)

~~~~text
| **P1 · ACCEPT 正向及有条件逆向** | 真实 \(f_q(A)=0\) 强制至少一个完整 parity class 被普通 fibres 覆盖。取 \(T=\{p>3:p\equiv3\bmod4,\ p^2\mid q\}\)，每个 target 固定为 \(A\bmod p\)。选择在 3 处整条安全的 \(\beta\)-parity，再选在 2 处有正支撑的 class。若有共同 ACP avoider，其奇数周期数据可与 \(2\)-primary 好相位经 CRT 拼成**同一对指数**，从而 \(f_q(A)>0\)。故 \((N)\Rightarrow\mathrm{LP}\) 无需 H1/H2。反向已证条件要求**同一组 targets 覆盖同一 \(\alpha\)-parity 的两个 classes**；模 4 选行并逐 prime 选坏 lift，得到 pretend zero。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L52–52](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L52-L52)

~~~~text
**Proposition P1 — PROVED。** `f_q(a) = 0` ⟹ 存在一个 parity class `c`，它不受 2 和 3 的影响，并被 inert primes `> 3` 的 fibres 完全覆盖。（`a` 奇：剩两个 class，3 至多影响其中一个 `β`-parity；`a` 偶：剩三个。）反向的充分条件：fibres 覆盖同一 `α`-parity 的两个 classes，就可取 `a` 为奇数、`3 | a` 得到 pretend zero。
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L54–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L54-L54)

~~~~text
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

正向，强在安全性对所有精度成立。每个目标固定为 A 在该素数的投影。末项对所有非负半指数的覆盖由 covered_iff 等价于覆盖完整有限 lcm 环面。未断言逆向。

实例见 `AC.Small.jointQ`、`AC.Small.composeQ`。

## F7 · `AC.Local.P1_panel`

[`A303656lean/P1.lean` L40](A303656lean/P1.lean#L40)

```lean
theorem P1_panel {q : ℕ} (hq : 0 < q) {V : Panel} (hv : active q ⊆ V)
    (h : ∀ c z, Avoids c V z) (A : ℤ) : 0 < f q A
```

```text
@AC.Local.P1_panel : ∀ {q : ℕ},
  0 < q →
    ∀ {V : AC.Panel},
      AC.Local.active q ⊆ V → (∀ (c : AC.Parity) (z : AC.Targets), AC.Avoids c V z) → ∀ (A : ℤ), 0 < AC.Local.f q A
```

[`analysis/wave3/R4/card.md` L13–13](../../../analysis/wave3/R4/card.md#L13-L13)

~~~~text
| **P1 · ACCEPT 正向及有条件逆向** | 真实 \(f_q(A)=0\) 强制至少一个完整 parity class 被普通 fibres 覆盖。取 \(T=\{p>3:p\equiv3\bmod4,\ p^2\mid q\}\)，每个 target 固定为 \(A\bmod p\)。选择在 3 处整条安全的 \(\beta\)-parity，再选在 2 处有正支撑的 class。若有共同 ACP avoider，其奇数周期数据可与 \(2\)-primary 好相位经 CRT 拼成**同一对指数**，从而 \(f_q(A)>0\)。故 \((N)\Rightarrow\mathrm{LP}\) 无需 H1/H2。反向已证条件要求**同一组 targets 覆盖同一 \(\alpha\)-parity 的两个 classes**；模 4 选行并逐 prime 选坏 lift，得到 pretend zero。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L56–57](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L56-L57)

~~~~text
> **ACP_c(T, z)。** 给定 parity class `c`、有限集 `T`（distinct inert primes `> 3`）和 residues `z_p ∈ F_p`。令 `N3 = lcm h3(p)`，`N5 = lcm h5(p)`。问：`⋃_{p∈T} π_p^{-1}(F_p^c(z_p)) = Z/N3 × Z/N5`？
> **(N)** ⟺ 对所有 `c, T, z` 答案为否。任何 zero 都给出某个 `c` 的 yes-instance（P1 + L1）。
~~~~

对该步骤的加强。有限局部版本。任意覆盖 q 的活跃素数集的面板 V 上的全称非覆盖，足以推出该 q 的所有目标正性。

实例见 `AC.Small.panelQ`、`AC.Small.composeQ`。

## F7 · `AC.Local.N_implies_LP`

[`A303656lean/P1.lean` L45](A303656lean/P1.lean#L45)

```lean
theorem N_implies_LP (h : NoCover) : LP
```

```text
AC.Local.N_implies_LP : AC.NoCover → AC.Local.LP
```

[`analysis/wave3/R4/card.md` L13–13](../../../analysis/wave3/R4/card.md#L13-L13)

~~~~text
| **P1 · ACCEPT 正向及有条件逆向** | 真实 \(f_q(A)=0\) 强制至少一个完整 parity class 被普通 fibres 覆盖。取 \(T=\{p>3:p\equiv3\bmod4,\ p^2\mid q\}\)，每个 target 固定为 \(A\bmod p\)。选择在 3 处整条安全的 \(\beta\)-parity，再选在 2 处有正支撑的 class。若有共同 ACP avoider，其奇数周期数据可与 \(2\)-primary 好相位经 CRT 拼成**同一对指数**，从而 \(f_q(A)>0\)。故 \((N)\Rightarrow\mathrm{LP}\) 无需 H1/H2。反向已证条件要求**同一组 targets 覆盖同一 \(\alpha\)-parity 的两个 classes**；模 4 选行并逐 prime 选坏 lift，得到 pretend zero。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L56–57](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L56-L57)

~~~~text
> **ACP_c(T, z)。** 给定 parity class `c`、有限集 `T`（distinct inert primes `> 3`）和 residues `z_p ∈ F_p`。令 `N3 = lcm h3(p)`，`N5 = lcm h5(p)`。问：`⋃_{p∈T} π_p^{-1}(F_p^c(z_p)) = Z/N3 × Z/N5`？
> **(N)** ⟺ 对所有 `c, T, z` 答案为否。任何 zero 都给出某个 `c` 的 yes-instance（P1 + L1）。
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L54–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L54-L54)

~~~~text
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

等价。NoCover 量化全部有限惰性素数集、parity 与 targets。LP 量化全部正 q 和 ZMod q。无 H1/H2 或数值假设。

实例见 `AC.Small.panelQ`、`AC.Small.composeQ`。

## F7 · `AC.Local.tail_implies_LP`

[`A303656lean/P1.lean` L49](A303656lean/P1.lean#L49)

```lean
theorem tail_implies_LP (old : OldCertificate) (tail : TailCondition) : LP
```

```text
AC.Local.tail_implies_LP : AC.OldCertificate → AC.TailCondition → AC.Local.LP
```

[`analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md` L393–418](../../../analysis/wave4/rounds/R01/S1-A-D-CRIT/report.md#L393-L418)

~~~~text
## 10. 控制未截断部分时可省去旧新 pair

**PROVED（同一 distorted measure 上的分组）**　把每轮的素数分为旧集 $O$ 与新集 $V$。令 $\alpha_{O,k},\alpha_{V,k}$ 分别为两子族在同一个低位状态上的覆盖比例。全轮的比例最多为两者之和。无论哪些低位 targets 已经揭示，(4) 和 (5) 都分别给出 $\mathbb E_{P_{k-1}}\alpha_{O,k}^2\le\Phi_{O,k}$、$\mathbb E_{P_{k-1}}\alpha_{V,k}^2\le\Phi_{V,k}$；两者均在**全体新旧先前 targets 共同决定的** $P_{k-1}$ 下成立。把每个子族自身的 (5) 或 (9) 的已认证上界除以 $4\delta_k(1-\delta_k)$ 后求和，记作 $B_O,B_V$。先逐轮对交叉项使用 Cauchy–Schwarz，再对轮索引使用同一不等式，得
$$
\sum_k\frac{\mathbb E_{P_{k-1}}\alpha_k^2}{4\delta_k(1-\delta_k)}
\le (\sqrt{B_O}+\sqrt{B_V})^2 .
\tag{12}
$$
例如 C 的有限旧集按 §9.1 有 $B_O<0.64$。若能对只含 $p>10^7$ 的每个有限新集在同一 schedule 下证明 $B_V<0.04$，则右边 $<(0.8+0.2)^2=1$。该接口不需要估计旧新 pair。新集条件本身尚未证明。

**PROVED（保留旧轮的最大覆盖比例）**　考虑同一案件的更精细输入。对旧集一轮令
$$
A_k=\min\left(1,\sum_{p\in O\cap R_k}\min(1/L_p,m_pn_p\bar w_p)\right).
$$
(1) 及完整环面上 fibre 总点数的上界保证 $0\le\alpha_{O,k}\le A_k$。若旧集单独运行，$A_k\le\delta_k$ 的轮可在 (2) 中精确记零。更一般地，若有全轮的点态覆盖上界 $A_k$，核表给出每个子点的密度至多 $1/(1-\min(A_k,\delta_k))$，可在 (4) 中逐坐标替换原有因子。这个更细的因子随所控制的素数族改变。下述扩集证书始终使用与新 targets 无关的原始 $I$。加入未列举素数后，仍要处理该轮的新坏集。正确的联合估计可由
$$
(x+y-\delta)_+\le(x-\lambda\delta)_+
                  +(y-(1-\lambda)\delta)_+,\qquad 0<\lambda<1
\tag{13}
$$
得到。把新集的正部用二次包络处理。若 $K_O(\lambda)$ 是各轮 $\mathbb E_{P_{k-1}}[(\alpha_{O,k}-\lambda\delta_k)_+]/(1-\delta_k)$ 的**对任何先前新旧 targets 均有效**的总上界，则
$$
\sum_kP_k(B_k)\le K_O(\lambda)+\frac{B_V}{1-\lambda}.
\tag{14}
$$
这是对坏集质量的界；原先 $\Phi$ 的数值本身无需满足 (14)。
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L41–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L41-L54)

~~~~text
**T 全程取 $\bar w_p=1/H_p$**。令
$$
 C_{pq}=\min\left\{D\bar w_p\bar w_q,\ \frac{\bar w_p}{H_{q|d}},\ \frac{\bar w_q}{H_{p|d}}\right\},
$$
$$
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

[`analysis/wave3/R4/card.md` L13–13](../../../analysis/wave3/R4/card.md#L13-L13)

~~~~text
| **P1 · ACCEPT 正向及有条件逆向** | 真实 \(f_q(A)=0\) 强制至少一个完整 parity class 被普通 fibres 覆盖。取 \(T=\{p>3:p\equiv3\bmod4,\ p^2\mid q\}\)，每个 target 固定为 \(A\bmod p\)。选择在 3 处整条安全的 \(\beta\)-parity，再选在 2 处有正支撑的 class。若有共同 ACP avoider，其奇数周期数据可与 \(2\)-primary 好相位经 CRT 拼成**同一对指数**，从而 \(f_q(A)>0\)。故 \((N)\Rightarrow\mathrm{LP}\) 无需 H1/H2。反向已证条件要求**同一组 targets 覆盖同一 \(\alpha\)-parity 的两个 classes**；模 4 选行并逐 prime 选坏 lift，得到 pretend zero。 |
~~~~

与两步合成的条件推论等价。F5 与 P1 的直接合成。大截断的 OldCertificate 与 TailCondition 均为显式前提，前者取统一覆盖所有相关完整历史的版本。

实例见 `AC.Small.restricted_tail`、`AC.Small.composeQ`。

## F7 · `AC.IntCRT.unique_class`

[`A303656lean/SquareCRT.lean` L58](A303656lean/SquareCRT.lean#L58)

```lean
theorem unique_class (V : Panel) (z : Lifts) :
    ∃! c : ZMod (modulus V), ∀ n : ℤ, (n : ZMod (modulus V)) = c ↔
      ∀ p ∈ V, (n : ZMod (p.val^2)) = z p
```

```text
AC.IntCRT.unique_class : ∀ (V : AC.Panel) (z : AC.IntCRT.Lifts), ∃! c, ∀ (n : ℤ), ↑n = c ↔ ∀ p ∈ V, ↑n = z p
```

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

对该步骤的加强。给出唯一剩余类，覆盖每个整数代表，含负整数。模数是面板中 p² 的乘积，crtRep 是小于模数的非负代表。不同性由有限集和 IP 的值相同即相等保证。

实例见 `AC.Small.crt_numbers`。

## F7 · `AC.IntCRT.obstruction_iff`

[`A303656lean/IntegerCRT.lean` L25](A303656lean/IntegerCRT.lean#L25)

```lean
theorem obstruction_iff (p : IP) (z : Lifts) {n : ℤ}
    (hn : (n : ZMod (p.val^2)) = z p) (x y : ℕ) :
    obstructs p z x y ↔ Exact p.val 1 (residual n x y)
```

```text
AC.IntCRT.obstruction_iff : ∀ (p : AC.IP) (z : AC.IntCRT.Lifts) {n : ℤ},
  ↑n = z p → ∀ (x y : ℕ), AC.IntCRT.obstructs p z x y ↔ AC.Local.Exact (↑p) 1 (AC.IntCRT.residual n x y)
```

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

与对应步骤等价。精确赋值 1 对模 p² 代表元的选择不变。使用有符号整数残差及原始幂，不用 eventual powers。

实例见 `AC.Small.crt_numbers`、`AC.Small.integer_pair_at_7604`。

## F7 · `AC.IntCRT.integer_point`

[`A303656lean/IntegerCRT.lean` L37](A303656lean/IntegerCRT.lean#L37)

```lean
theorem integer_point {V : Panel} {z : Lifts} {n : ℤ}
    (hn : (n : ZMod (modulus V)) = crtRep V z) {x y : ℕ}
    (ho : ∃ p ∈ V, obstructs p z x y) :
    ∀ a b : ℤ, n ≠ a^2 + b^2 + 3^x + 5^y
```

```text
@AC.IntCRT.integer_point : ∀ {V : AC.Panel} {z : AC.IntCRT.Lifts} {n : ℤ},
  ↑n = ↑(AC.IntCRT.crtRep V z) →
    ∀ {x y : ℕ}, (∃ p ∈ V, AC.IntCRT.obstructs p z x y) → ∀ (a b : ℤ), n ≠ a ^ 2 + b ^ 2 + 3 ^ x + 5 ^ y
```

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

逐对指数的更强结论。允许有符号的 n、a、b，任一惰性素数已有精确赋值 1 即可。直接由两平方和不可能有奇赋值一并处理所有残差符号。

实例见 `AC.Small.integer_pair_at_7604`。

## F7 · `AC.IntCRT.integer_CRT_for`

[`A303656lean/IntegerCRT.lean` L48](A303656lean/IntegerCRT.lean#L48)

```lean
theorem integer_CRT_for (V : Panel) (z : Lifts) (S : ℕ → ℕ → Prop)
    (ho : ∀ x y, S x y → ∃ p ∈ V, obstructs p z x y) :
    ∃ r : ℕ, r < modulus V ∧ (∀ p ∈ V, (r : ZMod (p.val^2)) = z p) ∧
      ∀ n : ℤ, (n : ZMod (modulus V)) = r → ∀ x y : ℕ, S x y →
        ∀ a b : ℤ, n ≠ a^2 + b^2 + 3^x + 5^y
```

```text
AC.IntCRT.integer_CRT_for : ∀ (V : AC.Panel) (z : AC.IntCRT.Lifts) (S : ℕ → ℕ → Prop),
  (∀ (x y : ℕ), S x y → ∃ p ∈ V, AC.IntCRT.obstructs p z x y) →
    ∃ r < AC.IntCRT.modulus V,
      (∀ p ∈ V, ↑r = z p) ∧ ∀ (n : ℤ), ↑n = ↑r → ∀ (x y : ℕ), S x y → ∀ (a b : ℤ), n ≠ a ^ 2 + b ^ 2 + 3 ^ x + 5 ^ y
```

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

原推论的参数化加强。任意指数对集合 S 上的假设可推出整条剩余类上这些指数对均不可能表示。取 S 恒真即得全部非负指数的版本。

实例见 `AC.Small.integer_pairs`、`AC.Small.two_obstructions`。

## F7 · `AC.IntCRT.integer_CRT`

[`A303656lean/IntegerCRT.lean` L56](A303656lean/IntegerCRT.lean#L56)

```lean
theorem integer_CRT (V : Panel) (z : Lifts)
    (ho : ∀ x y : ℕ, ∃ p ∈ V, obstructs p z x y) :
    ∀ n : ℕ, 1 < n → n ≡ crtRep V z [MOD modulus V] → exceptional n
```

```text
AC.IntCRT.integer_CRT : ∀ (V : AC.Panel) (z : AC.IntCRT.Lifts),
  (∀ (x y : ℕ), ∃ p ∈ V, AC.IntCRT.obstructs p z x y) →
    ∀ (n : ℕ), 1 < n → n ≡ AC.IntCRT.crtRep V z [MOD AC.IntCRT.modulus V] → AC.IntCRT.exceptional n
```

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L26–30](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L26-L30)

~~~~text
**Conjecture (Z.-W. Sun, OEIS A303656).** Every integer `n > 1` can be written
as `a² + b² + 3^c + 5^d` with `a, b, c, d ≥ 0`.

Let `R(n) = #{(c,d) : n − 3^c − 5^d ≥ 0 is a sum of two squares}` and
`E = {n > 1 : R(n) = 0}`.
~~~~

更强。保留对每个非负指数对的全称假设，joint-nonregular 不是从赋值 1 推出整数反例所必需的条件。结论与 Sun 表示的否定相同。

实例见 `AC.Small.crt_numbers`、`AC.Small.integer_pairs`、`AC.Small.two_obstructions`。

## F7 · `AC.IntCRT.genuine_integer_CRT`

[`A303656lean/IntegerCRT.lean` L67](A303656lean/IntegerCRT.lean#L67)

```lean
theorem genuine_integer_CRT (V : Panel) (z : Lifts)
    (_hg : ∀ p ∈ V, 5 < p.val ∧ jointNR p)
    (ho : ∀ x y : ℕ, ∃ p ∈ V, Exact p.val 1 (residual (z p).val x y)) :
    ∀ n : ℕ, 1 < n → n ≡ crtRep V z [MOD ∏ p ∈ V, p.val^2] →
      ¬ ∃ a b x y : ℕ, n = a^2 + b^2 + 3^x + 5^y
```

```text
AC.IntCRT.genuine_integer_CRT : ∀ (V : AC.Panel) (z : AC.IntCRT.Lifts),
  (∀ p ∈ V, 5 < ↑p ∧ AC.IntCRT.jointNR p) →
    (∀ (x y : ℕ), ∃ p ∈ V, AC.Local.Exact (↑p) 1 (AC.IntCRT.residual (↑(z p).val) x y)) →
      ∀ (n : ℕ), 1 < n → n ≡ AC.IntCRT.crtRep V z [MOD ∏ p ∈ V, ↑p ^ 2] → ¬∃ a b x y, n = a ^ 2 + b ^ 2 + 3 ^ x + 5 ^ y
```

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L26–30](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L26-L30)

~~~~text
**Conjecture (Z.-W. Sun, OEIS A303656).** Every integer `n > 1` can be written
as `a² + b² + 3^c + 5^d` with `a, b, c, d ≥ 0`.

Let `R(n) = #{(c,d) : n − 3^c − 5^d ≥ 0 is a sum of two squares}` and
`E = {n > 1 : R(n) = 0}`.
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L56–56](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L56-L56)

~~~~text
| Fact | A joint-nonregular prime satisfies `3^{p−1} ≡ 5^{p−1} ≡ 1 (mod p²)`. Only two base-3 Wieferich primes (11 and 1006003) are known below `9.7·10¹⁴`, and neither is base-5 Wieferich, so no joint-nonregular prime is known | Verified for the named primes |
~~~~

与 R4 整数 CRT 推论等价。作为 integer_CRT 的特例，显式保留 genuine joint-nonregular 条件，即模 p² 两个 (p−1) 次幂都等于 1。前一加强版显示此条件在已有全称赋值假设后无需调用。

实例见 `AC.Small.crt_numbers`、`AC.Small.integer_pairs`。

## F7 · `AC.IntCRT.raise_congr`

[`A303656lean/SharedLift.lean` L20](A303656lean/SharedLift.lean#L20)

```lean
theorem raise_congr {a b : ℤ} (h : (a : ZMod p.val) = b) :
    (a : ZMod (p.val^2))^p.val = (b : ZMod (p.val^2))^p.val
```

```text
AC.IntCRT.raise_congr : ∀ (p : AC.IP) {a b : ℤ}, ↑a = ↑b → ↑a ^ ↑p = ↑b ^ ↑p
```

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L42–43](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L42-L43)

~~~~text
(c) 因此 `p` 处的 bad set 总是包含在 `F_p(a mod p)` 中；并且对每个 `z` 存在 lift `a ≡ z (mod p)`（mod `p²`），使整个 fibre 都是 bad（取 `k = 2`）。
*证明。* fibre 中至多 `ord_p 3 ≤ p − 1` 个 tame classes，每个 class 的 `τ mod p²` 只排除 `z` 的一个 lift，而 lift 共 `p` 个（pigeonhole）。∎
~~~~

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

只给出对应的模平方步骤。模 p 相等的整数的 p 次幂模 p² 相等，精度恰用到二阶整除性。作为构造 τ mod p² 的基础引理。

实例见 `AC.Small.tame_panel`、`AC.Small.scaled_equivalence`。

## F7 · `AC.IntCRT.tame_nat`

[`A303656lean/SharedLift.lean` L32](A303656lean/SharedLift.lean#L32)

```lean
theorem tame_nat (n : ℕ) :
    tame p n = (n : ZMod (p.val^2))^p.val
```

```text
AC.IntCRT.tame_nat : ∀ (p : AC.IP) (n : ℕ), AC.IntCRT.tame p ↑n = ↑n ^ ↑p
```

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L42–43](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L42-L43)

~~~~text
(c) 因此 `p` 处的 bad set 总是包含在 `F_p(a mod p)` 中；并且对每个 `z` 存在 lift `a ≡ z (mod p)`（mod `p²`），使整个 fibre 都是 bad（取 `k = 2`）。
*证明。* fibre 中至多 `ord_p 3 ≤ p − 1` 个 tame classes，每个 class 的 `τ mod p²` 只排除 `z` 的一个 lift，而 lift 共 `p` 个（pigeonhole）。∎
~~~~

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

只给出对应的模平方步骤。有限精度版本。任意自然数代表的 p 次幂均给出同一个模 p² 的 tame lift。无需 p-adic 极限。

实例见 `AC.Small.tame_panel`、`AC.Small.scaled_equivalence`。

## F7 · `AC.IntCRT.lift_counts`

[`A303656lean/SharedLift.lean` L44](A303656lean/SharedLift.lean#L44)

```lean
theorem lift_counts (z : ZMod p.val) :
    (forbidden p z).card ≤ p.val - 1 ∧ (options p z).card = p.val
```

```text
AC.IntCRT.lift_counts : ∀ (p : AC.IP) (z : ZMod ↑p),
  (AC.IntCRT.forbidden p z).card ≤ ↑p - 1 ∧ (AC.IntCRT.options p z).card = ↑p
```

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L42–43](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L42-L43)

~~~~text
(c) 因此 `p` 处的 bad set 总是包含在 `F_p(a mod p)` 中；并且对每个 `z` 存在 lift `a ≡ z (mod p)`（mod `p²`），使整个 fibre 都是 bad（取 `k = 2`）。
*证明。* fibre 中至多 `ord_p 3 ≤ p − 1` 个 tame classes，每个 class 的 `τ mod p²` 只排除 `z` 的一个 lift，而 lift 共 `p` 个（pigeonhole）。∎
~~~~

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

对该步骤的加强。原文按 tame classes 计数。这里直接把全部候选坏值包含在非零第一坐标 a 映出的 tame(a)+tame(z−a) 内。得到至多 p−1 个排除值，模 p 的每个剩余类恰有 p 个 lift。

实例见 `AC.Small.tame_panel`、`AC.Small.scaled_equivalence`。

## F7 · `AC.IntCRT.spare`

[`A303656lean/SharedLift.lean` L54](A303656lean/SharedLift.lean#L54)

```lean
theorem spare (z : ZMod p.val) :
    ∃ r : ZMod (p.val^2), (r.val : ZMod p.val) = z ∧
      ∀ a : ZMod p.val, a ≠ 0 → r ≠ tame p a + tame p (z-a)
```

```text
AC.IntCRT.spare : ∀ (p : AC.IP) (z : ZMod ↑p),
  ∃ r, ↑r.val = z ∧ ∀ (a : ZMod ↑p), a ≠ 0 → r ≠ AC.IntCRT.tame p a + AC.IntCRT.tame p (z - a)
```

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L42–43](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L42-L43)

~~~~text
(c) 因此 `p` 处的 bad set 总是包含在 `F_p(a mod p)` 中；并且对每个 `z` 存在 lift `a ≡ z (mod p)`（mod `p²`），使整个 fibre 都是 bad（取 `k = 2`）。
*证明。* fibre 中至多 `ord_p 3 ≤ p − 1` 个 tame classes，每个 class 的 `τ mod p²` 只排除 `z` 的一个 lift，而 lift 共 `p` 个（pigeonhole）。∎
~~~~

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

更强的有限抽屉结论。一次选择一个 r 避开全部非零 a 的 tame 和，故兼顾所有 parity。还没有使用 jointNR。

实例见 `AC.Small.tame_panel`、`AC.Small.scaled_equivalence`。

## F7 · `AC.IntCRT.exact_iff`

[`A303656lean/SharedLift.lean` L63](A303656lean/SharedLift.lean#L63)

```lean
theorem exact_iff (r : ZMod (p.val^2)) (x y : ℕ) :
    Exact p.val 1 (residual r.val x y) ↔
      (3:ZMod p.val)^x + 5^y = r.val ∧ (3:ZMod (p.val^2))^x + 5^y ≠ r
```

```text
AC.IntCRT.exact_iff : ∀ (p : AC.IP) (r : ZMod (↑p ^ 2)) (x y : ℕ),
  AC.Local.Exact (↑p) 1 (AC.IntCRT.residual (↑r.val) x y) ↔ 3 ^ x + 5 ^ y = ↑r.val ∧ 3 ^ x + 5 ^ y ≠ r
```

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L42–43](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L42-L43)

~~~~text
(c) 因此 `p` 处的 bad set 总是包含在 `F_p(a mod p)` 中；并且对每个 `z` 存在 lift `a ≡ z (mod p)`（mod `p²`），使整个 fibre 都是 bad（取 `k = 2`）。
*证明。* fibre 中至多 `ord_p 3 ≤ p − 1` 个 tame classes，每个 class 的 `τ mod p²` 只排除 `z` 的一个 lift，而 lift 共 `p` 个（pigeonhole）。∎
~~~~

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

等价。整数差恰有一次 p 因子当且仅当模 p 命中且模 p² 未命中，含零和负差。

实例见 `AC.Small.tame_panel`、`AC.Small.scaled_equivalence`。

## F7 · `AC.IntCRT.tame_test`

[`A303656lean/SharedLift.lean` L73](A303656lean/SharedLift.lean#L73)

```lean
theorem tame_test {z : ZMod p.val} {r : ZMod (p.val^2)} (hr : (r.val : ZMod p.val) = z)
    (ha : ∀ a : ZMod p.val, a ≠ 0 → r ≠ tame p a + tame p (z-a)) (x y : ℕ) :
    Exact p.val 1 (residual r.val (p.val*x) (p.val*y)) ↔ (3:ZMod p.val)^x + 5^y = z
```

```text
AC.IntCRT.tame_test : ∀ (p : AC.IP) {z : ZMod ↑p} {r : ZMod (↑p ^ 2)},
  ↑r.val = z →
    (∀ (a : ZMod ↑p), a ≠ 0 → r ≠ AC.IntCRT.tame p a + AC.IntCRT.tame p (z - a)) →
      ∀ (x y : ℕ), AC.Local.Exact (↑p) 1 (AC.IntCRT.residual (↑r.val) (↑p * x) (↑p * y)) ↔ 3 ^ x + 5 ^ y = z
```

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L42–43](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L42-L43)

~~~~text
(c) 因此 `p` 处的 bad set 总是包含在 `F_p(a mod p)` 中；并且对每个 `z` 存在 lift `a ≡ z (mod p)`（mod `p²`），使整个 fibre 都是 bad（取 `k = 2`）。
*证明。* fibre 中至多 `ord_p 3 ≤ p − 1` 个 tame classes，每个 class 的 `τ mod p²` 只排除 `z` 的一个 lift，而 lift 共 `p` 个（pigeonhole）。∎
~~~~

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

先限于指定的指数，弱于 genuine 情形下的全指数结论。有限的充分条件。给定一个未排除的输出 lift，指数取 p 的倍数时可在任意惰性素数上用整个普通 fibre 精确判定赋值 1。

实例见 `AC.Small.tame_panel`、`AC.Small.scaled_equivalence`。

## F7 · `AC.IntCRT.tame_lift`

[`A303656lean/SharedLift.lean` L86](A303656lean/SharedLift.lean#L86)

```lean
theorem tame_lift (z : ZMod p.val) :
    ∃ r : ZMod (p.val^2), (r.val : ZMod p.val) = z ∧ ∀ x y : ℕ,
      Exact p.val 1 (residual r.val (p.val*x) (p.val*y)) ↔ (3:ZMod p.val)^x + 5^y = z
```

```text
AC.IntCRT.tame_lift : ∀ (p : AC.IP) (z : ZMod ↑p),
  ∃ r,
    ↑r.val = z ∧ ∀ (x y : ℕ), AC.Local.Exact (↑p) 1 (AC.IntCRT.residual (↑r.val) (↑p * x) (↑p * y)) ↔ 3 ^ x + 5 ^ y = z
```

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L42–43](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L42-L43)

~~~~text
(c) 因此 `p` 处的 bad set 总是包含在 `F_p(a mod p)` 中；并且对每个 `z` 存在 lift `a ≡ z (mod p)`（mod `p²`），使整个 fibre 都是 bad（取 `k = 2`）。
*证明。* fibre 中至多 `ord_p 3 ≤ p − 1` 个 tame classes，每个 class 的 `τ mod p²` 只排除 `z` 的一个 lift，而 lift 共 `p` 个（pigeonhole）。∎
~~~~

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

先限于指定的指数，弱于 genuine 情形下的全指数结论。固定模 p²，把原文 tame 和写成 3^(px)+5^(py)，对全部惰性素数和目标选出一个共用 lift。

实例见 `AC.Small.tame_panel`、`AC.Small.scaled_equivalence`。

## F7 · `AC.IntCRT.scale_test`

[`A303656lean/SharedLift.lean` L92](A303656lean/SharedLift.lean#L92)

```lean
theorem scale_test {z : ZMod p.val} {r : ZMod (p.val^2)} (hr : (r.val : ZMod p.val) = z)
    (ha : ∀ a : ZMod p.val, a ≠ 0 → r ≠ tame p a + tame p (z-a)) {e : ℕ}
    (h₃ : (3:ZMod (p.val^2))^e = 3^p.val) (h₅ : (5:ZMod (p.val^2))^e = 5^p.val)
    (x y : ℕ) :
    Exact p.val 1 (residual r.val (e*x) (e*y)) ↔ (3:ZMod p.val)^x + 5^y = z
```

```text
AC.IntCRT.scale_test : ∀ (p : AC.IP) {z : ZMod ↑p} {r : ZMod (↑p ^ 2)},
  ↑r.val = z →
    (∀ (a : ZMod ↑p), a ≠ 0 → r ≠ AC.IntCRT.tame p a + AC.IntCRT.tame p (z - a)) →
      ∀ {e : ℕ},
        3 ^ e = 3 ^ ↑p →
          5 ^ e = 5 ^ ↑p →
            ∀ (x y : ℕ), AC.Local.Exact (↑p) 1 (AC.IntCRT.residual (↑r.val) (e * x) (e * y)) ↔ 3 ^ x + 5 ^ y = z
```

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L42–43](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L42-L43)

~~~~text
(c) 因此 `p` 处的 bad set 总是包含在 `F_p(a mod p)` 中；并且对每个 `z` 存在 lift `a ≡ z (mod p)`（mod `p²`），使整个 fibre 都是 bad（取 `k = 2`）。
*证明。* fibre 中至多 `ord_p 3 ≤ p − 1` 个 tame classes，每个 class 的 `τ mod p²` 只排除 `z` 的一个 lift，而 lift 共 `p` 个（pigeonhole）。∎
~~~~

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

先限于指定的指数，弱于 genuine 情形下的全指数结论。实例的验证引理。若两个 e 次幂模 p² 均等于各自 p 次幂，指数同时扩大为 e 倍时保留同一判据。该有限计算只检验 tame 步骤。

实例见 `AC.Small.tame_panel`、`AC.Small.scaled_equivalence`。

## F7 · `AC.IntCRT.L1_lift`

[`A303656lean/SharedLift.lean` L106](A303656lean/SharedLift.lean#L106)

```lean
theorem L1_lift (hp : jointNR p) (z : ZMod p.val) :
    ∃ r : ZMod (p.val^2), (r.val : ZMod p.val) = z ∧ ∀ x y : ℕ,
      Exact p.val 1 (residual r.val x y) ↔ (3:ZMod p.val)^x + 5^y = z
```

```text
AC.IntCRT.L1_lift : ∀ (p : AC.IP),
  AC.IntCRT.jointNR p →
    ∀ (z : ZMod ↑p),
      ∃ r, ↑r.val = z ∧ ∀ (x y : ℕ), AC.Local.Exact (↑p) 1 (AC.IntCRT.residual (↑r.val) x y) ↔ 3 ^ x + 5 ^ y = z
```

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L42–43](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L42-L43)

~~~~text
(c) 因此 `p` 处的 bad set 总是包含在 `F_p(a mod p)` 中；并且对每个 `z` 存在 lift `a ≡ z (mod p)`（mod `p²`），使整个 fibre 都是 bad（取 `k = 2`）。
*证明。* fibre 中至多 `ord_p 3 ≤ p − 1` 个 tame classes，每个 class 的 `τ mod p²` 只排除 `z` 的一个 lift，而 lift 共 `p` 个（pigeonhole）。∎
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L56–57](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L56-L57)

~~~~text
> **ACP_c(T, z)。** 给定 parity class `c`、有限集 `T`（distinct inert primes `> 3`）和 residues `z_p ∈ F_p`。令 `N3 = lcm h3(p)`，`N5 = lcm h5(p)`。问：`⋃_{p∈T} π_p^{-1}(F_p^c(z_p)) = Z/N3 × Z/N5`？
> **(N)** ⟺ 对所有 `c, T, z` 答案为否。任何 zero 都给出某个 `c` 的 yes-instance（P1 + L1）。
~~~~

等价于 R4 修正版 L1 在 genuine 素数上的共同 lift 结论。使用两条 p−1 次幂模 p² 为 1，从而去掉指数中的 p 倍数。此处只论赋值 1，不主张高精度的一般 converse。

实例见 `AC.Small.tame_panel`、`AC.Small.scaled_equivalence`、`AC.Small.tame_CRT`。

## F7 · `AC.IntCRT.all_parities`

[`A303656lean/LiftPanel.lean` L15](A303656lean/LiftPanel.lean#L15)

```lean
theorem all_parities {V : Panel} (h : ∀ p ∈ V, jointNR p) (z : Targets) :
    ∃ r : Lifts, ∀ p ∈ V, ((r p).val : ZMod p.val) = z p ∧ ∀ c : Parity, ∀ a b : ℕ,
      obstructs p r (c.1.val + 2*a) (c.2.val + 2*b) ↔ value p.val c a b = z p
```

```text
@AC.IntCRT.all_parities : ∀ {V : AC.Panel},
  (∀ p ∈ V, AC.IntCRT.jointNR p) →
    ∀ (z : AC.Targets),
      ∃ r,
        ∀ p ∈ V,
          ↑(r p).val = z p ∧
            ∀ (c : AC.Parity) (a b : ℕ),
              AC.IntCRT.obstructs p r (↑c.1 + 2 * a) (↑c.2 + 2 * b) ↔ AC.value (↑p) c a b = z p
```

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L42–43](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L42-L43)

~~~~text
(c) 因此 `p` 处的 bad set 总是包含在 `F_p(a mod p)` 中；并且对每个 `z` 存在 lift `a ≡ z (mod p)`（mod `p²`），使整个 fibre 都是 bad（取 `k = 2`）。
*证明。* fibre 中至多 `ord_p 3 ≤ p − 1` 个 tame classes，每个 class 的 `τ mod p²` 只排除 `z` 的一个 lift，而 lift 共 `p` 个（pigeonhole）。∎
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L56–57](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L56-L57)

~~~~text
> **ACP_c(T, z)。** 给定 parity class `c`、有限集 `T`（distinct inert primes `> 3`）和 residues `z_p ∈ F_p`。令 `N3 = lcm h3(p)`，`N5 = lcm h5(p)`。问：`⋃_{p∈T} π_p^{-1}(F_p^c(z_p)) = Z/N3 × Z/N5`？
> **(N)** ⟺ 对所有 `c, T, z` 答案为否。任何 zero 都给出某个 `c` 的 yes-instance（P1 + L1）。
~~~~

与对应步骤等价。L1(c) 的有限面板版本。先对每个 p、固定输出 z_p 选 r_p，然后才量化四个 classes 和全部非负半指数。每个素数只用一个 lift。

实例见 `AC.Small.tame_panel`、`AC.Small.scaled_equivalence`、`AC.Small.tame_CRT`。

## F7 · `AC.IntCRT.cover_iff`

[`A303656lean/LiftPanel.lean` L30](A303656lean/LiftPanel.lean#L30)

```lean
theorem cover_iff {V : Panel} {z : Targets} {r : Lifts} {e : ℕ}
    (hl : ∀ p ∈ V, ∀ c : Parity, ∀ a b : ℕ,
      obstructs p r (e*(c.1.val + 2*a)) (e*(c.2.val + 2*b)) ↔ value p.val c a b = z p) :
    (∀ x y : ℕ, ∃ p ∈ V, obstructs p r (e*x) (e*y)) ↔ (∀ c, ¬ Avoids c V z)
```

```text
@AC.IntCRT.cover_iff : ∀ {V : AC.Panel} {z : AC.Targets} {r : AC.IntCRT.Lifts} {e : ℕ},
  (∀ p ∈ V,
      ∀ (c : AC.Parity) (a b : ℕ),
        AC.IntCRT.obstructs p r (e * (↑c.1 + 2 * a)) (e * (↑c.2 + 2 * b)) ↔ AC.value (↑p) c a b = z p) →
    ((∀ (x y : ℕ), ∃ p ∈ V, AC.IntCRT.obstructs p r (e * x) (e * y)) ↔ ∀ (c : AC.Parity), ¬AC.Avoids c V z)
```

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L42–43](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L42-L43)

~~~~text
(c) 因此 `p` 处的 bad set 总是包含在 `F_p(a mod p)` 中；并且对每个 `z` 存在 lift `a ≡ z (mod p)`（mod `p²`），使整个 fibre 都是 bad（取 `k = 2`）。
*证明。* fibre 中至多 `ord_p 3 ≤ p − 1` 个 tame classes，每个 class 的 `τ mod p²` 只排除 `z` 的一个 lift，而 lift 共 `p` 个（pigeonhole）。∎
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L56–57](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L56-L57)

~~~~text
> **ACP_c(T, z)。** 给定 parity class `c`、有限集 `T`（distinct inert primes `> 3`）和 residues `z_p ∈ F_p`。令 `N3 = lcm h3(p)`，`N5 = lcm h5(p)`。问：`⋃_{p∈T} π_p^{-1}(F_p^c(z_p)) = Z/N3 × Z/N5`？
> **(N)** ⟺ 对所有 `c, T, z` 答案为否。任何 zero 都给出某个 `c` 的 yes-instance（P1 + L1）。
~~~~

等价的量词整理。给定各点的 fibre 与赋值 1 对应关系，全体非负整数指数对的覆盖等价于同一组 targets 覆盖四种 parity。一般系数 e 用来检验有限实例，原文取 e=1。

实例见 `AC.Small.tame_panel`、`AC.Small.scaled_equivalence`、`AC.Small.tame_CRT`。

## F7 · `AC.IntCRT.CRT_from_all_classes`

[`A303656lean/LiftPanel.lean` L48](A303656lean/LiftPanel.lean#L48)

```lean
theorem CRT_from_all_classes (V : Panel) (z : Targets) (h : ∀ p ∈ V, jointNR p)
    (hc : ∀ c, ¬ Avoids c V z) :
    ∃ r : Lifts, (∀ p ∈ V, ((r p).val : ZMod p.val) = z p) ∧
      ∀ n : ℕ, 1 < n → n ≡ crtRep V r [MOD modulus V] → exceptional n
```

```text
AC.IntCRT.CRT_from_all_classes : ∀ (V : AC.Panel) (z : AC.Targets),
  (∀ p ∈ V, AC.IntCRT.jointNR p) →
    (∀ (c : AC.Parity), ¬AC.Avoids c V z) →
      ∃ r,
        (∀ p ∈ V, ↑(r p).val = z p) ∧
          ∀ (n : ℕ), 1 < n → n ≡ AC.IntCRT.crtRep V r [MOD AC.IntCRT.modulus V] → AC.IntCRT.exceptional n
```

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L42–43](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L42-L43)

~~~~text
(c) 因此 `p` 处的 bad set 总是包含在 `F_p(a mod p)` 中；并且对每个 `z` 存在 lift `a ≡ z (mod p)`（mod `p²`），使整个 fibre 都是 bad（取 `k = 2`）。
*证明。* fibre 中至多 `ord_p 3 ≤ p − 1` 个 tame classes，每个 class 的 `τ mod p²` 只排除 `z` 的一个 lift，而 lift 共 `p` 个（pigeonhole）。∎
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L56–57](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L56-L57)

~~~~text
> **ACP_c(T, z)。** 给定 parity class `c`、有限集 `T`（distinct inert primes `> 3`）和 residues `z_p ∈ F_p`。令 `N3 = lcm h3(p)`，`N5 = lcm h5(p)`。问：`⋃_{p∈T} π_p^{-1}(F_p^c(z_p)) = Z/N3 × Z/N5`？
> **(N)** ⟺ 对所有 `c, T, z` 答案为否。任何 zero 都给出某个 `c` 的 yes-instance（P1 + L1）。
~~~~

与两步合成的条件推论等价。R4 L1(c) 和整数 CRT 两条结论的合成。使用同一组 targets 在四个 classes 上全部覆盖以及 genuine 性质作为前提。没有主张单 class converse。

实例见 `AC.Small.tame_panel`、`AC.Small.scaled_equivalence`、`AC.Small.tame_CRT`。

## F7 · `AC.IntCRT.no_obstructions`

[`A303656lean/LiftPanel.lean` L58](A303656lean/LiftPanel.lean#L58)

```lean
theorem no_obstructions {V : Panel} (r : Lifts) {c : Parity}
    (ha : Avoids c V (fun p => ((r p).val : ZMod p.val))) :
    ∃ a b : ℕ, ∀ p ∈ V, ¬ obstructs p r (c.1.val + 2*a) (c.2.val + 2*b)
```

```text
@AC.IntCRT.no_obstructions : ∀ {V : AC.Panel} (r : AC.IntCRT.Lifts) {c : AC.Parity},
  (AC.Avoids c V fun p => ↑(r p).val) → ∃ a b, ∀ p ∈ V, ¬AC.IntCRT.obstructs p r (↑c.1 + 2 * a) (↑c.2 + 2 * b)
```

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/wave3/R4/card.md` L16–16](../../../analysis/wave3/R4/card.md#L16-L16)

~~~~text
| **整数 CRT 推论 · ACCEPT** | 有限个不同的 genuine joint-nonregular inert primes \(p>5\) 各带一个固定 \(A_p\bmod p^2\)。若对**每个**非负指数对，都有列表中某个 \(p\) 使 \(v_p(A_p-3^\alpha-5^\beta)=1\)，则 CRT 合并所得类模 \(\prod p^2\) 的每个 \(n>1\) 都是整数反例。负残差不能为两平方和，零残差与 valuation 1 冲突，正残差含奇次 inert 因子。 |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L42–43](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L42-L43)

~~~~text
(c) 因此 `p` 处的 bad set 总是包含在 `F_p(a mod p)` 中；并且对每个 `z` 存在 lift `a ≡ z (mod p)`（mod `p²`），使整个 fibre 都是 bad（取 `k = 2`）。
*证明。* fibre 中至多 `ord_p 3 ≤ p − 1` 个 tame classes，每个 class 的 `τ mod p²` 只排除 `z` 的一个 lift，而 lift 共 `p` 个（pigeonhole）。∎
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L56–57](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L56-L57)

~~~~text
> **ACP_c(T, z)。** 给定 parity class `c`、有限集 `T`（distinct inert primes `> 3`）和 residues `z_p ∈ F_p`。令 `N3 = lcm h3(p)`，`N5 = lcm h5(p)`。问：`⋃_{p∈T} π_p^{-1}(F_p^c(z_p)) = Z/N3 × Z/N5`？
> **(N)** ⟺ 对所有 `c, T, z` 答案为否。任何 zero 都给出某个 `c` 的 yes-instance（P1 + L1）。
~~~~

强于只对 genuine 素数作此判断。由赋值 1 必须命中普通 fibre 推出的逆否检查。若任一 parity 有共同避点，给定 lifts 不可能排除全部指数。无须 genuine 假设。

实例见 `AC.Small.tame_panel`、`AC.Small.scaled_equivalence`、`AC.Small.tame_CRT`。

## F7 · `AC.Local.depth_three`

[`A303656lean/R4Replay.lean` L14](A303656lean/R4Replay.lean#L14)

```lean
theorem depth_three (p : IP) {a : ℤ} (h : (p.val:ℤ)^2 ∣ a) (k : ℕ) (hk : k ≤ 3) :
    0 < beta (a : ZMod (p.val^k))
```

```text
AC.Local.depth_three : ∀ (p : AC.IP) {a : ℤ}, ↑↑p ^ 2 ∣ a → ∀ k ≤ 3, 0 < AC.Local.beta ↑a
```

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L42–45](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L42-L45)

~~~~text
(c) 因此 `p` 处的 bad set 总是包含在 `F_p(a mod p)` 中；并且对每个 `z` 存在 lift `a ≡ z (mod p)`（mod `p²`），使整个 fibre 都是 bad（取 `k = 2`）。
*证明。* fibre 中至多 `ord_p 3 ≤ p − 1` 个 tame classes，每个 class 的 `τ mod p²` 只排除 `z` 的一个 lift，而 lift 共 `p` 个（pigeonhole）。∎

**结论。** 对固定的 `(q, a)`，真正的 zero condition 严格强于 “unit-avoidance 处处失败”：`s ≡ a (mod p²)` 的 class 是 good；深度 `≥ w` 处不再 rigid，bad 部分依赖 `p`-primary 坐标。但作为**存在性**命题两者等价：bad sets ⊆ fibres（⇒），而任何 fibre covering 都能通过选 lift 变成真正的 zero（⇐）。regular prime `q` 的 bad set `{v_q(a − s) 奇且 < k}` 同样 ⊆ `F_q(a mod q)`。所以在 pretend model 里可以把所有 inert primes 都放进 `T`，搜索时用 fibre 是 exact 的。
~~~~

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/wave3/R4/card.md` L18–21](../../../analysis/wave3/R4/card.md#L18-L21)

~~~~text
**必须修订的文字与剩余缺口**

- **L1 第 45 行、L4 第 98 行。** \(s\equiv A\bmod p^2\) 保证该点在 \(k=2,3\) 有支撑；从 \(k=4\) 起，valuation 3 可以失败。L4 同陪集证明须比较到 \(T^{M-3}\)：若唯一漏点为 \(t_0\)，则 \(t_0=-(M-1)z/2\) 与 \(t_0^2=(M-1)(M-2)z^2/6\) 同时成立会迫使 \(M(M-1)(M+1)z^3/12=0\)，与 \(p\ge2M+1\) 矛盾。[L1 原文](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L34-L45) · [L4 原文](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L91-L100)
- **最危险的步骤是 README 第 38 行与 handoff 第 23 行的单 class `iff`。** 固定完整奇数目标 \(y\)，令 \(W_{ij}(y)\) 为 parity \((i,j)\) 中有共同真实 odd-prime survivor 的第二 half-exponent 标签模 \(3^h\)。自由选小素数目标时，精确条件是存在同一行 \(i\)、匹配 parity \(b\) 和中心 \(L\)，使 \(W_{i,1-b}(y)=\varnothing\)，且 \(W_{ib}(y)\subseteq\{t\ne L:v_3(t-L)\text{ 为偶数}\}\)。原生普通单 class covering 能否推出这组兼容条件，仍待独立证明或 native 反例。全局 (N)、LP、A303656 均保持开放。[#50 实际 P1](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L47-L57) · [后续条件替代，#3729 固定 head](https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/card.md#L11-L24)
~~~~

对该步骤的加强。R4 对 L1 第 45 行的精度修正。把模 p² 的命中写成 p²∣a。对任意惰性 p 和深度 k≤3 都有正支撑，含低精度。

实例见 `AC.Small.precision7`。

## F7 · `AC.Local.depth_four`

[`A303656lean/R4Replay.lean` L22](A303656lean/R4Replay.lean#L22)

```lean
theorem depth_four (p : IP) (k : ℕ) (hk : 4 ≤ k) :
    let A : ℤ := 2 + (p.val:ℤ)^3
    (A : ZMod (p.val^2)) = 3^0 + 5^0 ∧
    0 < beta ((residual A 0 0 : ℤ) : ZMod (p.val^3)) ∧
    beta ((residual A 0 0 : ℤ) : ZMod (p.val^k)) = 0
```

```text
AC.Local.depth_four : ∀ (p : AC.IP) (k : ℕ),
  4 ≤ k →
    have A := 2 + ↑↑p ^ 3;
    ↑A = 3 ^ 0 + 5 ^ 0 ∧ 0 < AC.Local.beta ↑(AC.IntCRT.residual A 0 0) ∧ AC.Local.beta ↑(AC.IntCRT.residual A 0 0) = 0
```

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L42–45](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L42-L45)

~~~~text
(c) 因此 `p` 处的 bad set 总是包含在 `F_p(a mod p)` 中；并且对每个 `z` 存在 lift `a ≡ z (mod p)`（mod `p²`），使整个 fibre 都是 bad（取 `k = 2`）。
*证明。* fibre 中至多 `ord_p 3 ≤ p − 1` 个 tame classes，每个 class 的 `τ mod p²` 只排除 `z` 的一个 lift，而 lift 共 `p` 个（pigeonhole）。∎

**结论。** 对固定的 `(q, a)`，真正的 zero condition 严格强于 “unit-avoidance 处处失败”：`s ≡ a (mod p²)` 的 class 是 good；深度 `≥ w` 处不再 rigid，bad 部分依赖 `p`-primary 坐标。但作为**存在性**命题两者等价：bad sets ⊆ fibres（⇒），而任何 fibre covering 都能通过选 lift 变成真正的 zero（⇐）。regular prime `q` 的 bad set `{v_q(a − s) 奇且 < k}` 同样 ⊆ `F_q(a mod q)`。所以在 pretend model 里可以把所有 inert primes 都放进 `T`，搜索时用 fibre 是 exact 的。
~~~~

[`analysis/wave3/R4/card.md` L9–9](../../../analysis/wave3/R4/card.md#L9-L9)

~~~~text
| **L1 · ACCEPT，修正精度措辞** | 对每个 inert \(p>3\)、每个 \(k\ge1\) 及任意目标 \(A\)，点态失败恰为 \(v_p(A-s(e)_p)\) 为奇数且严格小于 \(k\)，故坏集包含于 \(F_p^c(A\bmod p)\)。只固定该 prime 的 tame class \((a_0,b_0)\) 时，令 \(w=\min_{i=3,5}v_p(i^{p-1}-1)\)、\(\tau=\omega(3)^{a_0}+\omega(5)^{b_0}\)。整个 class 失败恰为 \(v_p(A-\tau)\) 奇且 \(<\min(k,w)\)。达到 \(k\) 或达到 \(w<k\) 时均有正支撑。genuine joint-nonregular \(p\) 的每个 \(z\bmod p\) 至多占用 \(p-1\) 个模 \(p^2\) lifts，所以存在**同一个**剩余 lift，使四个 parities 上该 fibre 内的 valuation 全为 1。 |
~~~~

[`analysis/wave3/R4/card.md` L18–21](../../../analysis/wave3/R4/card.md#L18-L21)

~~~~text
**必须修订的文字与剩余缺口**

- **L1 第 45 行、L4 第 98 行。** \(s\equiv A\bmod p^2\) 保证该点在 \(k=2,3\) 有支撑；从 \(k=4\) 起，valuation 3 可以失败。L4 同陪集证明须比较到 \(T^{M-3}\)：若唯一漏点为 \(t_0\)，则 \(t_0=-(M-1)z/2\) 与 \(t_0^2=(M-1)(M-2)z^2/6\) 同时成立会迫使 \(M(M-1)(M+1)z^3/12=0\)，与 \(p\ge2M+1\) 矛盾。[L1 原文](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L34-L45) · [L4 原文](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L91-L100)
- **最危险的步骤是 README 第 38 行与 handoff 第 23 行的单 class `iff`。** 固定完整奇数目标 \(y\)，令 \(W_{ij}(y)\) 为 parity \((i,j)\) 中有共同真实 odd-prime survivor 的第二 half-exponent 标签模 \(3^h\)。自由选小素数目标时，精确条件是存在同一行 \(i\)、匹配 parity \(b\) 和中心 \(L\)，使 \(W_{i,1-b}(y)=\varnothing\)，且 \(W_{ib}(y)\subseteq\{t\ne L:v_3(t-L)\text{ 为偶数}\}\)。原生普通单 class covering 能否推出这组兼容条件，仍待独立证明或 native 反例。全局 (N)、LP、A303656 均保持开放。[#50 实际 P1](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L47-L57) · [后续条件替代，#3729 固定 head](https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/card.md#L11-L24)
~~~~

对该步骤的加强。按 R4 明示的 valuation 3 例子，对所有惰性 p 取 A=2+p³、α=β=0。模 p² 命中，k=3 正，所有 k≥4 零。这只反驳脱离精度的点态推广。

实例见 `AC.Small.precision7`。

## F7 · `AC.Small.shared_phase`

[`A303656lean/R4Replay.lean` L60](A303656lean/R4Replay.lean#L60)

```lean
theorem shared_phase :
    (∀ b ∈ ({1,19,37}:Finset ℕ), 0 < phase3 b ↔ b = 1) ∧
    (∀ b ∈ ({1,19,37}:Finset ℕ), (3:ZMod 271)^19 + 5^b = 195 ↔ b = 1) ∧
    (∀ b ∈ ({1,19,37}:Finset ℕ), 0 < phase3 b → (3:ZMod 271)^19 + 5^b = 195)
```

```text
AC.Small.shared_phase : (∀ b ∈ {1, 19, 37}, 0 < AC.Small.phase3 b ↔ b = 1) ∧
  (∀ b ∈ {1, 19, 37}, 3 ^ 19 + 5 ^ b = 195 ↔ b = 1) ∧ ∀ b ∈ {1, 19, 37}, 0 < AC.Small.phase3 b → 3 ^ 19 + 5 ^ b = 195
```

[`analysis/wave3/R4/card.md` L13–13](../../../analysis/wave3/R4/card.md#L13-L13)

~~~~text
| **P1 · ACCEPT 正向及有条件逆向** | 真实 \(f_q(A)=0\) 强制至少一个完整 parity class 被普通 fibres 覆盖。取 \(T=\{p>3:p\equiv3\bmod4,\ p^2\mid q\}\)，每个 target 固定为 \(A\bmod p\)。选择在 3 处整条安全的 \(\beta\)-parity，再选在 2 处有正支撑的 class。若有共同 ACP avoider，其奇数周期数据可与 \(2\)-primary 好相位经 CRT 拼成**同一对指数**，从而 \(f_q(A)>0\)。故 \((N)\Rightarrow\mathrm{LP}\) 无需 H1/H2。反向已证条件要求**同一组 targets 覆盖同一 \(\alpha\)-parity 的两个 classes**；模 4 选行并逐 prime 选坏 lift，得到 pretend zero。 |
~~~~

[`analysis/wave3/R4/card.md` L21–30](../../../analysis/wave3/R4/card.md#L21-L30)

~~~~text
- **最危险的步骤是 README 第 38 行与 handoff 第 23 行的单 class `iff`。** 固定完整奇数目标 \(y\)，令 \(W_{ij}(y)\) 为 parity \((i,j)\) 中有共同真实 odd-prime survivor 的第二 half-exponent 标签模 \(3^h\)。自由选小素数目标时，精确条件是存在同一行 \(i\)、匹配 parity \(b\) 和中心 \(L\)，使 \(W_{i,1-b}(y)=\varnothing\)，且 \(W_{ib}(y)\subseteq\{t\ne L:v_3(t-L)\text{ 为偶数}\}\)。原生普通单 class covering 能否推出这组兼容条件，仍待独立证明或 native 反例。全局 (N)、LP、A303656 均保持开放。[#50 实际 P1](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L47-L57) · [后续条件替代，#3729 固定 head](https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/card.md#L11-L24)

**最短 adverse replay**　以下四项依次检出 L1 的非严格端点、L3 的对角线误用、L4 漏写 \(M\ge5\)，以及 P1 中丢失共享 \(3\)-primary 相位。最后一项固定 \(\alpha=19\)：在所列切片上，3 处有支撑的唯一一行恰好命中 \(271\) 的 target 195。

```python
assert sorted((344-pow(19,6*t,2401))%2401 for t in range(7)) == list(range(0,2401,343))
assert all((3*pow(9,(40+135*t)%405,163)+pow(25,(-9*t)%27,163))%163 == 0 for t in range(3))
assert sum((3-x)%7 in {1,2,4} for x in (1,2,4)) == 2
assert [((5-pow(5,b,81))%81, (pow(3,19,271)+pow(5,b,271))%271)
        for b in (1,19,37)] == [(0,195),(54,45),(27,59)]
~~~~

等价地复验 R4 的最后一条三点切片。模 81 在 5−5^β 处只允许 β=1，恰好该点在模 271 命中 195。范围只含 α=19 及 β=1、19、37 三点，未推出全局 converse 或其否定。

实例见 `AC.Small.shared_numbers`。

## F7 · `AC.Small.F120`

[`A303656lean/Profile120.lean` L67](A303656lean/Profile120.lean#L67)

```lean
theorem F120 (A : ℤ) : F 120 A = (num120 A:ℝ) / 120
```

```text
AC.Small.F120 : ∀ (A : ℤ), AC.Local.F 120 A = ↑(AC.Small.num120 A) / 120
```

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L70–70](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L70-L70)

~~~~text
| V1 | 复现 A2 audit：`q = 120` 时 `min F = 7/15`，恰在 `50, 70, 80, 100`；`E F = 1`，`E F² = 107/96` |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L59–99](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L59-L99)

~~~~text
def exponent_moduli(q, b1=3, b2=5):
    """Periods N1, N2 of the eventual sequences T_b1, T_b2 modulo q."""
    N1 = N2 = 1
    for p, k in factorint(q).items():
        pk = p ** k
        if p != b1 and gcd(b1, p) == 1:
            N1 = lcm(N1, order_mod(b1, pk))
        if p != b2 and gcd(b2, p) == 1:
            N2 = lcm(N2, order_mod(b2, pk))
    return N1, N2


def s_residues(q, b1=3, b2=5):
    """Dict pk -> (list over alpha of T_b1 mod pk, list over beta of T_b2 mod pk)."""
    N1, N2 = exponent_moduli(q, b1, b2)
    out = {}
    for p, k in factorint(q).items():
        pk = p ** k
        t1 = [0] * N1 if b1 % p == 0 else [pow(b1, al, pk) for al in range(N1)]
        t2 = [0] * N2 if b2 % p == 0 else [pow(b2, be, pk) for be in range(N2)]
        out[pk] = (t1, t2)
    return N1, N2, out


def F_q(q, a, b1=3, b2=5):
    """Exact F_q(a) = f_q(a)/pi as a Fraction."""
    N1, N2, res = s_residues(q, b1, b2)
    tabs = {pk: beta_table(pk) for pk in res}
    tot = 0
    den = 1
    for pk in res:
        den *= pk
    for al in range(N1):
        for be in range(N2):
            prod = 1
            for pk, (t1, t2) in res.items():
                prod *= tabs[pk][(a - t1[al] - t2[be]) % pk]
                if prod == 0:
                    break
            tot += prod
    return Fraction(tot, den * N1 * N2)
~~~~

与对应步骤等价。模 120 的逐余数恒等式。F 使用原始局部解数和两个共享指数，num120 是可在内核中约化的整数表。左右归一化完全相同。

实例见 `AC.Small.witness120`。

## F7 · `AC.Small.raw120`

[`A303656lean/ModelExample.lean` L15](A303656lean/ModelExample.lean#L15)

```lean
theorem raw120 :
    (∀ x : ZMod 120, 56 ≤ num120 x.val ∧
      (num120 x.val = 56 ↔ x.val ∈ ({50,70,80,100} : Finset ℕ))) ∧
    (∑ x : ZMod 120, num120 x.val) = 14400 ∧
    (∑ x : ZMod 120, (num120 x.val)^2) = 1926000
```

```text
AC.Small.raw120 : (∀ (x : ZMod 120),
    56 ≤ AC.Small.num120 ↑x.val ∧ (AC.Small.num120 ↑x.val = 56 ↔ x.val ∈ {50, 70, 80, 100})) ∧
  ∑ x, AC.Small.num120 ↑x.val = 14400 ∧ ∑ x, AC.Small.num120 ↑x.val ^ 2 = 1926000
```

[`analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md` L70–70](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md#L70-L70)

~~~~text
| V1 | 复现 A2 audit：`q = 120` 时 `min F = 7/15`，恰在 `50, 70, 80, 100`；`E F = 1`，`E F² = 107/96` |
~~~~

[`analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py` L59–99](../../../analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py#L59-L99)

~~~~text
def exponent_moduli(q, b1=3, b2=5):
    """Periods N1, N2 of the eventual sequences T_b1, T_b2 modulo q."""
    N1 = N2 = 1
    for p, k in factorint(q).items():
        pk = p ** k
        if p != b1 and gcd(b1, p) == 1:
            N1 = lcm(N1, order_mod(b1, pk))
        if p != b2 and gcd(b2, p) == 1:
            N2 = lcm(N2, order_mod(b2, pk))
    return N1, N2


def s_residues(q, b1=3, b2=5):
    """Dict pk -> (list over alpha of T_b1 mod pk, list over beta of T_b2 mod pk)."""
    N1, N2 = exponent_moduli(q, b1, b2)
    out = {}
    for p, k in factorint(q).items():
        pk = p ** k
        t1 = [0] * N1 if b1 % p == 0 else [pow(b1, al, pk) for al in range(N1)]
        t2 = [0] * N2 if b2 % p == 0 else [pow(b2, be, pk) for be in range(N2)]
        out[pk] = (t1, t2)
    return N1, N2, out


def F_q(q, a, b1=3, b2=5):
    """Exact F_q(a) = f_q(a)/pi as a Fraction."""
    N1, N2, res = s_residues(q, b1, b2)
    tabs = {pk: beta_table(pk) for pk in res}
    tot = 0
    den = 1
    for pk in res:
        den *= pk
    for al in range(N1):
        for be in range(N2):
            prod = 1
            for pk, (t1, t2) in res.items():
                prod *= tabs[pk][(a - t1[al] - t2[be]) % pk]
                if prod == 0:
                    break
            tot += prod
    return Fraction(tot, den * N1 * N2)
~~~~

与对应步骤等价。用整数表同时给出所有取等余数、一次及二次和。结合 F120 后由 minimum120 与 moments120 还原文中归一化。

实例见 `AC.Small.witness120`。

## F8 · A2、V 的目标陈述（未证）

下列 Prop 定义只陈述目标。已证明的条件推论列在后文，未将目标充当公理。

[AC.Limit 的极限空间及归一化 Haar 测度](A303656lean/Zhat.lean) 由正整数索引的相容剩余类构成。[以下定义](A303656lean/Limit.lean) 直接使用 F7 的 Local.f 与 IntCRT.exceptional。

```lean
def finite (q : ℕ+) (x : Zhat) := Local.f q.val (proj q x).val

def fac (j : ℕ) : ℕ+ := ⟨j.factorial,Nat.factorial_pos _⟩

def along (j : ℕ) := finite (fac j)

/-- Fixed representative. Clipping to zero only matters off the convergence set. -/
def limit (x : Zhat) : ℝ := max 0 (limUnder atTop (fun j => along j x))

def Convergence : Prop :=
  MemLp limit 2 H ∧ (∫ x, limit x ∂H) = Real.pi ∧
  (∀ᵐ x ∂H, Tendsto (fun j => along j x) atTop (𝓝 (limit x))) ∧
  Tendsto (fun j => eLpNorm (fun x => along j x - limit x) 2 H) atTop (𝓝 0)

def zeroSet : Set Zhat := {x | limit x = 0}
def finiteZeros : Set Zhat := ⋃ q : ℕ+, {x | finite q x = 0}

/-- The almost-everywhere equality of zero sets in the A2 card. -/
def ZeroLaw : Prop := zeroSet =ᵐ[H] finiteZeros

def A2 : Prop := Convergence ∧ ZeroLaw

def POS : Prop := ∀ᵐ x ∂H, 0 < limit x

open scoped Classical

def countOn (S : ℕ → Prop) (s : Finset ℕ) : ℕ := (s.filter S).card

def windowOn (S : ℕ → Prop) (X : ℕ) : ℝ := (countOn S (Finset.Icc X (2*X)) : ℝ) / X

def rateOn (S : ℕ → Prop) (N : ℕ) : ℝ := (countOn S (Finset.Icc 1 N) : ℝ) / N

def window := windowOn IntCRT.exceptional
def initialRate := rateOn IntCRT.exceptional

def DensityZero : Prop := Tendsto initialRate atTop (𝓝 0)

/-- Lane V, closed window with X+1 entries and denominator X. -/
def V : Prop := limsup window atTop ≤ H.real zeroSet
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

A2 对应 [主定理 A 与式 (1)、(2)](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=3)及 [定理 12 和命题 13](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。这里使用 f∞=πF。阶乘序列逐点取 limUnder 再截到非负，Limit.limit_agrees 证明在收敛点是原极限。A2 包含二次均值和几乎处处收敛、积分以及零集等式。不在此定义中宣称输出测度的构造结果。

V 对应 [式 (1)](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=4)和 [§7.2](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=30)。指标为自然数，闭区间 [X,2X] 的分母为 X。X=0 的取值不影响上极限。该表述以阶乘序列指定的极限代表计算零集。AC.Limit.convergence 已无条件证明 Convergence，早期接口中显式的收敛前提在后面的合成定理中已解除。

### F8 仍需的算术输入

AC.Tail.A2_of_L8 使用底数 5 的 PrimeTail。整数 P=n+5，axis 见 F7 定义。AC.Limit.V_from_I3 使用真实 W 的 I3。AC.Limit.V_by_moments 给出一组充分条件 First 与 Second。

`A303656lean/PrimeFiltration.lean` [L18](A303656lean/PrimeFiltration.lean#L18)

```lean
def primes (n : ℕ) := (range (n+6)).filter Nat.Prime
```

`A303656lean/Rough.lean` [L19](A303656lean/Rough.lean#L19)

```lean
def Smooth (n m : ℕ) := m.primeFactors ⊆ primes n
```

`A303656lean/EulerBound.lean` [L67](A303656lean/EulerBound.lean#L67)

```lean
def PrimeTail (B : ℝ) : Prop :=
  ∀ n (s : Finset ℕ), (∀ p ∈ s, Nat.Prime p ∧ n+5 < p ∧ Smooth n (axis p 5)) →
    ∑ p ∈ s, 1/(p:ℝ) ≤ B
```

`A303656lean/Weight.lean` [L16](A303656lean/Weight.lean#L16)、[L19](A303656lean/Weight.lean#L19)、[L46](A303656lean/Weight.lean#L46)、[L48](A303656lean/Weight.lean#L48)、[L57](A303656lean/Weight.lean#L57)、[L59](A303656lean/Weight.lean#L59)

```lean
def pairs (m : ℕ) := ((Icc (-(m:ℤ)) m) ×ˢ (Icc (-(m:ℤ)) m)).filter
  (fun p => p.1^2+p.2^2 = (m:ℤ))

def r2 (m : ℕ) := (pairs m).card

def shift (t : ℕ × ℕ) := 3^t.1 + 5^t.2

def domain (n : ℕ) := (range (n+1) ×ˢ range (n+1)).filter (fun t => shift t ≤ n)

def totalR (n : ℕ) := ∑ t ∈ domain n, r2 (n-shift t)

def W (n : ℕ) : ℝ := (totalR n : ℝ) / (domain n).card
```

`A303656lean/Periodic.lean` [L16](A303656lean/Periodic.lean#L16)

```lean
def empirical (u : ℕ → ℝ) (X : ℕ) := (∑ n ∈ Icc X (2*X), u n) / X
```

`A303656lean/L2Limit.lean` [L22](A303656lean/L2Limit.lean#L22)

```lean
def C := ∫ x, (limit x)^2 ∂H
```

`A303656lean/Threshold.lean` [L18](A303656lean/Threshold.lean#L18)、[L52](A303656lean/Threshold.lean#L52)、[L54](A303656lean/Threshold.lean#L54)、[L56](A303656lean/Threshold.lean#L56)、[L59](A303656lean/Threshold.lean#L59)

```lean
def residue (q : ℕ+) (r : ZMod q.val) : ℝ := Local.f q.val r.val

def errorAt (u : ℕ → ℝ) (q : ℕ+) (n : ℕ) := (u n - Local.f q.val n)^2

def squareErr := errorAt W

def energy (q : ℕ+) := ∫ x, (limit x - finite q x)^2 ∂H

def I3 : Prop :=
  ∀ q : ℕ+, Tendsto (empirical (squareErr q)) atTop (𝓝 (energy q))
```

`A303656lean/VMoments.lean` [L16](A303656lean/VMoments.lean#L16)、[L19](A303656lean/VMoments.lean#L19)、[L22](A303656lean/VMoments.lean#L22)、[L24](A303656lean/VMoments.lean#L24)

```lean
def progression (u : ℕ → ℝ) (q : ℕ+) (a : ZMod q.val) (n : ℕ) :=
  u n * bit ((n : ZMod q.val) = a)

def FirstAt (u : ℕ → ℝ) (q : ℕ+) : Prop :=
  ∀ a, Tendsto (empirical (progression u q a)) atTop (𝓝 (residue q a / q.val))

def First : Prop := ∀ q, FirstAt W q

def Second : Prop := Tendsto (empirical (fun n => (W n)^2)) atTop (𝓝 C)
```

以下 PDF 摘录来自 Poppler 25.03.0 的 pdftotext -layout，按页用 splitlines() 编号。控制字符转义，删除行尾空白。公式的根号、上下标及部分运算符可能在文本层缺失，原版式见每条链接所指页面。

## F8 · `AC.Limit.cylinder_mass`

[`A303656lean/Cylinder.lean` L25](A303656lean/Cylinder.lean#L25)

```lean
theorem cylinder_mass (q : ℕ+) (a : ZMod q.val) : H.real (cylinder q a) = 1/q.val
```

```text
AC.Limit.cylinder_mass : ∀ (q : ℕ+) (a : ZMod ↑q), AC.Limit.H.real (AC.Limit.cylinder q a) = 1 / ↑↑q
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

与该处有限商公式等价。基础步骤。Zhat 取所有正模数上相容剩余类的闭加法子群，H 是用整个紧空间归一化的 Haar 测度。每个剩余类的质量精确为 1/q。

实例见 `AC.Small.profinite120`。

## F8 · `AC.Limit.proj_integral`

[`A303656lean/Cylinder.lean` L38](A303656lean/Cylinder.lean#L38)

```lean
theorem proj_integral (q : ℕ+) (g : ZMod q.val → ℝ) :
    (∫ x, g (proj q x) ∂H) = avg g
```

```text
AC.Limit.proj_integral : ∀ (q : ℕ+) (g : ZMod ↑q → ℝ),
  ∫ (x : AC.Limit.Zhat), g ((AC.Limit.proj q) x) ∂AC.Limit.H = AC.avg g
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

与该处有限商公式等价。有限投影公式。适用于任意实函数，结论是 Haar 积分等于有限均匀均值。

实例见 `AC.Small.profinite120`。

## F8 · `AC.Limit.LP_iff_null`

[`A303656lean/PosLP.lean` L52](A303656lean/PosLP.lean#L52)

```lean
theorem LP_iff_null : Local.LP ↔ H finiteZeros = 0
```

```text
AC.Limit.LP_iff_null : AC.Local.LP ↔ AC.Limit.H AC.Limit.finiteZeros = 0
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

仅此条不足以推出原结论。原 A2 的有限零集部分。无条件证明 LP 当且仅当所有有限零柱集的并为零测集。LP_iff_empty 还给出点态空集版本。未取用极限密度的零集等式。

实例见 `AC.Small.profinite120`。

## F8 · `AC.Limit.POS_iff_LP`

[`A303656lean/PosLP.lean` L61](A303656lean/PosLP.lean#L61)

```lean
theorem POS_iff_LP (h : ZeroLaw) : POS ↔ Local.LP
```

```text
AC.Limit.POS_iff_LP : AC.Limit.ZeroLaw → (AC.Limit.POS ↔ AC.Local.LP)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

条件式，弱于无条件的 A2。给定 ZeroLaw 后，利用有限零柱集的正测性推出 POS 与 LP 等价。ZeroLaw 在 AC.Tail.A2_of_L8 中以 PrimeTail 为条件得到，尚缺无条件证明。

实例见 `AC.Small.profinite120`。

## F8 · `AC.Limit.density_of_windows`

[`A303656lean/Windows.lean` L61](A303656lean/Windows.lean#L61)

```lean
theorem density_of_windows (S : ℕ → Prop) (h : limsup (windowOn S) atTop ≤ 0) :
    Tendsto (rateOn S) atTop (𝓝 0)
```

```text
AC.Limit.density_of_windows : ∀ (S : ℕ → Prop),
  Filter.limsup (AC.Limit.windowOn S) Filter.atTop ≤ 0 → Filter.Tendsto (AC.Limit.rateOn S) Filter.atTop (nhds 0)
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L26–30](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L26-L30)

~~~~text
**Conjecture (Z.-W. Sun, OEIS A303656).** Every integer `n > 1` can be written
as `a² + b² + 3^c + 5^d` with `a, b, c, d ≥ 0`.

Let `R(n) = #{(c,d) : n − 3^c − 5^d ≥ 0 is a sum of two squares}` and
`E = {n > 1 : R(n) = 0}`.
~~~~

比原文所需的这一步更强。V 的最后一步，对任意自然数集合。若闭区间计数除以 X 的实数上极限非正，则 [1,N] 计数除以 N 趋于零。另证每个窗口比率最终有界，排除无界实数 limsup 的歧义。

实例见 `AC.Small.sparse_window`。

## F8 · `AC.Limit.V_density`

[`A303656lean/Windows.lean` L77](A303656lean/Windows.lean#L77)

```lean
theorem V_density (v : V) (h : POS) : DensityZero
```

```text
AC.Limit.V_density : AC.Limit.V → AC.Limit.POS → AC.Limit.DensityZero
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L52–52](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L52-L52)

~~~~text
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
~~~~

与原文在这些前提下的推论等价。条件式。从 V 的上极限不等式与 POS 推出原整数问题的例外集自然密度为零。未证明 V 本体。

实例见 `AC.Small.sparse_window`。

## F8 · `AC.Limit.chain`

[`A303656lean/Windows.lean` L82](A303656lean/Windows.lean#L82)

```lean
theorem chain (a : ZeroLaw) (v : V) (n : NoCover) : DensityZero
```

```text
AC.Limit.chain : AC.Limit.ZeroLaw → AC.Limit.V → AC.NoCover → AC.Limit.DensityZero
```

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

与原文在这些前提下的推论等价。显式前提是零集等式 ZeroLaw、闭区间界 V 与全称 (N)。不宣称已证 A2、V 或 (N)。

实例见 `AC.Small.composeQ`、`AC.Small.profinite120`、`AC.Small.sparse_window`。

## F8 · `AC.Limit.finite_pos_project`

[`A303656lean/Persistence.lean` L38](A303656lean/Persistence.lean#L38)

```lean
theorem finite_pos_project {m n : ℕ+} (h : m.val ∣ n.val) (x : Zhat) (hg : 0 < finite n x) :
    0 < finite m x
```

```text
@AC.Limit.finite_pos_project : ∀ {m n : ℕ+},
  ↑m ∣ ↑n → ∀ (x : AC.Limit.Zhat), 0 < AC.Limit.finite n x → 0 < AC.Limit.finite m x
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

原文有限零集方向的等价逆否形式。对任意整除关系，把同一个输出在大模数上的正性投影到小模数，逐个素幂降低两平方见证的精度。

实例见 `AC.Small.profinite120`、`AC.Small.project120`。

## F8 · `AC.Limit.finite_zero_lift`

[`A303656lean/Persistence.lean` L46](A303656lean/Persistence.lean#L46)

```lean
theorem finite_zero_lift {m n : ℕ+} (h : m.val ∣ n.val) (x : Zhat) (hz : finite m x = 0) :
    finite n x = 0
```

```text
@AC.Limit.finite_zero_lift : ∀ {m n : ℕ+},
  ↑m ∣ ↑n → ∀ (x : AC.Limit.Zhat), AC.Limit.finite m x = 0 → AC.Limit.finite n x = 0
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

与该处有限商公式等价。无条件的有限层零值传播。它是正性投影的逆否推论，使用真实 f_q 的非负性。

实例见 `AC.Small.profinite120`、`AC.Small.project120`。

## F8 · `AC.Limit.finite_zero_limit`

[`A303656lean/Persistence.lean` L52](A303656lean/Persistence.lean#L52)

```lean
theorem finite_zero_limit : finiteZeros ⊆ zeroSet
```

```text
AC.Limit.finite_zero_limit : AC.Limit.finiteZeros ⊆ AC.Limit.zeroSet
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

A2 的一个方向加强到点态包含。每个零柱集上，从某一阶乘起所有更深层严格等于零，因此不以几乎处处收敛为前提。

实例见 `AC.Small.profinite120`、`AC.Small.project120`。

## F8 · `AC.Limit.POS_implies_LP`

[`A303656lean/Persistence.lean` L61](A303656lean/Persistence.lean#L61)

```lean
theorem POS_implies_LP (h : POS) : LP
```

```text
AC.Limit.POS_implies_LP : AC.Limit.POS → AC.Local.LP
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

仅证明 A2 的一个方向。对本文定义的阶乘极限代表，无需假定收敛或零集等式。

实例见 `AC.Small.profinite120`、`AC.Small.project120`。

## F8 · `AC.Limit.zeroLaw_iff`

[`A303656lean/Persistence.lean` L64](A303656lean/Persistence.lean#L64)

```lean
theorem zeroLaw_iff : ZeroLaw ↔ H (zeroSet \ finiteZeros) = 0
```

```text
AC.Limit.zeroLaw_iff : AC.Limit.ZeroLaw ↔ AC.Limit.H (AC.Limit.zeroSet \ AC.Limit.finiteZeros) = 0
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

与 ZeroLaw 等价。用已证的点态包含，剩下的目标恰为没有有限零见证而极限为零的集合是零测集。

实例见 `AC.Small.profinite120`、`AC.Small.project120`。

## F8 · `AC.Limit.mem_pairs`

[`A303656lean/Weight.lean` L21](A303656lean/Weight.lean#L21)

```lean
theorem mem_pairs {m : ℕ} {p : ℤ × ℤ} : p ∈ pairs m ↔ p.1^2 + p.2^2 = (m:ℤ)
```

```text
@AC.Limit.mem_pairs : ∀ {m : ℕ} {p : ℤ × ℤ}, p ∈ AC.Limit.pairs m ↔ p.1 ^ 2 + p.2 ^ 2 = ↑m
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L26–30](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L26-L30)

~~~~text
**Conjecture (Z.-W. Sun, OEIS A303656).** Every integer `n > 1` can be written
as `a² + b² + 3^c + 5^d` with `a, b, c, d ≥ 0`.

Let `R(n) = #{(c,d) : n − 3^c − 5^d ≥ 0 is a sum of two squares}` and
`E = {n > 1 : R(n) = 0}`.
~~~~

[原文 PDF 第 5 页 L50–51（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=5) 原文「r₂(m) 计数全部 signed、ordered integer pairs (a,b)∈ℤ²」。等价有限化。用区间 [−m,m]，证明既无遗漏也无重复。只定义 m≥0，在本求和域已足够。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 5 页 L50–51 原文摘录</summary>

~~~~text
50 | 记 s(c, d) = 3c + 5d ；r2 (m) 计数全部 signed、ordered integer pairs (a, b) ∈ Z2 ，约定 r2 (0) =
51 | 1、r2 (m) = 0 对 m < 0。因此 r2 (m) > 0 ⇐⇒ m ∈ S2。对非零的 signed difference t，统一
~~~~

</details>

实例见 `AC.Small.W_values`。

## F8 · `AC.Limit.r2_pos`

[`A303656lean/Weight.lean` L33](A303656lean/Weight.lean#L33)

```lean
theorem r2_pos (m : ℕ) : 0 < r2 m ↔ ∃ a b : ℕ, a^2+b^2 = m
```

```text
AC.Limit.r2_pos : ∀ (m : ℕ), 0 < AC.Limit.r2 m ↔ ∃ a b, a ^ 2 + b ^ 2 = m
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L26–30](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L26-L30)

~~~~text
**Conjecture (Z.-W. Sun, OEIS A303656).** Every integer `n > 1` can be written
as `a² + b² + 3^c + 5^d` with `a, b, c, d ≥ 0`.

Let `R(n) = #{(c,d) : n − 3^c − 5^d ≥ 0 is a sum of two squares}` and
`E = {n > 1 : R(n) = 0}`.
~~~~

[原文 PDF 第 5 页 L50–51（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=5) 原文「r₂(m)>0 ⇐⇒ m∈S₂」。等价，绝对值把有符号解变成非负整数解。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 5 页 L50–51 原文摘录</summary>

~~~~text
50 | 记 s(c, d) = 3c + 5d ；r2 (m) 计数全部 signed、ordered integer pairs (a, b) ∈ Z2 ，约定 r2 (0) =
51 | 1、r2 (m) = 0 对 m < 0。因此 r2 (m) > 0 ⇐⇒ m ∈ S2。对非零的 signed difference t，统一
~~~~

</details>

实例见 `AC.Small.W_values`。

## F8 · `AC.Limit.mem_domain`

[`A303656lean/Weight.lean` L50](A303656lean/Weight.lean#L50)

```lean
theorem mem_domain {n : ℕ} {t : ℕ × ℕ} : t ∈ domain n ↔ shift t ≤ n
```

```text
@AC.Limit.mem_domain : ∀ {n : ℕ} {t : ℕ × ℕ}, t ∈ AC.Limit.domain n ↔ AC.Limit.shift t ≤ n
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L26–30](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L26-L30)

~~~~text
**Conjecture (Z.-W. Sun, OEIS A303656).** Every integer `n > 1` can be written
as `a² + b² + 3^c + 5^d` with `a, b, c, d ≥ 0`.

Let `R(n) = #{(c,d) : n − 3^c − 5^d ≥ 0 is a sum of two squares}` and
`E = {n > 1 : R(n) = 0}`.
~~~~

[原文 PDF 第 5 页 L46–48（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=5) 原文 D(n)={(c,d)∈ℤ²≥0 : 3ᶜ+5ᵈ≤n}。等价，两个指数各截到 n 已包含全部可行对。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 5 页 L46–48 原文摘录</summary>

~~~~text
46 |                             D(n) = {(c, d) ∈ Z2≥0 : 3c + 5d ≤ n},
47 |
48 |                         R(n) = #{(c, d) ∈ D(n) : n − 3c − 5d ∈ S2}.
~~~~

</details>

实例见 `AC.Small.W_values`。

## F8 · `AC.Limit.W_pos`

[`A303656lean/Weight.lean` L63](A303656lean/Weight.lean#L63)

```lean
theorem W_pos {n : ℕ} (hn : 1 < n) :
    0 < W n ↔ ∃ a b x y : ℕ, n = a^2+b^2+3^x+5^y
```

```text
@AC.Limit.W_pos : ∀ {n : ℕ}, 1 < n → (0 < AC.Limit.W n ↔ ∃ a b x y, n = a ^ 2 + b ^ 2 + 3 ^ x + 5 ^ y)
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L26–30](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L26-L30)

~~~~text
**Conjecture (Z.-W. Sun, OEIS A303656).** Every integer `n > 1` can be written
as `a² + b² + 3^c + 5^d` with `a, b, c, d ≥ 0`.

Let `R(n) = #{(c,d) : n − 3^c − 5^d ≥ 0 is a sum of two squares}` and
`E = {n > 1 : R(n) = 0}`.
~~~~

[原文 PDF 第 29 页 L41–48（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29) 式 (I.1) 采用完整 D(n)，原句为「则 W (n) > 0 当且仅当 R(n) > 0」。等价，右侧直接展开为非负整数解的存在性。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 29 页 L41–48 原文摘录</summary>

~~~~text
41 | 令 r2 (0) = 1，并把 r2 (m) 在 m < 0 时延拓为零。定义一个与 X 无关的序列
42 |                                1         X
43 |                    W (n) =                         r2 (n − 3c − 5d ),       n > 1.                 (I.1)
44 |                              |D(n)|
45 |                                       (c,d)∈D(n)
46 |
47 |
48 | 则 W (n) > 0 当且仅当 R(n) > 0，而且
~~~~

</details>

实例见 `AC.Small.W_values`。

## F8 · `AC.Limit.W_zero`

[`A303656lean/Weight.lean` L86](A303656lean/Weight.lean#L86)

```lean
theorem W_zero {n : ℕ} (hn : 1 < n) : W n = 0 ↔ IntCRT.exceptional n
```

```text
@AC.Limit.W_zero : ∀ {n : ℕ}, 1 < n → (AC.Limit.W n = 0 ↔ AC.IntCRT.exceptional n)
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L26–30](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L26-L30)

~~~~text
**Conjecture (Z.-W. Sun, OEIS A303656).** Every integer `n > 1` can be written
as `a² + b² + 3^c + 5^d` with `a, b, c, d ≥ 0`.

Let `R(n) = #{(c,d) : n − 3^c − 5^d ≥ 0 is a sum of two squares}` and
`E = {n > 1 : R(n) = 0}`.
~~~~

[原文 PDF 第 29 页 L41–48（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29) 式 (I.1) 采用完整 D(n)，原句为「则 W (n) > 0 当且仅当 R(n) > 0」。等价的零值形式，W 非负，且 exceptional 用同一个 n>1 限制。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 29 页 L41–48 原文摘录</summary>

~~~~text
41 | 令 r2 (0) = 1，并把 r2 (m) 在 m < 0 时延拓为零。定义一个与 X 无关的序列
42 |                                1         X
43 |                    W (n) =                         r2 (n − 3c − 5d ),       n > 1.                 (I.1)
44 |                              |D(n)|
45 |                                       (c,d)∈D(n)
46 |
47 |
48 | 则 W (n) > 0 当且仅当 R(n) > 0，而且
~~~~

</details>

实例见 `AC.Small.W_values`。

## F8 · `AC.Limit.full_period`

[`A303656lean/Periodic.lean` L20](A303656lean/Periodic.lean#L20)

```lean
theorem full_period (a : ℕ) :
    ∑ k ∈ range q.val, g ((a+k:ℕ):ZMod q.val) = q.val * avg g
```

```text
AC.Limit.full_period : ∀ (q : ℕ+) (g : ZMod ↑q → ℝ) (a : ℕ), ∑ k ∈ Finset.range ↑q, g ↑(a + k) = ↑↑q * AC.avg g
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

只核验所引证明的这一步。[原文 PDF 第 30 页 L46（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=30) 原句为「固定 q 时整数 residue classes equidistribute」。完整周期的和恰好为 q 倍均值。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 30 页 L46–46 原文摘录</summary>

~~~~text
46 | 固定 q 时整数 residue classes equidistribute，因此第二项趋于 ϕ(fq ) dH。先 X → ∞，再沿
~~~~

</details>

实例见 `AC.Small.closed_three`。

## F8 · `AC.Limit.window_error`

[`A303656lean/Periodic.lean` L44](A303656lean/Periodic.lean#L44)

```lean
theorem window_error (X : ℕ) :
    |(∑ n ∈ Icc X (2*X), g n) - X*avg g| ≤ 2*bound q g + |avg g|
```

```text
AC.Limit.window_error : ∀ (q : ℕ+) (g : ZMod ↑q → ℝ) (X : ℕ),
  |∑ n ∈ Finset.Icc X (2 * X), g ↑n - ↑X * AC.avg g| ≤ 2 * AC.Limit.bound q g + |AC.avg g|
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

比原文所需的这一步更强。[原文 PDF 第 30 页 L46（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=30) 原句为「固定 q 时整数 residue classes equidistribute」。给出定量形式，未除以 X 的偏差由独立于 X 的常数控制，含闭区间多出的端点。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 30 页 L46–46 原文摘录</summary>

~~~~text
46 | 固定 q 时整数 residue classes equidistribute，因此第二项趋于 ϕ(fq ) dH。先 X → ∞，再沿
~~~~

</details>

实例见 `AC.Small.closed_three`。

## F8 · `AC.Limit.periodic`

[`A303656lean/Periodic.lean` L60](A303656lean/Periodic.lean#L60)

```lean
theorem periodic (q : ℕ+) (g : ZMod q.val → ℝ) :
    Tendsto (empirical (fun n => g n)) atTop (𝓝 (∫ x, g (proj q x) ∂H))
```

```text
AC.Limit.periodic : ∀ (q : ℕ+) (g : ZMod ↑q → ℝ),
  Filter.Tendsto (AC.Limit.empirical fun n => g ↑n) Filter.atTop
    (nhds (∫ (x : AC.Limit.Zhat), g ((AC.Limit.proj q) x) ∂AC.Limit.H))
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[原文 PDF 第 30 页 L46（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=30) 原句为「固定 q 时整数 residue classes equidistribute」。等价的任意有限商实函数版本，极限是 H 上对应柱函数的积分。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 30 页 L46–46 原文摘录</summary>

~~~~text
46 | 固定 q 时整数 residue classes equidistribute，因此第二项趋于 ϕ(fq ) dH。先 X → ∞，再沿
~~~~

</details>

实例见 `AC.Small.closed_three`。

## F8 · `AC.Limit.small_frequency`

[`A303656lean/Threshold.lean` L34](A303656lean/Threshold.lean#L34)

```lean
theorem small_frequency (q : ℕ+) (τ : ℝ) :
    Tendsto (empirical (testSmall q τ)) atTop (𝓝 (H.real (small q τ)))
```

```text
AC.Limit.small_frequency : ∀ (q : ℕ+) (τ : ℝ),
  Filter.Tendsto (AC.Limit.empirical (AC.Limit.testSmall q τ)) Filter.atTop
    (nhds (AC.Limit.H.real (AC.Limit.small q τ)))
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

固定阈值集合的 Haar 质量等于闭区间频率的极限。等价于将有限商等分布用于一个指标函数。[原文 PDF 第 30 页 L46（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=30)

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 30 页 L46–46 原文摘录</summary>

~~~~text
46 | 固定 q 时整数 residue classes equidistribute，因此第二项趋于 ϕ(fq ) dH。先 X → ∞，再沿
~~~~

</details>

实例见 `AC.Small.small120`、`AC.Small.mask_error`、`AC.Small.mask_test`。

## F8 · `AC.Limit.I4a_fixed`

[`A303656lean/Threshold.lean` L93](A303656lean/Threshold.lean#L93)

```lean
theorem I4a_fixed (q : ℕ+) {E : ℝ} (h : Tendsto (empirical (errorAt u q)) atTop (𝓝 E)) {τ : ℝ} (ht : 0 < τ) :
    limsup (windowOn S) atTop ≤ H.real (small q τ) + E / τ^2
```

```text
AC.Limit.I4a_fixed : ∀ (S : ℕ → Prop) (u : ℕ → ℝ),
  (∀ (n : ℕ), S n → u n = 0) →
    ∀ (q : ℕ+) {E : ℝ},
      Filter.Tendsto (AC.Limit.empirical (AC.Limit.errorAt u q)) Filter.atTop (nhds E) →
        ∀ {τ : ℝ},
          0 < τ → Filter.limsup (AC.Limit.windowOn S) Filter.atTop ≤ AC.Limit.H.real (AC.Limit.small q τ) + E / τ ^ 2
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

比原文所需的这一步更强。[原文 PDF 第 30 页 L36–40（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=30) 式 (I.4a) 原式为 limsup X⁻¹#{n∈I_X : R(n)=0} ≤ H{f_q≤τ}+(C−‖f_q‖₂²)/τ²。定模版本，对任意 S、权重 u 与该模数下的均方误差极限 E，假设 u 在 S 上为零。与数值例子共用同一证明。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 30 页 L36–40 原文摘录</summary>

~~~~text
36 | 更具体地，记 C = kF k22 。对每个 fixed q 和 fixed τ > 0，
37 |                                                                                    2
38 |                              1                                     C − kfq k2
39 |                    lim sup     #{n ∈ IX : R(n) = 0} ≤ H{fq ≤ τ } +            .                (I.4a)
40 |                      X       X                                        τ2
~~~~

</details>

实例见 `AC.Small.small120`、`AC.Small.mask_error`、`AC.Small.mask_test`。

## F8 · `AC.Limit.I4a`

[`A303656lean/Threshold.lean` L103](A303656lean/Threshold.lean#L103)

```lean
theorem I4a (h : I3) (q : ℕ+) {τ : ℝ} (ht : 0 < τ) :
    limsup window atTop ≤ H.real (small q τ) + energy q / τ^2
```

```text
AC.Limit.I4a : AC.Limit.I3 →
  ∀ (q : ℕ+) {τ : ℝ},
    0 < τ →
      Filter.limsup AC.Limit.window Filter.atTop ≤ AC.Limit.H.real (AC.Limit.small q τ) + AC.Limit.energy q / τ ^ 2
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

比无条件的极限结论弱。[原文 PDF 第 30 页 L36–40（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=30) 式 (I.4a) 原式为 limsup X⁻¹#{n∈I_X : R(n)=0} ≤ H{f_q≤τ}+(C−‖f_q‖₂²)/τ²。[原文 PDF 第 29 页 L53–56（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29) 式 (I.3) 原式为 lim_X ‖W−f_q‖²₂,ₓ = ‖F−f_q‖²_{L²(H)} = ‖F‖²₂−‖f_q‖²₂。条件式，以 (I.3) 第一等式为显式假设。分子保留 ‖F−f_q‖² 而非平方差，尚未使用投影正交。考察的权重与例外集均为原问题的实际定义。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 30 页 L36–40 原文摘录</summary>

~~~~text
36 | 更具体地，记 C = kF k22 。对每个 fixed q 和 fixed τ > 0，
37 |                                                                                    2
38 |                              1                                     C − kfq k2
39 |                    lim sup     #{n ∈ IX : R(n) = 0} ≤ H{fq ≤ τ } +            .                (I.4a)
40 |                      X       X                                        τ2
~~~~

</details>

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 29 页 L53–56 原文摘录</summary>

~~~~text
53 | 所以对每个 fixed q，
54 |
55 |                    lim kW − fq k22,X = kF − fq k2L2 (H) = kF k22 − kfq k22 .                       (I.3)
56 |                     X
~~~~

</details>

实例见 `AC.Small.mask_test`、`AC.Small.W_values`。

## F8 · `AC.Limit.integral_sq`

[`A303656lean/Transfer.lean` L18](A303656lean/Transfer.lean#L18)

```lean
theorem integral_sq {f : Zhat → ℝ} (h : MemLp f 2 H) :
    (∫ x, (f x)^2 ∂H) = (eLpNorm f 2 H).toReal^2
```

```text
@AC.Limit.integral_sq : ∀ {f : AC.Limit.Zhat → ℝ},
  MeasureTheory.MemLp f 2 AC.Limit.H →
    ∫ (x : AC.Limit.Zhat), f x ^ 2 ∂AC.Limit.H = (MeasureTheory.eLpNorm f 2 AC.Limit.H).toReal ^ 2
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

与原文的 L² 记法等价。[原文 PDF 第 29 页 L53–56（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29) 式 (I.3) 原式为 lim_X ‖W−f_q‖²₂,ₓ = ‖F−f_q‖²_{L²(H)} = ‖F‖²₂−‖f_q‖²₂。L² 的实值积分与 Mathlib 的扩展非负实数范数之间的恒等式，无条件。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 29 页 L53–56 原文摘录</summary>

~~~~text
53 | 所以对每个 fixed q，
54 |
55 |                    lim kW − fq k22,X = kF − fq k2L2 (H) = kF k22 − kfq k22 .                       (I.3)
56 |                     X
~~~~

</details>

实例见 `AC.Small.mask_test`。

## F8 · `AC.Limit.energy_zero`

[`A303656lean/Transfer.lean` L26](A303656lean/Transfer.lean#L26)

```lean
theorem energy_zero (h : Convergence) : Tendsto (fun j => energy (fac j)) atTop (𝓝 0)
```

```text
AC.Limit.energy_zero : AC.Limit.Convergence →
  Filter.Tendsto (fun j => AC.Limit.energy (AC.Limit.fac j)) Filter.atTop (nhds 0)
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

比无条件的极限结论弱。[原文 PDF 第 29 页 L53–56（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29) 式 (I.3) 原式为 lim_X ‖W−f_q‖²₂,ₓ = ‖F−f_q‖²_{L²(H)} = ‖F‖²₂−‖f_q‖²₂。由 Convergence 的 L² 部分推得 ‖F−f_{j!}‖² → 0。这个输入已由 AC.Limit.convergence 无条件证明。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 29 页 L53–56 原文摘录</summary>

~~~~text
53 | 所以对每个 fixed q，
54 |
55 |                    lim kW − fq k22,X = kF − fq k2L2 (H) = kF k22 − kfq k22 .                       (I.3)
56 |                     X
~~~~

</details>

实例见 `AC.Small.profinite120`、`AC.Small.mask_test`。

## F8 · `AC.Limit.tail_mass`

[`A303656lean/Transfer.lean` L63](A303656lean/Transfer.lean#L63)

```lean
theorem tail_mass (h : Convergence) :
    ∃ L ≤ H.real zeroSet, Tendsto (fun m => H.real (tailSmall m)) atTop (𝓝 L)
```

```text
AC.Limit.tail_mass : AC.Limit.Convergence →
  ∃ L ≤ AC.Limit.H.real AC.Limit.zeroSet,
    Filter.Tendsto (fun m => AC.Limit.H.real (AC.Limit.tailSmall m)) Filter.atTop (nhds L)
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[原文 PDF 第 30 页 L46–49（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=30)按原文先固定阈值后取极限，使用单调递减的可测集合，避开阈值处有原子的歧义。足以推出零集上界，不涵盖弱收敛的其他测试函数。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 30 页 L46–49 原文摘录</summary>

~~~~text
46 | 固定 q 时整数 residue classes equidistribute，因此第二项趋于 ϕ(fq ) dH。先 X → ∞，再沿
47 | factorial moduli 令 q → ∞，利用 (I.3) 和 fq → F in L2 ，得到 weak convergence。
48 | 例如用 ϕε (t) = max(0, 1 − t/ε)，有 1W =0 ≤ ϕε (W )。先取 X → ∞，再取 ε ↓ 0，dominated
49 | convergence 给出 (I.4)。这没有把 shrinking threshold 放进 qualitative L2 estimate。
~~~~

</details>

实例见 `AC.Small.profinite120`、`AC.Small.mask_test`。

## F8 · `AC.Limit.V_of_I3`

[`A303656lean/Transfer.lean` L71](A303656lean/Transfer.lean#L71)

```lean
theorem V_of_I3 (a : Convergence) (h : I3) : V
```

```text
AC.Limit.V_of_I3 : AC.Limit.Convergence → AC.Limit.I3 → AC.Limit.V
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

比无条件的极限结论弱。[原文 PDF 第 29 页 L53–56（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29) 式 (I.3) 原式为 lim_X ‖W−f_q‖²₂,ₓ = ‖F−f_q‖²_{L²(H)} = ‖F‖²₂−‖f_q‖²₂。V 的条件证明，假设 (I.3) 第一等式与 Convergence，先固定 q、τ 取 X 极限，再沿阶乘取 q 极限，最后阈值趋零。无需统一误差率。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 29 页 L53–56 原文摘录</summary>

~~~~text
53 | 所以对每个 fixed q，
54 |
55 |                    lim kW − fq k22,X = kF − fq k2L2 (H) = kF k22 − kfq k22 .                       (I.3)
56 |                     X
~~~~

</details>

实例见 `AC.Small.profinite120`、`AC.Small.mask_test`。

## F8 · `AC.Limit.chain_I3`

[`A303656lean/Transfer.lean` L83](A303656lean/Transfer.lean#L83)

```lean
theorem chain_I3 (a : A2) (h : I3) (n : NoCover) : DensityZero
```

```text
AC.Limit.chain_I3 : AC.Limit.A2 → AC.Limit.I3 → AC.NoCover → AC.Limit.DensityZero
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

比无条件的极限结论弱。[原文 PDF 第 29 页 L53–56（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29) 式 (I.3) 原式为 lim_X ‖W−f_q‖²₂,ₓ = ‖F−f_q‖²_{L²(H)} = ‖F‖²₂−‖f_q‖²₂。把 V 输入替换为 (I.3) 的第一等式和 A2 中的收敛条件，显式保留 A2 和 (N)。没有声称无条件密度零。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 29 页 L53–56 原文摘录</summary>

~~~~text
53 | 所以对每个 fixed q，
54 |
55 |                    lim kW − fq k22,X = kF − fq k2L2 (H) = kF k22 − kfq k22 .                       (I.3)
56 |                     X
~~~~

</details>

实例见 `AC.Small.profinite120`、`AC.Small.mask_test`。

## F8 · `AC.Limit.splitSolution_bij`

[`A303656lean/BetaCRT.lean` L46](A303656lean/BetaCRT.lean#L46)

```lean
theorem splitSolution_bij (q : ℕ+) (a : ZMod q.val) : Bijective (splitSolution q a)
```

```text
AC.Limit.splitSolution_bij : ∀ (q : ℕ+) (a : ZMod ↑q), Function.Bijective (AC.Limit.splitSolution q a)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

比原文所需的这一步更强。[A2 原文 PDF 第 4 页 L48–52（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=4) 原文 β_q(y)=q⁻¹#{(u,v) mod q : u²+v²≡y (mod q)}。对解集本身的 CRT 双射，无需先引用任何局部密度表。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 4 页 L48–52 原文摘录</summary>

~~~~text
48 | 设 U, V 独立 Haar 于 G，ν = Law(U 2 + V 2 ) =             p νp 。 仍按任务定义
49 |
50 |                               1
51 |                       βq (y) = #{(u, v) mod q : u2 + v 2 ≡ y        (mod q)}.
52 |                               q
~~~~

</details>

实例见 `AC.Small.beta12`。

## F8 · `AC.Limit.beta_crt`

[`A303656lean/BetaCRT.lean` L70](A303656lean/BetaCRT.lean#L70)

```lean
theorem beta_crt (q : ℕ+) (a : ZMod q.val) :
    beta a = ∏ p ∈ q.val.primeFactors, beta (red (Nat.ordProj_dvd q.val p) a)
```

```text
AC.Limit.beta_crt : ∀ (q : ℕ+) (a : ZMod ↑q),
  AC.Local.beta a = ∏ p ∈ (↑q).primeFactors, AC.Local.beta ((AC.Grid.red ⋯) a)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

[A2 原文 PDF 第 4 页 L48–52（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=4) 原文 β_q(y)=q⁻¹#{(u,v) mod q : u²+v²≡y (mod q)}。等价乘法分解，从解集的双射推导，空积也成立。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 4 页 L48–52 原文摘录</summary>

~~~~text
48 | 设 U, V 独立 Haar 于 G，ν = Law(U 2 + V 2 ) =             p νp 。 仍按任务定义
49 |
50 |                               1
51 |                       βq (y) = #{(u, v) mod q : u2 + v 2 ≡ y        (mod q)}.
52 |                               q
~~~~

</details>

实例见 `AC.Small.beta12`。

## F8 · `AC.Limit.powerAt_project`

[`A303656lean/Eventual.lean` L32](A303656lean/Eventual.lean#L32)

```lean
theorem powerAt_project {d q : ℕ+} (h : d.val ∣ q.val) (b j : ℕ) :
    red h (powerAt q b j) = powerAt d b j
```

```text
@AC.Limit.powerAt_project : ∀ {d q : ℕ+} (h : ↑d ∣ ↑q) (b j : ℕ),
  (AC.Grid.red h) (AC.Limit.powerAt q b j) = AC.Limit.powerAt d b j
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

与该处有限商公式等价。[A2 原文 PDF 第 4 页 L17–43（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=4) 原文「其中第二行通过 α mod ord_{pᵏ}(b) 在各有限深度定义，彼此相容。它是连续映射。」素幂定义在任意整除投影下相容。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 4 页 L17–43 原文摘录</summary>

~~~~text
17 |    b 定义 Tb (α) ∈ G：
18 | 对α∈Z                                             
19 |                                                  0,      p = b,
20 |                                    (Tb (α))p =
21 |                                                   bα ,   p 6= b,
22 |
23 | 其中第二行通过 α mod ordpk (b) 在各有限深度定义，彼此相容。 它是连续映射。令
24 |
25 |                       b2,
26 |                     E=Z     λ = H ⊗ H,    s(α, β) = T3 (α) + T5 (β),     µ = s∗ λ.
27 |
28 |
29 | PROVED. 命题 2：上述 pushforward 正是任务中的 µq
30 |
31 | 若 q = bv d、(d, b) = 1，则 Tb mod q 在一个大小为 ordd (b) 的 eventual cycle 上均匀分布；约定
32 | ord1 (b) = 1。
33 | 证明。 对实际整数指数 c ≥ v，bc ≡ 0 (mod bv )；其模 d 的值 以 ordd (b) 为周期。CRT 唯一
34 | 确定模 q 的 cycle。任意增长矩形 0 ≤ c < C、0 ≤ d < D 中，有限 preperiod 所占比例为
35 | Oq (C −1 + D−1 )，余下 periodic states 均匀。 对任务中的 HX ，用矩形 3c ≤ X/2、5d ≤ X/2
36 | 包住它；差集中的 pair 至少有一个 power 大于 X/4，这样的指数只有 O(1) 个，故差集大
37 | 小为 O(log X)，而矩形大小为 \x10 (log X)2 。 所以固定 q 的极限相同。此处不声称对增长的 q
38 | uniform。                                                             □
39 |
40 | PROVED. 必须保留的 boundary 区别
41 |
42 | 即使 α 恰是普通整数，T3 (α) 在 3‑adic coordinate 仍是 0， 不是实际整数 3α ；T5 同理。因而 µ
43 | 是大指数的 limiting law， 不是把所有有限小指数原样嵌入 G 的 counting measure。
~~~~

</details>

实例见 `AC.Small.eventual120`。

## F8 · `AC.Limit.powerAt_eventual`

[`A303656lean/Eventual.lean` L45](A303656lean/Eventual.lean#L45)

```lean
theorem powerAt_eventual (q : ℕ+) (b j : ℕ) (hj : q.val ≤ j) :
    powerAt q b j = (b : ZMod q.val)^j
```

```text
AC.Limit.powerAt_eventual : ∀ (q : ℕ+) (b j : ℕ), ↑q ≤ j → AC.Limit.powerAt q b j = ↑b ^ j
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

比原文所需的这一步更强。[A2 原文 PDF 第 4 页 L17–43（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=4) 原文「其中第二行通过 α mod ord_{pᵏ}(b) 在各有限深度定义，彼此相容。它是连续映射。」固定 q 的充分界，j≥q 时与普通幂相等。原文更小的起始指数不是这里的结论。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 4 页 L17–43 原文摘录</summary>

~~~~text
17 |    b 定义 Tb (α) ∈ G：
18 | 对α∈Z                                             
19 |                                                  0,      p = b,
20 |                                    (Tb (α))p =
21 |                                                   bα ,   p 6= b,
22 |
23 | 其中第二行通过 α mod ordpk (b) 在各有限深度定义，彼此相容。 它是连续映射。令
24 |
25 |                       b2,
26 |                     E=Z     λ = H ⊗ H,    s(α, β) = T3 (α) + T5 (β),     µ = s∗ λ.
27 |
28 |
29 | PROVED. 命题 2：上述 pushforward 正是任务中的 µq
30 |
31 | 若 q = bv d、(d, b) = 1，则 Tb mod q 在一个大小为 ordd (b) 的 eventual cycle 上均匀分布；约定
32 | ord1 (b) = 1。
33 | 证明。 对实际整数指数 c ≥ v，bc ≡ 0 (mod bv )；其模 d 的值 以 ordd (b) 为周期。CRT 唯一
34 | 确定模 q 的 cycle。任意增长矩形 0 ≤ c < C、0 ≤ d < D 中，有限 preperiod 所占比例为
35 | Oq (C −1 + D−1 )，余下 periodic states 均匀。 对任务中的 HX ，用矩形 3c ≤ X/2、5d ≤ X/2
36 | 包住它；差集中的 pair 至少有一个 power 大于 X/4，这样的指数只有 O(1) 个，故差集大
37 | 小为 O(log X)，而矩形大小为 \x10 (log X)2 。 所以固定 q 的极限相同。此处不声称对增长的 q
38 | uniform。                                                             □
39 |
40 | PROVED. 必须保留的 boundary 区别
41 |
42 | 即使 α 恰是普通整数，T3 (α) 在 3‑adic coordinate 仍是 0， 不是实际整数 3α ；T5 同理。因而 µ
43 | 是大指数的 limiting law， 不是把所有有限小指数原样嵌入 G 的 counting measure。
~~~~

</details>

实例见 `AC.Small.eventual120`。

## F8 · `AC.Limit.continuous_eventualPower`

[`A303656lean/Eventual.lean` L77](A303656lean/Eventual.lean#L77)

```lean
theorem continuous_eventualPower (b : ℕ) : Continuous (eventualPower b)
```

```text
AC.Limit.continuous_eventualPower : ∀ (b : ℕ), Continuous (AC.Limit.eventualPower b)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

[A2 原文 PDF 第 4 页 L17–43（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=4) 原文「其中第二行通过 α mod ord_{pᵏ}(b) 在各有限深度定义，彼此相容。它是连续映射。」T_b 的连续性，推广到任意自然数底数。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 4 页 L17–43 原文摘录</summary>

~~~~text
17 |    b 定义 Tb (α) ∈ G：
18 | 对α∈Z                                             
19 |                                                  0,      p = b,
20 |                                    (Tb (α))p =
21 |                                                   bα ,   p 6= b,
22 |
23 | 其中第二行通过 α mod ordpk (b) 在各有限深度定义，彼此相容。 它是连续映射。令
24 |
25 |                       b2,
26 |                     E=Z     λ = H ⊗ H,    s(α, β) = T3 (α) + T5 (β),     µ = s∗ λ.
27 |
28 |
29 | PROVED. 命题 2：上述 pushforward 正是任务中的 µq
30 |
31 | 若 q = bv d、(d, b) = 1，则 Tb mod q 在一个大小为 ordd (b) 的 eventual cycle 上均匀分布；约定
32 | ord1 (b) = 1。
33 | 证明。 对实际整数指数 c ≥ v，bc ≡ 0 (mod bv )；其模 d 的值 以 ordd (b) 为周期。CRT 唯一
34 | 确定模 q 的 cycle。任意增长矩形 0 ≤ c < C、0 ≤ d < D 中，有限 preperiod 所占比例为
35 | Oq (C −1 + D−1 )，余下 periodic states 均匀。 对任务中的 HX ，用矩形 3c ≤ X/2、5d ≤ X/2
36 | 包住它；差集中的 pair 至少有一个 power 大于 X/4，这样的指数只有 O(1) 个，故差集大
37 | 小为 O(log X)，而矩形大小为 \x10 (log X)2 。 所以固定 q 的极限相同。此处不声称对增长的 q
38 | uniform。                                                             □
39 |
40 | PROVED. 必须保留的 boundary 区别
41 |
42 | 即使 α 恰是普通整数，T3 (α) 在 3‑adic coordinate 仍是 0， 不是实际整数 3α ；T5 同理。因而 µ
43 | 是大指数的 limiting law， 不是把所有有限小指数原样嵌入 G 的 counting measure。
~~~~

</details>

实例见 `AC.Small.eventual120`。

## F8 · `AC.Limit.proj_power_large`

[`A303656lean/Eventual.lean` L91](A303656lean/Eventual.lean#L91)

```lean
theorem proj_power_large (q : ℕ+) (b j : ℕ) (hj : q.val ≤ j) :
    proj q (eventualPower b (embed j)) = (b:ZMod q.val)^j
```

```text
AC.Limit.proj_power_large : ∀ (q : ℕ+) (b j : ℕ),
  ↑q ≤ j → (AC.Limit.proj q) (AC.Limit.eventualPower b (AC.Limit.embed ↑j)) = ↑b ^ j
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

比原文所需的这一步更强。[A2 原文 PDF 第 4 页 L17–43（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=4) 原文「其中第二行通过 α mod ord_{pᵏ}(b) 在各有限深度定义，彼此相容。它是连续映射。」嵌入大整数时的定模公式。未将任意小指数都认作普通幂。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 4 页 L17–43 原文摘录</summary>

~~~~text
17 |    b 定义 Tb (α) ∈ G：
18 | 对α∈Z                                             
19 |                                                  0,      p = b,
20 |                                    (Tb (α))p =
21 |                                                   bα ,   p 6= b,
22 |
23 | 其中第二行通过 α mod ordpk (b) 在各有限深度定义，彼此相容。 它是连续映射。令
24 |
25 |                       b2,
26 |                     E=Z     λ = H ⊗ H,    s(α, β) = T3 (α) + T5 (β),     µ = s∗ λ.
27 |
28 |
29 | PROVED. 命题 2：上述 pushforward 正是任务中的 µq
30 |
31 | 若 q = bv d、(d, b) = 1，则 Tb mod q 在一个大小为 ordd (b) 的 eventual cycle 上均匀分布；约定
32 | ord1 (b) = 1。
33 | 证明。 对实际整数指数 c ≥ v，bc ≡ 0 (mod bv )；其模 d 的值 以 ordd (b) 为周期。CRT 唯一
34 | 确定模 q 的 cycle。任意增长矩形 0 ≤ c < C、0 ≤ d < D 中，有限 preperiod 所占比例为
35 | Oq (C −1 + D−1 )，余下 periodic states 均匀。 对任务中的 HX ，用矩形 3c ≤ X/2、5d ≤ X/2
36 | 包住它；差集中的 pair 至少有一个 power 大于 X/4，这样的指数只有 O(1) 个，故差集大
37 | 小为 O(log X)，而矩形大小为 \x10 (log X)2 。 所以固定 q 的极限相同。此处不声称对增长的 q
38 | uniform。                                                             □
39 |
40 | PROVED. 必须保留的 boundary 区别
41 |
42 | 即使 α 恰是普通整数，T3 (α) 在 3‑adic coordinate 仍是 0， 不是实际整数 3α ；T5 同理。因而 µ
43 | 是大指数的 limiting law， 不是把所有有限小指数原样嵌入 G 的 counting measure。
~~~~

</details>

实例见 `AC.Small.eventual120`。

## F8 · `AC.Limit.output_integral`

[`A303656lean/Output.lean` L91](A303656lean/Output.lean#L91)

```lean
theorem output_integral (q : ℕ+) (g : ZMod q.val → ℝ) :
    (∫ x, g (proj q x) ∂rho) =
      avg (fun i => avg (fun j => avg (fun u => avg (fun v => g (valueAt q i j u v)))))
```

```text
AC.Limit.output_integral : ∀ (q : ℕ+) (g : ZMod ↑q → ℝ),
  ∫ (x : AC.Limit.Zhat), g ((AC.Limit.proj q) x) ∂AC.Limit.rho =
    AC.avg fun i => AC.avg fun j => AC.avg fun u => AC.avg fun v => g (AC.Limit.valueAt q i j u v)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

与该处有限商公式等价。[A2 原文 PDF 第 4 页 L23–26（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=4) 与 [A2 原文 PDF 第 4 页 L48–52（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=4)。用四个独立 Haar 输入直接计算和的分布，等于原文两个独立分布的卷积在有限商上的积分，任意实测试函数。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 4 页 L23–26 原文摘录</summary>

~~~~text
23 | 其中第二行通过 α mod ordpk (b) 在各有限深度定义，彼此相容。 它是连续映射。令
24 |
25 |                       b2,
26 |                     E=Z     λ = H ⊗ H,    s(α, β) = T3 (α) + T5 (β),     µ = s∗ λ.
~~~~

</details>

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 4 页 L48–52 原文摘录</summary>

~~~~text
48 | 设 U, V 独立 Haar 于 G，ν = Law(U 2 + V 2 ) =             p νp 。 仍按任务定义
49 |
50 |                               1
51 |                       βq (y) = #{(u, v) mod q : u2 + v 2 ≡ y        (mod q)}.
52 |                               q
~~~~

</details>

实例见 `AC.Small.law120`、`AC.Small.eventual120`。

## F8 · `AC.Limit.summand_beta`

[`A303656lean/Marginal.lean` L16](A303656lean/Marginal.lean#L16)

```lean
theorem summand_beta (q : ℕ+) (a : ZMod q.val) (i j : ℕ) :
    summand q.val a.val i j =
      beta (a - powerAt q 3 i - powerAt q 5 j)
```

```text
AC.Limit.summand_beta : ∀ (q : ℕ+) (a : ZMod ↑q) (i j : ℕ),
  AC.Local.summand (↑q) (↑a.val) i j = AC.Local.beta (a - AC.Limit.powerAt q 3 i - AC.Limit.powerAt q 5 j)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

与该处有限商公式等价。[A2 原文 PDF 第 4 页 L48–52（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=4) 原文 β_q(y)=q⁻¹#{(u,v) mod q : u²+v²≡y (mod q)}。F7 局部乘积等于对真实组合余数取 β_q，同一对指数传递到所有素数。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 4 页 L48–52 原文摘录</summary>

~~~~text
48 | 设 U, V 独立 Haar 于 G，ν = Law(U 2 + V 2 ) =             p νp 。 仍按任务定义
49 |
50 |                               1
51 |                       βq (y) = #{(u, v) mod q : u2 + v 2 ≡ y        (mod q)}.
52 |                               q
~~~~

</details>

实例见 `AC.Small.law120`、`AC.Small.eventual120`。

## F8 · `AC.Limit.finite_count`

[`A303656lean/Marginal.lean` L24](A303656lean/Marginal.lean#L24)

```lean
theorem finite_count (q : ℕ+) (a : ZMod q.val) :
    F q.val a.val = q.val *
      avg (fun i => avg (fun j => avg (fun u =>
        avg (fun v => bit (valueAt q i j u v = a)))))
```

```text
AC.Limit.finite_count : ∀ (q : ℕ+) (a : ZMod ↑q),
  AC.Local.F ↑q ↑a.val =
    ↑↑q * AC.avg fun i => AC.avg fun j => AC.avg fun u => AC.avg fun v => AC.bit (AC.Limit.valueAt q i j u v = a)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

实际 profile 的等价计数式，q 倍的有限均匀概率，同时涉及两个指数、两个平方变量。

实例见 `AC.Small.law120`、`AC.Small.eventual120`。

## F8 · `AC.Limit.rho_cylinder`

[`A303656lean/Marginal.lean` L42](A303656lean/Marginal.lean#L42)

```lean
theorem rho_cylinder (q : ℕ+) (a : ZMod q.val) :
    F q.val a.val = q.val * rho.real (cylinder q a)
```

```text
AC.Limit.rho_cylinder : ∀ (q : ℕ+) (a : ZMod ↑q), AC.Local.F ↑q ↑a.val = ↑↑q * AC.Limit.rho.real (AC.Limit.cylinder q a)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

R2 第 9 行的等价式 F_q(a)=qρ(a+qℤ̂)。ρ 用四个独立 Haar 输入的像测度定义。已证概率归一化。

实例见 `AC.Small.law120`、`AC.Small.eventual120`。

## F8 · `AC.Limit.finite_eq_mass`

[`A303656lean/Marginal.lean` L53](A303656lean/Marginal.lean#L53)

```lean
theorem finite_eq_mass (q : ℕ+) (x : Zhat) :
    finite q x = Real.pi * (q.val * rho.real (cylinder q (proj q x)))
```

```text
AC.Limit.finite_eq_mass : ∀ (q : ℕ+) (x : AC.Limit.Zhat),
  AC.Limit.finite q x = Real.pi * (↑↑q * AC.Limit.rho.real (AC.Limit.cylinder q ((AC.Limit.proj q) x)))
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

等价，明确 F7 的 f_q=πF_q，实数 π>0，归一因子没有省略。

实例见 `AC.Small.law120`、`AC.Small.eventual120`。

## F8 · `AC.Limit.finite_zero_iff`

[`A303656lean/Marginal.lean` L57](A303656lean/Marginal.lean#L57)

```lean
theorem finite_zero_iff (q : ℕ+) (x : Zhat) :
    finite q x = 0 ↔ rho (cylinder q (proj q x)) = 0
```

```text
AC.Limit.finite_zero_iff : ∀ (q : ℕ+) (x : AC.Limit.Zhat),
  AC.Limit.finite q x = 0 ↔ AC.Limit.rho (AC.Limit.cylinder q ((AC.Limit.proj q) x)) = 0
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

有限模数下的零值等价于输出柱集为零测集，正因子不影响。

实例见 `AC.Small.law120`、`AC.Small.eventual120`。

## F8 · `AC.Limit.K_eq_range`

[`A303656lean/OutputSupport.lean` L17](A303656lean/OutputSupport.lean#L17)

```lean
theorem K_eq_range : K = Set.range output
```

```text
AC.Limit.K_eq_range : AC.Limit.K = Set.range AC.Limit.output
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

原文支集定义的等价描述。连续映射在紧空间上的像闭，输入测度对所有非空开集赋正质量。

实例见 `AC.Small.law120`、`AC.Small.eventual120`。

## F8 · `AC.Limit.support_finite`

[`A303656lean/OutputSupport.lean` L52](A303656lean/OutputSupport.lean#L52)

```lean
theorem support_finite : finiteZeros = Kᶜ
```

```text
AC.Limit.support_finite : AC.Limit.finiteZeros = AC.Limit.Kᶜ
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

与原文的支集等式等价。[A2 原文 PDF 第 13 页 L40–42（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13) 的点态等式。用阶乘模数的柱集构造邻域基，不依赖 L² 收敛。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L40–42 原文摘录</summary>

~~~~text
40 | 每个右侧 cylinder 是 open 且 ρ‑null，所以在 supp ρ 之外。 反过来，support 外的点有一个
41 | ρ‑null finite cylinder 邻域，故属于右侧。 配合 (19) 得 (1)。 最后，G \ K open；非空 open set
42 | 的 Haar measure 严格正， 所以 H(G \ K) = 0 当且仅当 K = G，得到 (2)。                 □
~~~~

</details>

实例见 `AC.Small.law120`、`AC.Small.eventual120`。

## F8 · `AC.Limit.LP_iff_full`

[`A303656lean/OutputSupport.lean` L65](A303656lean/OutputSupport.lean#L65)

```lean
theorem LP_iff_full : Local.LP ↔ K = Set.univ
```

```text
AC.Limit.LP_iff_full : AC.Local.LP ↔ AC.Limit.K = Set.univ
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

等价于原文 LP ⇔ K=G 部分，点态支集公式已经足够。

实例见 `AC.Small.law120`、`AC.Small.eventual120`。

## F8 · `AC.Limit.LP_iff_surjective`

[`A303656lean/OutputSupport.lean` L69](A303656lean/OutputSupport.lean#L69)

```lean
theorem LP_iff_surjective : Local.LP ↔ Function.Surjective output
```

```text
AC.Limit.LP_iff_surjective : AC.Local.LP ↔ Function.Surjective AC.Limit.output
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

用已经证明的紧像公式把满支集改写为实际输出映射满射，等价。

实例见 `AC.Small.law120`、`AC.Small.eventual120`。

## F8 · `AC.Limit.off_support_zero`

[`A303656lean/OutputSupport.lean` L72](A303656lean/OutputSupport.lean#L72)

```lean
theorem off_support_zero : Kᶜ ⊆ zeroSet
```

```text
AC.Limit.off_support_zero : AC.Limit.Kᶜ ⊆ AC.Limit.zeroSet
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

比原文所需的这一步更强。点态包含 Kᶜ ⊆ {f∞=0}。原文只要求几乎处处，此方向用有限零值传播得到逐点结论。

实例见 `AC.Small.law120`、`AC.Small.eventual120`。

## F8 · `AC.Limit.zeroLaw_on_K`

[`A303656lean/OutputSupport.lean` L76](A303656lean/OutputSupport.lean#L76)

```lean
theorem zeroLaw_on_K : ZeroLaw ↔ H (zeroSet ∩ K) = 0
```

```text
AC.Limit.zeroLaw_on_K : AC.Limit.ZeroLaw ↔ AC.Limit.H (AC.Limit.zeroSet ∩ AC.Limit.K) = 0
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–48](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L48)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.
~~~~

等价，不是对 ZeroLaw 的证明。留下的集合恰为支集内仍满足 f∞=0 的点。

实例见 `AC.Small.law120`、`AC.Small.eventual120`。

## F8 · `AC.Limit.test_dvd`

[`A303656lean/FiniteProjection.lean` L45](A303656lean/FiniteProjection.lean#L45)

```lean
theorem test_dvd {d q : ℕ+} (hd : d.val ∣ q.val) (g : ZMod d.val → ℝ) :
    (∫ x, finite q x * g (proj d x) ∂H) = Real.pi * ∫ x, g (proj d x) ∂rho
```

```text
@AC.Limit.test_dvd : ∀ {d q : ℕ+},
  ↑d ∣ ↑q →
    ∀ (g : ZMod ↑d → ℝ),
      ∫ (x : AC.Limit.Zhat), AC.Limit.finite q x * g ((AC.Limit.proj d) x) ∂AC.Limit.H =
        Real.pi * ∫ (x : AC.Limit.Zhat), g ((AC.Limit.proj d) x) ∂AC.Limit.rho
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

与该处有限商公式等价。[原文 PDF 第 18 页 L29–42（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18) 原文 (18) E_H(f_{q′} | n mod q)=f_q。在所有较粗商函数上测试，公共积分以实际输出测度书写。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L29–42 原文摘录</summary>

~~~~text
29 | Step 3: exact conditional expectation. 若 q ′ = kq，每个 (u, v) mod q 有 k 2 个 lifts，故
30 |                                    1     X
31 |                                                    βq′ (a′ ) = βq (a).
32 |                                    k
33 |                                        a′ ≡a (q)
34 |
35 | 结合 µq′ 的 pushforward 为 µq ，
36 |
37 |                                    EH (fq′ | n mod q) = fq .                                     (18)
38 |               P
39 | fq ≥ 0，且 q −1 a fq (a) = π。因此 fj! 是 L2 ‑bounded martingale。由 martingale conver‑
40 | gence theorem，它在 L2 与 a.e. 收敛到非负 f∞ ；L1 convergence 保持 mean，L2 conver‑
41 | gence 保持 norm，结合(17)得到所述 π 和 C。因为 factorial sigma‑fields 生成 profinite
42 | Borel sigma‑field，没有遗留的 finite‑modulus coordinate。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.law120`。

## F8 · `AC.Limit.finite_mean`

[`A303656lean/FiniteProjection.lean` L52](A303656lean/FiniteProjection.lean#L52)

```lean
theorem finite_mean (q : ℕ+) : (∫ x, finite q x ∂H) = Real.pi
```

```text
AC.Limit.finite_mean : ∀ (q : ℕ+), ∫ (x : AC.Limit.Zhat), AC.Limit.finite q x ∂AC.Limit.H = Real.pi
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

[原文 PDF 第 18 页 L39（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18) 原文「q⁻¹∑_a f_q(a)=π」。等价 Haar 积分式。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L39–39 原文摘录</summary>

~~~~text
39 | fq ≥ 0，且 q −1 a fq (a) = π。因此 fj! 是 L2 ‑bounded martingale。由 martingale conver‑
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.law120`。

## F8 · `AC.Limit.mixed`

[`A303656lean/FiniteProjection.lean` L57](A303656lean/FiniteProjection.lean#L57)

```lean
theorem mixed {d q : ℕ+} (hd : d.val ∣ q.val) :
    (∫ x, finite q x * finite d x ∂H) = second d
```

```text
@AC.Limit.mixed : ∀ {d q : ℕ+},
  ↑d ∣ ↑q → ∫ (x : AC.Limit.Zhat), AC.Limit.finite q x * AC.Limit.finite d x ∂AC.Limit.H = AC.Limit.second d
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

仅此条不足以推出原结论。[原文 PDF 第 18 页 L29–42（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18) 原文 (18) E_H(f_{q′} | n mod q)=f_q。以较粗层函数自身作测试函数，得到两层内积等式。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L29–42 原文摘录</summary>

~~~~text
29 | Step 3: exact conditional expectation. 若 q ′ = kq，每个 (u, v) mod q 有 k 2 个 lifts，故
30 |                                    1     X
31 |                                                    βq′ (a′ ) = βq (a).
32 |                                    k
33 |                                        a′ ≡a (q)
34 |
35 | 结合 µq′ 的 pushforward 为 µq ，
36 |
37 |                                    EH (fq′ | n mod q) = fq .                                     (18)
38 |               P
39 | fq ≥ 0，且 q −1 a fq (a) = π。因此 fj! 是 L2 ‑bounded martingale。由 martingale conver‑
40 | gence theorem，它在 L2 与 a.e. 收敛到非负 f∞ ；L1 convergence 保持 mean，L2 conver‑
41 | gence 保持 norm，结合(17)得到所述 π 和 C。因为 factorial sigma‑fields 生成 profinite
42 | Borel sigma‑field，没有遗留的 finite‑modulus coordinate。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.law120`。

## F8 · `AC.Limit.difference`

[`A303656lean/FiniteProjection.lean` L67](A303656lean/FiniteProjection.lean#L67)

```lean
theorem difference {d q : ℕ+} (hd : d.val ∣ q.val) :
    (∫ x, (finite q x - finite d x)^2 ∂H) = second q - second d
```

```text
@AC.Limit.difference : ∀ {d q : ℕ+},
  ↑d ∣ ↑q →
    ∫ (x : AC.Limit.Zhat), (AC.Limit.finite q x - AC.Limit.finite d x) ^ 2 ∂AC.Limit.H =
      AC.Limit.second q - AC.Limit.second d
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

仅此条不足以推出原结论。[原文 PDF 第 18 页 L29–42（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18) 原文 (18) E_H(f_{q′} | n mod q)=f_q。有限层的平方差版本。适用于任意整除关系。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L29–42 原文摘录</summary>

~~~~text
29 | Step 3: exact conditional expectation. 若 q ′ = kq，每个 (u, v) mod q 有 k 2 个 lifts，故
30 |                                    1     X
31 |                                                    βq′ (a′ ) = βq (a).
32 |                                    k
33 |                                        a′ ≡a (q)
34 |
35 | 结合 µq′ 的 pushforward 为 µq ，
36 |
37 |                                    EH (fq′ | n mod q) = fq .                                     (18)
38 |               P
39 | fq ≥ 0，且 q −1 a fq (a) = π。因此 fj! 是 L2 ‑bounded martingale。由 martingale conver‑
40 | gence theorem，它在 L2 与 a.e. 收敛到非负 f∞ ；L1 convergence 保持 mean，L2 conver‑
41 | gence 保持 norm，结合(17)得到所述 π 和 C。因为 factorial sigma‑fields 生成 profinite
42 | Borel sigma‑field，没有遗留的 finite‑modulus coordinate。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.law120`。

## F8 · `AC.Limit.second_mono`

[`A303656lean/FiniteProjection.lean` L81](A303656lean/FiniteProjection.lean#L81)

```lean
theorem second_mono {d q : ℕ+} (hd : d.val ∣ q.val) : second d ≤ second q
```

```text
@AC.Limit.second_mono : ∀ {d q : ℕ+}, ↑d ∣ ↑q → AC.Limit.second d ≤ AC.Limit.second q
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

仅此条不足以推出原结论。二阶矩随模数整除单调。这里是期望的单调性，不把 V 的局部核当作逐点单调。[原文 PDF 第 18 页 L20–24（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18)

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L20–24 原文摘录</summary>

~~~~text
20 |                                   Kj! (T ) −→           κ2 (T )V (T ).
21 |                                                      π2
22 | Dominated convergence 因而给出
23 |                                            kfj! k22 −→ C.                                        (17)
24 | 这里不假设 Kpa (T ) 随 a pointwise monotone；实际并非总是如此。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.law120`。

## F8 · `AC.Limit.finite_setIntegral`

[`A303656lean/QuotientSets.lean` L36](A303656lean/QuotientSets.lean#L36)

```lean
theorem finite_setIntegral {d q : ℕ+} (hd : d.val ∣ q.val) {s : Set Zhat}
    (hs : MeasurableSet[classes d] s) :
    (∫ x in s, finite q x ∂H) = Real.pi * rho.real s
```

```text
@AC.Limit.finite_setIntegral : ∀ {d q : ℕ+},
  ↑d ∣ ↑q →
    ∀ {s : Set AC.Limit.Zhat},
      MeasurableSet s → ∫ (x : AC.Limit.Zhat) in s, AC.Limit.finite q x ∂AC.Limit.H = Real.pi * AC.Limit.rho.real s
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

与该处有限商公式等价。[原文 PDF 第 18 页 L29–42（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18) 原文 (18) E_H(f_{q′} | n mod q)=f_q。较粗层上任意可测事件的积分，含 π 因子。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L29–42 原文摘录</summary>

~~~~text
29 | Step 3: exact conditional expectation. 若 q ′ = kq，每个 (u, v) mod q 有 k 2 个 lifts，故
30 |                                    1     X
31 |                                                    βq′ (a′ ) = βq (a).
32 |                                    k
33 |                                        a′ ≡a (q)
34 |
35 | 结合 µq′ 的 pushforward 为 µq ，
36 |
37 |                                    EH (fq′ | n mod q) = fq .                                     (18)
38 |               P
39 | fq ≥ 0，且 q −1 a fq (a) = π。因此 fj! 是 L2 ‑bounded martingale。由 martingale conver‑
40 | gence theorem，它在 L2 与 a.e. 收敛到非负 f∞ ；L1 convergence 保持 mean，L2 conver‑
41 | gence 保持 norm，结合(17)得到所述 π 和 C。因为 factorial sigma‑fields 生成 profinite
42 | Borel sigma‑field，没有遗留的 finite‑modulus coordinate。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.law120`。

## F8 · `AC.Limit.cond_finite`

[`A303656lean/Expectation.lean` L17](A303656lean/Expectation.lean#L17)

```lean
theorem cond_finite {d q : ℕ+} (hd : d.val ∣ q.val) :
    H[finite q | classes d] =ᵐ[H] finite d
```

```text
@AC.Limit.cond_finite : ∀ {d q : ℕ+},
  ↑d ∣ ↑q → AC.Limit.H[AC.Limit.finite q | AC.Limit.classes d] =ᵐ[AC.Limit.H] AC.Limit.finite d
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

[原文 PDF 第 18 页 L29–42（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18) 原文 (18) E_H(f_{q′} | n mod q)=f_q。原式，使用 Mathlib 的条件期望，等号为 H 几乎处处。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L29–42 原文摘录</summary>

~~~~text
29 | Step 3: exact conditional expectation. 若 q ′ = kq，每个 (u, v) mod q 有 k 2 个 lifts，故
30 |                                    1     X
31 |                                                    βq′ (a′ ) = βq (a).
32 |                                    k
33 |                                        a′ ≡a (q)
34 |
35 | 结合 µq′ 的 pushforward 为 µq ，
36 |
37 |                                    EH (fq′ | n mod q) = fq .                                     (18)
38 |               P
39 | fq ≥ 0，且 q −1 a fq (a) = π。因此 fj! 是 L2 ‑bounded martingale。由 martingale conver‑
40 | gence theorem，它在 L2 与 a.e. 收敛到非负 f∞ ；L1 convergence 保持 mean，L2 conver‑
41 | gence 保持 norm，结合(17)得到所述 π 和 C。因为 factorial sigma‑fields 生成 profinite
42 | Borel sigma‑field，没有遗留的 finite‑modulus coordinate。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.law120`。

## F8 · `AC.Limit.residue_Borel`

[`A303656lean/Expectation.lean` L56](A303656lean/Expectation.lean#L56)

```lean
theorem residue_Borel :
    (inferInstance : MeasurableSpace Zhat) = MeasurableSpace.generateFrom residueEvents
```

```text
AC.Limit.residue_Borel : inferInstance = MeasurableSpace.generateFrom AC.Limit.residueEvents
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

与该处有限商公式等价。[原文 PDF 第 18 页 L39–42（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18) 原文「factorial sigma‑fields 生成 profinite Borel sigma‑field」。由所有有限余类事件生成，证明只用了阶乘邻域基。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L39–42 原文摘录</summary>

~~~~text
39 | fq ≥ 0，且 q −1 a fq (a) = π。因此 fj! 是 L2 ‑bounded martingale。由 martingale conver‑
40 | gence theorem，它在 L2 与 a.e. 收敛到非负 f∞ ；L1 convergence 保持 mean，L2 conver‑
41 | gence 保持 norm，结合(17)得到所述 π 和 C。因为 factorial sigma‑fields 生成 profinite
42 | Borel sigma‑field，没有遗留的 finite‑modulus coordinate。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.law120`。

## F8 · `AC.Limit.along_martingale`

[`A303656lean/Martingale.lean` L17](A303656lean/Martingale.lean#L17)

```lean
theorem along_martingale : Martingale along levels H
```

```text
AC.Limit.along_martingale : MeasureTheory.Martingale AC.Limit.along AC.Limit.levels AC.Limit.H
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

仅此条不足以推出原结论。[原文 PDF 第 18 页 L29–42（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18) 原文 (18) E_H(f_{q′} | n mod q)=f_q。无条件证明实际 f_{j!} 过程是鞅。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L29–42 原文摘录</summary>

~~~~text
29 | Step 3: exact conditional expectation. 若 q ′ = kq，每个 (u, v) mod q 有 k 2 个 lifts，故
30 |                                    1     X
31 |                                                    βq′ (a′ ) = βq (a).
32 |                                    k
33 |                                        a′ ≡a (q)
34 |
35 | 结合 µq′ 的 pushforward 为 µq ，
36 |
37 |                                    EH (fq′ | n mod q) = fq .                                     (18)
38 |               P
39 | fq ≥ 0，且 q −1 a fq (a) = π。因此 fj! 是 L2 ‑bounded martingale。由 martingale conver‑
40 | gence theorem，它在 L2 与 a.e. 收敛到非负 f∞ ；L1 convergence 保持 mean，L2 conver‑
41 | gence 保持 norm，结合(17)得到所述 π 和 C。因为 factorial sigma‑fields 生成 profinite
42 | Borel sigma‑field，没有遗留的 finite‑modulus coordinate。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.law120`。

## F8 · `AC.Limit.bounded_one`

[`A303656lean/Martingale.lean` L20](A303656lean/Martingale.lean#L20)

```lean
theorem bounded_one : (⨆ j, eLpNorm (along j) 1 H) < ∞
```

```text
AC.Limit.bounded_one : ⨆ j, MeasureTheory.eLpNorm (AC.Limit.along j) 1 AC.Limit.H < ⊤
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

仅此条不足以推出原结论。[原文 PDF 第 18 页 L29–42（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18) 原文 (18) E_H(f_{q′} | n mod q)=f_q。使用 f_q≥0 与均值 π，得到一致 L¹ 上界。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L29–42 原文摘录</summary>

~~~~text
29 | Step 3: exact conditional expectation. 若 q ′ = kq，每个 (u, v) mod q 有 k 2 个 lifts，故
30 |                                    1     X
31 |                                                    βq′ (a′ ) = βq (a).
32 |                                    k
33 |                                        a′ ≡a (q)
34 |
35 | 结合 µq′ 的 pushforward 为 µq ，
36 |
37 |                                    EH (fq′ | n mod q) = fq .                                     (18)
38 |               P
39 | fq ≥ 0，且 q −1 a fq (a) = π。因此 fj! 是 L2 ‑bounded martingale。由 martingale conver‑
40 | gence theorem，它在 L2 与 a.e. 收敛到非负 f∞ ；L1 convergence 保持 mean，L2 conver‑
41 | gence 保持 norm，结合(17)得到所述 π 和 C。因为 factorial sigma‑fields 生成 profinite
42 | Borel sigma‑field，没有遗留的 finite‑modulus coordinate。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.law120`。

## F8 · `AC.Limit.along_ae`

[`A303656lean/Martingale.lean` L25](A303656lean/Martingale.lean#L25)

```lean
theorem along_ae : ∀ᵐ x ∂H, Tendsto (fun j => along j x) atTop (𝓝 (limit x))
```

```text
AC.Limit.along_ae : ∀ᵐ (x : AC.Limit.Zhat) ∂AC.Limit.H,
  Filter.Tendsto (fun j => AC.Limit.along j x) Filter.atTop (nhds (AC.Limit.limit x))
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

仅此条不足以推出原结论。[A2 原文 PDF 第 3 页 L25–27（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=3)「f_{j!}→f∞ := πF 于 L²(H) 及 Haar‑a.e.」。此处只证明几乎处处部分，使用 L¹ 有界鞅收敛，不需要二阶矩输入。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 3 页 L25–27 原文摘录</summary>

~~~~text
25 | 1. ρ = µ ∗ ν 有密度 F ∈ L2 (H)，F ≥ 0， F dH = 1。
26 | 2. 任务中的 fq /π 是 F 关于 x mod q 的 conditional expectation。 因而 fj! → f∞ := πF 于
27 |    L2 (H) 及 Haar‑a.e.。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.convergence_point`、`AC.Small.law120`。

## F8 · `AC.Limit.bound_iff`

[`A303656lean/L2Limit.lean` L28](A303656lean/L2Limit.lean#L28)

```lean
theorem bound_iff : SecondBound ↔ BddAbove (Set.range moment)
```

```text
AC.Limit.bound_iff : AC.Limit.SecondBound ↔ BddAbove (Set.range AC.Limit.moment)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

与 (17) 的有界性部分等价。所有正模数的一致界与只考虑阶乘的一致界相同，因为任一 q 整除 q!。[原文 PDF 第 18 页 L20–24（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18)

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L20–24 原文摘录</summary>

~~~~text
20 |                                   Kj! (T ) −→           κ2 (T )V (T ).
21 |                                                      π2
22 | Dominated convergence 因而给出
23 |                                            kfj! k22 −→ C.                                        (17)
24 | 这里不假设 Kpa (T ) 随 a pointwise monotone；实际并非总是如此。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.convergence_point`、`AC.Small.law120`。

## F8 · `AC.Limit.second_limit`

[`A303656lean/L2Limit.lean` L42](A303656lean/L2Limit.lean#L42)

```lean
theorem second_limit (h : Convergence) : Tendsto moment atTop (𝓝 C)
```

```text
AC.Limit.second_limit : AC.Limit.Convergence → Filter.Tendsto AC.Limit.moment Filter.atTop (nhds AC.Limit.C)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

比无条件的极限结论弱。[原文 PDF 第 29 页 L53–56（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29) (I.3) 第二等式 ‖F−f_q‖² = ‖F‖²−‖f_q‖²。在 Convergence 前提下，阶乘层二阶矩趋于 C，即极限函数平方积分。这里的 Convergence 前提已由 AC.Limit.convergence 解除。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 29 页 L53–56 原文摘录</summary>

~~~~text
53 | 所以对每个 fixed q，
54 |
55 |                    lim kW − fq k22,X = kF − fq k2L2 (H) = kF k22 − kfq k22 .                       (I.3)
56 |                     X
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.convergence_point`、`AC.Small.law120`。

## F8 · `AC.Limit.energy_eq`

[`A303656lean/L2Limit.lean` L53](A303656lean/L2Limit.lean#L53)

```lean
theorem energy_eq (h : Convergence) (q : ℕ+) : energy q = C - second q
```

```text
AC.Limit.energy_eq : AC.Limit.Convergence → ∀ (q : ℕ+), AC.Limit.energy q = AC.Limit.C - AC.Limit.second q
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

比无条件的极限结论弱。[原文 PDF 第 29 页 L53–56（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29) (I.3) 第二等式 ‖F−f_q‖² = ‖F‖²−‖f_q‖²。原式，显式假定 Convergence，以有限层内积公式取极限。这里的 Convergence 前提已由 AC.Limit.convergence 解除。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 29 页 L53–56 原文摘录</summary>

~~~~text
53 | 所以对每个 fixed q，
54 |
55 |                    lim kW − fq k22,X = kF − fq k2L2 (H) = kF k22 − kfq k22 .                       (I.3)
56 |                     X
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.convergence_point`、`AC.Small.law120`。

## F8 · `AC.Limit.convergence_iff`

[`A303656lean/Martingale.lean` L38](A303656lean/Martingale.lean#L38)

```lean
theorem convergence_iff : Convergence ↔ SecondBound
```

```text
AC.Limit.convergence_iff : AC.Limit.Convergence ↔ AC.Limit.SecondBound
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[A2 原文 PDF 第 8 页 L23–27（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8) 原文「由 finite quotient projection，Fq = E_H[F | x mod q]」。证明完整 Convergence 等价于所有有限层的二阶矩有共同上界 SecondBound，未在本定理证明该界。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 8 页 L23–27 原文摘录</summary>

~~~~text
23 | 所有求和均为非负项，没有条件收敛重排。Plancherel 与 Fourier uniqueness 给 ρ = F H，F ∈
24 | L2 。由 finite quotient projection，Fq = EH [F | x mod q]； j! 的 sigma‑fields 增大生成 Borel
25 | sigma‑field，故 L2 martingale convergence 及 Lévy upward theorem 给 Fj! → F 于 L2 与
26 |                        R
27 | a.e.。 非负性、总质量及 f∞ = π 随即成立。                                                       □
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.convergence_point`、`AC.Small.law120`。

## F8 · `AC.Limit.cond_limit`

[`A303656lean/Expectation.lean` L26](A303656lean/Expectation.lean#L26)

```lean
theorem cond_limit (h : Convergence) (q : ℕ+) :
    H[limit | classes q] =ᵐ[H] finite q
```

```text
AC.Limit.cond_limit : AC.Limit.Convergence →
  ∀ (q : ℕ+), AC.Limit.H[AC.Limit.limit | AC.Limit.classes q] =ᵐ[AC.Limit.H] AC.Limit.finite q
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

比无条件的极限结论弱。[A2 原文 PDF 第 8 页 L23–27（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8) 原文「由 finite quotient projection，Fq = E_H[F | x mod q]」。取 f∞=πF，等价地用 f_q 表达，显式假设 Convergence。这里的 Convergence 前提已由 AC.Limit.convergence 解除。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 8 页 L23–27 原文摘录</summary>

~~~~text
23 | 所有求和均为非负项，没有条件收敛重排。Plancherel 与 Fourier uniqueness 给 ρ = F H，F ∈
24 | L2 。由 finite quotient projection，Fq = EH [F | x mod q]； j! 的 sigma‑fields 增大生成 Borel
25 | sigma‑field，故 L2 martingale convergence 及 Lévy upward theorem 给 Fj! → F 于 L2 与
26 |                        R
27 | a.e.。 非负性、总质量及 f∞ = π 随即成立。                                                       □
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.convergence_point`、`AC.Small.law120`。

## F8 · `AC.Limit.density_L2`

[`A303656lean/OutputDensity.lean` L18](A303656lean/OutputDensity.lean#L18)

```lean
theorem density_L2 (h : Convergence) : MemLp density 2 H
```

```text
AC.Limit.density_L2 : AC.Limit.Convergence → MeasureTheory.MemLp AC.Limit.density 2 AC.Limit.H
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

比无条件的极限结论弱。[A2 原文 PDF 第 3 页 L25–27（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=3) 原文 ρ=µ∗ν 的密度 F∈L²(H)。此处 density=f∞/π，显式假设收敛。这里的 Convergence 前提已由 AC.Limit.convergence 解除。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 3 页 L25–27 原文摘录</summary>

~~~~text
25 | 1. ρ = µ ∗ ν 有密度 F ∈ L2 (H)，F ≥ 0， F dH = 1。
26 | 2. 任务中的 fq /π 是 F 关于 x mod q 的 conditional expectation。 因而 fj! → f∞ := πF 于
27 |    L2 (H) 及 Haar‑a.e.。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.convergence_point`、`AC.Small.law120`。

## F8 · `AC.Limit.density_mean`

[`A303656lean/OutputDensity.lean` L23](A303656lean/OutputDensity.lean#L23)

```lean
theorem density_mean (h : Convergence) : (∫ x, density x ∂H) = 1
```

```text
AC.Limit.density_mean : AC.Limit.Convergence → ∫ (x : AC.Limit.Zhat), AC.Limit.density x ∂AC.Limit.H = 1
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

比无条件的极限结论弱。归一化结论 ∫F=1，显式假定收敛。[A2 原文 PDF 第 3 页 L25（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=3)这里的 Convergence 前提已由 AC.Limit.convergence 解除。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 3 页 L25–25 原文摘录</summary>

~~~~text
25 | 1. ρ = µ ∗ ν 有密度 F ∈ L2 (H)，F ≥ 0， F dH = 1。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.convergence_point`、`AC.Small.law120`。

## F8 · `AC.Limit.rho_withDensity`

[`A303656lean/OutputDensity.lean` L27](A303656lean/OutputDensity.lean#L27)

```lean
theorem rho_withDensity (h : Convergence) :
    rho = H.withDensity (fun x => ENNReal.ofReal (density x))
```

```text
AC.Limit.rho_withDensity : AC.Limit.Convergence →
  AC.Limit.rho = AC.Limit.H.withDensity fun x => ENNReal.ofReal (AC.Limit.density x)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

比无条件的极限结论弱。[原文 PDF 第 20 页 L7–16（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=20) 原文 d(µ∗λ)/dH=f∞/π，以 H.withDensity 表述，给定 Convergence 后从有限柱集积分推出测度相等。这里的 Convergence 前提已由 AC.Limit.convergence 解除。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 20 页 L7–16 原文摘录</summary>

~~~~text
 7 |                       b 2 经 norm map (u, v) 7→ u2 + v 2 的 pushforward。则
 8 | 令 λ 是 Haar measure on Z
 9 |
10 |                                                d(µ ∗ λ)
11 |                               µ ∗ λ
12 |  H,                = f∞ /π.
13 |                                                  dH
14 | 因为在每个 finite cylinder a mod q 上，λ 的 mass 为 βq (a)/q，故 µ∗λ 的 mass 为 fq (a)/(πq)；
15 | martingale limit 给出完全相同的 cylinder masses。有限 cylinders 决定 Borel probability
16 | measure，因而两者相等。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.convergence_point`、`AC.Small.law120`。

## F8 · `AC.Limit.rho_ac_support`

[`A303656lean/OutputDensity.lean` L53](A303656lean/OutputDensity.lean#L53)

```lean
theorem rho_ac_support (h : Convergence) : rho ≪ H.restrict K
```

```text
AC.Limit.rho_ac_support : AC.Limit.Convergence → AC.Limit.rho.AbsolutelyContinuous (AC.Limit.H.restrict AC.Limit.K)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

比无条件的极限结论弱。[A2 原文 PDF 第 3 页 L19–33（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=3) ρ 在支集上与 H 等价的一个方向，需要 Convergence。这里的 Convergence 前提已由 AC.Limit.convergence 解除。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 3 页 L19–33 原文摘录</summary>

~~~~text
19 | PROVED. 主定理 A：support 上的等价测度
20 |
21 | 记G = Zb = Q Zp ，H 为 normalized Haar。下文构造的 eventual‑power measure µ 与 norm
22 |              p
23 | measure ν = Law(U 2 + V 2 ) 满足：
24 |                                   R
25 | 1. ρ = µ ∗ ν 有密度 F ∈ L2 (H)，F ≥ 0， F dH = 1。
26 | 2. 任务中的 fq /π 是 F 关于 x mod q 的 conditional expectation。 因而 fj! → f∞ := πF 于
27 |    L2 (H) 及 Haar‑a.e.。
28 | 3. 对 K = supp ρ，有
29 |                                             [
30 |                     {f∞ = 0} = G \ K =          {x : fq (x mod q) = 0}   mod H‑null.               (1)
31 |                                          q≥1
32 |
33 | 这里 H|K 是限制测度，不要求再归一化。完整证明在第 2‑‑6 节。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.convergence_point`、`AC.Small.law120`。

## F8 · `AC.Limit.support_ac_iff`

[`A303656lean/OutputDensity.lean` L60](A303656lean/OutputDensity.lean#L60)

```lean
theorem support_ac_iff (h : Convergence) : H.restrict K ≪ rho ↔ ZeroLaw
```

```text
AC.Limit.support_ac_iff : AC.Limit.Convergence →
  ((AC.Limit.H.restrict AC.Limit.K).AbsolutelyContinuous AC.Limit.rho ↔ AC.Limit.ZeroLaw)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[A2 原文 PDF 第 3 页 L19–33（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=3) 在 Convergence 前提下，限制到支集的 Haar 测度对 ρ 绝对连续等价于零集公式。未推断此方向自动成立。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 3 页 L19–33 原文摘录</summary>

~~~~text
19 | PROVED. 主定理 A：support 上的等价测度
20 |
21 | 记G = Zb = Q Zp ，H 为 normalized Haar。下文构造的 eventual‑power measure µ 与 norm
22 |              p
23 | measure ν = Law(U 2 + V 2 ) 满足：
24 |                                   R
25 | 1. ρ = µ ∗ ν 有密度 F ∈ L2 (H)，F ≥ 0， F dH = 1。
26 | 2. 任务中的 fq /π 是 F 关于 x mod q 的 conditional expectation。 因而 fj! → f∞ := πF 于
27 |    L2 (H) 及 Haar‑a.e.。
28 | 3. 对 K = supp ρ，有
29 |                                             [
30 |                     {f∞ = 0} = G \ K =          {x : fq (x mod q) = 0}   mod H‑null.               (1)
31 |                                          q≥1
32 |
33 | 这里 H|K 是限制测度，不要求再归一化。完整证明在第 2‑‑6 节。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.convergence_point`、`AC.Small.law120`。

## F8 · `AC.Limit.A2_iff_bound_zero`

[`A303656lean/Martingale.lean` L41](A303656lean/Martingale.lean#L41)

```lean
theorem A2_iff_bound_zero : A2 ↔ SecondBound ∧ H (zeroSet ∩ K) = 0
```

```text
AC.Limit.A2_iff_bound_zero : AC.Limit.A2 ↔ AC.Limit.SecondBound ∧ AC.Limit.H (AC.Limit.zeroSet ∩ AC.Limit.K) = 0
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

与所列 A2 目标等价，精确拆成一致二阶矩界和支集内零集的测度为零。该改写本身无条件。

实例见 `AC.Small.projection120`、`AC.Small.convergence_point`、`AC.Small.law120`。

## F8 · `AC.Limit.I4a_difference`

[`A303656lean/Martingale.lean` L44](A303656lean/Martingale.lean#L44)

```lean
theorem I4a_difference (b : SecondBound) (h : I3) (q : ℕ+) {τ : ℝ} (ht : 0 < τ) :
    limsup window atTop ≤ H.real (small q τ) + (C - second q) / τ^2
```

```text
AC.Limit.I4a_difference : AC.Limit.SecondBound →
  AC.Limit.I3 →
    ∀ (q : ℕ+) {τ : ℝ},
      0 < τ →
        Filter.limsup AC.Limit.window Filter.atTop ≤
          AC.Limit.H.real (AC.Limit.small q τ) + (AC.Limit.C - AC.Limit.second q) / τ ^ 2
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

比无条件的极限结论弱。[原文 PDF 第 30 页 L36–40（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=30) 原式 (I.4a) 的分子为 C−‖f_q‖²。条件版，显式假设 SecondBound 与定模估计 I3。SecondBound 已由 AC.Quad.bounded 解除，I3 仍是算术假设。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 30 页 L36–40 原文摘录</summary>

~~~~text
36 | 更具体地，记 C = kF k22 。对每个 fixed q 和 fixed τ > 0，
37 |                                                                                    2
38 |                              1                                     C − kfq k2
39 |                    lim sup     #{n ∈ IX : R(n) = 0} ≤ H{fq ≤ τ } +            .                (I.4a)
40 |                      X       X                                        τ2
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.convergence_point`、`AC.Small.law120`。

## F8 · `AC.Limit.V_of_bound`

[`A303656lean/Martingale.lean` L49](A303656lean/Martingale.lean#L49)

```lean
theorem V_of_bound (b : SecondBound) (h : I3) : V
```

```text
AC.Limit.V_of_bound : AC.Limit.SecondBound → AC.Limit.I3 → AC.Limit.V
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

比无条件的极限结论弱。[原文 PDF 第 30 页 L31–51（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=30) V 的条件版，使用 SecondBound 代入已证明的 Convergence 等价式，另需算术输入 I3。SecondBound 已由 AC.Quad.bounded 解除，I3 仍是算术假设。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 30 页 L31–51 原文摘录</summary>

~~~~text
31 | W (n) 在 IX 上的 empirical law weakly converges 到 F 的 Haar law。特别地，
32 |                                           1
33 |                                 lim sup     #{n ∈ IX : R(n) = 0} ≤ η.                           (I.4)
34 |                                   X       X
35 |
36 | 更具体地，记 C = kF k22 。对每个 fixed q 和 fixed τ > 0，
37 |                                                                                    2
38 |                              1                                     C − kfq k2
39 |                    lim sup     #{n ∈ IX : R(n) = 0} ≤ H{fq ≤ τ } +            .                (I.4a)
40 |                      X       X                                        τ2
41 |
42 | 证明。 对 bounded Lipschitz function ϕ，固定 q 后，Cauchy–Schwarz 给出
43 |
44 |                     |EX ϕ(W ) − EX ϕ(fq )| ≤ (1 + o(1)) Lip(ϕ) kW − fq k2,X .
45 |                                                       R
46 | 固定 q 时整数 residue classes equidistribute，因此第二项趋于 ϕ(fq ) dH。先 X → ∞，再沿
47 | factorial moduli 令 q → ∞，利用 (I.3) 和 fq → F in L2 ，得到 weak convergence。
48 | 例如用 ϕε (t) = max(0, 1 − t/ε)，有 1W =0 ≤ ϕε (W )。先取 X → ∞，再取 ε ↓ 0，dominated
49 | convergence 给出 (I.4)。这没有把 shrinking threshold 放进 qualitative L2 estimate。
50 | (I.4a) 直接来自：在 W = 0, fq > τ 上有 |W − fq |2 > τ 2 ，然后使用 (I.3) 与 finite‑quotient
51 | equidistribution。
~~~~

</details>

实例见 `AC.Small.projection120`、`AC.Small.convergence_point`、`AC.Small.law120`。

## F8 · `AC.Romanoff.valuation_le`

[`A303656lean/LogDivisor.lean` L65](A303656lean/LogDivisor.lean#L65)

```lean
theorem valuation_le (N : ℕ) {p : ℕ} (hp : p.Prime) :
    valuation N p ≤ 2 * weight N / p
```

```text
AC.Romanoff.valuation_le : ∀ (N : ℕ) {p : ℕ}, Nat.Prime p → AC.Romanoff.valuation N p ≤ 2 * AC.Romanoff.weight N / ↑p
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

只核验所引证明的这一步。[原文 PDF 第 12 页 L4–31（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=12) 的辅助估计。把 p 的倍数 d 送到 d/p，按 1/d 加权的平均 v_p 不超过 2/p。与原证明所用调和估计用途相同。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 12 页 L4–31 原文摘录</summary>

~~~~text
 4 | 所用的 elementary bound σ−1 (N )
 5 |  log log(3N ) 可如下证明。取 z = max(3, log N )；p > z
 6 | 的 prime factors 对 Euler product 的 logarithm 贡献至多
 7 |                                        X1            2 log N
 8 |                                   2              ≤           = O(1).
 9 |                                              p       z log z
10 |                                        p|N
11 |                                        p>z
12 |                                       P
13 | 对 p ≤ z，Chebyshev 的 θ(t)
14 |  t 蕴含 p≤z (log p)/p
15 |  log z。取 u = 1 + 1/ log z，比较
16 | Q           −1 −1 与 ζ(u)：logarithm 的 difference 为
17 |   p≤z (1 − p )
18 |                                                           
19 |                                              X log p
20 |                          O(u − 1)                          + O(1) = O(1).
21 |                                                      p
22 |                                              p≤z
23 |
24 |
25 | 而 ζ(u) ≤ 1 + (u − 1)−1
26 |  log z。所用 Chebyshev bound 也可直接得到：(n, 2n] 内的 prime
27 |                  \x01
28 | product 整除 2n   n ≤ 2 ，故 θ(2n) − θ(n) ≤ 2n log 2；在 powers of 2 上求和并向上取整给出
29 |                      2n
30 |
31 | θ(y) ≤ 4(log 2)y。这里不需 prime number theorem。
~~~~

</details>

实例见 `AC.Small.axis_test`、`AC.Small.series_test`。

## F8 · `AC.Romanoff.log_weight`

[`A303656lean/LogDivisor.lean` L90](A303656lean/LogDivisor.lean#L90)

```lean
theorem log_weight (N : ℕ) :
    ∑ d ∈ N.divisors, log d / d ≤ 2 * weight N * primeWeight N
```

```text
AC.Romanoff.log_weight : ∀ (N : ℕ),
  ∑ d ∈ N.divisors, Real.log ↑d / ↑d ≤ 2 * AC.Romanoff.weight N * AC.Romanoff.primeWeight N
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

只核验所引证明的这一步。[原文 PDF 第 12 页 L4–31（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=12) 的辅助估计。将 log d 展开成各素数的赋值和，控制所有约数的对数矩。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 12 页 L4–31 原文摘录</summary>

~~~~text
 4 | 所用的 elementary bound σ−1 (N )
 5 |  log log(3N ) 可如下证明。取 z = max(3, log N )；p > z
 6 | 的 prime factors 对 Euler product 的 logarithm 贡献至多
 7 |                                        X1            2 log N
 8 |                                   2              ≤           = O(1).
 9 |                                              p       z log z
10 |                                        p|N
11 |                                        p>z
12 |                                       P
13 | 对 p ≤ z，Chebyshev 的 θ(t)
14 |  t 蕴含 p≤z (log p)/p
15 |  log z。取 u = 1 + 1/ log z，比较
16 | Q           −1 −1 与 ζ(u)：logarithm 的 difference 为
17 |   p≤z (1 − p )
18 |                                                           
19 |                                              X log p
20 |                          O(u − 1)                          + O(1) = O(1).
21 |                                                      p
22 |                                              p≤z
23 |
24 |
25 | 而 ζ(u) ≤ 1 + (u − 1)−1
26 |  log z。所用 Chebyshev bound 也可直接得到：(n, 2n] 内的 prime
27 |                  \x01
28 | product 整除 2n   n ≤ 2 ，故 θ(2n) − θ(n) ≤ 2n log 2；在 powers of 2 上求和并向上取整给出
29 |                      2n
30 |
31 | θ(y) ≤ 4(log 2)y。这里不需 prime number theorem。
~~~~

</details>

实例见 `AC.Small.axis_test`、`AC.Small.series_test`。

## F8 · `AC.Romanoff.weight_bound`

[`A303656lean/SigmaDiv.lean` L29](A303656lean/SigmaDiv.lean#L29)

```lean
theorem weight_bound (N : ℕ) : weight N ≤ 10 + 8*primeWeight N
```

```text
AC.Romanoff.weight_bound : ∀ (N : ℕ), AC.Romanoff.weight N ≤ 10 + 8 * AC.Romanoff.primeWeight N
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

只核验所引证明的这一步。[原文 PDF 第 12 页 L4–31（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=12) 的辅助估计。只需收敛性。利用对数矩上下分段，不依赖 Mertens 乘积界。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 12 页 L4–31 原文摘录</summary>

~~~~text
 4 | 所用的 elementary bound σ−1 (N )
 5 |  log log(3N ) 可如下证明。取 z = max(3, log N )；p > z
 6 | 的 prime factors 对 Euler product 的 logarithm 贡献至多
 7 |                                        X1            2 log N
 8 |                                   2              ≤           = O(1).
 9 |                                              p       z log z
10 |                                        p|N
11 |                                        p>z
12 |                                       P
13 | 对 p ≤ z，Chebyshev 的 θ(t)
14 |  t 蕴含 p≤z (log p)/p
15 |  log z。取 u = 1 + 1/ log z，比较
16 | Q           −1 −1 与 ζ(u)：logarithm 的 difference 为
17 |   p≤z (1 − p )
18 |                                                           
19 |                                              X log p
20 |                          O(u − 1)                          + O(1) = O(1).
21 |                                                      p
22 |                                              p≤z
23 |
24 |
25 | 而 ζ(u) ≤ 1 + (u − 1)−1
26 |  log z。所用 Chebyshev bound 也可直接得到：(n, 2n] 内的 prime
27 |                  \x01
28 | product 整除 2n   n ≤ 2 ，故 θ(2n) − θ(n) ≤ 2n log 2；在 powers of 2 上求和并向上取整给出
29 |                      2n
30 |
31 | θ(y) ≤ 4(log 2)y。这里不需 prime number theorem。
~~~~

</details>

实例见 `AC.Small.axis_test`、`AC.Small.series_test`。

## F8 · `AC.Romanoff.prime_weight_bound`

[`A303656lean/SigmaDiv.lean` L68](A303656lean/SigmaDiv.lean#L68)

```lean
theorem prime_weight_bound {N z : ℕ} (hn : N ≠ 0) (hz : 0 < z) :
    primeWeight N ≤ log z * (1 + log z) + log N / z
```

```text
@AC.Romanoff.prime_weight_bound : ∀ {N z : ℕ},
  N ≠ 0 → 0 < z → AC.Romanoff.primeWeight N ≤ Real.log ↑z * (1 + Real.log ↑z) + Real.log ↑N / ↑z
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[原文 PDF 第 12 页 L4–31（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=12) 的辅助估计。把小素数放大到所有小整数，因此这里保留 log² 量级。弱于原文 log 量级，足以推出级数收敛。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 12 页 L4–31 原文摘录</summary>

~~~~text
 4 | 所用的 elementary bound σ−1 (N )
 5 |  log log(3N ) 可如下证明。取 z = max(3, log N )；p > z
 6 | 的 prime factors 对 Euler product 的 logarithm 贡献至多
 7 |                                        X1            2 log N
 8 |                                   2              ≤           = O(1).
 9 |                                              p       z log z
10 |                                        p|N
11 |                                        p>z
12 |                                       P
13 | 对 p ≤ z，Chebyshev 的 θ(t)
14 |  t 蕴含 p≤z (log p)/p
15 |  log z。取 u = 1 + 1/ log z，比较
16 | Q           −1 −1 与 ζ(u)：logarithm 的 difference 为
17 |   p≤z (1 − p )
18 |                                                           
19 |                                              X log p
20 |                          O(u − 1)                          + O(1) = O(1).
21 |                                                      p
22 |                                              p≤z
23 |
24 |
25 | 而 ζ(u) ≤ 1 + (u − 1)−1
26 |  log z。所用 Chebyshev bound 也可直接得到：(n, 2n] 内的 prime
27 |                  \x01
28 | product 整除 2n   n ≤ 2 ，故 θ(2n) − θ(n) ≤ 2n log 2；在 powers of 2 上求和并向上取整给出
29 |                      2n
30 |
31 | θ(y) ≤ 4(log 2)y。这里不需 prime number theorem。
~~~~

</details>

实例见 `AC.Small.axis_test`、`AC.Small.series_test`。

## F8 · `AC.Romanoff.covers`

[`A303656lean/SmallOrders.lean` L69](A303656lean/SmallOrders.lean#L69)

```lean
theorem covers {d T R : ℕ} (hd : d ≠ 0) (hr : d ≤ R) (ht : axis d 5 ≤ T) :
    d ∣ 5^R * aux T
```

```text
@AC.Romanoff.covers : ∀ {d T R : ℕ}, d ≠ 0 → d ≤ R → AC.Local.axis d 5 ≤ T → d ∣ 5 ^ R * AC.Romanoff.aux T
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

比原文所需的这一步更强。[原文 PDF 第 11 页 L41–61（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=11) 原文 (3) J₅=∑_{(d,5)=1}1/(d ord_d(5))<∞。原文 P_T=∏_{1≤k≤⌊T⌋}(5ᵏ−1)。含 5 因子的 d 也允许，通过乘以额外的 5 幂覆盖。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 11 页 L41–61 原文摘录</summary>

~~~~text
41 | Lemma T1. [PROVED]
42 | 约定 ord1 (5) = 1。则
43 |                                           X             1
44 |                                  J5 :=                         < ∞.                                      (3)
45 |                                                     d ordd (5)
46 |                                          (d,5)=1
47 |
48 | 这里包括全部 composite moduli 和 prime powers。
49 | Proof. 令
50 |                                     X         1                   Y
51 |                        A(T ) =                  ,        PT =              (5k − 1).
52 |                                               d
53 |                                   (d,5)=1                       1≤k≤⌊T ⌋
54 |                                  ordd (5)≤T
55 |
56 | 每个计入的 d 整除 PT ，且 log PT
57 |  T 2 ，故
58 |
59 |                        A(T ) ≤ σ−1 (PT )
60 |  log log(3PT )
61 |  log(T + 2).
~~~~

</details>

实例见 `AC.Small.axis_test`、`AC.Small.series_test`。

## F8 · `AC.Romanoff.horizon`

[`A303656lean/SmallOrders.lean` L75](A303656lean/SmallOrders.lean#L75)

```lean
theorem horizon (s : Finset ℕ) (k : ℕ) (hs : ∀ d ∈ s, d ≠ 0 ∧ axis d 5 ≤ 2^(k+1)) :
    ∑ d ∈ s, 1/(d:ℝ) ≤ 150 * (1 + (k:ℝ)^2)
```

```text
AC.Romanoff.horizon : ∀ (s : Finset ℕ) (k : ℕ),
  (∀ d ∈ s, d ≠ 0 ∧ AC.Local.axis d 5 ≤ 2 ^ (k + 1)) → ∑ d ∈ s, 1 / ↑d ≤ 150 * (1 + ↑k ^ 2)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[原文 PDF 第 11 页 L41–61（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=11) 原文 (3) J₅=∑_{(d,5)=1}1/(d ord_d(5))<∞。原文 A(T)≪ log(T+2)，这里 T=2^{k+1}，给出较弱的显式 150(1+k²) 上界，允许任意有限模数集，含 5 的幂。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 11 页 L41–61 原文摘录</summary>

~~~~text
41 | Lemma T1. [PROVED]
42 | 约定 ord1 (5) = 1。则
43 |                                           X             1
44 |                                  J5 :=                         < ∞.                                      (3)
45 |                                                     d ordd (5)
46 |                                          (d,5)=1
47 |
48 | 这里包括全部 composite moduli 和 prime powers。
49 | Proof. 令
50 |                                     X         1                   Y
51 |                        A(T ) =                  ,        PT =              (5k − 1).
52 |                                               d
53 |                                   (d,5)=1                       1≤k≤⌊T ⌋
54 |                                  ordd (5)≤T
55 |
56 | 每个计入的 d 整除 PT ，且 log PT
57 |  T 2 ，故
58 |
59 |                        A(T ) ≤ σ−1 (PT )
60 |  log log(3PT )
61 |  log(T + 2).
~~~~

</details>

实例见 `AC.Small.axis_test`、`AC.Small.series_test`。

## F8 · `AC.Romanoff.partial_le`

[`A303656lean/Romanoff.lean` L48](A303656lean/Romanoff.lean#L48)

```lean
theorem partial_le (s : Finset ℕ) : ∑ d ∈ s, term5 d ≤ ∑' k, cost k
```

```text
AC.Romanoff.partial_le : ∀ (s : Finset ℕ), ∑ d ∈ s, AC.Romanoff.term5 d ≤ ∑' (k : ℕ), AC.Romanoff.cost k
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

只核验所引证明的这一步。[原文 PDF 第 11 页 L41–61（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=11) 原文 (3) J₅=∑_{(d,5)=1}1/(d ord_d(5))<∞。按阶的二进区间求和，与 Abel 求和同样足以推出定性收敛。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 11 页 L41–61 原文摘录</summary>

~~~~text
41 | Lemma T1. [PROVED]
42 | 约定 ord1 (5) = 1。则
43 |                                           X             1
44 |                                  J5 :=                         < ∞.                                      (3)
45 |                                                     d ordd (5)
46 |                                          (d,5)=1
47 |
48 | 这里包括全部 composite moduli 和 prime powers。
49 | Proof. 令
50 |                                     X         1                   Y
51 |                        A(T ) =                  ,        PT =              (5k − 1).
52 |                                               d
53 |                                   (d,5)=1                       1≤k≤⌊T ⌋
54 |                                  ordd (5)≤T
55 |
56 | 每个计入的 d 整除 PT ，且 log PT
57 |  T 2 ，故
58 |
59 |                        A(T ) ≤ σ−1 (PT )
60 |  log log(3PT )
61 |  log(T + 2).
~~~~

</details>

实例见 `AC.Small.axis_test`、`AC.Small.series_test`。

## F8 · `AC.Romanoff.summable5`

[`A303656lean/Romanoff.lean` L63](A303656lean/Romanoff.lean#L63)

```lean
theorem summable5 : Summable term5
```

```text
AC.Romanoff.summable5 : Summable AC.Romanoff.term5
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

等价于定性部分。[原文 PDF 第 12 页 L50–58（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=12) 原文 T2 的收敛断言为 ∑_{D≥1}1/(D ord_{D₀}(5))<∞，D₀=D/5^{v₅(D)}。先对 F7 真实周期 axis d 5 证明收敛。d=0 按实数除零约定为 0，无额外贡献。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 12 页 L50–58 原文摘录</summary>

~~~~text
50 | Lemma T2：剥掉 5‑part. [PROVED]
51 | 写 D0 = D/5v5 (D) ，则
52 |                                        X         1        5
53 |                               J5∗ :=                     = J5 < ∞.
54 |                                              D ordD0 (5)  4
55 |                                        D≥1
56 |                                                                                √
57 | 记 T5 (Y ) 为该 series 的 D > Y tail，则 T5 (Y ) → 0。按 5v5 (D) ≤                         Y 与其补集分开，还可得同
58 | 样的 O(log log(3Y )/ log(3Y )) tail bound。
~~~~

</details>

实例见 `AC.Small.axis_test`、`AC.Small.series_test`。

## F8 · `AC.Romanoff.period_iff`

[`A303656lean/PeriodOrder.lean` L18](A303656lean/PeriodOrder.lean#L18)

```lean
theorem period_iff (q : ℕ+) (b x y : ℕ) :
    powerAt q b x = powerAt q b y ↔ x ≡ y [MOD axis q.val b]
```

```text
AC.Romanoff.period_iff : ∀ (q : ℕ+) (b x y : ℕ),
  AC.Limit.powerAt q b x = AC.Limit.powerAt q b y ↔ x ≡ y [MOD AC.Local.axis (↑q) b]
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[A2 原文 PDF 第 4 页 L17–36（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=4) 等价，任意自然底数下相同 eventual power 当且仅当指数同余模 axis。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 4 页 L17–36 原文摘录</summary>

~~~~text
17 |    b 定义 Tb (α) ∈ G：
18 | 对α∈Z                                             
19 |                                                  0,      p = b,
20 |                                    (Tb (α))p =
21 |                                                   bα ,   p 6= b,
22 |
23 | 其中第二行通过 α mod ordpk (b) 在各有限深度定义，彼此相容。 它是连续映射。令
24 |
25 |                       b2,
26 |                     E=Z     λ = H ⊗ H,    s(α, β) = T3 (α) + T5 (β),     µ = s∗ λ.
27 |
28 |
29 | PROVED. 命题 2：上述 pushforward 正是任务中的 µq
30 |
31 | 若 q = bv d、(d, b) = 1，则 Tb mod q 在一个大小为 ordd (b) 的 eventual cycle 上均匀分布；约定
32 | ord1 (b) = 1。
33 | 证明。 对实际整数指数 c ≥ v，bc ≡ 0 (mod bv )；其模 d 的值 以 ordd (b) 为周期。CRT 唯一
34 | 确定模 q 的 cycle。任意增长矩形 0 ≤ c < C、0 ≤ d < D 中，有限 preperiod 所占比例为
35 | Oq (C −1 + D−1 )，余下 periodic states 均匀。 对任务中的 HX ，用矩形 3c ≤ X/2、5d ≤ X/2
36 | 包住它；差集中的 pair 至少有一个 power 大于 X/4，这样的指数只有 O(1) 个，故差集大
~~~~

</details>

实例见 `AC.Small.axis_test`、`AC.Small.series_test`。

## F8 · `AC.Romanoff.axis_dvd_axis`

[`A303656lean/PeriodOrder.lean` L41](A303656lean/PeriodOrder.lean#L41)

```lean
theorem axis_dvd_axis {d q : ℕ+} (hd : d.val ∣ q.val) (b : ℕ) :
    axis d.val b ∣ axis q.val b
```

```text
@AC.Romanoff.axis_dvd_axis : ∀ {d q : ℕ+}, ↑d ∣ ↑q → ∀ (b : ℕ), AC.Local.axis (↑d) b ∣ AC.Local.axis (↑q) b
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

与该处有限商公式等价。[A2 原文 PDF 第 4 页 L17–36（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=4) 由周期的极小性和模数间的相容性推出。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 4 页 L17–36 原文摘录</summary>

~~~~text
17 |    b 定义 Tb (α) ∈ G：
18 | 对α∈Z                                             
19 |                                                  0,      p = b,
20 |                                    (Tb (α))p =
21 |                                                   bα ,   p 6= b,
22 |
23 | 其中第二行通过 α mod ordpk (b) 在各有限深度定义，彼此相容。 它是连续映射。令
24 |
25 |                       b2,
26 |                     E=Z     λ = H ⊗ H,    s(α, β) = T3 (α) + T5 (β),     µ = s∗ λ.
27 |
28 |
29 | PROVED. 命题 2：上述 pushforward 正是任务中的 µq
30 |
31 | 若 q = bv d、(d, b) = 1，则 Tb mod q 在一个大小为 ordd (b) 的 eventual cycle 上均匀分布；约定
32 | ord1 (b) = 1。
33 | 证明。 对实际整数指数 c ≥ v，bc ≡ 0 (mod bv )；其模 d 的值 以 ordd (b) 为周期。CRT 唯一
34 | 确定模 q 的 cycle。任意增长矩形 0 ≤ c < C、0 ≤ d < D 中，有限 preperiod 所占比例为
35 | Oq (C −1 + D−1 )，余下 periodic states 均匀。 对任务中的 HX ，用矩形 3c ≤ X/2、5d ≤ X/2
36 | 包住它；差集中的 pair 至少有一个 power 大于 X/4，这样的指数只有 O(1) 个，故差集大
~~~~

</details>

实例见 `AC.Small.axis_test`、`AC.Small.series_test`。

## F8 · `AC.Romanoff.axis_order`

[`A303656lean/PeriodOrder.lean` L49](A303656lean/PeriodOrder.lean#L49)

```lean
theorem axis_order {d : ℕ} (hd : d ≠ 0) :
    axis d 5 = orderOf (5 : ZMod (ordCompl[5] d))
```

```text
@AC.Romanoff.axis_order : ∀ {d : ℕ}, d ≠ 0 → AC.Local.axis d 5 = orderOf 5
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

与该处有限商公式等价。[原文 PDF 第 12 页 L50–58（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=12) 原文 T2 的收敛断言为 ∑_{D≥1}1/(D ord_{D₀}(5))<∞，D₀=D/5^{v₅(D)}。精确证明 axis d 5 等于去 5 幂后的乘法阶，d>0，含 D₀=1 的情形。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 12 页 L50–58 原文摘录</summary>

~~~~text
50 | Lemma T2：剥掉 5‑part. [PROVED]
51 | 写 D0 = D/5v5 (D) ，则
52 |                                        X         1        5
53 |                               J5∗ :=                     = J5 < ∞.
54 |                                              D ordD0 (5)  4
55 |                                        D≥1
56 |                                                                                √
57 | 记 T5 (Y ) 为该 series 的 D > Y tail，则 T5 (Y ) → 0。按 5v5 (D) ≤                         Y 与其补集分开，还可得同
58 | 样的 O(log log(3Y )/ log(3Y )) tail bound。
~~~~

</details>

实例见 `AC.Small.axis_test`、`AC.Small.series_test`。

## F8 · `AC.Romanoff.T1_summable`

[`A303656lean/PeriodOrder.lean` L88](A303656lean/PeriodOrder.lean#L88)

```lean
theorem T1_summable :
    Summable (fun d : {m : ℕ // Nat.Coprime 5 m} =>
      1 / ((d.val:ℝ) * orderOf (5 : ZMod d.val)))
```

```text
AC.Romanoff.T1_summable : Summable fun d => 1 / (↑↑d * ↑(orderOf 5))
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

等价于定性部分。[原文 PDF 第 11 页 L41–61（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=11) 原文 (3) J₅=∑_{(d,5)=1}1/(d ord_d(5))<∞。[A2 原文 PDF 第 7 页 L26–32（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=7) 引理 6 的 b=5 特例，即 V 的 T1 定性收敛原句。没有声称证明任意底数的版本或原文定量尾界。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 11 页 L41–61 原文摘录</summary>

~~~~text
41 | Lemma T1. [PROVED]
42 | 约定 ord1 (5) = 1。则
43 |                                           X             1
44 |                                  J5 :=                         < ∞.                                      (3)
45 |                                                     d ordd (5)
46 |                                          (d,5)=1
47 |
48 | 这里包括全部 composite moduli 和 prime powers。
49 | Proof. 令
50 |                                     X         1                   Y
51 |                        A(T ) =                  ,        PT =              (5k − 1).
52 |                                               d
53 |                                   (d,5)=1                       1≤k≤⌊T ⌋
54 |                                  ordd (5)≤T
55 |
56 | 每个计入的 d 整除 PT ，且 log PT
57 |  T 2 ，故
58 |
59 |                        A(T ) ≤ σ−1 (PT )
60 |  log log(3PT )
61 |  log(T + 2).
~~~~

</details>

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 7 页 L26–32 原文摘录</summary>

~~~~text
26 | PROVED. 引理 6：Romanoff 型全模数和收敛
27 |
28 | 对固定 b ≥ 2，约定 ord1 (b) = 1，则
29 |                                       X            1
30 |                                                           < ∞.                                    (6)
31 |                                                d ordd (b)
32 |                                      (d,b)=1
~~~~

</details>

实例见 `AC.Small.axis_test`、`AC.Small.series_test`。

## F8 · `AC.Romanoff.T2_summable`

[`A303656lean/PeriodOrder.lean` L80](A303656lean/PeriodOrder.lean#L80)

```lean
theorem T2_summable :
    Summable (fun d : ℕ => 1 / ((d:ℝ) * orderOf (5 : ZMod (ordCompl[5] d))))
```

```text
AC.Romanoff.T2_summable : Summable fun d => 1 / (↑d * ↑(orderOf 5))
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

等价于定性部分。[原文 PDF 第 12 页 L50–58（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=12) 原文 T2 的收敛断言为 ∑_{D≥1}1/(D ord_{D₀}(5))<∞，D₀=D/5^{v₅(D)}。定性收敛原句，d=0 项为零。没有使用或断言 J₅*=5J₅/4 和大小尾界。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 12 页 L50–58 原文摘录</summary>

~~~~text
50 | Lemma T2：剥掉 5‑part. [PROVED]
51 | 写 D0 = D/5v5 (D) ，则
52 |                                        X         1        5
53 |                               J5∗ :=                     = J5 < ∞.
54 |                                              D ordD0 (5)  4
55 |                                        D≥1
56 |                                                                                √
57 | 记 T5 (Y ) 为该 series 的 D > Y tail，则 T5 (Y ) → 0。按 5v5 (D) ≤                         Y 与其补集分开，还可得同
58 | 样的 O(log log(3Y )/ log(3Y )) tail bound。
~~~~

</details>

实例见 `AC.Small.axis_test`、`AC.Small.series_test`。

## F8 · `AC.Quad.linear_atom`

[`A303656lean/Plane.lean` L73](A303656lean/Plane.lean#L73)

```lean
theorem linear_atom (a : Plane q) (b : ZMod q.val) :
    q.val * avg (fun x => bit (form a x = b)) ≤ 2 * (content a:ℝ)
```

```text
@AC.Quad.linear_atom : ∀ {q : ℕ+} (a : AC.Quad.Plane q) (b : ZMod ↑q),
  (↑↑q * AC.avg fun x => AC.bit ((AC.Quad.form a) x = b)) ≤ 2 * ↑(AC.Quad.content a)
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

只核验所引证明的这一步。[原文 PDF 第 14 页 L20–31（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=14)。辅助计数，固定平移 a 后，二次型之差变成线性方程。像包含 2 gcd(q,a₁,a₂) 的倍数，所以任一纤维的相对大小至多为该量除以 q。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 14 页 L20–31 原文摘录</summary>

~~~~text
20 | 3.4   Local autocorrelation kernels 的直接推导
21 |
22 | 定义
23 |                              1
24 |                      βq (a) = #{(u, v) mod q : u2 + v 2 ≡ a (mod q)},
25 |                              q
26 |                          X                               1 X
27 |             fq (a) = π       µq (b)βq (a − b),  Kq (t) =       βq (a)βq (a + t).
28 |                                                          q
29 |                      b mod q                                                    a mod q
30 |
31 |
~~~~

</details>

实例见 `AC.Small.linear12`。

## F8 · `AC.Quad.entry_price`

[`A303656lean/Entry.lean` L52](A303656lean/Entry.lean#L52)

```lean
theorem entry_price (a : Plane q) (t : ZMod q.val) :
    q.val * entry a t ≤ 2 * ∑ d ∈ q.val.divisors, unitPrice t d a
```

```text
@AC.Quad.entry_price : ∀ {q : ℕ+} (a : AC.Quad.Plane q) (t : ZMod ↑q),
  ↑↑q * AC.Quad.entry a t ≤ 2 * ∑ d ∈ (↑q).divisors, AC.Quad.unitPrice t d a
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

只核验所引证明的这一步。[原文 PDF 第 18 页 L13–15（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18)。辅助界。有解时 content 整除右端，取公因子和的这一项并应用线性计数。未设 q 为奇数。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L13–15 原文摘录</summary>

~~~~text
13 | 由 positive expansion，
14 |
15 |                          0 ≤ Kq (T ) ≤ 2V (T ),               EV (T ) < ∞.
~~~~

</details>

实例见 `AC.Small.linear12`。

## F8 · `AC.Quad.pair_bound`

[`A303656lean/Entry.lean` L84](A303656lean/Entry.lean#L84)

```lean
theorem pair_bound (q : ℕ+) (t : ZMod q.val) :
    q.val * avg (fun a : Plane q => entry a t) ≤ 2 * divSum q t
```

```text
AC.Quad.pair_bound : ∀ (q : ℕ+) (t : ZMod ↑q), (↑↑q * AC.avg fun a => AC.Quad.entry a t) ≤ 2 * AC.Quad.divSum q t
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

给出较弱的上界。[原文 PDF 第 18 页 L13–15（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18)。在两个坐标上平均整除指示函数，得 2∑_{d∣q, d∣t} 1/d。放入偶因子使此界较原文的 2V(T) 宽。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L13–15 原文摘录</summary>

~~~~text
13 | 由 positive expansion，
14 |
15 |                          0 ≤ Kq (T ) ≤ 2V (T ),               EV (T ) < ∞.
~~~~

</details>

实例见 `AC.Small.linear12`。

## F8 · `AC.Quad.kernel_identity`

[`A303656lean/QuadKernel.lean` L31](A303656lean/QuadKernel.lean#L31)

```lean
theorem kernel_identity (q : ℕ+) (s t : ZMod q.val) :
    kernel q s t = q.val * avg (fun a : Plane q => entry a (t-s))
```

```text
AC.Quad.kernel_identity : ∀ (q : ℕ+) (s t : ZMod ↑q),
  AC.Quad.kernel q s t = ↑↑q * AC.avg fun a => AC.Quad.entry a (t - s)
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[原文 PDF 第 14 页 L20–31（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=14) 原文 Kq(t)=q⁻¹∑a βq(a)βq(a+t)。取变量 a=r−t，再交换两点的角色，得到等价的平移平均。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 14 页 L20–31 原文摘录</summary>

~~~~text
20 | 3.4   Local autocorrelation kernels 的直接推导
21 |
22 | 定义
23 |                              1
24 |                      βq (a) = #{(u, v) mod q : u2 + v 2 ≡ a (mod q)},
25 |                              q
26 |                          X                               1 X
27 |             fq (a) = π       µq (b)βq (a − b),  Kq (t) =       βq (a)βq (a + t).
28 |                                                          q
29 |                      b mod q                                                    a mod q
30 |
31 |
~~~~

</details>

实例见 `AC.Small.kernel3`。

## F8 · `AC.Quad.kernel_le`

[`A303656lean/QuadKernel.lean` L51](A303656lean/QuadKernel.lean#L51)

```lean
theorem kernel_le (q : ℕ+) (s t : ZMod q.val) :
    kernel q s t ≤ 2 * divSum q (t-s)
```

```text
AC.Quad.kernel_le : ∀ (q : ℕ+) (s t : ZMod ↑q), AC.Quad.kernel q s t ≤ 2 * AC.Quad.divSum q (t - s)
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[原文 PDF 第 18 页 L13–15（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18) 原文 0≤Kq(T)≤2V(T)。这里仅证上界，其中除数和允许偶因子，故使用较弱的控制函数，仍能证明一致有界。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L13–15 原文摘录</summary>

~~~~text
13 | 由 positive expansion，
14 |
15 |                          0 ≤ Kq (T ) ≤ 2V (T ),               EV (T ) < ∞.
~~~~

</details>

实例见 `AC.Small.kernel3`。

## F8 · `AC.Quad.V16`

[`A303656lean/QuadKernel.lean` L80](A303656lean/QuadKernel.lean#L80)

```lean
theorem V16 (q : ℕ+) :
    second q = Real.pi^2 * avg (fun x : ExpPair q =>
      avg (fun y : ExpPair q => kernel q (shiftAt q x) (shiftAt q y)))
```

```text
AC.Quad.V16 : ∀ (q : ℕ+),
  AC.Limit.second q =
    Real.pi ^ 2 * AC.avg fun x => AC.avg fun y => AC.Quad.kernel q (AC.Quad.shiftAt q x) (AC.Quad.shiftAt q y)
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[原文 PDF 第 18 页 L9–11（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18) 原文 ‖fq‖₂²=π² E_{µ⊗µ} Kq(S−S′)。完全等价。独立抽两次有序指数对，有限求和对应 µ 的两个边缘。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L9–11 原文摘录</summary>

~~~~text
 9 | Step 2: finite local norms converge to the same C. 有限群上的 convolution identity 给出
10 |
11 |                               kfq k22 = π 2 Eµ⊗µ Kq (S − S ′ ).                                  (16)
~~~~

</details>

实例见 `AC.Small.kernel3`、`AC.Small.profinite120`。

## F8 · `AC.Quad.power_atom`

[`A303656lean/SecondBound.lean` L21](A303656lean/SecondBound.lean#L21)

```lean
theorem power_atom (hd : d.val ∣ q.val) (b : ℕ) (t : ZMod d.val) :
    avg (fun j : ZMod (axis q.val b) => bit (red hd (powerAt q b j.val) = t)) ≤
      1 / (axis d.val b:ℝ)
```

```text
@AC.Quad.power_atom : ∀ {d q : ℕ+} (hd : ↑d ∣ ↑q) (b : ℕ) (t : ZMod ↑d),
  (AC.avg fun j => AC.bit ((AC.Grid.red hd) (AC.Limit.powerAt q b j.val) = t)) ≤ 1 / ↑(AC.Local.axis (↑d) b)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 8 页 L12–20（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8)。辅助概率界。约化至 d 后，非空纤维恰为一个指数周期类。包含底数与模数不互素的情况。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 8 页 L12–20 原文摘录</summary>

~~~~text
12 | 由 |b
13 |    σ3 | ≤ 1，先按 exact denominator 分组，再以全部 numerators 放大 primitive numera‑
14 | tors 的和，得
15 |                     X                   X             1                  X            1
16 |                           |b
17 |                            ρ(χ)|2 ≤ 4                              =5                        < ∞.
18 |                                               q ordq/5v5 (q) (5)                  d ordd (5)
19 |                       b
20 |                     χ∈G                 q≥1                             (d,5)=1
~~~~

</details>

实例见 `AC.Small.axis_test`、`AC.Small.series_test`。

## F8 · `AC.Quad.collision`

[`A303656lean/SecondBound.lean` L40](A303656lean/SecondBound.lean#L40)

```lean
theorem collision (hd : d.val ∣ q.val) (s : ZMod q.val) :
    avg (fun y : ExpPair q => bit (d.val ∣ (shiftAt q y - s).val)) ≤
      1 / (axis d.val 5:ℝ)
```

```text
@AC.Quad.collision : ∀ {d q : ℕ+},
  ↑d ∣ ↑q → ∀ (s : ZMod ↑q), (AC.avg fun y => AC.bit (↑d ∣ (AC.Quad.shiftAt q y - s).val)) ≤ 1 / ↑(AC.Local.axis (↑d) 5)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 8 页 L12–20（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8)。对应原文只用底数 5 控制分母。固定第一个指数，用第二个指数的最大点质量控制同余概率。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 8 页 L12–20 原文摘录</summary>

~~~~text
12 | 由 |b
13 |    σ3 | ≤ 1，先按 exact denominator 分组，再以全部 numerators 放大 primitive numera‑
14 | tors 的和，得
15 |                     X                   X             1                  X            1
16 |                           |b
17 |                            ρ(χ)|2 ≤ 4                              =5                        < ∞.
18 |                                               q ordq/5v5 (q) (5)                  d ordd (5)
19 |                       b
20 |                     χ∈G                 q≥1                             (d,5)=1
~~~~

</details>

实例见 `AC.Small.axis_test`、`AC.Small.series_test`。

## F8 · `AC.Quad.mean_divSum`

[`A303656lean/SecondBound.lean` L52](A303656lean/SecondBound.lean#L52)

```lean
theorem mean_divSum (q : ℕ+) (s : ZMod q.val) :
    avg (fun y : ExpPair q => divSum q (shiftAt q y - s)) ≤
      ∑ d ∈ q.val.divisors, term5 d
```

```text
AC.Quad.mean_divSum : ∀ (q : ℕ+) (s : ZMod ↑q),
  (AC.avg fun y => AC.Quad.divSum q (AC.Quad.shiftAt q y - s)) ≤ ∑ d ∈ (↑q).divisors, AC.Romanoff.term5 d
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 8 页 L12–20（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8)。把有限控制函数在一个平移量上平均，界为 ∑_{d∣q} 1/(d ord_{d/5^v₅(d)}(5))，有限版。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 8 页 L12–20 原文摘录</summary>

~~~~text
12 | 由 |b
13 |    σ3 | ≤ 1，先按 exact denominator 分组，再以全部 numerators 放大 primitive numera‑
14 | tors 的和，得
15 |                     X                   X             1                  X            1
16 |                           |b
17 |                            ρ(χ)|2 ≤ 4                              =5                        < ∞.
18 |                                               q ordq/5v5 (q) (5)                  d ordd (5)
19 |                       b
20 |                     χ∈G                 q≥1                             (d,5)=1
~~~~

</details>

实例见 `AC.Small.axis_test`、`AC.Small.series_test`。

## F8 · `AC.Quad.second_upper`

[`A303656lean/SecondBound.lean` L72](A303656lean/SecondBound.lean#L72)

```lean
theorem second_upper (q : ℕ+) : second q ≤ Real.pi^2 * (2 * ∑' d, term5 d)
```

```text
AC.Quad.second_upper : ∀ (q : ℕ+), AC.Limit.second q ≤ Real.pi ^ 2 * (2 * ∑' (d : ℕ), AC.Romanoff.term5 d)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

就二阶矩的一致界而言结论相同。[A2 原文 PDF 第 8 页 L12–25（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8)。改用有限商的二次型平移，显式证 ‖f_q‖₂² ≤ 2π²∑_{d≥1} 1/(d ord_{d/5^v₅(d)}(5))。不主张得到了原文的 Fourier 系数公式。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 8 页 L12–25 原文摘录</summary>

~~~~text
12 | 由 |b
13 |    σ3 | ≤ 1，先按 exact denominator 分组，再以全部 numerators 放大 primitive numera‑
14 | tors 的和，得
15 |                     X                   X             1                  X            1
16 |                           |b
17 |                            ρ(χ)|2 ≤ 4                              =5                        < ∞.
18 |                                               q ordq/5v5 (q) (5)                  d ordd (5)
19 |                       b
20 |                     χ∈G                 q≥1                             (d,5)=1
21 |
22 |
23 | 所有求和均为非负项，没有条件收敛重排。Plancherel 与 Fourier uniqueness 给 ρ = F H，F ∈
24 | L2 。由 finite quotient projection，Fq = EH [F | x mod q]； j! 的 sigma‑fields 增大生成 Borel
25 | sigma‑field，故 L2 martingale convergence 及 Lévy upward theorem 给 Fj! → F 于 L2 与
~~~~

</details>

实例见 `AC.Small.series_test`、`AC.Small.profinite120`。

## F8 · `AC.Quad.bounded`

[`A303656lean/SecondBound.lean` L77](A303656lean/SecondBound.lean#L77)

```lean
theorem bounded : SecondBound
```

```text
AC.Quad.bounded : AC.Limit.SecondBound
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

等价于定性部分。[A2 原文 PDF 第 8 页 L23–27（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8)。定性一致有界，由上一条和已证的级数收敛得出。对所有 q 同时成立。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 8 页 L23–27 原文摘录</summary>

~~~~text
23 | 所有求和均为非负项，没有条件收敛重排。Plancherel 与 Fourier uniqueness 给 ρ = F H，F ∈
24 | L2 。由 finite quotient projection，Fq = EH [F | x mod q]； j! 的 sigma‑fields 增大生成 Borel
25 | sigma‑field，故 L2 martingale convergence 及 Lévy upward theorem 给 Fj! → F 于 L2 与
26 |                        R
27 | a.e.。 非负性、总质量及 f∞ = π 随即成立。                                                       □
~~~~

</details>

实例见 `AC.Small.projection120`。

## F8 · `AC.Limit.convergence`

[`A303656lean/Profinite.lean` L18](A303656lean/Profinite.lean#L18)

```lean
theorem convergence : Convergence
```

```text
AC.Limit.convergence : AC.Limit.Convergence
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 3 页 L25–27（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=3) 原文 fj! → f∞ := πF 于 L²(H) 及 Haar-a.e.。等价，附带均值、极限的 L² 可积性，已解除一致有界前提。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 3 页 L25–27 原文摘录</summary>

~~~~text
25 | 1. ρ = µ ∗ ν 有密度 F ∈ L2 (H)，F ≥ 0， F dH = 1。
26 | 2. 任务中的 fq /π 是 F 关于 x mod q 的 conditional expectation。 因而 fj! → f∞ := πF 于
27 |    L2 (H) 及 Haar‑a.e.。
~~~~

</details>

实例见 `AC.Small.positive_on_50`、`AC.Small.projection120`。

## F8 · `AC.Limit.A2_density`

[`A303656lean/Profinite.lean` L21](A303656lean/Profinite.lean#L21)

```lean
theorem A2_density :
    rho = H.withDensity (fun x => ENNReal.ofReal (density x)) ∧
    MemLp density 2 H ∧ (∀ x, 0 ≤ density x) ∧ (∫ x, density x ∂H) = 1
```

```text
AC.Limit.A2_density : (AC.Limit.rho = AC.Limit.H.withDensity fun x => ENNReal.ofReal (AC.Limit.density x)) ∧
  MeasureTheory.MemLp AC.Limit.density 2 AC.Limit.H ∧
    (∀ (x : AC.Limit.Zhat), 0 ≤ AC.Limit.density x) ∧ ∫ (x : AC.Limit.Zhat), AC.Limit.density x ∂AC.Limit.H = 1
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 3 页 L21–25（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=3) 原文 ρ=µ∗ν 有密度 F∈L²(H)，F≥0，∫F dH=1。等价。ρ 直接定义为四个独立 Haar 输入经同一和式所得的推前，F=f∞/π。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 3 页 L21–25 原文摘录</summary>

~~~~text
21 | 记G = Zb = Q Zp ，H 为 normalized Haar。下文构造的 eventual‑power measure µ 与 norm
22 |              p
23 | measure ν = Law(U 2 + V 2 ) 满足：
24 |                                   R
25 | 1. ρ = µ ∗ ν 有密度 F ∈ L2 (H)，F ≥ 0， F dH = 1。
~~~~

</details>

实例见 `AC.Small.positive_on_50`、`AC.Small.projection120`。

## F8 · `AC.Limit.A2_projection`

[`A303656lean/Profinite.lean` L26](A303656lean/Profinite.lean#L26)

```lean
theorem A2_projection (q : ℕ+) :
    H[density | classes q] =ᵐ[H] (fun x => finite q x / Real.pi)
```

```text
AC.Limit.A2_projection : ∀ (q : ℕ+),
  AC.Limit.H[AC.Limit.density | AC.Limit.classes q] =ᵐ[AC.Limit.H] fun x => AC.Limit.finite q x / Real.pi
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 3 页 L25–27（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=3) 原文 fq/π 是 F 关于 x mod q 的 conditional expectation。等价，Lean 用 H-a.e. 相等。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 3 页 L25–27 原文摘录</summary>

~~~~text
25 | 1. ρ = µ ∗ ν 有密度 F ∈ L2 (H)，F ≥ 0， F dH = 1。
26 | 2. 任务中的 fq /π 是 F 关于 x mod q 的 conditional expectation。 因而 fj! → f∞ := πF 于
27 |    L2 (H) 及 Haar‑a.e.。
~~~~

</details>

实例见 `AC.Small.positive_on_50`、`AC.Small.projection120`。

## F8 · `AC.Limit.A2_iff_support`

[`A303656lean/Profinite.lean` L38](A303656lean/Profinite.lean#L38)

```lean
theorem A2_iff_support : A2 ↔ H.restrict K ≪ rho
```

```text
AC.Limit.A2_iff_support : AC.Limit.A2 ↔ (AC.Limit.H.restrict AC.Limit.K).AbsolutelyContinuous AC.Limit.rho
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 3 页 L28–33（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=3)。支集外已逐点为零，ρ≪H 无条件成立。把 (1) 剩余部分改写为 H|K ≪ ρ，K 上不重新归一化。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 3 页 L28–33 原文摘录</summary>

~~~~text
28 | 3. 对 K = supp ρ，有
29 |                                             [
30 |                     {f∞ = 0} = G \ K =          {x : fq (x mod q) = 0}   mod H‑null.               (1)
31 |                                          q≥1
32 |
33 | 这里 H|K 是限制测度，不要求再归一化。完整证明在第 2‑‑6 节。
~~~~

</details>

实例见 `AC.Small.positive_on_50`、`AC.Small.projection120`。

## F8 · `AC.Limit.A2_iff_zero_on_support`

[`A303656lean/Profinite.lean` L41](A303656lean/Profinite.lean#L41)

```lean
theorem A2_iff_zero_on_support : A2 ↔ H (zeroSet ∩ K) = 0
```

```text
AC.Limit.A2_iff_zero_on_support : AC.Limit.A2 ↔ AC.Limit.H (AC.Limit.zeroSet ∩ AC.Limit.K) = 0
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 3 页 L28–33（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=3) 原文 {f∞=0}=G∖K=⋃q{fq=0} mod H-null。点态有限零集与支集外的等式已证，故等价于 H({f∞=0}∩K)=0。此处未断言该值为零。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 3 页 L28–33 原文摘录</summary>

~~~~text
28 | 3. 对 K = supp ρ，有
29 |                                             [
30 |                     {f∞ = 0} = G \ K =          {x : fq (x mod q) = 0}   mod H‑null.               (1)
31 |                                          q≥1
32 |
33 | 这里 H|K 是限制测度，不要求再归一化。完整证明在第 2‑‑6 节。
~~~~

</details>

实例见 `AC.Small.positive_on_50`、`AC.Small.projection120`。

## F8 · `AC.Limit.Aloc`

[`A303656lean/Profinite.lean` L44](A303656lean/Profinite.lean#L44)

```lean
theorem Aloc : rho ≪ H ∧ (POS ↔ H ≪ rho)
```

```text
AC.Limit.Aloc : AC.Limit.rho.AbsolutelyContinuous AC.Limit.H ∧
  (AC.Limit.POS ↔ AC.Limit.H.AbsolutelyContinuous AC.Limit.rho)
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[原文 PDF 第 20 页 L4–20（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=20) 原文 (POS) 等价于 H≪µ∗λ。ρ 是同一输出分布，先证 ρ≪H，再证明反向绝对连续与 POS 等价。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 20 页 L4–20 原文摘录</summary>

~~~~text
 4 | 4.5   一个严格的 measure‑theoretic 重述
 5 |
 6 | Corollary Aloc . [PROVED]
 7 |                       b 2 经 norm map (u, v) 7→ u2 + v 2 的 pushforward。则
 8 | 令 λ 是 Haar measure on Z
 9 |
10 |                                                d(µ ∗ λ)
11 |                               µ ∗ λ
12 |  H,                = f∞ /π.
13 |                                                  dH
14 | 因为在每个 finite cylinder a mod q 上，λ 的 mass 为 βq (a)/q，故 µ∗λ 的 mass 为 fq (a)/(πq)；
15 | martingale limit 给出完全相同的 cylinder masses。有限 cylinders 决定 Borel probability
16 | measure，因而两者相等。
17 | [PROVED] (POS) 因而等价于 H
18 |  µ∗λ，即这两个 measures 互相 absolutely continuous。
19 | 这个重述确实是 purely local 的；尚不能把 actual almost‑all representability 与该 measure
20 | equivalence 画等号。
~~~~

</details>

实例见 `AC.Small.positive_on_50`、`AC.Small.projection120`。

## F8 · `AC.Limit.C_eq`

[`A303656lean/Profinite.lean` L57](A303656lean/Profinite.lean#L57)

```lean
theorem C_eq : Tendsto moment atTop (𝓝 C) ∧
    ∀ q, energy q = C - second q
```

```text
AC.Limit.C_eq : Filter.Tendsto AC.Limit.moment Filter.atTop (nhds AC.Limit.C) ∧
  ∀ (q : ℕ+), AC.Limit.energy q = AC.Limit.C - AC.Limit.second q
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[原文 PDF 第 18 页 L19–24（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18)、[原文 PDF 第 29 页 L53–56（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29)。原文 ‖fj!‖₂²→C 及 ‖F−fq‖² = ‖F‖²−‖fq‖²。这里 C 定义为极限函数的二阶矩，未识别为整数相关常数。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L19–24 原文摘录</summary>

~~~~text
19 |                                                      8
20 |                                   Kj! (T ) −→           κ2 (T )V (T ).
21 |                                                      π2
22 | Dominated convergence 因而给出
23 |                                            kfj! k22 −→ C.                                        (17)
24 | 这里不假设 Kpa (T ) 随 a pointwise monotone；实际并非总是如此。
~~~~

</details>

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 29 页 L53–56 原文摘录</summary>

~~~~text
53 | 所以对每个 fixed q，
54 |
55 |                    lim kW − fq k22,X = kF − fq k2L2 (H) = kF k22 − kfq k22 .                       (I.3)
56 |                     X
~~~~

</details>

实例见 `AC.Small.positive_on_50`、`AC.Small.projection120`。

## F8 · `AC.Limit.I3_iff`

[`A303656lean/Profinite.lean` L61](A303656lean/Profinite.lean#L61)

```lean
theorem I3_iff : I3 ↔ ∀ q : ℕ+,
    Tendsto (empirical (squareErr q)) atTop (𝓝 (C - second q))
```

```text
AC.Limit.I3_iff : AC.Limit.I3 ↔
  ∀ (q : ℕ+),
    Filter.Tendsto (AC.Limit.empirical (AC.Limit.squareErr q)) Filter.atTop (nhds (AC.Limit.C - AC.Limit.second q))
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[原文 PDF 第 29 页 L53–56（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29)。原文 lim_X ‖W−fq‖²_{2,X} = ‖F−fq‖² = ‖F‖²−‖fq‖²。第二等号已证，无条件改写第一等号。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 29 页 L53–56 原文摘录</summary>

~~~~text
53 | 所以对每个 fixed q，
54 |
55 |                    lim kW − fq k22,X = kF − fq k2L2 (H) = kF k22 − kfq k22 .                       (I.3)
56 |                     X
~~~~

</details>

实例见 `AC.Small.mask_test`、`AC.Small.positive_on_50`。

## F8 · `AC.Limit.V_from_I3`

[`A303656lean/Profinite.lean` L66](A303656lean/Profinite.lean#L66)

```lean
theorem V_from_I3 (h : I3) : V
```

```text
AC.Limit.V_from_I3 : AC.Limit.I3 → AC.Limit.V
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

比无条件的极限结论弱。[原文 PDF 第 29 页 L53–56（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29)。从 (I.3) 第一等式推出原文 V，已解除收敛及二阶矩假设。未证明算术前提。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 29 页 L53–56 原文摘录</summary>

~~~~text
53 | 所以对每个 fixed q，
54 |
55 |                    lim kW − fq k22,X = kF − fq k2L2 (H) = kF k22 − kfq k22 .                       (I.3)
56 |                     X
~~~~

</details>

实例见 `AC.Small.mask_test`。

## F8 · `AC.Limit.checked_chain`

[`A303656lean/Profinite.lean` L69](A303656lean/Profinite.lean#L69)

```lean
theorem checked_chain (hz : H (zeroSet ∩ K) = 0) (h : I3) (n : NoCover) : DensityZero
```

```text
AC.Limit.checked_chain : AC.Limit.H (AC.Limit.zeroSet ∩ AC.Limit.K) = 0 →
  AC.Limit.I3 → AC.NoCover → AC.Limit.DensityZero
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

与原文在这些前提下的推论等价。合成推论。把 A2 和 V 替换为当前尚缺的两个具体目标，分别为支集内零集零测和 (I.3) 第一等式。第三个前提 (N) 仍是全称条件。

实例见 `AC.Small.mask_test`、`AC.Small.positive_on_50`。

## F8 · `AC.Limit.tail_density`

[`A303656lean/Profinite.lean` L72](A303656lean/Profinite.lean#L72)

```lean
theorem tail_density (hz : H (zeroSet ∩ K) = 0) (h : I3)
    (old : OldCertificate) (tail : TailCondition) : DensityZero
```

```text
AC.Limit.tail_density : AC.Limit.H (AC.Limit.zeroSet ∩ AC.Limit.K) = 0 →
  AC.Limit.I3 → AC.OldCertificate → AC.TailCondition → AC.Limit.DensityZero
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L46–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L46-L54)

~~~~text
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

与原文在这些前提下的推论等价。把 (N) 的充分条件替入 checked_chain。旧证书和全称尾条件为显式输入，没有加入任何浮点证书或无限前提的证明。

实例见 `AC.Small.mask_test`、`AC.Small.positive_on_50`。

## F8 · `AC.Precision.axis_stride`

[`A303656lean/Tame.lean` L54](A303656lean/Tame.lean#L54)

```lean
theorem axis_stride (hs : m.primeFactors ⊆ P) (b : ℕ) :
    axis m b ∣ stride P * m
```

```text
@AC.Precision.axis_stride : ∀ {m : ℕ} {P : Finset ℕ},
  m.primeFactors ⊆ P → ∀ (b : ℕ), AC.Local.axis m b ∣ AC.Precision.stride P * m
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

比原文所需的这一步更强。[A2 原文 PDF 第 13 页 L4–29（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。原文按各底数分别选取公共步长。这里选 M=2∏_{p∈P}(p−1)，证明 m 的所有素因子在 P 中时 axis(m,b)∣M·m。因而平移 M·m 倍可固定 m 分量。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L4–29 原文摘录</summary>

~~~~text
 4 | PROVED. 命题 13：每个 finite‑prime marginal 局部常值
 5 |
 6 | 对有限 prime set P，µP 有 locally constant Haar density； ρP 的 density 也局部常值，因而
 7 | 由某个有限 modulus 决定。
 8 | 证明。 对 b = 3, 5，选 Mb 为所有 odd p ∈ P、p 6= b 的 ordp (b) 的公倍数；若 2 ∈ P，另令 M3 为
 9 | 偶数。 条件于 α = a mod M3 、β = b0 mod M5 ，写 α = a + M3 γ、β = b0 + M5 δ，γ, δ 仍独立
10 |        b
11 | Haar 于 Z。
12 | 对 p 6= b，令 kb,p = vp (bMb −1)。 odd p 时 kb,p ≥ 1；p = 2 时 k3,2 ≥ 3、k5,2 ≥ 2。 对 g = 1+pk u、u
13 |                                                 j
14 | unit，在这些范围内 binomial expansion 给 vp (g p −1) = k +j。故 g 在每个 mod‑pn principal‑
15 | unit group 中的 orbit 恰为全部 1 + pk Z/pn Z。于是 g γp 推 Haar 到 additive ball 1 + pk Zp 的
16 | normalized Haar。
17 | 令 r3 = a、r5 = b0 。因此条件于上述 torsion residues 后，Tb 的 p‑coordinate 为 brb + pkb,p Zp
18 | 上的 additive Haar；own‑base coordinate 为 0，可记 kb,b = ∞。不同 p 使用独立的 γp , δp 。 两
19 | 个 additive Haar balls 之和仍 uniform 于半径取较大者的 ball，即 depth
20 |
21 |                                 Kp = min(k3,p , k5,p ) < ∞.
22 |
23 | 这里有限性使用了 3, 5 互素。对 finitely many torsion residues 混合， µP 仍对 open additive
24 |             Q
25 | subgroup p∈P pKp Zp translation‑invariant；与 νP 卷积保持该性质。 故可取 modulus mP =
26 | Q
27 |   p∈P p
28 |         Kp ， 使该 marginal density 恰为 F
29 |                                       mP 的 pullback。                    □
~~~~

</details>

实例见 `AC.Small.panel5`、`AC.Small.periods5`、`AC.Small.stable5`。

## F8 · `AC.Precision.local_period`

[`A303656lean/Tame.lean` L79](A303656lean/Tame.lean#L79)

```lean
theorem local_period (hP : ∀ r ∈ P, Nat.Prime r) (h : p ∈ P) :
    OrbitPeriod p (base p ^ stride P) (depth P p)
```

```text
@AC.Precision.local_period : ∀ {p : ℕ} {P : Finset ℕ},
  (∀ r ∈ P, Nat.Prime r) →
    p ∈ P → AC.Local.OrbitPeriod p (AC.Precision.base p ^ AC.Precision.stride P) (AC.Precision.depth P p)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 13 页 L4–29（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。原文 g 在每个 mod-pⁿ principal-unit group 中的 orbit 恰为全部 1+pᵏℤ/pⁿℤ。等价的周期式。选 p=5 时 b=3，其他素数 b=5，只需一个单位底数。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L4–29 原文摘录</summary>

~~~~text
 4 | PROVED. 命题 13：每个 finite‑prime marginal 局部常值
 5 |
 6 | 对有限 prime set P，µP 有 locally constant Haar density； ρP 的 density 也局部常值，因而
 7 | 由某个有限 modulus 决定。
 8 | 证明。 对 b = 3, 5，选 Mb 为所有 odd p ∈ P、p 6= b 的 ordp (b) 的公倍数；若 2 ∈ P，另令 M3 为
 9 | 偶数。 条件于 α = a mod M3 、β = b0 mod M5 ，写 α = a + M3 γ、β = b0 + M5 δ，γ, δ 仍独立
10 |        b
11 | Haar 于 Z。
12 | 对 p 6= b，令 kb,p = vp (bMb −1)。 odd p 时 kb,p ≥ 1；p = 2 时 k3,2 ≥ 3、k5,2 ≥ 2。 对 g = 1+pk u、u
13 |                                                 j
14 | unit，在这些范围内 binomial expansion 给 vp (g p −1) = k +j。故 g 在每个 mod‑pn principal‑
15 | unit group 中的 orbit 恰为全部 1 + pk Z/pn Z。于是 g γp 推 Haar 到 additive ball 1 + pk Zp 的
16 | normalized Haar。
17 | 令 r3 = a、r5 = b0 。因此条件于上述 torsion residues 后，Tb 的 p‑coordinate 为 brb + pkb,p Zp
18 | 上的 additive Haar；own‑base coordinate 为 0，可记 kb,b = ∞。不同 p 使用独立的 γp , δp 。 两
19 | 个 additive Haar balls 之和仍 uniform 于半径取较大者的 ball，即 depth
20 |
21 |                                 Kp = min(k3,p , k5,p ) < ∞.
22 |
23 | 这里有限性使用了 3, 5 互素。对 finitely many torsion residues 混合， µP 仍对 open additive
24 |             Q
25 | subgroup p∈P pKp Zp translation‑invariant；与 νP 卷积保持该性质。 故可取 modulus mP =
26 | Q
27 |   p∈P p
28 |         Kp ， 使该 marginal density 恰为 F
29 |                                       mP 的 pullback。                    □
~~~~

</details>

实例见 `AC.Small.panel5`、`AC.Small.periods5`、`AC.Small.stable5`。

## F8 · `AC.Precision.cutoff_primes`

[`A303656lean/Cutoff.lean` L36](A303656lean/Cutoff.lean#L36)

```lean
theorem cutoff_primes (hP : ∀ r ∈ P, Nat.Prime r) :
    (cutoff P).primeFactors = P
```

```text
@AC.Precision.cutoff_primes : ∀ {P : Finset ℕ}, (∀ r ∈ P, Nat.Prime r) → (AC.Precision.cutoff P).primeFactors = P
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 13 页 L4–29（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。从正深度得截断模数的素数支撑恰为 P。空集对应模 1。这里的精度不追求最小。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L4–29 原文摘录</summary>

~~~~text
 4 | PROVED. 命题 13：每个 finite‑prime marginal 局部常值
 5 |
 6 | 对有限 prime set P，µP 有 locally constant Haar density； ρP 的 density 也局部常值，因而
 7 | 由某个有限 modulus 决定。
 8 | 证明。 对 b = 3, 5，选 Mb 为所有 odd p ∈ P、p 6= b 的 ordp (b) 的公倍数；若 2 ∈ P，另令 M3 为
 9 | 偶数。 条件于 α = a mod M3 、β = b0 mod M5 ，写 α = a + M3 γ、β = b0 + M5 δ，γ, δ 仍独立
10 |        b
11 | Haar 于 Z。
12 | 对 p 6= b，令 kb,p = vp (bMb −1)。 odd p 时 kb,p ≥ 1；p = 2 时 k3,2 ≥ 3、k5,2 ≥ 2。 对 g = 1+pk u、u
13 |                                                 j
14 | unit，在这些范围内 binomial expansion 给 vp (g p −1) = k +j。故 g 在每个 mod‑pn principal‑
15 | unit group 中的 orbit 恰为全部 1 + pk Z/pn Z。于是 g γp 推 Haar 到 additive ball 1 + pk Zp 的
16 | normalized Haar。
17 | 令 r3 = a、r5 = b0 。因此条件于上述 torsion residues 后，Tb 的 p‑coordinate 为 brb + pkb,p Zp
18 | 上的 additive Haar；own‑base coordinate 为 0，可记 kb,b = ∞。不同 p 使用独立的 γp , δp 。 两
19 | 个 additive Haar balls 之和仍 uniform 于半径取较大者的 ball，即 depth
20 |
21 |                                 Kp = min(k3,p , k5,p ) < ∞.
22 |
23 | 这里有限性使用了 3, 5 互素。对 finitely many torsion residues 混合， µP 仍对 open additive
24 |             Q
25 | subgroup p∈P pKp Zp translation‑invariant；与 νP 卷积保持该性质。 故可取 modulus mP =
26 | Q
27 |   p∈P p
28 |         Kp ， 使该 marginal density 恰为 F
29 |                                       mP 的 pullback。                    □
~~~~

</details>

实例见 `AC.Small.panel5`、`AC.Small.periods5`、`AC.Small.stable5`。

## F8 · `AC.Precision.cutoff_depth`

[`A303656lean/Cutoff.lean` L49](A303656lean/Cutoff.lean#L49)

```lean
theorem cutoff_depth (hP : ∀ r ∈ P, Nat.Prime r) (hp : p ∈ P) :
    (cutoff P).factorization p = depth P p
```

```text
@AC.Precision.cutoff_depth : ∀ {p : ℕ} {P : Finset ℕ},
  (∀ r ∈ P, Nat.Prime r) → p ∈ P → (AC.Precision.cutoff P).factorization p = AC.Precision.depth P p
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

截断模数可以更大，结论仍为等价的局部常值性。[A2 原文 PDF 第 13 页 L4–29（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。截断模数是每个指定的 p^depth 之积。原文对两个底数取最小深度，取其中任一个有限深度可使模数更大，局部常值结论不变。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L4–29 原文摘录</summary>

~~~~text
 4 | PROVED. 命题 13：每个 finite‑prime marginal 局部常值
 5 |
 6 | 对有限 prime set P，µP 有 locally constant Haar density； ρP 的 density 也局部常值，因而
 7 | 由某个有限 modulus 决定。
 8 | 证明。 对 b = 3, 5，选 Mb 为所有 odd p ∈ P、p 6= b 的 ordp (b) 的公倍数；若 2 ∈ P，另令 M3 为
 9 | 偶数。 条件于 α = a mod M3 、β = b0 mod M5 ，写 α = a + M3 γ、β = b0 + M5 δ，γ, δ 仍独立
10 |        b
11 | Haar 于 Z。
12 | 对 p 6= b，令 kb,p = vp (bMb −1)。 odd p 时 kb,p ≥ 1；p = 2 时 k3,2 ≥ 3、k5,2 ≥ 2。 对 g = 1+pk u、u
13 |                                                 j
14 | unit，在这些范围内 binomial expansion 给 vp (g p −1) = k +j。故 g 在每个 mod‑pn principal‑
15 | unit group 中的 orbit 恰为全部 1 + pk Z/pn Z。于是 g γp 推 Haar 到 additive ball 1 + pk Zp 的
16 | normalized Haar。
17 | 令 r3 = a、r5 = b0 。因此条件于上述 torsion residues 后，Tb 的 p‑coordinate 为 brb + pkb,p Zp
18 | 上的 additive Haar；own‑base coordinate 为 0，可记 kb,b = ∞。不同 p 使用独立的 γp , δp 。 两
19 | 个 additive Haar balls 之和仍 uniform 于半径取较大者的 ball，即 depth
20 |
21 |                                 Kp = min(k3,p , k5,p ) < ∞.
22 |
23 | 这里有限性使用了 3, 5 互素。对 finitely many torsion residues 混合， µP 仍对 open additive
24 |             Q
25 | subgroup p∈P pKp Zp translation‑invariant；与 νP 卷积保持该性质。 故可取 modulus mP =
26 | Q
27 |   p∈P p
28 |         Kp ， 使该 marginal density 恰为 F
29 |                                       mP 的 pullback。                    □
~~~~

</details>

实例见 `AC.Small.panel5`、`AC.Small.periods5`、`AC.Small.stable5`。

## F8 · `AC.Precision.spin_inj`

[`A303656lean/Spin.lean` L37](A303656lean/Spin.lean#L37)

```lean
theorem spin_inj (hP : ∀ r ∈ P, Nat.Prime r) (hs : q.val.primeFactors ⊆ P)
    (hp : p ∈ q.val.primeFactors) (i : ℕ) :
    Injective (fun t : ZMod (p^(q.val.factorization p - depth P p)) =>
      powerAt q (base p) (i + inc P q p * t.val))
```

```text
@AC.Precision.spin_inj : ∀ {P : Finset ℕ} {p : ℕ} {q : ℕ+},
  (∀ r ∈ P, Nat.Prime r) →
    (↑q).primeFactors ⊆ P →
      p ∈ (↑q).primeFactors →
        ∀ (i : ℕ),
          Function.Injective fun t => AC.Limit.powerAt q (AC.Precision.base p) (i + AC.Precision.inc P q p * t.val)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 13 页 L4–29（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。对应原文的乘法轨道。平移一个指数时保持其余坐标固定，取模 p^(k−depth) 的参数彼此不同。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L4–29 原文摘录</summary>

~~~~text
 4 | PROVED. 命题 13：每个 finite‑prime marginal 局部常值
 5 |
 6 | 对有限 prime set P，µP 有 locally constant Haar density； ρP 的 density 也局部常值，因而
 7 | 由某个有限 modulus 决定。
 8 | 证明。 对 b = 3, 5，选 Mb 为所有 odd p ∈ P、p 6= b 的 ordp (b) 的公倍数；若 2 ∈ P，另令 M3 为
 9 | 偶数。 条件于 α = a mod M3 、β = b0 mod M5 ，写 α = a + M3 γ、β = b0 + M5 δ，γ, δ 仍独立
10 |        b
11 | Haar 于 Z。
12 | 对 p 6= b，令 kb,p = vp (bMb −1)。 odd p 时 kb,p ≥ 1；p = 2 时 k3,2 ≥ 3、k5,2 ≥ 2。 对 g = 1+pk u、u
13 |                                                 j
14 | unit，在这些范围内 binomial expansion 给 vp (g p −1) = k +j。故 g 在每个 mod‑pn principal‑
15 | unit group 中的 orbit 恰为全部 1 + pk Z/pn Z。于是 g γp 推 Haar 到 additive ball 1 + pk Zp 的
16 | normalized Haar。
17 | 令 r3 = a、r5 = b0 。因此条件于上述 torsion residues 后，Tb 的 p‑coordinate 为 brb + pkb,p Zp
18 | 上的 additive Haar；own‑base coordinate 为 0，可记 kb,b = ∞。不同 p 使用独立的 γp , δp 。 两
19 | 个 additive Haar balls 之和仍 uniform 于半径取较大者的 ball，即 depth
20 |
21 |                                 Kp = min(k3,p , k5,p ) < ∞.
22 |
23 | 这里有限性使用了 3, 5 互素。对 finitely many torsion residues 混合， µP 仍对 open additive
24 |             Q
25 | subgroup p∈P pKp Zp translation‑invariant；与 νP 卷积保持该性质。 故可取 modulus mP =
26 | Q
27 |   p∈P p
28 |         Kp ， 使该 marginal density 恰为 F
29 |                                       mP 的 pullback。                    □
~~~~

</details>

实例见 `AC.Small.panel5`、`AC.Small.periods5`、`AC.Small.stable5`。

## F8 · `AC.Precision.spin_red`

[`A303656lean/Spin.lean` L54](A303656lean/Spin.lean#L54)

```lean
theorem spin_red (hP : ∀ r ∈ P, Nat.Prime r) (hs : q.val.primeFactors ⊆ P)
    (hp : p ∈ q.val.primeFactors) (h : depth P p ≤ q.val.factorization p) (i t : ℕ) :
    red (reduce_dvd h) (powerAt q (base p) (i + inc P q p * t)) =
    red (reduce_dvd h) (powerAt q (base p) i)
```

```text
@AC.Precision.spin_red : ∀ {P : Finset ℕ} {p : ℕ} {q : ℕ+},
  (∀ r ∈ P, Nat.Prime r) →
    (↑q).primeFactors ⊆ P →
      p ∈ (↑q).primeFactors →
        ∀ (h : AC.Precision.depth P p ≤ (↑q).factorization p) (i t : ℕ),
          (AC.Grid.red ⋯) (AC.Limit.powerAt q (AC.Precision.base p) (i + AC.Precision.inc P q p * t)) =
            (AC.Grid.red ⋯) (AC.Limit.powerAt q (AC.Precision.base p) i)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 13 页 L4–29（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。与原文的 additive ball 对应。对同一幂值投影到低层不变，和单射、大小等式一起给出全剩余类。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L4–29 原文摘录</summary>

~~~~text
 4 | PROVED. 命题 13：每个 finite‑prime marginal 局部常值
 5 |
 6 | 对有限 prime set P，µP 有 locally constant Haar density； ρP 的 density 也局部常值，因而
 7 | 由某个有限 modulus 决定。
 8 | 证明。 对 b = 3, 5，选 Mb 为所有 odd p ∈ P、p 6= b 的 ordp (b) 的公倍数；若 2 ∈ P，另令 M3 为
 9 | 偶数。 条件于 α = a mod M3 、β = b0 mod M5 ，写 α = a + M3 γ、β = b0 + M5 δ，γ, δ 仍独立
10 |        b
11 | Haar 于 Z。
12 | 对 p 6= b，令 kb,p = vp (bMb −1)。 odd p 时 kb,p ≥ 1；p = 2 时 k3,2 ≥ 3、k5,2 ≥ 2。 对 g = 1+pk u、u
13 |                                                 j
14 | unit，在这些范围内 binomial expansion 给 vp (g p −1) = k +j。故 g 在每个 mod‑pn principal‑
15 | unit group 中的 orbit 恰为全部 1 + pk Z/pn Z。于是 g γp 推 Haar 到 additive ball 1 + pk Zp 的
16 | normalized Haar。
17 | 令 r3 = a、r5 = b0 。因此条件于上述 torsion residues 后，Tb 的 p‑coordinate 为 brb + pkb,p Zp
18 | 上的 additive Haar；own‑base coordinate 为 0，可记 kb,b = ∞。不同 p 使用独立的 γp , δp 。 两
19 | 个 additive Haar balls 之和仍 uniform 于半径取较大者的 ball，即 depth
20 |
21 |                                 Kp = min(k3,p , k5,p ) < ∞.
22 |
23 | 这里有限性使用了 3, 5 互素。对 finitely many torsion residues 混合， µP 仍对 open additive
24 |             Q
25 | subgroup p∈P pKp Zp translation‑invariant；与 νP 卷积保持该性质。 故可取 modulus mP =
26 | Q
27 |   p∈P p
28 |         Kp ， 使该 marginal density 恰为 F
29 |                                       mP 的 pullback。                    □
~~~~

</details>

实例见 `AC.Small.panel5`、`AC.Small.periods5`、`AC.Small.stable5`。

## F8 · `AC.Precision.single_reduce`

[`A303656lean/PowerMean.lean` L79](A303656lean/PowerMean.lean#L79)

```lean
theorem single_reduce (hP : ∀ r ∈ P, Nat.Prime r) (hs : q.val.primeFactors ⊆ P)
    (hp : p ∈ q.val.primeFactors) (h : depth P p ≤ q.val.factorization p)
    (hd : d.val = reduce P q.val p) (hdq : d.val ∣ q.val) (s : Bool) (a : ZMod q.val) :
    single q (base p) s a = single d (base p) s (red hdq a)
```

```text
@AC.Precision.single_reduce : ∀ {P : Finset ℕ} {p : ℕ} {q d : ℕ+},
  (∀ r ∈ P, Nat.Prime r) →
    (↑q).primeFactors ⊆ P →
      p ∈ (↑q).primeFactors →
        AC.Precision.depth P p ≤ (↑q).factorization p →
          ↑d = AC.Precision.reduce P (↑q) p →
            ∀ (hdq : ↑d ∣ ↑q) (s : Bool) (a : ZMod ↑q),
              AC.Precision.single q (AC.Precision.base p) s a =
                AC.Precision.single d (AC.Precision.base p) s ((AC.Grid.red hdq) a)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 13 页 L4–29（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。原文把一个幂的条件分布写成 normalized additive Haar。这里用有限商的平移平均证明相同结论，允许再卷积两平方分布。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L4–29 原文摘录</summary>

~~~~text
 4 | PROVED. 命题 13：每个 finite‑prime marginal 局部常值
 5 |
 6 | 对有限 prime set P，µP 有 locally constant Haar density； ρP 的 density 也局部常值，因而
 7 | 由某个有限 modulus 决定。
 8 | 证明。 对 b = 3, 5，选 Mb 为所有 odd p ∈ P、p 6= b 的 ordp (b) 的公倍数；若 2 ∈ P，另令 M3 为
 9 | 偶数。 条件于 α = a mod M3 、β = b0 mod M5 ，写 α = a + M3 γ、β = b0 + M5 δ，γ, δ 仍独立
10 |        b
11 | Haar 于 Z。
12 | 对 p 6= b，令 kb,p = vp (bMb −1)。 odd p 时 kb,p ≥ 1；p = 2 时 k3,2 ≥ 3、k5,2 ≥ 2。 对 g = 1+pk u、u
13 |                                                 j
14 | unit，在这些范围内 binomial expansion 给 vp (g p −1) = k +j。故 g 在每个 mod‑pn principal‑
15 | unit group 中的 orbit 恰为全部 1 + pk Z/pn Z。于是 g γp 推 Haar 到 additive ball 1 + pk Zp 的
16 | normalized Haar。
17 | 令 r3 = a、r5 = b0 。因此条件于上述 torsion residues 后，Tb 的 p‑coordinate 为 brb + pkb,p Zp
18 | 上的 additive Haar；own‑base coordinate 为 0，可记 kb,b = ∞。不同 p 使用独立的 γp , δp 。 两
19 | 个 additive Haar balls 之和仍 uniform 于半径取较大者的 ball，即 depth
20 |
21 |                                 Kp = min(k3,p , k5,p ) < ∞.
22 |
23 | 这里有限性使用了 3, 5 互素。对 finitely many torsion residues 混合， µP 仍对 open additive
24 |             Q
25 | subgroup p∈P pKp Zp translation‑invariant；与 νP 卷积保持该性质。 故可取 modulus mP =
26 | Q
27 |   p∈P p
28 |         Kp ， 使该 marginal density 恰为 F
29 |                                       mP 的 pullback。                    □
~~~~

</details>

实例见 `AC.Small.panel5`、`AC.Small.periods5`、`AC.Small.stable5`。

## F8 · `AC.Precision.two_reduce`

[`A303656lean/Stabilize.lean` L35](A303656lean/Stabilize.lean#L35)

```lean
theorem two_reduce (hP : ∀ r ∈ P, Nat.Prime r) (hs : q.val.primeFactors ⊆ P)
    (hp : p ∈ q.val.primeFactors) (h : depth P p ≤ q.val.factorization p)
    (hd : d.val = reduce P q.val p) (hdq : d.val ∣ q.val) (s : Bool) (a : ZMod q.val) :
    two q 3 5 s a = two d 3 5 s (red hdq a)
```

```text
@AC.Precision.two_reduce : ∀ {P : Finset ℕ} {p : ℕ} {q d : ℕ+},
  (∀ r ∈ P, Nat.Prime r) →
    (↑q).primeFactors ⊆ P →
      p ∈ (↑q).primeFactors →
        AC.Precision.depth P p ≤ (↑q).factorization p →
          ↑d = AC.Precision.reduce P (↑q) p →
            ∀ (hdq : ↑d ∣ ↑q) (s : Bool) (a : ZMod ↑q),
              AC.Precision.two q 3 5 s a = AC.Precision.two d 3 5 s ((AC.Grid.red hdq) a)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 13 页 L4–29（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。原文对两个幂求和后再卷积。此处保留两个共享指数，只平移选出的一个，分别保留纯幂和及卷积值。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L4–29 原文摘录</summary>

~~~~text
 4 | PROVED. 命题 13：每个 finite‑prime marginal 局部常值
 5 |
 6 | 对有限 prime set P，µP 有 locally constant Haar density； ρP 的 density 也局部常值，因而
 7 | 由某个有限 modulus 决定。
 8 | 证明。 对 b = 3, 5，选 Mb 为所有 odd p ∈ P、p 6= b 的 ordp (b) 的公倍数；若 2 ∈ P，另令 M3 为
 9 | 偶数。 条件于 α = a mod M3 、β = b0 mod M5 ，写 α = a + M3 γ、β = b0 + M5 δ，γ, δ 仍独立
10 |        b
11 | Haar 于 Z。
12 | 对 p 6= b，令 kb,p = vp (bMb −1)。 odd p 时 kb,p ≥ 1；p = 2 时 k3,2 ≥ 3、k5,2 ≥ 2。 对 g = 1+pk u、u
13 |                                                 j
14 | unit，在这些范围内 binomial expansion 给 vp (g p −1) = k +j。故 g 在每个 mod‑pn principal‑
15 | unit group 中的 orbit 恰为全部 1 + pk Z/pn Z。于是 g γp 推 Haar 到 additive ball 1 + pk Zp 的
16 | normalized Haar。
17 | 令 r3 = a、r5 = b0 。因此条件于上述 torsion residues 后，Tb 的 p‑coordinate 为 brb + pkb,p Zp
18 | 上的 additive Haar；own‑base coordinate 为 0，可记 kb,b = ∞。不同 p 使用独立的 γp , δp 。 两
19 | 个 additive Haar balls 之和仍 uniform 于半径取较大者的 ball，即 depth
20 |
21 |                                 Kp = min(k3,p , k5,p ) < ∞.
22 |
23 | 这里有限性使用了 3, 5 互素。对 finitely many torsion residues 混合， µP 仍对 open additive
24 |             Q
25 | subgroup p∈P pKp Zp translation‑invariant；与 νP 卷积保持该性质。 故可取 modulus mP =
26 | Q
27 |   p∈P p
28 |         Kp ， 使该 marginal density 恰为 F
29 |                                       mP 的 pullback。                    □
~~~~

</details>

实例见 `AC.Small.panel5`、`AC.Small.periods5`、`AC.Small.stable5`。

## F8 · `AC.Precision.stabilize`

[`A303656lean/Stabilize.lean` L46](A303656lean/Stabilize.lean#L46)

```lean
theorem stabilize (hP : ∀ r ∈ P, Nat.Prime r) (q : ℕ+) (hs : q.val.primeFactors ⊆ P)
    (hq : cutoff P ∣ q.val) (s : Bool) (x : Zhat) :
    two q 3 5 s (proj q x) = two (panel P hP) 3 5 s (proj (panel P hP) x)
```

```text
@AC.Precision.stabilize : ∀ {P : Finset ℕ} (hP : ∀ r ∈ P, Nat.Prime r) (q : ℕ+),
  (↑q).primeFactors ⊆ P →
    AC.Precision.cutoff P ∣ ↑q →
      ∀ (s : Bool) (x : AC.Limit.Zhat),
        AC.Precision.two q 3 5 s ((AC.Limit.proj q) x) =
          AC.Precision.two (AC.Precision.panel P hP) 3 5 s ((AC.Limit.proj (AC.Precision.panel P hP)) x)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 13 页 L4–29（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。对应原文由某个有限 modulus 决定。对任一由 P 支撑且为截断模数的倍数的 q，两个有限密度均逐点稳定。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L4–29 原文摘录</summary>

~~~~text
 4 | PROVED. 命题 13：每个 finite‑prime marginal 局部常值
 5 |
 6 | 对有限 prime set P，µP 有 locally constant Haar density； ρP 的 density 也局部常值，因而
 7 | 由某个有限 modulus 决定。
 8 | 证明。 对 b = 3, 5，选 Mb 为所有 odd p ∈ P、p 6= b 的 ordp (b) 的公倍数；若 2 ∈ P，另令 M3 为
 9 | 偶数。 条件于 α = a mod M3 、β = b0 mod M5 ，写 α = a + M3 γ、β = b0 + M5 δ，γ, δ 仍独立
10 |        b
11 | Haar 于 Z。
12 | 对 p 6= b，令 kb,p = vp (bMb −1)。 odd p 时 kb,p ≥ 1；p = 2 时 k3,2 ≥ 3、k5,2 ≥ 2。 对 g = 1+pk u、u
13 |                                                 j
14 | unit，在这些范围内 binomial expansion 给 vp (g p −1) = k +j。故 g 在每个 mod‑pn principal‑
15 | unit group 中的 orbit 恰为全部 1 + pk Z/pn Z。于是 g γp 推 Haar 到 additive ball 1 + pk Zp 的
16 | normalized Haar。
17 | 令 r3 = a、r5 = b0 。因此条件于上述 torsion residues 后，Tb 的 p‑coordinate 为 brb + pkb,p Zp
18 | 上的 additive Haar；own‑base coordinate 为 0，可记 kb,b = ∞。不同 p 使用独立的 γp , δp 。 两
19 | 个 additive Haar balls 之和仍 uniform 于半径取较大者的 ball，即 depth
20 |
21 |                                 Kp = min(k3,p , k5,p ) < ∞.
22 |
23 | 这里有限性使用了 3, 5 互素。对 finitely many torsion residues 混合， µP 仍对 open additive
24 |             Q
25 | subgroup p∈P pKp Zp translation‑invariant；与 νP 卷积保持该性质。 故可取 modulus mP =
26 | Q
27 |   p∈P p
28 |         Kp ， 使该 marginal density 恰为 F
29 |                                       mP 的 pullback。                    □
~~~~

</details>

实例见 `AC.Small.panel5`、`AC.Small.periods5`、`AC.Small.stable5`。

## F8 · `AC.Precision.finite_stable`

[`A303656lean/Stabilize.lean` L69](A303656lean/Stabilize.lean#L69)

```lean
theorem finite_stable (hP : ∀ r ∈ P, Nat.Prime r) (hs : q.val.primeFactors ⊆ P)
    (hq : cutoff P ∣ q.val) : finite q = finite (panel P hP)
```

```text
@AC.Precision.finite_stable : ∀ {P : Finset ℕ} {q : ℕ+} (hP : ∀ r ∈ P, Nat.Prime r),
  (↑q).primeFactors ⊆ P → AC.Precision.cutoff P ∣ ↑q → AC.Limit.finite q = AC.Limit.finite (AC.Precision.panel P hP)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

与该处有限商公式等价。[A2 原文 PDF 第 13 页 L4–29（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。ρ 的有限密度稳定式，乘 π 以后等价。目标取同一 x∈ℤ̂。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L4–29 原文摘录</summary>

~~~~text
 4 | PROVED. 命题 13：每个 finite‑prime marginal 局部常值
 5 |
 6 | 对有限 prime set P，µP 有 locally constant Haar density； ρP 的 density 也局部常值，因而
 7 | 由某个有限 modulus 决定。
 8 | 证明。 对 b = 3, 5，选 Mb 为所有 odd p ∈ P、p 6= b 的 ordp (b) 的公倍数；若 2 ∈ P，另令 M3 为
 9 | 偶数。 条件于 α = a mod M3 、β = b0 mod M5 ，写 α = a + M3 γ、β = b0 + M5 δ，γ, δ 仍独立
10 |        b
11 | Haar 于 Z。
12 | 对 p 6= b，令 kb,p = vp (bMb −1)。 odd p 时 kb,p ≥ 1；p = 2 时 k3,2 ≥ 3、k5,2 ≥ 2。 对 g = 1+pk u、u
13 |                                                 j
14 | unit，在这些范围内 binomial expansion 给 vp (g p −1) = k +j。故 g 在每个 mod‑pn principal‑
15 | unit group 中的 orbit 恰为全部 1 + pk Z/pn Z。于是 g γp 推 Haar 到 additive ball 1 + pk Zp 的
16 | normalized Haar。
17 | 令 r3 = a、r5 = b0 。因此条件于上述 torsion residues 后，Tb 的 p‑coordinate 为 brb + pkb,p Zp
18 | 上的 additive Haar；own‑base coordinate 为 0，可记 kb,b = ∞。不同 p 使用独立的 γp , δp 。 两
19 | 个 additive Haar balls 之和仍 uniform 于半径取较大者的 ball，即 depth
20 |
21 |                                 Kp = min(k3,p , k5,p ) < ∞.
22 |
23 | 这里有限性使用了 3, 5 互素。对 finitely many torsion residues 混合， µP 仍对 open additive
24 |             Q
25 | subgroup p∈P pKp Zp translation‑invariant；与 νP 卷积保持该性质。 故可取 modulus mP =
26 | Q
27 |   p∈P p
28 |         Kp ， 使该 marginal density 恰为 F
29 |                                       mP 的 pullback。                    □
~~~~

</details>

实例见 `AC.Small.panel5`、`AC.Small.periods5`、`AC.Small.stable5`。

## F8 · `AC.Precision.f_stable`

[`A303656lean/Stabilize.lean` L74](A303656lean/Stabilize.lean#L74)

```lean
theorem f_stable (hP : ∀ r ∈ P, Nat.Prime r) {n : ℕ} (hn : n ≠ 0)
    (hs : n.primeFactors ⊆ P) (hq : cutoff P ∣ n) (A : ℤ) :
    f n A = f (cutoff P) A
```

```text
@AC.Precision.f_stable : ∀ {P : Finset ℕ},
  (∀ r ∈ P, Nat.Prime r) →
    ∀ {n : ℕ},
      n ≠ 0 →
        n.primeFactors ⊆ P →
          AC.Precision.cutoff P ∣ n → ∀ (A : ℤ), AC.Local.f n A = AC.Local.f (AC.Precision.cutoff P) A
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

与该处有限商公式等价。[A2 原文 PDF 第 13 页 L4–29（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。同一结论对实际整数目标表述，用 F7 的 f_q。由整数对每个有限商满射可还原任意有限目标。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L4–29 原文摘录</summary>

~~~~text
 4 | PROVED. 命题 13：每个 finite‑prime marginal 局部常值
 5 |
 6 | 对有限 prime set P，µP 有 locally constant Haar density； ρP 的 density 也局部常值，因而
 7 | 由某个有限 modulus 决定。
 8 | 证明。 对 b = 3, 5，选 Mb 为所有 odd p ∈ P、p 6= b 的 ordp (b) 的公倍数；若 2 ∈ P，另令 M3 为
 9 | 偶数。 条件于 α = a mod M3 、β = b0 mod M5 ，写 α = a + M3 γ、β = b0 + M5 δ，γ, δ 仍独立
10 |        b
11 | Haar 于 Z。
12 | 对 p 6= b，令 kb,p = vp (bMb −1)。 odd p 时 kb,p ≥ 1；p = 2 时 k3,2 ≥ 3、k5,2 ≥ 2。 对 g = 1+pk u、u
13 |                                                 j
14 | unit，在这些范围内 binomial expansion 给 vp (g p −1) = k +j。故 g 在每个 mod‑pn principal‑
15 | unit group 中的 orbit 恰为全部 1 + pk Z/pn Z。于是 g γp 推 Haar 到 additive ball 1 + pk Zp 的
16 | normalized Haar。
17 | 令 r3 = a、r5 = b0 。因此条件于上述 torsion residues 后，Tb 的 p‑coordinate 为 brb + pkb,p Zp
18 | 上的 additive Haar；own‑base coordinate 为 0，可记 kb,b = ∞。不同 p 使用独立的 γp , δp 。 两
19 | 个 additive Haar balls 之和仍 uniform 于半径取较大者的 ball，即 depth
20 |
21 |                                 Kp = min(k3,p , k5,p ) < ∞.
22 |
23 | 这里有限性使用了 3, 5 互素。对 finitely many torsion residues 混合， µP 仍对 open additive
24 |             Q
25 | subgroup p∈P pKp Zp translation‑invariant；与 νP 卷积保持该性质。 故可取 modulus mP =
26 | Q
27 |   p∈P p
28 |         Kp ， 使该 marginal density 恰为 F
29 |                                       mP 的 pullback。                    □
~~~~

</details>

实例见 `AC.Small.panel5`、`AC.Small.periods5`、`AC.Small.stable5`。

## F8 · `AC.Precision.two_mass`

[`A303656lean/PowerLaw.lean` L47](A303656lean/PowerLaw.lean#L47)

```lean
theorem two_mass (q : ℕ+) (s : Bool) (a : ZMod q.val) :
    two q 3 5 s a = q.val * (law s).real (cylinder q a)
```

```text
AC.Precision.two_mass : ∀ (q : ℕ+) (s : Bool) (a : ZMod ↑q),
  AC.Precision.two q 3 5 s a = ↑↑q * (AC.Precision.law s).real (AC.Limit.cylinder q a)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

与该处有限商公式等价。[A2 原文 PDF 第 13 页 L4–29（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。原文 µP、ρP 的有限边缘分布。false 选取两个幂之和，true 加入两个独立平方。归一化为 q 倍余类质量。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L4–29 原文摘录</summary>

~~~~text
 4 | PROVED. 命题 13：每个 finite‑prime marginal 局部常值
 5 |
 6 | 对有限 prime set P，µP 有 locally constant Haar density； ρP 的 density 也局部常值，因而
 7 | 由某个有限 modulus 决定。
 8 | 证明。 对 b = 3, 5，选 Mb 为所有 odd p ∈ P、p 6= b 的 ordp (b) 的公倍数；若 2 ∈ P，另令 M3 为
 9 | 偶数。 条件于 α = a mod M3 、β = b0 mod M5 ，写 α = a + M3 γ、β = b0 + M5 δ，γ, δ 仍独立
10 |        b
11 | Haar 于 Z。
12 | 对 p 6= b，令 kb,p = vp (bMb −1)。 odd p 时 kb,p ≥ 1；p = 2 时 k3,2 ≥ 3、k5,2 ≥ 2。 对 g = 1+pk u、u
13 |                                                 j
14 | unit，在这些范围内 binomial expansion 给 vp (g p −1) = k +j。故 g 在每个 mod‑pn principal‑
15 | unit group 中的 orbit 恰为全部 1 + pk Z/pn Z。于是 g γp 推 Haar 到 additive ball 1 + pk Zp 的
16 | normalized Haar。
17 | 令 r3 = a、r5 = b0 。因此条件于上述 torsion residues 后，Tb 的 p‑coordinate 为 brb + pkb,p Zp
18 | 上的 additive Haar；own‑base coordinate 为 0，可记 kb,b = ∞。不同 p 使用独立的 γp , δp 。 两
19 | 个 additive Haar balls 之和仍 uniform 于半径取较大者的 ball，即 depth
20 |
21 |                                 Kp = min(k3,p , k5,p ) < ∞.
22 |
23 | 这里有限性使用了 3, 5 互素。对 finitely many torsion residues 混合， µP 仍对 open additive
24 |             Q
25 | subgroup p∈P pKp Zp translation‑invariant；与 νP 卷积保持该性质。 故可取 modulus mP =
26 | Q
27 |   p∈P p
28 |         Kp ， 使该 marginal density 恰为 F
29 |                                       mP 的 pullback。                    □
~~~~

</details>

实例见 `AC.Small.panel5`、`AC.Small.periods5`、`AC.Small.stable5`。

## F8 · `AC.Precision.law_trim`

[`A303656lean/PrimeMarginal.lean` L64](A303656lean/PrimeMarginal.lean#L64)

```lean
theorem law_trim (hP : ∀ r ∈ P, Nat.Prime r) (s : Bool) :
    (law s).trim (coordinates_le P) =
      (H.withDensity (fun x => ENNReal.ofReal (profile (panel P hP) s x))).trim
        (coordinates_le P)
```

```text
@AC.Precision.law_trim : ∀ {P : Finset ℕ} (hP : ∀ r ∈ P, Nat.Prime r) (s : Bool),
  (AC.Precision.law s).trim ⋯ =
    (AC.Limit.H.withDensity fun x => ENNReal.ofReal (AC.Precision.profile (AC.Precision.panel P hP) s x)).trim ⋯
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

与该处有限商公式等价。[A2 原文 PDF 第 13 页 L4–29（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。以所有 P 支撑的有限商生成的 σ-代数表示完整 P 坐标。给出边缘律与截断密度乘 Haar 在该 σ-代数上的等式。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L4–29 原文摘录</summary>

~~~~text
 4 | PROVED. 命题 13：每个 finite‑prime marginal 局部常值
 5 |
 6 | 对有限 prime set P，µP 有 locally constant Haar density； ρP 的 density 也局部常值，因而
 7 | 由某个有限 modulus 决定。
 8 | 证明。 对 b = 3, 5，选 Mb 为所有 odd p ∈ P、p 6= b 的 ordp (b) 的公倍数；若 2 ∈ P，另令 M3 为
 9 | 偶数。 条件于 α = a mod M3 、β = b0 mod M5 ，写 α = a + M3 γ、β = b0 + M5 δ，γ, δ 仍独立
10 |        b
11 | Haar 于 Z。
12 | 对 p 6= b，令 kb,p = vp (bMb −1)。 odd p 时 kb,p ≥ 1；p = 2 时 k3,2 ≥ 3、k5,2 ≥ 2。 对 g = 1+pk u、u
13 |                                                 j
14 | unit，在这些范围内 binomial expansion 给 vp (g p −1) = k +j。故 g 在每个 mod‑pn principal‑
15 | unit group 中的 orbit 恰为全部 1 + pk Z/pn Z。于是 g γp 推 Haar 到 additive ball 1 + pk Zp 的
16 | normalized Haar。
17 | 令 r3 = a、r5 = b0 。因此条件于上述 torsion residues 后，Tb 的 p‑coordinate 为 brb + pkb,p Zp
18 | 上的 additive Haar；own‑base coordinate 为 0，可记 kb,b = ∞。不同 p 使用独立的 γp , δp 。 两
19 | 个 additive Haar balls 之和仍 uniform 于半径取较大者的 ball，即 depth
20 |
21 |                                 Kp = min(k3,p , k5,p ) < ∞.
22 |
23 | 这里有限性使用了 3, 5 互素。对 finitely many torsion residues 混合， µP 仍对 open additive
24 |             Q
25 | subgroup p∈P pKp Zp translation‑invariant；与 νP 卷积保持该性质。 故可取 modulus mP =
26 | Q
27 |   p∈P p
28 |         Kp ， 使该 marginal density 恰为 F
29 |                                       mP 的 pullback。                    □
~~~~

</details>

实例见 `AC.Small.panel5`、`AC.Small.periods5`、`AC.Small.stable5`。

## F8 · `AC.Precision.Prop13`

[`A303656lean/PrimeMarginal.lean` L79](A303656lean/PrimeMarginal.lean#L79)

```lean
theorem Prop13 (hP : ∀ r ∈ P, Nat.Prime r) (s : Bool) :
    IsLocallyConstant (profile (panel P hP) s) ∧
    Measurable[coordinates P] (profile (panel P hP) s) ∧
    ∀ t : Set Zhat, MeasurableSet[coordinates P] t →
      (∫ x in t, profile (panel P hP) s x ∂H) = (law s).real t
```

```text
@AC.Precision.Prop13 : ∀ {P : Finset ℕ} (hP : ∀ r ∈ P, Nat.Prime r) (s : Bool),
  IsLocallyConstant (AC.Precision.profile (AC.Precision.panel P hP) s) ∧
    Measurable (AC.Precision.profile (AC.Precision.panel P hP) s) ∧
      ∀ (t : Set AC.Limit.Zhat),
        MeasurableSet t →
          ∫ (x : AC.Limit.Zhat) in t, AC.Precision.profile (AC.Precision.panel P hP) s x ∂AC.Limit.H =
            (AC.Precision.law s).real t
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 13 页 L4–29（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。原文『对有限 prime set P，µP 有 locally constant Haar density。ρP 的 density 也局部常值，因而由某个有限 modulus 决定。』等价。二者分别由 false、true 选出。给出局部常值性、可测性和所有完整坐标事件上的积分等式。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L4–29 原文摘录</summary>

~~~~text
 4 | PROVED. 命题 13：每个 finite‑prime marginal 局部常值
 5 |
 6 | 对有限 prime set P，µP 有 locally constant Haar density； ρP 的 density 也局部常值，因而
 7 | 由某个有限 modulus 决定。
 8 | 证明。 对 b = 3, 5，选 Mb 为所有 odd p ∈ P、p 6= b 的 ordp (b) 的公倍数；若 2 ∈ P，另令 M3 为
 9 | 偶数。 条件于 α = a mod M3 、β = b0 mod M5 ，写 α = a + M3 γ、β = b0 + M5 δ，γ, δ 仍独立
10 |        b
11 | Haar 于 Z。
12 | 对 p 6= b，令 kb,p = vp (bMb −1)。 odd p 时 kb,p ≥ 1；p = 2 时 k3,2 ≥ 3、k5,2 ≥ 2。 对 g = 1+pk u、u
13 |                                                 j
14 | unit，在这些范围内 binomial expansion 给 vp (g p −1) = k +j。故 g 在每个 mod‑pn principal‑
15 | unit group 中的 orbit 恰为全部 1 + pk Z/pn Z。于是 g γp 推 Haar 到 additive ball 1 + pk Zp 的
16 | normalized Haar。
17 | 令 r3 = a、r5 = b0 。因此条件于上述 torsion residues 后，Tb 的 p‑coordinate 为 brb + pkb,p Zp
18 | 上的 additive Haar；own‑base coordinate 为 0，可记 kb,b = ∞。不同 p 使用独立的 γp , δp 。 两
19 | 个 additive Haar balls 之和仍 uniform 于半径取较大者的 ball，即 depth
20 |
21 |                                 Kp = min(k3,p , k5,p ) < ∞.
22 |
23 | 这里有限性使用了 3, 5 互素。对 finitely many torsion residues 混合， µP 仍对 open additive
24 |             Q
25 | subgroup p∈P pKp Zp translation‑invariant；与 νP 卷积保持该性质。 故可取 modulus mP =
26 | Q
27 |   p∈P p
28 |         Kp ， 使该 marginal density 恰为 F
29 |                                       mP 的 pullback。                    □
~~~~

</details>

实例见 `AC.Small.panel5`、`AC.Small.periods5`、`AC.Small.stable5`。

## F8 · `AC.Precision.cond_complete`

[`A303656lean/PrimeMarginal.lean` L97](A303656lean/PrimeMarginal.lean#L97)

```lean
theorem cond_complete (hP : ∀ r ∈ P, Nat.Prime r) :
    H[limit | coordinates P] =ᵐ[H] finite (panel P hP)
```

```text
@AC.Precision.cond_complete : ∀ {P : Finset ℕ} (hP : ∀ r ∈ P, Nat.Prime r),
  AC.Limit.H[AC.Limit.limit | AC.Precision.coordinates P] =ᵐ[AC.Limit.H] AC.Limit.finite (AC.Precision.panel P hP)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 13 页 L4–29（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。『使该 marginal density 恰为 F_mP 的 pullback。』等价。已证明主密度和完整坐标上的边缘公式，因此条件期望等于截断有限函数。等式两边均乘 π。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L4–29 原文摘录</summary>

~~~~text
 4 | PROVED. 命题 13：每个 finite‑prime marginal 局部常值
 5 |
 6 | 对有限 prime set P，µP 有 locally constant Haar density； ρP 的 density 也局部常值，因而
 7 | 由某个有限 modulus 决定。
 8 | 证明。 对 b = 3, 5，选 Mb 为所有 odd p ∈ P、p 6= b 的 ordp (b) 的公倍数；若 2 ∈ P，另令 M3 为
 9 | 偶数。 条件于 α = a mod M3 、β = b0 mod M5 ，写 α = a + M3 γ、β = b0 + M5 δ，γ, δ 仍独立
10 |        b
11 | Haar 于 Z。
12 | 对 p 6= b，令 kb,p = vp (bMb −1)。 odd p 时 kb,p ≥ 1；p = 2 时 k3,2 ≥ 3、k5,2 ≥ 2。 对 g = 1+pk u、u
13 |                                                 j
14 | unit，在这些范围内 binomial expansion 给 vp (g p −1) = k +j。故 g 在每个 mod‑pn principal‑
15 | unit group 中的 orbit 恰为全部 1 + pk Z/pn Z。于是 g γp 推 Haar 到 additive ball 1 + pk Zp 的
16 | normalized Haar。
17 | 令 r3 = a、r5 = b0 。因此条件于上述 torsion residues 后，Tb 的 p‑coordinate 为 brb + pkb,p Zp
18 | 上的 additive Haar；own‑base coordinate 为 0，可记 kb,b = ∞。不同 p 使用独立的 γp , δp 。 两
19 | 个 additive Haar balls 之和仍 uniform 于半径取较大者的 ball，即 depth
20 |
21 |                                 Kp = min(k3,p , k5,p ) < ∞.
22 |
23 | 这里有限性使用了 3, 5 互素。对 finitely many torsion residues 混合， µP 仍对 open additive
24 |             Q
25 | subgroup p∈P pKp Zp translation‑invariant；与 νP 卷积保持该性质。 故可取 modulus mP =
26 | Q
27 |   p∈P p
28 |         Kp ， 使该 marginal density 恰为 F
29 |                                       mP 的 pullback。                    □
~~~~

</details>

实例见 `AC.Small.panel5`、`AC.Small.periods5`、`AC.Small.stable5`。

## F8 · `AC.Precision.past_full`

[`A303656lean/PrimeFiltration.lean` L42](A303656lean/PrimeFiltration.lean#L42)

```lean
theorem past_full : (⨆ n, past n) = (inferInstance : MeasurableSpace Zhat)
```

```text
AC.Precision.past_full : ⨆ n, ↑AC.Precision.past n = inferInstance
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 12 页 L4–49（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。原文 FP 增大生成 G 的全部 Borel sigma-field。等价。以 n+5 为素数界，由每个有限商被某层包含推出。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L4–49 原文摘录</summary>

~~~~text
 4 | PROVED. 定理 11：uniform positivity inheritance
 5 |
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
32 | 除以 F≤P (x)2 得 (16)；归一化后的 density 均值为 1， 再用 Cauchy‑‑Schwarz 得 (17)。 这也可
33 | 解释为 posterior mixture 的 Jensen inequality，但证明无需假定 posterior 与 prior 等价。
34 | 当 F≤P (x) = 0 时，非负性和条件平均为零给 F (x, y) = 0 对 a.e. y 成立。                 □
35 |
36 | PROVED. 定理 12：没有 finite‑prime 层看不见的正测零集
37 |
38 |                                          [
39 |                        {F = 0} =             {F≤P = 0}        mod H‑null.                  (19)
40 |                                      P ≥5
41 |
42 |                            T
43 | 证明。 置 A = {F > 0}、B =          P ≥5 {F≤P > 0}。 非负性给 A ⊂ B modulo null sets。定理 11
44 | 给
45 |                                EH [1A | FP ] ≥ C0−1 1{F≤P >0} .
46 | 这里只需整数 P ≥ 5，所以所有 exceptional null sets 的并仍为 null。 FP 增大生成 G 的全部
47 | Borel sigma‑field，Lévy upward theorem 给 EH [1A | FP ] → 1A a.e.。 在 B 上，左侧每一步
48 | 至少为 C0−1 ，故其极限不可能为 0。 所以 B ⊂ A modulo null，得证。 此处常数独立于 P 是关
49 | 键；只有每个固定 P 的有限界并不够。                                                        □
~~~~

</details>

实例见 `AC.Small.relative5`、`AC.Small.stable5`。

## F8 · `AC.Precision.low_cond`

[`A303656lean/PrimeFiltration.lean` L52](A303656lean/PrimeFiltration.lean#L52)

```lean
theorem low_cond (n : ℕ) : H[limit | past n] =ᵐ[H] low n
```

```text
AC.Precision.low_cond : ∀ (n : ℕ), AC.Limit.H[AC.Limit.limit | ↑AC.Precision.past n] =ᵐ[AC.Limit.H] AC.Precision.low n
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 12 页 L4–49（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。原文 F≤P = EH[F | FP]。等价，两边均乘 π，并用已证的命题 13 确定右侧的局部常值版本。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L4–49 原文摘录</summary>

~~~~text
 4 | PROVED. 定理 11：uniform positivity inheritance
 5 |
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
32 | 除以 F≤P (x)2 得 (16)；归一化后的 density 均值为 1， 再用 Cauchy‑‑Schwarz 得 (17)。 这也可
33 | 解释为 posterior mixture 的 Jensen inequality，但证明无需假定 posterior 与 prior 等价。
34 | 当 F≤P (x) = 0 时，非负性和条件平均为零给 F (x, y) = 0 对 a.e. y 成立。                 □
35 |
36 | PROVED. 定理 12：没有 finite‑prime 层看不见的正测零集
37 |
38 |                                          [
39 |                        {F = 0} =             {F≤P = 0}        mod H‑null.                  (19)
40 |                                      P ≥5
41 |
42 |                            T
43 | 证明。 置 A = {F > 0}、B =          P ≥5 {F≤P > 0}。 非负性给 A ⊂ B modulo null sets。定理 11
44 | 给
45 |                                EH [1A | FP ] ≥ C0−1 1{F≤P >0} .
46 | 这里只需整数 P ≥ 5，所以所有 exceptional null sets 的并仍为 null。 FP 增大生成 G 的全部
47 | Borel sigma‑field，Lévy upward theorem 给 EH [1A | FP ] → 1A a.e.。 在 B 上，左侧每一步
48 | 至少为 C0−1 ，故其极限不可能为 0。 所以 B ⊂ A modulo null，得证。 此处常数独立于 P 是关
49 | 键；只有每个固定 P 的有限界并不够。                                                        □
~~~~

</details>

实例见 `AC.Small.relative5`、`AC.Small.stable5`。

## F8 · `AC.Precision.low_zeros`

[`A303656lean/PrimeFiltration.lean` L58](A303656lean/PrimeFiltration.lean#L58)

```lean
theorem low_zeros :
    (⋃ n, {x | low n x = 0}) = finiteZeros
```

```text
AC.Precision.low_zeros : ⋃ n, {x | AC.Precision.low n x = 0} = AC.Limit.finiteZeros
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 13 页 L31–42（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。原文 ⋃P{F≤P=0}=⋃q{Fq=0}。等价。每个 q 和对应截断模数的公倍数仍由该组素数支撑，直接用同一输出降层。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L31–42 原文摘录</summary>

~~~~text
31 | PROVED. 主定理 A 的完成
32 |
33 | 对 P = {p : p ≤ P }，命题 13 把定理 12 的每个零集变成 finite quotient zero‑cylinders。反
34 | 向，若 Fq (a) = 0，取 P 含 q 的所有 prime factors，则 非负 continuous function F≤P 在该
35 | cylinder 上的积分为 0，故在其中处处为 0。 因此
36 |                       [             [
37 |                          {F≤P = 0} = {Fq (x mod q) = 0}.
38 |                            P               q
39 |
40 | 每个右侧 cylinder 是 open 且 ρ‑null，所以在 supp ρ 之外。 反过来，support 外的点有一个
41 | ρ‑null finite cylinder 邻域，故属于右侧。 配合 (19) 得 (1)。 最后，G \ K open；非空 open set
42 | 的 Haar measure 严格正， 所以 H(G \ K) = 0 当且仅当 K = G，得到 (2)。                 □
~~~~

</details>

实例见 `AC.Small.relative5`、`AC.Small.stable5`。

## F8 · `AC.Precision.mark_limit`

[`A303656lean/Relative.lean` L39](A303656lean/Relative.lean#L39)

```lean
theorem mark_limit (hg : MemLp g 2 H) :
    ∀ᵐ x ∂H, Tendsto (fun n => H[mark g | past n] x) atTop (𝓝 (mark g x))
```

```text
@AC.Precision.mark_limit : ∀ {g : AC.Limit.Zhat → ℝ},
  MeasureTheory.MemLp g 2 AC.Limit.H →
    ∀ᵐ (x : AC.Limit.Zhat) ∂AC.Limit.H,
      Filter.Tendsto (fun n => AC.Limit.H[AC.Precision.mark g | ↑AC.Precision.past n] x) Filter.atTop
        (nhds (AC.Precision.mark g x))
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

比原文所需的这一步更强。[A2 原文 PDF 第 12 页 L4–49（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。原文 Lévy upward theorem 给 EH[1A | FP]→1A a.e.。更一般，任一真实 L² 函数的正集均可，允许选取 a.e. 相等的可测版本。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L4–49 原文摘录</summary>

~~~~text
 4 | PROVED. 定理 11：uniform positivity inheritance
 5 |
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
32 | 除以 F≤P (x)2 得 (16)；归一化后的 density 均值为 1， 再用 Cauchy‑‑Schwarz 得 (17)。 这也可
33 | 解释为 posterior mixture 的 Jensen inequality，但证明无需假定 posterior 与 prior 等价。
34 | 当 F≤P (x) = 0 时，非负性和条件平均为零给 F (x, y) = 0 对 a.e. y 成立。                 □
35 |
36 | PROVED. 定理 12：没有 finite‑prime 层看不见的正测零集
37 |
38 |                                          [
39 |                        {F = 0} =             {F≤P = 0}        mod H‑null.                  (19)
40 |                                      P ≥5
41 |
42 |                            T
43 | 证明。 置 A = {F > 0}、B =          P ≥5 {F≤P > 0}。 非负性给 A ⊂ B modulo null sets。定理 11
44 | 给
45 |                                EH [1A | FP ] ≥ C0−1 1{F≤P >0} .
46 | 这里只需整数 P ≥ 5，所以所有 exceptional null sets 的并仍为 null。 FP 增大生成 G 的全部
47 | Borel sigma‑field，Lévy upward theorem 给 EH [1A | FP ] → 1A a.e.。 在 B 上，左侧每一步
48 | 至少为 C0−1 ，故其极限不可能为 0。 所以 B ⊂ A modulo null，得证。 此处常数独立于 P 是关
49 | 键；只有每个固定 P 的有限界并不够。                                                        □
~~~~

</details>

实例见 `AC.Small.relative5`、`AC.Small.stable5`。

## F8 · `AC.Precision.tangent`

[`A303656lean/Relative.lean` L53](A303656lean/Relative.lean#L53)

```lean
theorem tangent (hg : MemLp g 2 H) (hn : ∀ x, 0 ≤ g x) (t : ℝ) (n : ℕ) :
    ∀ᵐ x ∂H, 2*t * H[g | past n] x ≤ H[sq g | past n] x + t^2 * H[mark g | past n] x
```

```text
@AC.Precision.tangent : ∀ {g : AC.Limit.Zhat → ℝ},
  MeasureTheory.MemLp g 2 AC.Limit.H →
    (∀ (x : AC.Limit.Zhat), 0 ≤ g x) →
      ∀ (t : ℝ) (n : ℕ),
        ∀ᵐ (x : AC.Limit.Zhat) ∂AC.Limit.H,
          2 * t * AC.Limit.H[g | ↑AC.Precision.past n] x ≤
            AC.Limit.H[AC.Precision.sq g | ↑AC.Precision.past n] x +
              t ^ 2 * AC.Limit.H[AC.Precision.mark g | ↑AC.Precision.past n] x
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 12 页 L4–49（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。辅助条件 Cauchy–Schwarz 步骤。对任意固定实数 t，将非负函数满足的 2tg≤g²+t²1_{g>0} 取条件期望。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L4–49 原文摘录</summary>

~~~~text
 4 | PROVED. 定理 11：uniform positivity inheritance
 5 |
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
32 | 除以 F≤P (x)2 得 (16)；归一化后的 density 均值为 1， 再用 Cauchy‑‑Schwarz 得 (17)。 这也可
33 | 解释为 posterior mixture 的 Jensen inequality，但证明无需假定 posterior 与 prior 等价。
34 | 当 F≤P (x) = 0 时，非负性和条件平均为零给 F (x, y) = 0 对 a.e. y 成立。                 □
35 |
36 | PROVED. 定理 12：没有 finite‑prime 层看不见的正测零集
37 |
38 |                                          [
39 |                        {F = 0} =             {F≤P = 0}        mod H‑null.                  (19)
40 |                                      P ≥5
41 |
42 |                            T
43 | 证明。 置 A = {F > 0}、B =          P ≥5 {F≤P > 0}。 非负性给 A ⊂ B modulo null sets。定理 11
44 | 给
45 |                                EH [1A | FP ] ≥ C0−1 1{F≤P >0} .
46 | 这里只需整数 P ≥ 5，所以所有 exceptional null sets 的并仍为 null。 FP 增大生成 G 的全部
47 | Borel sigma‑field，Lévy upward theorem 给 EH [1A | FP ] → 1A a.e.。 在 B 上，左侧每一步
48 | 至少为 C0−1 ，故其极限不可能为 0。 所以 B ⊂ A modulo null，得证。 此处常数独立于 P 是关
49 | 键；只有每个固定 P 的有限界并不够。                                                        □
~~~~

</details>

实例见 `AC.Small.relative5`、`AC.Small.stable5`。

## F8 · `AC.Precision.relative_algebra`

[`A303656lean/Relative.lean` L73](A303656lean/Relative.lean#L73)

```lean
theorem relative_algebra {c u v w : ℝ} (hc : 0 < c) (hu : 0 < u)
    (hv : v ≤ c*u^2) (h : 2*(c*u)*u ≤ v+(c*u)^2*w) : c⁻¹ ≤ w
```

```text
@AC.Precision.relative_algebra : ∀ {c u v w : ℝ},
  0 < c → 0 < u → v ≤ c * u ^ 2 → 2 * (c * u) * u ≤ v + (c * u) ^ 2 * w → c⁻¹ ≤ w
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 12 页 L4–49（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。由式 (16) 到式 (17) 的实数不等式，代入 t=c·u 只需正的条件均值 u。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L4–49 原文摘录</summary>

~~~~text
 4 | PROVED. 定理 11：uniform positivity inheritance
 5 |
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
32 | 除以 F≤P (x)2 得 (16)；归一化后的 density 均值为 1， 再用 Cauchy‑‑Schwarz 得 (17)。 这也可
33 | 解释为 posterior mixture 的 Jensen inequality，但证明无需假定 posterior 与 prior 等价。
34 | 当 F≤P (x) = 0 时，非负性和条件平均为零给 F (x, y) = 0 对 a.e. y 成立。                 □
35 |
36 | PROVED. 定理 12：没有 finite‑prime 层看不见的正测零集
37 |
38 |                                          [
39 |                        {F = 0} =             {F≤P = 0}        mod H‑null.                  (19)
40 |                                      P ≥5
41 |
42 |                            T
43 | 证明。 置 A = {F > 0}、B =          P ≥5 {F≤P > 0}。 非负性给 A ⊂ B modulo null sets。定理 11
44 | 给
45 |                                EH [1A | FP ] ≥ C0−1 1{F≤P >0} .
46 | 这里只需整数 P ≥ 5，所以所有 exceptional null sets 的并仍为 null。 FP 增大生成 G 的全部
47 | Borel sigma‑field，Lévy upward theorem 给 EH [1A | FP ] → 1A a.e.。 在 B 上，左侧每一步
48 | 至少为 C0−1 ，故其极限不可能为 0。 所以 B ⊂ A modulo null，得证。 此处常数独立于 P 是关
49 | 键；只有每个固定 P 的有限界并不够。                                                        □
~~~~

</details>

实例见 `AC.Small.relative5`、`AC.Small.stable5`。

## F8 · `AC.Precision.inherit_bound`

[`A303656lean/Detection.lean` L27](A303656lean/Detection.lean#L27)

```lean
theorem inherit_bound (hg : MemLp g 2 H) (hn : ∀ x, 0 ≤ g x)
    (hw : ∀ n, H[g | past n] =ᵐ[H] w n)
    (hv : ∀ n, ∃ q : ℕ+, ∃ a : ZMod q.val → ℝ, ∀ x, w n x = a (proj q x))
    (hc : 0 < c) (h : RelativeBound g w c) : Inheritance g w c
```

```text
@AC.Precision.inherit_bound : ∀ {g : AC.Limit.Zhat → ℝ} {w : ℕ → AC.Limit.Zhat → ℝ} {c : ℝ},
  MeasureTheory.MemLp g 2 AC.Limit.H →
    (∀ (x : AC.Limit.Zhat), 0 ≤ g x) →
      (∀ (n : ℕ), AC.Limit.H[g | ↑AC.Precision.past n] =ᵐ[AC.Limit.H] w n) →
        (∀ (n : ℕ), ∃ q a, ∀ (x : AC.Limit.Zhat), w n x = a ((AC.Limit.proj q) x)) →
          0 < c → AC.Precision.RelativeBound g w c → AC.Precision.Inheritance g w c
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 12 页 L4–49（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。原文再用 Cauchy–Schwarz 得 (17)。对有限商可读的条件均值，实参只有有限多个值，可以先合并所有 a.e. 例外集再代入。此版本以 (16) 为前提。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L4–49 原文摘录</summary>

~~~~text
 4 | PROVED. 定理 11：uniform positivity inheritance
 5 |
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
32 | 除以 F≤P (x)2 得 (16)；归一化后的 density 均值为 1， 再用 Cauchy‑‑Schwarz 得 (17)。 这也可
33 | 解释为 posterior mixture 的 Jensen inequality，但证明无需假定 posterior 与 prior 等价。
34 | 当 F≤P (x) = 0 时，非负性和条件平均为零给 F (x, y) = 0 对 a.e. y 成立。                 □
35 |
36 | PROVED. 定理 12：没有 finite‑prime 层看不见的正测零集
37 |
38 |                                          [
39 |                        {F = 0} =             {F≤P = 0}        mod H‑null.                  (19)
40 |                                      P ≥5
41 |
42 |                            T
43 | 证明。 置 A = {F > 0}、B =          P ≥5 {F≤P > 0}。 非负性给 A ⊂ B modulo null sets。定理 11
44 | 给
45 |                                EH [1A | FP ] ≥ C0−1 1{F≤P >0} .
46 | 这里只需整数 P ≥ 5，所以所有 exceptional null sets 的并仍为 null。 FP 增大生成 G 的全部
47 | Borel sigma‑field，Lévy upward theorem 给 EH [1A | FP ] → 1A a.e.。 在 B 上，左侧每一步
48 | 至少为 C0−1 ，故其极限不可能为 0。 所以 B ⊂ A modulo null，得证。 此处常数独立于 P 是关
49 | 键；只有每个固定 P 的有限界并不够。                                                        □
~~~~

</details>

实例见 `AC.Small.relative5`、`AC.Small.stable5`。

## F8 · `AC.Precision.detect`

[`A303656lean/Detection.lean` L42](A303656lean/Detection.lean#L42)

```lean
theorem detect (hg : MemLp g 2 H) (hc : 0 < c) (h : Inheritance g w c) :
    ∀ᵐ x ∂H, (∀ n, 0 < w n x) → 0 < g x
```

```text
@AC.Precision.detect : ∀ {g : AC.Limit.Zhat → ℝ} {w : ℕ → AC.Limit.Zhat → ℝ} {c : ℝ},
  MeasureTheory.MemLp g 2 AC.Limit.H →
    0 < c → AC.Precision.Inheritance g w c → ∀ᵐ (x : AC.Limit.Zhat) ∂AC.Limit.H, (∀ (n : ℕ), 0 < w n x) → 0 < g x
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

比原文所需的这一步更强。[A2 原文 PDF 第 12 页 L4–49（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。定理 12 在所有有限素数条件均值均为正之处的方向，对任何 L² 函数成立。需要统一下界 1/c，不能把 c 的存在量词移到每层之内。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L4–49 原文摘录</summary>

~~~~text
 4 | PROVED. 定理 11：uniform positivity inheritance
 5 |
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
32 | 除以 F≤P (x)2 得 (16)；归一化后的 density 均值为 1， 再用 Cauchy‑‑Schwarz 得 (17)。 这也可
33 | 解释为 posterior mixture 的 Jensen inequality，但证明无需假定 posterior 与 prior 等价。
34 | 当 F≤P (x) = 0 时，非负性和条件平均为零给 F (x, y) = 0 对 a.e. y 成立。                 □
35 |
36 | PROVED. 定理 12：没有 finite‑prime 层看不见的正测零集
37 |
38 |                                          [
39 |                        {F = 0} =             {F≤P = 0}        mod H‑null.                  (19)
40 |                                      P ≥5
41 |
42 |                            T
43 | 证明。 置 A = {F > 0}、B =          P ≥5 {F≤P > 0}。 非负性给 A ⊂ B modulo null sets。定理 11
44 | 给
45 |                                EH [1A | FP ] ≥ C0−1 1{F≤P >0} .
46 | 这里只需整数 P ≥ 5，所以所有 exceptional null sets 的并仍为 null。 FP 增大生成 G 的全部
47 | Borel sigma‑field，Lévy upward theorem 给 EH [1A | FP ] → 1A a.e.。 在 B 上，左侧每一步
48 | 至少为 C0−1 ，故其极限不可能为 0。 所以 B ⊂ A modulo null，得证。 此处常数独立于 P 是关
49 | 键；只有每个固定 P 的有限界并不够。                                                        □
~~~~

</details>

实例见 `AC.Small.relative5`、`AC.Small.stable5`。

## F8 · `AC.Precision.A2_17`

[`A303656lean/Detection.lean` L52](A303656lean/Detection.lean#L52)

```lean
theorem A2_17 (hc : 0 < c) (h : RelativeBound limit low c) :
    Inheritance limit low c
```

```text
@AC.Precision.A2_17 : ∀ {c : ℝ},
  0 < c →
    AC.Precision.RelativeBound AC.Limit.limit AC.Precision.low c →
      AC.Precision.Inheritance AC.Limit.limit AC.Precision.low c
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 12 页 L4–49（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。式 (16) ⇒ (17)。RelativeBound 用条件二阶矩乘回正的分母，等价。此处保留 (16) 为输入。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L4–49 原文摘录</summary>

~~~~text
 4 | PROVED. 定理 11：uniform positivity inheritance
 5 |
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
32 | 除以 F≤P (x)2 得 (16)；归一化后的 density 均值为 1， 再用 Cauchy‑‑Schwarz 得 (17)。 这也可
33 | 解释为 posterior mixture 的 Jensen inequality，但证明无需假定 posterior 与 prior 等价。
34 | 当 F≤P (x) = 0 时，非负性和条件平均为零给 F (x, y) = 0 对 a.e. y 成立。                 □
35 |
36 | PROVED. 定理 12：没有 finite‑prime 层看不见的正测零集
37 |
38 |                                          [
39 |                        {F = 0} =             {F≤P = 0}        mod H‑null.                  (19)
40 |                                      P ≥5
41 |
42 |                            T
43 | 证明。 置 A = {F > 0}、B =          P ≥5 {F≤P > 0}。 非负性给 A ⊂ B modulo null sets。定理 11
44 | 给
45 |                                EH [1A | FP ] ≥ C0−1 1{F≤P >0} .
46 | 这里只需整数 P ≥ 5，所以所有 exceptional null sets 的并仍为 null。 FP 增大生成 G 的全部
47 | Borel sigma‑field，Lévy upward theorem 给 EH [1A | FP ] → 1A a.e.。 在 B 上，左侧每一步
48 | 至少为 C0−1 ，故其极限不可能为 0。 所以 B ⊂ A modulo null，得证。 此处常数独立于 P 是关
49 | 键；只有每个固定 P 的有限界并不够。                                                        □
~~~~

</details>

实例见 `AC.Small.relative5`、`AC.Small.stable5`。

## F8 · `AC.Precision.A2_19`

[`A303656lean/Detection.lean` L57](A303656lean/Detection.lean#L57)

```lean
theorem A2_19 (hc : 0 < c) (h : Inheritance limit low c) :
    zeroSet =ᵐ[H] ⋃ n, {x | low n x = 0}
```

```text
@AC.Precision.A2_19 : ∀ {c : ℝ},
  0 < c →
    AC.Precision.Inheritance AC.Limit.limit AC.Precision.low c →
      AC.Limit.zeroSet =ᵐ[AC.Limit.H] ⋃ n, {x | AC.Precision.low n x = 0}
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 12 页 L4–49（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。原文定理 12，{F=0}=⋃_{P≥5}{F≤P=0} mod H-null。等价，输入是定理 11 的式 (17)。有限层零点属于极限零集的方向已逐点证明。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L4–49 原文摘录</summary>

~~~~text
 4 | PROVED. 定理 11：uniform positivity inheritance
 5 |
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
32 | 除以 F≤P (x)2 得 (16)；归一化后的 density 均值为 1， 再用 Cauchy‑‑Schwarz 得 (17)。 这也可
33 | 解释为 posterior mixture 的 Jensen inequality，但证明无需假定 posterior 与 prior 等价。
34 | 当 F≤P (x) = 0 时，非负性和条件平均为零给 F (x, y) = 0 对 a.e. y 成立。                 □
35 |
36 | PROVED. 定理 12：没有 finite‑prime 层看不见的正测零集
37 |
38 |                                          [
39 |                        {F = 0} =             {F≤P = 0}        mod H‑null.                  (19)
40 |                                      P ≥5
41 |
42 |                            T
43 | 证明。 置 A = {F > 0}、B =          P ≥5 {F≤P > 0}。 非负性给 A ⊂ B modulo null sets。定理 11
44 | 给
45 |                                EH [1A | FP ] ≥ C0−1 1{F≤P >0} .
46 | 这里只需整数 P ≥ 5，所以所有 exceptional null sets 的并仍为 null。 FP 增大生成 G 的全部
47 | Borel sigma‑field，Lévy upward theorem 给 EH [1A | FP ] → 1A a.e.。 在 B 上，左侧每一步
48 | 至少为 C0−1 ，故其极限不可能为 0。 所以 B ⊂ A modulo null，得证。 此处常数独立于 P 是关
49 | 键；只有每个固定 P 的有限界并不够。                                                        □
~~~~

</details>

实例见 `AC.Small.relative5`、`AC.Small.stable5`。

## F8 · `AC.Precision.A2_from_relative`

[`A303656lean/Detection.lean` L65](A303656lean/Detection.lean#L65)

```lean
theorem A2_from_relative (h : ∃ c, 0 < c ∧ RelativeBound limit low c) : A2
```

```text
AC.Precision.A2_from_relative : (∃ c, 0 < c ∧ AC.Precision.RelativeBound AC.Limit.limit AC.Precision.low c) →
  AC.Limit.A2
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

比无条件的极限结论弱。[A2 原文 PDF 第 12 页 L4–49（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。给定式 (16) 的一致常数，证明 A2 包括完整零集等式。后文 AC.Tail.A2_16 将这个相对二阶矩界归约到定理 9 的底数 5 版本。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L4–49 原文摘录</summary>

~~~~text
 4 | PROVED. 定理 11：uniform positivity inheritance
 5 |
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
32 | 除以 F≤P (x)2 得 (16)；归一化后的 density 均值为 1， 再用 Cauchy‑‑Schwarz 得 (17)。 这也可
33 | 解释为 posterior mixture 的 Jensen inequality，但证明无需假定 posterior 与 prior 等价。
34 | 当 F≤P (x) = 0 时，非负性和条件平均为零给 F (x, y) = 0 对 a.e. y 成立。                 □
35 |
36 | PROVED. 定理 12：没有 finite‑prime 层看不见的正测零集
37 |
38 |                                          [
39 |                        {F = 0} =             {F≤P = 0}        mod H‑null.                  (19)
40 |                                      P ≥5
41 |
42 |                            T
43 | 证明。 置 A = {F > 0}、B =          P ≥5 {F≤P > 0}。 非负性给 A ⊂ B modulo null sets。定理 11
44 | 给
45 |                                EH [1A | FP ] ≥ C0−1 1{F≤P >0} .
46 | 这里只需整数 P ≥ 5，所以所有 exceptional null sets 的并仍为 null。 FP 增大生成 G 的全部
47 | Borel sigma‑field，Lévy upward theorem 给 EH [1A | FP ] → 1A a.e.。 在 B 上，左侧每一步
48 | 至少为 C0−1 ，故其极限不可能为 0。 所以 B ⊂ A modulo null，得证。 此处常数独立于 P 是关
49 | 键；只有每个固定 P 的有限界并不够。                                                        □
~~~~

</details>

实例见 `AC.Small.relative5`、`AC.Small.stable5`。

## F8 · `AC.Precision.positive_iff`

[`A303656lean/Detection.lean` L71](A303656lean/Detection.lean#L71)

```lean
theorem positive_iff (h : ∃ c, 0 < c ∧ RelativeBound limit low c) :
    (POS ↔ LP) ∧ (LP ↔ K = Set.univ)
```

```text
AC.Precision.positive_iff : (∃ c, 0 < c ∧ AC.Precision.RelativeBound AC.Limit.limit AC.Precision.low c) →
  (AC.Limit.POS ↔ AC.Local.LP) ∧ (AC.Local.LP ↔ AC.Limit.K = Set.univ)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

比无条件的极限结论弱。[A2 原文 PDF 第 12 页 L4–49（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。给定式 (16) 推出 POS ⇔ LP ⇔ K=G，结论与主定理推论相同。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L4–49 原文摘录</summary>

~~~~text
 4 | PROVED. 定理 11：uniform positivity inheritance
 5 |
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
32 | 除以 F≤P (x)2 得 (16)；归一化后的 density 均值为 1， 再用 Cauchy‑‑Schwarz 得 (17)。 这也可
33 | 解释为 posterior mixture 的 Jensen inequality，但证明无需假定 posterior 与 prior 等价。
34 | 当 F≤P (x) = 0 时，非负性和条件平均为零给 F (x, y) = 0 对 a.e. y 成立。                 □
35 |
36 | PROVED. 定理 12：没有 finite‑prime 层看不见的正测零集
37 |
38 |                                          [
39 |                        {F = 0} =             {F≤P = 0}        mod H‑null.                  (19)
40 |                                      P ≥5
41 |
42 |                            T
43 | 证明。 置 A = {F > 0}、B =          P ≥5 {F≤P > 0}。 非负性给 A ⊂ B modulo null sets。定理 11
44 | 给
45 |                                EH [1A | FP ] ≥ C0−1 1{F≤P >0} .
46 | 这里只需整数 P ≥ 5，所以所有 exceptional null sets 的并仍为 null。 FP 增大生成 G 的全部
47 | Borel sigma‑field，Lévy upward theorem 给 EH [1A | FP ] → 1A a.e.。 在 B 上，左侧每一步
48 | 至少为 C0−1 ，故其极限不可能为 0。 所以 B ⊂ A modulo null，得证。 此处常数独立于 P 是关
49 | 键；只有每个固定 P 的有限界并不够。                                                        □
~~~~

</details>

实例见 `AC.Small.relative5`、`AC.Small.stable5`。

## F8 · `AC.Precision.density_from_relative`

[`A303656lean/Detection.lean` L75](A303656lean/Detection.lean#L75)

```lean
theorem density_from_relative (h : ∃ c, 0 < c ∧ RelativeBound limit low c)
    (a : I3) (n : NoCover) : DensityZero
```

```text
AC.Precision.density_from_relative : (∃ c, 0 < c ∧ AC.Precision.RelativeBound AC.Limit.limit AC.Precision.low c) →
  AC.Limit.I3 → AC.NoCover → AC.Limit.DensityZero
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

与原文在这些前提下的推论等价。[A2 原文 PDF 第 12 页 L4–49（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。合成条件推论，给定 (16)、V 的 (I.3) 第一等式和 (N) 可得 density(E)=0。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L4–49 原文摘录</summary>

~~~~text
 4 | PROVED. 定理 11：uniform positivity inheritance
 5 |
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
32 | 除以 F≤P (x)2 得 (16)；归一化后的 density 均值为 1， 再用 Cauchy‑‑Schwarz 得 (17)。 这也可
33 | 解释为 posterior mixture 的 Jensen inequality，但证明无需假定 posterior 与 prior 等价。
34 | 当 F≤P (x) = 0 时，非负性和条件平均为零给 F (x, y) = 0 对 a.e. y 成立。                 □
35 |
36 | PROVED. 定理 12：没有 finite‑prime 层看不见的正测零集
37 |
38 |                                          [
39 |                        {F = 0} =             {F≤P = 0}        mod H‑null.                  (19)
40 |                                      P ≥5
41 |
42 |                            T
43 | 证明。 置 A = {F > 0}、B =          P ≥5 {F≤P > 0}。 非负性给 A ⊂ B modulo null sets。定理 11
44 | 给
45 |                                EH [1A | FP ] ≥ C0−1 1{F≤P >0} .
46 | 这里只需整数 P ≥ 5，所以所有 exceptional null sets 的并仍为 null。 FP 增大生成 G 的全部
47 | Borel sigma‑field，Lévy upward theorem 给 EH [1A | FP ] → 1A a.e.。 在 B 上，左侧每一步
48 | 至少为 C0−1 ，故其极限不可能为 0。 所以 B ⊂ A modulo null，得证。 此处常数独立于 P 是关
49 | 键；只有每个固定 P 的有限界并不够。                                                        □
~~~~

</details>

实例见 `AC.Small.relative5`、`AC.Small.mask_test`。

## F8 · `AC.Tail.large_eq`

[`A303656lean/Rough.lean` L35](A303656lean/Rough.lean#L35)

```lean
theorem large_eq (n : ℕ) (hq : q ≠ 0) :
    largePart n q = q / (∏ p ∈ primes n, ordProj[p] q)
```

```text
@AC.Tail.large_eq : ∀ {q : ℕ} (n : ℕ),
  q ≠ 0 → AC.Tail.largePart n q = q / ∏ p ∈ AC.Precision.primes n, p ^ q.factorization p
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

与该处有限商公式等价。[A2 原文 PDF 第 10 页 L4–23（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=10)。给出 r_P(t)=t/∏_{ℓ≤P}ℓ^{vℓ(t)}，以素因子分拆证明完全相等。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 10 页 L4–23 原文摘录</summary>

~~~~text
 4 | 4.3 Composite denominators 的完整控制
 5 |          Q
 6 | 令 QP =       ℓ≤P ℓ，并记
 7 |                                                              t
 8 |                                          rP (t) = Q              vℓ (t)
 9 |                                                                           .
10 |                                                        ℓ≤P ℓ
11 |
12 | 下式中 d = 1 始终被包含，ord1 (b) = 1。
13 |
14 | PROVED. 定理 9：uniform tail Romanoff estimate
15 |
16 | 固定 b ≥ 2。对 P 不小于 2 及 b 的所有 prime factors，有
17 |                                                 X                1
18 |                           Ctail,b (P ) :=                                ≤ Cb ,                   (11)
19 |                                                            d rP (ordd b)
20 |                                                  d≥1
21 |                                               (d,QP )=1
22 |
23 |
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.orderTail_eq`

[`A303656lean/Rough.lean` L105](A303656lean/Rough.lean#L105)

```lean
theorem orderTail_eq {d : ℕ} (n : ℕ) (hd : d ≠ 0) (hr : Rough n d) :
    orderTail n d = orderOf (5:ZMod d) / (∏ p ∈ primes n, ordProj[p] (orderOf (5:ZMod d)))
```

```text
@AC.Tail.orderTail_eq : ∀ {d : ℕ} (n : ℕ),
  d ≠ 0 →
    AC.Tail.Rough n d → AC.Tail.orderTail n d = orderOf 5 / ∏ p ∈ AC.Precision.primes n, p ^ (orderOf 5).factorization p
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

与该处有限商公式等价。[A2 原文 PDF 第 10 页 L4–23（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=10)。d 的所有素因子都大于 P≥5 时，底数 5 的周期就是 ord_d(5)。故 orderTail 恰为 r_P(ord_d 5)，包括 d=1。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 10 页 L4–23 原文摘录</summary>

~~~~text
 4 | 4.3 Composite denominators 的完整控制
 5 |          Q
 6 | 令 QP =       ℓ≤P ℓ，并记
 7 |                                                              t
 8 |                                          rP (t) = Q              vℓ (t)
 9 |                                                                           .
10 |                                                        ℓ≤P ℓ
11 |
12 | 下式中 d = 1 始终被包含，ord1 (b) = 1。
13 |
14 | PROVED. 定理 9：uniform tail Romanoff estimate
15 |
16 | 固定 b ≥ 2。对 P 不小于 2 及 b 的所有 prime factors，有
17 |                                                 X                1
18 |                           Ctail,b (P ) :=                                ≤ Cb ,                   (11)
19 |                                                            d rP (ordd b)
20 |                                                  d≥1
21 |                                               (d,QP )=1
22 |
23 |
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.smooth_axis`

[`A303656lean/Rough.lean` L78](A303656lean/Rough.lean#L78)

```lean
theorem smooth_axis (hm : m ≠ 0) (hs : Smooth n m) (b : ℕ) : Smooth n (axis m b)
```

```text
@AC.Tail.smooth_axis : ∀ {n m : ℕ}, m ≠ 0 → AC.Tail.Smooth n m → ∀ (b : ℕ), AC.Tail.Smooth n (AC.Local.axis m b)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

比原文所需的这一步更强。[A2 原文 PDF 第 12 页 L15–19（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。原文 ord_{p^k}(b) ∣ p^{k−1}(p−1)，所以所有 exponent-primary dependencies 都 ≤p。对任意由 ≤P 的素数支撑的 m，证明指数周期的所有素数也 ≤P。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L15–19 原文摘录</summary>

~~~~text
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.crt_atom`

[`A303656lean/Frozen.lean` L31](A303656lean/Frozen.lean#L31)

```lean
theorem crt_atom {m r q : ℕ} [NeZero q] [NeZero m] [NeZero r] (hm : m ∣ q) (hr : r ∣ q)
    (hc : m.Coprime r) (w : ZMod m → ℝ) (a : ZMod r) :
    avg (fun x : ZMod q => w (red hm x) * bit (red hr x = a)) =
      avg (fun x : ZMod q => w (red hm x)) / r
```

```text
@AC.Tail.crt_atom : ∀ {m r q : ℕ} [inst : NeZero q] [NeZero m] [NeZero r] (hm : m ∣ q) (hr : r ∣ q),
  m.Coprime r →
    ∀ (w : ZMod m → ℝ) (a : ZMod r),
      (AC.avg fun x => w ((AC.Grid.red hm) x) * AC.bit ((AC.Grid.red hr) x = a)) =
        (AC.avg fun x => w ((AC.Grid.red hm) x)) / ↑r
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

比原文所需的这一步更强。[A2 原文 PDF 第 11 页 L35–42（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11)。固定已见素数后，其余指数坐标保持均匀。这里直接证明互素模数的任意第一坐标权重与第二坐标单点事件的乘积平均分解。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 11 页 L35–42 原文摘录</summary>

~~~~text
35 | 证明。 G>P 的一个 primitive character 写成 a/q，其 conductor q 的所有 prime factors 都
36 | > P 。它是奇数且与 15 互素。 命题 7 给 |b  ν>P (a/q)|2 = q −2 。
37 | 设 t = ordq 5。条件 βℓ≤P 后，β mod t 的 small‑primary part 固定，其他 part uniform。其
38 | power 模 q 因而 uniform 于一个大小 rP (t) 的 multiplicative coset。完整 finite Parseval 为
39 |                          X                        q
40 |                              |b
41 |                               σ5,θ (a/q)|2 =             .                  (15)
42 |                                              rP (ordq 5)
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.frozen_atom`

[`A303656lean/Frozen.lean` L44](A303656lean/Frozen.lean#L44)

```lean
theorem frozen_atom (hs : Smooth n m.val) (hm : m.val ∣ q.val) (hd : d.val ∣ q.val)
    (w : ZMod (axis m.val 5) → ℝ) (hw : ∀ i, 0 ≤ w i)
    (a : ZMod d.val) :
    let h := axis_dvd_axis hm 5
    avg (fun j : ZMod (axis q.val 5) => w (red h j) * bit (powerAt d 5 j.val = a)) ≤
    avg (fun j : ZMod (axis q.val 5) => w (red h j)) / orderTail n d.val
```

```text
@AC.Tail.frozen_atom : ∀ {m d q : ℕ+} {n : ℕ},
  AC.Tail.Smooth n ↑m →
    ∀ (hm : ↑m ∣ ↑q),
      ↑d ∣ ↑q →
        ∀ (w : ZMod (AC.Local.axis (↑m) 5) → ℝ),
          (∀ (i : ZMod (AC.Local.axis (↑m) 5)), 0 ≤ w i) →
            ∀ (a : ZMod ↑d),
              have h := ⋯;
              (AC.avg fun j => w ((AC.Grid.red h) j) * AC.bit (AC.Limit.powerAt d 5 j.val = a)) ≤
                (AC.avg fun j => w ((AC.Grid.red h) j)) / ↑(AC.Tail.orderTail n ↑d)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 11 页 L35–46（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11)。原文条件 βℓ≤P 后，β mod t 的 small-primary part 固定，其他 part uniform。对任意非负小素数权重得碰撞质量上界。只需有限商，不主张联合可测密度的构造。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 11 页 L35–46 原文摘录</summary>

~~~~text
35 | 证明。 G>P 的一个 primitive character 写成 a/q，其 conductor q 的所有 prime factors 都
36 | > P 。它是奇数且与 15 互素。 命题 7 给 |b  ν>P (a/q)|2 = q −2 。
37 | 设 t = ordq 5。条件 βℓ≤P 后，β mod t 的 small‑primary part 固定，其他 part uniform。其
38 | power 模 q 因而 uniform 于一个大小 rP (t) 的 multiplicative coset。完整 finite Parseval 为
39 |                          X                        q
40 |                              |b
41 |                               σ5,θ (a/q)|2 =             .                  (15)
42 |                                              rP (ordq 5)
43 |                                  a mod q
44 |
45 | 条件后 α>P , β>P 仍独立，因此 Fourier coefficients 相乘。 舍去模不超过 1 的 base‑3 factor，
46 | 并以全部 numerators 放大 primitive 和，得到
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.weighted_collision`

[`A303656lean/Weighted.lean` L32](A303656lean/Weighted.lean#L32)

```lean
theorem weighted_collision (hs : Smooth n m.val) (hm : m.val ∣ q.val)
    (hr : r.val ∣ q.val) (hd : d.val ∣ r.val) (a : ZMod m.val) (s : ZMod r.val) :
    avg (fun y : ExpPair q => prior q m a y * bit (d.val ∣ (offset q r y - s).val)) ≤
      avg (prior q m a) / orderTail n d.val
```

```text
@AC.Tail.weighted_collision : ∀ {m d r q : ℕ+} {n : ℕ},
  AC.Tail.Smooth n ↑m →
    ↑m ∣ ↑q →
      ↑r ∣ ↑q →
        ↑d ∣ ↑r →
          ∀ (a : ZMod ↑m) (s : ZMod ↑r),
            (AC.avg fun y => AC.Tail.prior q m a y * AC.bit (↑d ∣ (AC.Tail.offset q r y - s).val)) ≤
              AC.avg (AC.Tail.prior q m a) / ↑(AC.Tail.orderTail n ↑d)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 11 页 L35–50（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11)。对应原文 (15) 的计数用途。固定第一个指数后，第二个指数的同余给出所需的碰撞概率，所有素数使用同一指数对。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 11 页 L35–50 原文摘录</summary>

~~~~text
35 | 证明。 G>P 的一个 primitive character 写成 a/q，其 conductor q 的所有 prime factors 都
36 | > P 。它是奇数且与 15 互素。 命题 7 给 |b  ν>P (a/q)|2 = q −2 。
37 | 设 t = ordq 5。条件 βℓ≤P 后，β mod t 的 small‑primary part 固定，其他 part uniform。其
38 | power 模 q 因而 uniform 于一个大小 rP (t) 的 multiplicative coset。完整 finite Parseval 为
39 |                          X                        q
40 |                              |b
41 |                               σ5,θ (a/q)|2 =             .                  (15)
42 |                                              rP (ordq 5)
43 |                                  a mod q
44 |
45 | 条件后 α>P , β>P 仍独立，因此 Fourier coefficients 相乘。 舍去模不超过 1 的 base‑3 factor，
46 | 并以全部 numerators 放大 primitive 和，得到
47 |                      X                          X               1
48 |                              |b
49 |                               ρθ,>P (χ)|2 ≤                             = Ctail,5 (P ).
50 |                                                           q rP (ordq 5)
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.weighted_divSum`

[`A303656lean/Weighted.lean` L53](A303656lean/Weighted.lean#L53)

```lean
theorem weighted_divSum (hs : Smooth n m.val) (hm : m.val ∣ q.val)
    (hr : r.val ∣ q.val) (a : ZMod m.val) (s : ZMod r.val) :
    avg (fun y : ExpPair q => prior q m a y * divSum r (offset q r y - s)) ≤
      avg (prior q m a) * ∑ d ∈ r.val.divisors, term n d
```

```text
@AC.Tail.weighted_divSum : ∀ {m r q : ℕ+} {n : ℕ},
  AC.Tail.Smooth n ↑m →
    ↑m ∣ ↑q →
      ↑r ∣ ↑q →
        ∀ (a : ZMod ↑m) (s : ZMod ↑r),
          (AC.avg fun y => AC.Tail.prior q m a y * AC.Quad.divSum r (AC.Tail.offset q r y - s)) ≤
            AC.avg (AC.Tail.prior q m a) * ∑ d ∈ (↑r).divisors, AC.Tail.term n d
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 11 页 L45–56（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11)。把 d 遍历粗糙模数的所有除数，权重与底数 5 尾周期的上界逐项相乘，包含全部幂次。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 11 页 L45–56 原文摘录</summary>

~~~~text
45 | 条件后 α>P , β>P 仍独立，因此 Fourier coefficients 相乘。 舍去模不超过 1 的 base‑3 factor，
46 | 并以全部 numerators 放大 primitive 和，得到
47 |                      X                          X               1
48 |                              |b
49 |                               ρθ,>P (χ)|2 ≤                             = Ctail,5 (P ).
50 |                                                           q rP (ordq 5)
51 |                       [
52 |                     χ∈G >P
53 |                                               (q,QP )=1
54 |
55 |
56 | Plancherel 给 (14)。注意不同 θ 不一定只改变每个 coefficient 的 phase；这里仅使用完整
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.weighted_kernel`

[`A303656lean/Weighted.lean` L75](A303656lean/Weighted.lean#L75)

```lean
theorem weighted_kernel {c : ℝ} (hc : ∑ d ∈ r.val.divisors, term n d ≤ c)
    (hs : Smooth n m.val) (hm : m.val ∣ q.val)
    (hr : r.val ∣ q.val) (a : ZMod m.val) (s : ZMod r.val) :
    avg (fun y : ExpPair q => prior q m a y * kernel r s (offset q r y)) ≤
      2 * (avg (prior q m a) * c)
```

```text
@AC.Tail.weighted_kernel : ∀ {m r q : ℕ+} {n : ℕ} {c : ℝ},
  ∑ d ∈ (↑r).divisors, AC.Tail.term n d ≤ c →
    AC.Tail.Smooth n ↑m →
      ↑m ∣ ↑q →
        ↑r ∣ ↑q →
          ∀ (a : ZMod ↑m) (s : ZMod ↑r),
            (AC.avg fun y => AC.Tail.prior q m a y * AC.Quad.kernel r s (AC.Tail.offset q r y)) ≤
              2 * (AC.avg (AC.Tail.prior q m a) * c)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[A2 原文 PDF 第 11 页 L45–56（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11)。直接对自相关核估计。控制函数含全部因子，给出系数 2，未证明原文 Parseval 恒等式。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 11 页 L45–56 原文摘录</summary>

~~~~text
45 | 条件后 α>P , β>P 仍独立，因此 Fourier coefficients 相乘。 舍去模不超过 1 的 base‑3 factor，
46 | 并以全部 numerators 放大 primitive 和，得到
47 |                      X                          X               1
48 |                              |b
49 |                               ρθ,>P (χ)|2 ≤                             = Ctail,5 (P ).
50 |                                                           q rP (ordq 5)
51 |                       [
52 |                     χ∈G >P
53 |                                               (q,QP )=1
54 |
55 |
56 | Plancherel 给 (14)。注意不同 θ 不一定只改变每个 coefficient 的 phase；这里仅使用完整
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.mix_eq`

[`A303656lean/Blend.lean` L31](A303656lean/Blend.lean#L31)

```lean
theorem mix_eq (hm : m.val ∣ q.val) (hr : r.val ∣ q.val)
    (he : q.val = m.val * r.val) (hc : m.val.Coprime r.val) (a : ZMod q.val) :
    f q.val a.val = blend q m r (red hm a) (red hr a)
```

```text
@AC.Tail.mix_eq : ∀ {m r q : ℕ+} (hm : ↑m ∣ ↑q) (hr : ↑r ∣ ↑q),
  ↑q = ↑m * ↑r →
    (↑m).Coprime ↑r →
      ∀ (a : ZMod ↑q), AC.Local.f ↑q ↑a.val = AC.Tail.blend q m r ((AC.Grid.red hm) a) ((AC.Grid.red hr) a)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

与该处有限商公式等价。[A2 原文 PDF 第 12 页 L15–21（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。原文 (18) 的有限 CRT 版本。完全等价的有限和表述，过去和尾部分量使用同一对指数。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L15–21 原文摘录</summary>

~~~~text
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.blend_sq`

[`A303656lean/Blend.lean` L45](A303656lean/Blend.lean#L45)

```lean
theorem blend_sq (q m r : ℕ+) (a : ZMod m.val) :
    avg (fun b => (blend q m r a b)^2) =
      Real.pi^2 * avg (fun x : ExpPair q => prior q m a x * avg (fun y : ExpPair q =>
        prior q m a y * kernel r (offset q r x) (offset q r y)))
```

```text
AC.Tail.blend_sq : ∀ (q m r : ℕ+) (a : ZMod ↑m),
  (AC.avg fun b => AC.Tail.blend q m r a b ^ 2) =
    Real.pi ^ 2 *
      AC.avg fun x =>
        AC.Tail.prior q m a x *
          AC.avg fun y => AC.Tail.prior q m a y * AC.Quad.kernel r (AC.Tail.offset q r x) (AC.Tail.offset q r y)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

与该处有限商公式等价。[A2 原文 PDF 第 12 页 L18–30（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。对应 (18) 的平方平均。用核展开有限混合的平方，保留两个相同与不同指数对的全部项。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L18–30 原文摘录</summary>

~~~~text
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.finite_local`

[`A303656lean/Blend.lean` L63](A303656lean/Blend.lean#L63)

```lean
theorem finite_local {c : ℝ} (hc : ∑ d ∈ r.val.divisors, term n d ≤ c) (hs : Smooth n m.val)
    (hm : m.val ∣ q.val) (hr : r.val ∣ q.val) (a : ZMod m.val) :
    avg (fun b => (blend q m r a b)^2) ≤ 2*c * (f m.val a.val)^2
```

```text
@AC.Tail.finite_local : ∀ {m r q : ℕ+} {n : ℕ} {c : ℝ},
  ∑ d ∈ (↑r).divisors, AC.Tail.term n d ≤ c →
    AC.Tail.Smooth n ↑m →
      ↑m ∣ ↑q →
        ↑r ∣ ↑q → ∀ (a : ZMod ↑m), (AC.avg fun b => AC.Tail.blend q m r a b ^ 2) ≤ 2 * c * AC.Local.f ↑m ↑a.val ^ 2
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 12 页 L6–31（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。对应 (16) 的有限版本。只要求该尾模数所有除数的阶级数和 ≤c。给出绝对二阶矩 ≤2c 乘以小素数边缘的平方。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L6–31 原文摘录</summary>

~~~~text
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.finite_relative`

[`A303656lean/Blend.lean` L73](A303656lean/Blend.lean#L73)

```lean
theorem finite_relative {c : ℝ} (hu : Uniform c) (hs : Smooth n m.val) (ht : Rough n r.val)
    (hm : m.val ∣ q.val) (hr : r.val ∣ q.val) (a : ZMod m.val) :
    avg (fun b => (blend q m r a b)^2) ≤ 2*c * (f m.val a.val)^2
```

```text
@AC.Tail.finite_relative : ∀ {m r q : ℕ+} {n : ℕ} {c : ℝ},
  AC.Tail.Uniform c →
    AC.Tail.Smooth n ↑m →
      AC.Tail.Rough n ↑r →
        ↑m ∣ ↑q →
          ↑r ∣ ↑q → ∀ (a : ZMod ↑m), (AC.avg fun b => AC.Tail.blend q m r a b ^ 2) ≤ 2 * c * AC.Local.f ↑m ↑a.val ^ 2
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 12 页 L6–31（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。原文从 (11) 导出 (16)。在有限商上取同一个统一上界，保留系数 2。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L6–31 原文摘录</summary>

~~~~text
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.test_relative`

[`A303656lean/TestTail.lean` L23](A303656lean/TestTail.lean#L23)

```lean
theorem test_relative (hu : Uniform c) (hs : Smooth n m.val) (ht : Rough n r.val)
    (he : q.val = m.val*r.val) (g : ZMod m.val → ℝ) (hg : ∀ a, 0 ≤ g a) :
    (∫ x, g (proj m x) * (finite q x)^2 ∂H) ≤
      2*c * ∫ x, g (proj m x) * (finite m x)^2 ∂H
```

```text
@AC.Tail.test_relative : ∀ {c : ℝ} {n : ℕ} {q m r : ℕ+},
  AC.Tail.Uniform c →
    AC.Tail.Smooth n ↑m →
      AC.Tail.Rough n ↑r →
        ↑q = ↑m * ↑r →
          ∀ (g : ZMod ↑m → ℝ),
            (∀ (a : ZMod ↑m), 0 ≤ g a) →
              ∫ (x : AC.Limit.Zhat), g ((AC.Limit.proj m) x) * AC.Limit.finite q x ^ 2 ∂AC.Limit.H ≤
                2 * c * ∫ (x : AC.Limit.Zhat), g ((AC.Limit.proj m) x) * AC.Limit.finite m x ^ 2 ∂AC.Limit.H
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 12 页 L6–31（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。在小素数输出上乘任意非负权重，再用 Haar 积分。是 (16) 不除以条件均值的积分版本。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L6–31 原文摘录</summary>

~~~~text
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.set_relative`

[`A303656lean/TestTail.lean` L43](A303656lean/TestTail.lean#L43)

```lean
theorem set_relative (hu : Uniform c) (hs : Smooth n m.val) (ht : Rough n r.val)
    (he : q.val = m.val*r.val) {t : Set Zhat} (hm : MeasurableSet[classes m] t) :
    (∫ x in t, (finite q x)^2 ∂H) ≤ 2*c * ∫ x in t, (finite m x)^2 ∂H
```

```text
@AC.Tail.set_relative : ∀ {c : ℝ} {n : ℕ} {q m r : ℕ+},
  AC.Tail.Uniform c →
    AC.Tail.Smooth n ↑m →
      AC.Tail.Rough n ↑r →
        ↑q = ↑m * ↑r →
          ∀ {t : Set AC.Limit.Zhat},
            MeasurableSet t →
              ∫ (x : AC.Limit.Zhat) in t, AC.Limit.finite q x ^ 2 ∂AC.Limit.H ≤
                2 * c * ∫ (x : AC.Limit.Zhat) in t, AC.Limit.finite m x ^ 2 ∂AC.Limit.H
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 12 页 L23–34（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。任意有限小素数事件上的二阶矩积分上界，含条件均值为 0 的情形。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L23–34 原文摘录</summary>

~~~~text
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
32 | 除以 F≤P (x)2 得 (16)；归一化后的 density 均值为 1， 再用 Cauchy‑‑Schwarz 得 (17)。 这也可
33 | 解释为 posterior mixture 的 Jensen inequality，但证明无需假定 posterior 与 prior 等价。
34 | 当 F≤P (x) = 0 时，非负性和条件平均为零给 F (x, y) = 0 对 a.e. y 成立。                 □
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.set_limit`

[`A303656lean/TestTail.lean` L65](A303656lean/TestTail.lean#L65)

```lean
theorem set_limit (t : Set Zhat) :
    Tendsto (fun j => ∫ x in t, (along j x)^2 ∂H) atTop (𝓝 (∫ x in t, (limit x)^2 ∂H))
```

```text
AC.Tail.set_limit : ∀ (t : Set AC.Limit.Zhat),
  Filter.Tendsto (fun j => ∫ (x : AC.Limit.Zhat) in t, AC.Limit.along j x ^ 2 ∂AC.Limit.H) Filter.atTop
    (nhds (∫ (x : AC.Limit.Zhat) in t, AC.Limit.limit x ^ 2 ∂AC.Limit.H))
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 11 页 L58–62（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11)。由已证的 L² 收敛，对限制测度也有平方积分收敛。不需要逐点选取所有条件密度的版本。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 11 页 L58–62 原文摘录</summary>

~~~~text
58 | 为处理可测性，取 G>P 的一条可数 cofinal quotient chain。 各 finite quotient density 对
59 | (θ, y) measurable，且对每个固定 θ 构成 非负、均值 1、L2 有界的 martingale。取其 measur‑
60 | able limsup，并在非有限处置 0， 得到 jointly measurable 版本。对每个 θ，L2 convergence
61 | 保持总质量 1， Fatou 保持统一平方范数界。此构造允许后续 Tonelli 使用，不需任意选择
62 | uncountably many versions。                                           □
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.on_event`

[`A303656lean/TestTail.lean` L94](A303656lean/TestTail.lean#L94)

```lean
theorem on_event (hu : Uniform c) {t : Set Zhat} (ht : t ∈ events (primes n)) :
    (∫ x in t, (limit x)^2 ∂H) ≤ 2*c * ∫ x in t, (Precision.low n x)^2 ∂H
```

```text
@AC.Tail.on_event : ∀ {c : ℝ} {n : ℕ},
  AC.Tail.Uniform c →
    ∀ {t : Set AC.Limit.Zhat},
      t ∈ AC.Precision.events (AC.Precision.primes n) →
        ∫ (x : AC.Limit.Zhat) in t, AC.Limit.limit x ^ 2 ∂AC.Limit.H ≤
          2 * c * ∫ (x : AC.Limit.Zhat) in t, AC.Precision.low n x ^ 2 ∂AC.Limit.H
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 12 页 L23–34（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。对每个小素数有限商事件，先取阶乘层极限。精度最终达到命题 13 的截断，所以右端固定。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L23–34 原文摘录</summary>

~~~~text
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
32 | 除以 F≤P (x)2 得 (16)；归一化后的 density 均值为 1， 再用 Cauchy‑‑Schwarz 得 (17)。 这也可
33 | 解释为 posterior mixture 的 Jensen inequality，但证明无需假定 posterior 与 prior 等价。
34 | 当 F≤P (x) = 0 时，非负性和条件平均为零给 F (x, y) = 0 对 a.e. y 成立。                 □
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.stages_sup`

[`A303656lean/PassTail.lean` L48](A303656lean/PassTail.lean#L48)

```lean
theorem stages_sup (n : ℕ) : (⨆ j, stages n j) = Precision.past n
```

```text
AC.Tail.stages_sup : ∀ (n : ℕ), ⨆ j, ↑(AC.Tail.stages n) j = ↑AC.Precision.past n
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

与该处有限商公式等价。[A2 原文 PDF 第 11 页 L58–62（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11)。将 j! 的 ≤P 部分作为各素数完整坐标的共尾模数列，生成对应 σ-代数。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 11 页 L58–62 原文摘录</summary>

~~~~text
58 | 为处理可测性，取 G>P 的一条可数 cofinal quotient chain。 各 finite quotient density 对
59 | (θ, y) measurable，且对每个固定 θ 构成 非负、均值 1、L2 有界的 martingale。取其 measur‑
60 | able limsup，并在非有限处置 0， 得到 jointly measurable 版本。对每个 θ，L2 convergence
61 | 保持总质量 1， Fatou 保持统一平方范数界。此构造允许后续 Tonelli 使用，不需任意选择
62 | uncountably many versions。                                           □
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.relative_tail`

[`A303656lean/PassTail.lean` L70](A303656lean/PassTail.lean#L70)

```lean
theorem relative_tail (hu : Uniform c) (n : ℕ) :
    H[Precision.sq limit | Precision.past n] ≤ᵐ[H]
      (fun x => 2*c * (Precision.low n x)^2)
```

```text
@AC.Tail.relative_tail : ∀ {c : ℝ},
  AC.Tail.Uniform c →
    ∀ (n : ℕ),
      AC.Limit.H[AC.Precision.sq AC.Limit.limit | ↑AC.Precision.past n] ≤ᵐ[AC.Limit.H] fun x =>
        2 * c * AC.Precision.low n x ^ 2
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

相同条件下更强，含零均值情形。[A2 原文 PDF 第 12 页 L6–34（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。在完整的小素数坐标上证明条件二阶矩界。有限事件先取极限，后用 Lévy upward，包含零均值部分。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L6–34 原文摘录</summary>

~~~~text
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
32 | 除以 F≤P (x)2 得 (16)；归一化后的 density 均值为 1， 再用 Cauchy‑‑Schwarz 得 (17)。 这也可
33 | 解释为 posterior mixture 的 Jensen inequality，但证明无需假定 posterior 与 prior 等价。
34 | 当 F≤P (x) = 0 时，非负性和条件平均为零给 F (x, y) = 0 对 a.e. y 成立。                 □
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.A2_16`

[`A303656lean/PassTail.lean` L86](A303656lean/PassTail.lean#L86)

```lean
theorem A2_16 (hu : Uniform c) :
    RelativeBound limit Precision.low (2*c)
```

```text
@AC.Tail.A2_16 : ∀ {c : ℝ}, AC.Tail.Uniform c → AC.Precision.RelativeBound AC.Limit.limit AC.Precision.low (2 * c)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

在定理 9 的前提下与式 (16) 等价。[A2 原文 PDF 第 12 页 L6–34（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12)。原文 (16) ∫_{G>P}(F(x,y)/F≤P(x))²dH>P(y)≤C₀。以条件期望书写，两边乘回正分母。给定定理 9 的 c，这里取 2c，仍与 P 无关。没有断言原文 (14) 每个 θ 的密度上界。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L6–34 原文摘录</summary>

~~~~text
 6 | 令 FP = σ(xp : p ≤ P )， F≤P = EH [F | FP ]。在 Haar‑a.e. 满足 F≤P (x) > 0 的 x 上，
 7 |                            Z         \x12              \x132
 8 |                                          F (x, y)
 9 |                                                          dH>P (y) ≤ C0 ,                   (16)
10 |                                G>P       F≤P (x)
11 |
12 | 从而
13 |                                H>P {y : F (x, y) > 0} ≥ C0−1 .                             (17)
14 |
15 | 证明。 对 p 6= b，ordpk (b) | pk−1 (p − 1)，所以所有 exponent‑primary dependencies 都 ≤ p；
16 | own‑base coordinate 恒为 0。 故 s≤P 只依赖 θ，不依赖 tail exponents。
17 |                                  Q
18 | 记 λ≤P 为 θ 的 Haar law， B≤P = p≤P Bp ，并写 kθ (x) = B≤P (x − s≤P (θ))。 source 中 norm
19 | 的 past 与 tail 独立，所以 Tonelli 与条件 law 给
20 |                          Z                                Z
21 |                F (x, y) = kθ (x)gθ (y) dλ≤P (θ), F≤P (x) = kθ (x) dλ≤P (θ)   (18)
22 |
23 | 于相应 Haar‑a.e. 成立。 有限 product 的 B≤P 属于 L2 ，Young inequality 保证 F≤P 有限 a.e.。
24 | 固定这样的 x，对 θ 作加权 Cauchy‑‑Schwarz，再对 y 用 Tonelli：
25 |        Z                            Z       \x12Z                \x13
26 |          F (x, y) dH>P (y) ≤ F≤P (x) kθ (x)
27 |                  2                                   2
28 |                                                gθ (y) dH>P (y) dλ≤P (θ)
29 |
30 |                                 ≤ C0 F≤P (x)2 .
31 |
32 | 除以 F≤P (x)2 得 (16)；归一化后的 density 均值为 1， 再用 Cauchy‑‑Schwarz 得 (17)。 这也可
33 | 解释为 posterior mixture 的 Jensen inequality，但证明无需假定 posterior 与 prior 等价。
34 | 当 F≤P (x) = 0 时，非负性和条件平均为零给 F (x, y) = 0 对 a.e. y 成立。                 □
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.A2_of_T9`

[`A303656lean/PassTail.lean` L98](A303656lean/PassTail.lean#L98)

```lean
theorem A2_of_T9 (hu : Uniform c) : A2
```

```text
@AC.Tail.A2_of_T9 : ∀ {c : ℝ}, AC.Tail.Uniform c → AC.Limit.A2
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

比无条件的极限结论弱。[A2 原文 PDF 第 10 页 L4–24（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=10)。合成定理。在 (11) 的底数 5 特例下推出完整 A2。Uniform 表示非负级数在任意有限子集的和均 ≤c，等价于整个级数收敛且和 ≤c。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 10 页 L4–24 原文摘录</summary>

~~~~text
 4 | 4.3 Composite denominators 的完整控制
 5 |          Q
 6 | 令 QP =       ℓ≤P ℓ，并记
 7 |                                                              t
 8 |                                          rP (t) = Q              vℓ (t)
 9 |                                                                           .
10 |                                                        ℓ≤P ℓ
11 |
12 | 下式中 d = 1 始终被包含，ord1 (b) = 1。
13 |
14 | PROVED. 定理 9：uniform tail Romanoff estimate
15 |
16 | 固定 b ≥ 2。对 P 不小于 2 及 b 的所有 prime factors，有
17 |                                                 X                1
18 |                           Ctail,b (P ) :=                                ≤ Cb ,                   (11)
19 |                                                            d rP (ordd b)
20 |                                                  d≥1
21 |                                               (d,QP )=1
22 |
23 |
24 | 其中 Cb 与 P 无关。特别地，b = 5 时对所有 P ≥ 5 一致。
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.equivalence_of_T9`

[`A303656lean/PassTail.lean` L101](A303656lean/PassTail.lean#L101)

```lean
theorem equivalence_of_T9 (hu : Uniform c) : (POS ↔ LP) ∧ (LP ↔ K = Set.univ)
```

```text
@AC.Tail.equivalence_of_T9 : ∀ {c : ℝ},
  AC.Tail.Uniform c → (AC.Limit.POS ↔ AC.Local.LP) ∧ (AC.Local.LP ↔ AC.Limit.K = Set.univ)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

比无条件的极限结论弱。[A2 原文 PDF 第 3 页 L35–41（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=3)。给定定理 9 的底数 5 输入推出原文 (2)，未证明 native bases 的 LP。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 3 页 L35–41 原文摘录</summary>

~~~~text
35 | PROVED. 主定理的精确推论
36 |
37 | 令
38 |                         LP :   fq (a) > 0   对所有 q ≥ 1 及所有 a ∈ Z/qZ.
39 | 则
40 |                                    POS ⇐⇒ LP ⇐⇒ K = G.                                             (2)
41 | 这是对无限族有限商的全称判据。它没有给出一个统一的有限搜索上界。
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.density_of_T9`

[`A303656lean/PassTail.lean` L104](A303656lean/PassTail.lean#L104)

```lean
theorem density_of_T9 (hu : Uniform c) (hv : I3) (hn : NoCover) : DensityZero
```

```text
@AC.Tail.density_of_T9 : ∀ {c : ℝ}, AC.Tail.Uniform c → AC.Limit.I3 → AC.NoCover → AC.Limit.DensityZero
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

与原文在这些前提下的推论等价。[A2 原文 PDF 第 10 页 L14–24（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=10)。在定理 9、V 的 (I.3) 第一等式与 (N) 下推出密度结论。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 10 页 L14–24 原文摘录</summary>

~~~~text
14 | PROVED. 定理 9：uniform tail Romanoff estimate
15 |
16 | 固定 b ≥ 2。对 P 不小于 2 及 b 的所有 prime factors，有
17 |                                                 X                1
18 |                           Ctail,b (P ) :=                                ≤ Cb ,                   (11)
19 |                                                            d rP (ordd b)
20 |                                                  d≥1
21 |                                               (d,QP )=1
22 |
23 |
24 | 其中 Cb 与 P 无关。特别地，b = 5 时对所有 P ≥ 5 一致。
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`、`AC.Small.mask_test`。

## F8 · `AC.Tail.weight_drop`

[`A303656lean/Drop.lean` L48](A303656lean/Drop.lean#L48)

```lean
theorem weight_drop (hn : N ≠ 0) (hp : p.Prime) :
    weight N ≤ exp (2/p) * weight (ordCompl[p] N)
```

```text
@AC.Tail.weight_drop : ∀ {N p : ℕ},
  N ≠ 0 → Nat.Prime p → AC.Romanoff.weight N ≤ Real.exp (2 / ↑p) * AC.Romanoff.weight (N / p ^ N.factorization p)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 10 页 L33–46（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=10)。有限 Euler product 估计，去掉完整 p 幂的代价至多 exp(2/p)，用从倍数上去掉一个 p 的单射证明。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 10 页 L33–46 原文摘录</summary>

~~~~text
33 | 每个出现的 d 的 ordd b 都是 Y ‑smooth。若 p | d，则 ordp b | ordd b，故该 prime 的 order 也是
34 | Y ‑smooth。因此                      Y
35 |                         AP (T ) ≤      (1 − 1/p)−1 .                     (12)
36 |                                                     p>P
37 |                                               P + (ordp b)≤Y
38 |
39 | 这是有意放大的集合：右侧允许每个 prime 的所有 powers，也放弃了 composite order 的 lcm
40 | constraint。故它不遗漏 prime powers，更不假定 regularity。
41 | 对 p > Y ，引理 8 与 − log(1 − 1/p) ≤ 2/p 使 product 一致有界。 对 P < p ≤ Y ，Mertens
42 | product ratio 给
43 |                              Y                 log Y
44 |                                  (1 − 1/p)−1
45 |        .
46 |                                                log P
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.weight_small`

[`A303656lean/EulerBound.lean` L21](A303656lean/EulerBound.lean#L21)

```lean
theorem weight_small (h : ∀ p ∈ N.primeFactors, p ≤ 2^(k+1)) :
    weight N ≤ 150 * (1 + (k:ℝ)^2)
```

```text
@AC.Tail.weight_small : ∀ {N k : ℕ}, (∀ p ∈ N.primeFactors, p ≤ 2 ^ (k + 1)) → AC.Romanoff.weight N ≤ 150 * (1 + ↑k ^ 2)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

给出较弱的上界。[A2 原文 PDF 第 10 页 L41–53（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=10)。对小于等于 T=2^{k+1} 的素因子，仅用 O(1+k²) 的界替代 Mertens 比值。较弱但足以求和。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 10 页 L41–53 原文摘录</summary>

~~~~text
41 | 对 p > Y ，引理 8 与 − log(1 − 1/p) ≤ 2/p 使 product 一致有界。 对 P < p ≤ Y ，Mertens
42 | product ratio 给
43 |                              Y                 log Y
44 |                                  (1 − 1/p)−1
45 |        .
46 |                                                log P
47 |                                  P <p≤Y
48 |
49 | 故                                              \x12         \x13
50 |                                                    log T
51 |                                  AP (T )
52 | b max 1,         .                                      (13)
53 |                                                    log P
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.weight_large`

[`A303656lean/EulerBound.lean` L45](A303656lean/EulerBound.lean#L45)

```lean
theorem weight_large (s : Finset ℕ) (hp : ∀ p ∈ s, Nat.Prime p)
    (hn : N ≠ 0) (h : ∀ p ∈ N.primeFactors, 2^(k+1) < p → p ∈ s) :
    weight N ≤ exp (2 * ∑ p ∈ s, 1/(p:ℝ)) * (150 * (1 + (k:ℝ)^2))
```

```text
@AC.Tail.weight_large : ∀ {N k : ℕ} (s : Finset ℕ),
  (∀ p ∈ s, Nat.Prime p) →
    N ≠ 0 →
      (∀ p ∈ N.primeFactors, 2 ^ (k + 1) < p → p ∈ s) →
        AC.Romanoff.weight N ≤ Real.exp (2 * ∑ p ∈ s, 1 / ↑p) * (150 * (1 + ↑k ^ 2))
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 10 页 L33–53（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=10)。按大素数归纳，保留所有素数幂。以有限 Euler 上界与小素因子的对数平方界相乘。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 10 页 L33–53 原文摘录</summary>

~~~~text
33 | 每个出现的 d 的 ordd b 都是 Y ‑smooth。若 p | d，则 ordp b | ordd b，故该 prime 的 order 也是
34 | Y ‑smooth。因此                      Y
35 |                         AP (T ) ≤      (1 − 1/p)−1 .                     (12)
36 |                                                     p>P
37 |                                               P + (ordp b)≤Y
38 |
39 | 这是有意放大的集合：右侧允许每个 prime 的所有 powers，也放弃了 composite order 的 lcm
40 | constraint。故它不遗漏 prime powers，更不假定 regularity。
41 | 对 p > Y ，引理 8 与 − log(1 − 1/p) ≤ 2/p 使 product 一致有界。 对 P < p ≤ Y ，Mertens
42 | product ratio 给
43 |                              Y                 log Y
44 |                                  (1 − 1/p)−1
45 |        .
46 |                                                log P
47 |                                  P <p≤Y
48 |
49 | 故                                              \x12         \x13
50 |                                                    log T
51 |                                  AP (T )
52 | b max 1,         .                                      (13)
53 |                                                    log P
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.smooth_prime_order`

[`A303656lean/EulerBound.lean` L88](A303656lean/EulerBound.lean#L88)

```lean
theorem smooth_prime_order {d p T : ℕ} (hd : d ≠ 0) (hp : p ∈ d.primeFactors)
    (h : orderTail n d ≤ T) : Smooth (max n (T-5)) (axis p 5)
```

```text
@AC.Tail.smooth_prime_order : ∀ {n d p T : ℕ},
  d ≠ 0 → p ∈ d.primeFactors → AC.Tail.orderTail n d ≤ T → AC.Tail.Smooth (max n (T - 5)) (AC.Local.axis p 5)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 10 页 L25–39（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=10)。原文若 p|d，则 ord_p b | ord_d b。r_P(ord_d b)≤T 使其所有素因子 ≤max(P,T)。对 d 与 5 互素的粗糙部分等价，底数取 5。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 10 页 L25–39 原文摘录</summary>

~~~~text
25 | 证明。 对 T ≥ 1，定义
26 |                                           X          1
27 |                         AP (T ) =                      ,         Y = max(P, T ).
28 |                                                      d
29 |                                       (d,QP )=1
30 |                                     rP (ordd b)≤T
31 |
32 |
33 | 每个出现的 d 的 ordd b 都是 Y ‑smooth。若 p | d，则 ordp b | ordd b，故该 prime 的 order 也是
34 | Y ‑smooth。因此                      Y
35 |                         AP (T ) ≤      (1 − 1/p)−1 .                     (12)
36 |                                                     p>P
37 |                                               P + (ordp b)≤Y
38 |
39 | 这是有意放大的集合：右侧允许每个 prime 的所有 powers，也放弃了 composite order 的 lcm
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.tail_horizon`

[`A303656lean/T9.lean` L26](A303656lean/T9.lean#L26)

```lean
theorem tail_horizon (hB : PrimeTail B) (s : Finset ℕ) (k : ℕ)
    (hs : ∀ d ∈ s, d ≠ 0 ∧ Rough n d ∧ orderTail n d ≤ 2^(k+1)) :
    ∑ d ∈ s, 1/(d:ℝ) ≤ exp (2*B) * (150 * (1+(k:ℝ)^2))
```

```text
@AC.Tail.tail_horizon : ∀ {B : ℝ} {n : ℕ},
  AC.Tail.PrimeTail B →
    ∀ (s : Finset ℕ) (k : ℕ),
      (∀ d ∈ s, d ≠ 0 ∧ AC.Tail.Rough n d ∧ AC.Tail.orderTail n d ≤ 2 ^ (k + 1)) →
        ∑ d ∈ s, 1 / ↑d ≤ Real.exp (2 * B) * (150 * (1 + ↑k ^ 2))
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R2/card.md` L10–10](../../../analysis/wave3/R2/card.md#L10-L10)

~~~~text
| **Smooth-order input** | **FIXABLE.** Pomerance–Shparlinski’s Theorem 3 has lower endpoint \(\exp\sqrt{\log x\,\log\log x}\). Printed p. 344 gives base 2 and p. 346 supplies the fixed-base extension. A2’s narrower working range suffices. The frozen correction also repairs the supporting shell endpoint and treats bounded \(u\) separately. [Published theorem](https://math.dartmouth.edu/~carlp/PDF/paper128.pdf#page=7) · [Frozen correction](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L54) |
~~~~

给出较弱的上界。[A2 原文 PDF 第 10 页 L25–54（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=10)。原文 (12)–(13)，用引理 8 控制 p>max(P,T) 的素数和。这里只取有限分母集合，得到常数乘以 1+(log T)² 的较宽上界。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 10 页 L25–54 原文摘录</summary>

~~~~text
25 | 证明。 对 T ≥ 1，定义
26 |                                           X          1
27 |                         AP (T ) =                      ,         Y = max(P, T ).
28 |                                                      d
29 |                                       (d,QP )=1
30 |                                     rP (ordd b)≤T
31 |
32 |
33 | 每个出现的 d 的 ordd b 都是 Y ‑smooth。若 p | d，则 ordp b | ordd b，故该 prime 的 order 也是
34 | Y ‑smooth。因此                      Y
35 |                         AP (T ) ≤      (1 − 1/p)−1 .                     (12)
36 |                                                     p>P
37 |                                               P + (ordp b)≤Y
38 |
39 | 这是有意放大的集合：右侧允许每个 prime 的所有 powers，也放弃了 composite order 的 lcm
40 | constraint。故它不遗漏 prime powers，更不假定 regularity。
41 | 对 p > Y ，引理 8 与 − log(1 − 1/p) ≤ 2/p 使 product 一致有界。 对 P < p ≤ Y ，Mertens
42 | product ratio 给
43 |                              Y                 log Y
44 |                                  (1 − 1/p)−1
45 |        .
46 |                                                log P
47 |                                  P <p≤Y
48 |
49 | 故                                              \x12         \x13
50 |                                                    log T
51 |                                  AP (T )
52 | b max 1,         .                                      (13)
53 |                                                    log P
54 | 最后对非负项用 Tonelli：
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.tail_band`

[`A303656lean/T9.lean` L55](A303656lean/T9.lean#L55)

```lean
theorem tail_band (hB : PrimeTail B) (s : Finset ℕ) (k : ℕ)
    (hs : ∀ d ∈ s, d ≠ 0 ∧ Rough n d ∧ band n d = k) :
    ∑ d ∈ s, term n d ≤ exp (2*B) * cost k
```

```text
@AC.Tail.tail_band : ∀ {B : ℝ} {n : ℕ},
  AC.Tail.PrimeTail B →
    ∀ (s : Finset ℕ) (k : ℕ),
      (∀ d ∈ s, d ≠ 0 ∧ AC.Tail.Rough n d ∧ AC.Tail.band n d = k) →
        ∑ d ∈ s, AC.Tail.term n d ≤ Real.exp (2 * B) * AC.Romanoff.cost k
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R2/card.md` L10–10](../../../analysis/wave3/R2/card.md#L10-L10)

~~~~text
| **Smooth-order input** | **FIXABLE.** Pomerance–Shparlinski’s Theorem 3 has lower endpoint \(\exp\sqrt{\log x\,\log\log x}\). Printed p. 344 gives base 2 and p. 346 supplies the fixed-base extension. A2’s narrower working range suffices. The frozen correction also repairs the supporting shell endpoint and treats bounded \(u\) separately. [Published theorem](https://math.dartmouth.edu/~carlp/PDF/paper128.pdf#page=7) · [Frozen correction](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L54) |
~~~~

只核验所引证明的这一步。[A2 原文 PDF 第 10 页 L54–70（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=10)。原文 (11) 的单个二进层，系数 ∝(1+k²)·2^(−k)，可求和。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 10 页 L54–70 原文摘录</summary>

~~~~text
54 | 最后对非负项用 Tonelli：
55 |                                          Z ∞
56 |                                                            dT
57 |                         Ctail,b (P ) =          AP (T )
58 |                                           1                T2
59 |                                           Z P          Z ∞
60 |                                           dT       1       log T
61 |
62 | b        +                   dT
63 |                                         1 T
64 |                                             2    log P P     T2
65 |                                         \x12             \x13
66 |                                                  1
67 |                                     = Ob 1 +            = Ob (1).
68 |                                               P log P
69 |
70 | 没有交换带符号级数，也没有把 prime modulus 的结论直接当作 composite 结论。                                                   □
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.T9`

[`A303656lean/T9.lean` L76](A303656lean/T9.lean#L76)

```lean
theorem T9 (hB : PrimeTail B) : Uniform (exp (2*B) * ∑' k, cost k)
```

```text
@AC.Tail.T9 : ∀ {B : ℝ}, AC.Tail.PrimeTail B → AC.Tail.Uniform (Real.exp (2 * B) * ∑' (k : ℕ), AC.Romanoff.cost k)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R2/card.md` L10–10](../../../analysis/wave3/R2/card.md#L10-L10)

~~~~text
| **Smooth-order input** | **FIXABLE.** Pomerance–Shparlinski’s Theorem 3 has lower endpoint \(\exp\sqrt{\log x\,\log\log x}\). Printed p. 344 gives base 2 and p. 346 supplies the fixed-base extension. A2’s narrower working range suffices. The frozen correction also repairs the supporting shell endpoint and treats bounded \(u\) separately. [Published theorem](https://math.dartmouth.edu/~carlp/PDF/paper128.pdf#page=7) · [Frozen correction](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L54) |
~~~~

[A2 原文 PDF 第 10 页 L14–70（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=10)。原文 (11) ∑_{d≥1,(d,Q_P)=1}1/(d·r_P(ord_d 5))≤C₅。使用有限子和表述，非负项故等价。只做 b=5、整数 P≥5，PrimeTail B 对应引理 8 同范围的素数调和和上界。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 10 页 L14–70 原文摘录</summary>

~~~~text
14 | PROVED. 定理 9：uniform tail Romanoff estimate
15 |
16 | 固定 b ≥ 2。对 P 不小于 2 及 b 的所有 prime factors，有
17 |                                                 X                1
18 |                           Ctail,b (P ) :=                                ≤ Cb ,                   (11)
19 |                                                            d rP (ordd b)
20 |                                                  d≥1
21 |                                               (d,QP )=1
22 |
23 |
24 | 其中 Cb 与 P 无关。特别地，b = 5 时对所有 P ≥ 5 一致。
25 | 证明。 对 T ≥ 1，定义
26 |                                           X          1
27 |                         AP (T ) =                      ,         Y = max(P, T ).
28 |                                                      d
29 |                                       (d,QP )=1
30 |                                     rP (ordd b)≤T
31 |
32 |
33 | 每个出现的 d 的 ordd b 都是 Y ‑smooth。若 p | d，则 ordp b | ordd b，故该 prime 的 order 也是
34 | Y ‑smooth。因此                      Y
35 |                         AP (T ) ≤      (1 − 1/p)−1 .                     (12)
36 |                                                     p>P
37 |                                               P + (ordp b)≤Y
38 |
39 | 这是有意放大的集合：右侧允许每个 prime 的所有 powers，也放弃了 composite order 的 lcm
40 | constraint。故它不遗漏 prime powers，更不假定 regularity。
41 | 对 p > Y ，引理 8 与 − log(1 − 1/p) ≤ 2/p 使 product 一致有界。 对 P < p ≤ Y ，Mertens
42 | product ratio 给
43 |                              Y                 log Y
44 |                                  (1 − 1/p)−1
45 |        .
46 |                                                log P
47 |                                  P <p≤Y
48 |
49 | 故                                              \x12         \x13
50 |                                                    log T
51 |                                  AP (T )
52 | b max 1,         .                                      (13)
53 |                                                    log P
54 | 最后对非负项用 Tonelli：
55 |                                          Z ∞
56 |                                                            dT
57 |                         Ctail,b (P ) =          AP (T )
58 |                                           1                T2
59 |                                           Z P          Z ∞
60 |                                           dT       1       log T
61 |
62 | b        +                   dT
63 |                                         1 T
64 |                                             2    log P P     T2
65 |                                         \x12             \x13
66 |                                                  1
67 |                                     = Ob 1 +            = Ob (1).
68 |                                               P log P
69 |
70 | 没有交换带符号级数，也没有把 prime modulus 的结论直接当作 composite 结论。                                                   □
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.A2_of_L8`

[`A303656lean/T9.lean` L87](A303656lean/T9.lean#L87)

```lean
theorem A2_of_L8 (hB : PrimeTail B) : A2
```

```text
@AC.Tail.A2_of_L8 : ∀ {B : ℝ}, AC.Tail.PrimeTail B → AC.Limit.A2
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R2/card.md` L10–10](../../../analysis/wave3/R2/card.md#L10-L10)

~~~~text
| **Smooth-order input** | **FIXABLE.** Pomerance–Shparlinski’s Theorem 3 has lower endpoint \(\exp\sqrt{\log x\,\log\log x}\). Printed p. 344 gives base 2 and p. 346 supplies the fixed-base extension. A2’s narrower working range suffices. The frozen correction also repairs the supporting shell endpoint and treats bounded \(u\) separately. [Published theorem](https://math.dartmouth.edu/~carlp/PDF/paper128.pdf#page=7) · [Frozen correction](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L54) |
~~~~

比无条件的极限结论弱。[A2 原文 PDF 第 8 页 L31–66（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8)。给定引理 8 的底数 5 情形，已证完整 A2。PrimeTail B 是对所有 n、任意有限素数集合 s，若每个 p>n+5 且 ord_p(5) 的全部素因子 ≤n+5，则 ∑_{p∈s}1/p≤B。未将 PS02 或其推论作为公理。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 8 页 L31–66 原文摘录</summary>

~~~~text
31 | 4 关键 arithmetic 输入：uniform tail Romanoff estimate
32 |
33 | 4.1 外部定理的精确假设
34 |
35 | PROVED. 所用文献输入 [PS02, Theorem 3]
36 |
37 | 设 Lb (x, y) 是满足 p ≤ x、p - b 且 ordp (b) 为 y‑smooth 的 primes 数目。 记 u = log x/ log y，ϱ
38 | 为 Dickman‑‑de Bruijn function。原文对 b = 2 给出：
39 |                                  q              \x01
40 |                              exp log x log log x ≤ y ≤ x                         (7)
41 |
42 | 时，
43 |                                                           uϱ(u/2)
44 |                                            L2 (x, y)
45 |             π(x).                                             (8)
46 |                                                           log(2u)
47 | 原文印刷页 346 明确说明 fixed integer base b ≥ 2 的 extension。 在 Theorem 3 的证明中，改
48 | 变 base 只把 exact‑order 计数 #{p : ordp (b) = t}
49 | b t 的常数改变；该计数由 p | bt − 1 立即得
50 | 到。 因此 fixed b 的版本具有相同的 (7)，implied constant 可依赖 b， 但不依赖 x, y。这里没有
51 | 使用 GRH。原 PDF 的根号位置已按第 7 页图像核验： 根号仅覆盖 log x。
52 |
53 |
54 | 4.2 把 finite‑range theorem 延伸到全部 prime tail
55 |
56 | PROVED. 引理 8：smooth‑order primes 的 harmonic tail 一致有界
57 |
58 | 对固定 b ≥ 2，存在 Kb < ∞，使所有 y ≥ 2 满足
59 |                                                           X           1
60 |                                         Mb (y) :=                       ≤ Kb .                                      (9)
61 |                                                                       p
62 |                                                         p>y, p-b
63 |                                                      P + (ordp b)≤y
64 |
65 |
66 | 约定 P + (1) = 1。
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.POS_iff_LP_of_L8`

[`A303656lean/T9.lean` L90](A303656lean/T9.lean#L90)

```lean
theorem POS_iff_LP_of_L8 (hB : PrimeTail B) : (POS ↔ LP) ∧ (LP ↔ K = Set.univ)
```

```text
@AC.Tail.POS_iff_LP_of_L8 : ∀ {B : ℝ},
  AC.Tail.PrimeTail B → (AC.Limit.POS ↔ AC.Local.LP) ∧ (AC.Local.LP ↔ AC.Limit.K = Set.univ)
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R2/card.md` L10–10](../../../analysis/wave3/R2/card.md#L10-L10)

~~~~text
| **Smooth-order input** | **FIXABLE.** Pomerance–Shparlinski’s Theorem 3 has lower endpoint \(\exp\sqrt{\log x\,\log\log x}\). Printed p. 344 gives base 2 and p. 346 supplies the fixed-base extension. A2’s narrower working range suffices. The frozen correction also repairs the supporting shell endpoint and treats bounded \(u\) separately. [Published theorem](https://math.dartmouth.edu/~carlp/PDF/paper128.pdf#page=7) · [Frozen correction](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L54) |
~~~~

比无条件的极限结论弱。[A2 原文 PDF 第 3 页 L35–41（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=3)。给定同一素数调和和上界，推出原文 POS ⇔ LP ⇔ K=G。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 3 页 L35–41 原文摘录</summary>

~~~~text
35 | PROVED. 主定理的精确推论
36 |
37 | 令
38 |                         LP :   fq (a) > 0   对所有 q ≥ 1 及所有 a ∈ Z/qZ.
39 | 则
40 |                                    POS ⇐⇒ LP ⇐⇒ K = G.                                             (2)
41 | 这是对无限族有限商的全称判据。它没有给出一个统一的有限搜索上界。
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`。

## F8 · `AC.Tail.density_of_L8`

[`A303656lean/T9.lean` L93](A303656lean/T9.lean#L93)

```lean
theorem density_of_L8 (hB : PrimeTail B) (hv : I3) (hn : NoCover) : DensityZero
```

```text
@AC.Tail.density_of_L8 : ∀ {B : ℝ}, AC.Tail.PrimeTail B → AC.Limit.I3 → AC.NoCover → AC.Limit.DensityZero
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R2/card.md` L10–10](../../../analysis/wave3/R2/card.md#L10-L10)

~~~~text
| **Smooth-order input** | **FIXABLE.** Pomerance–Shparlinski’s Theorem 3 has lower endpoint \(\exp\sqrt{\log x\,\log\log x}\). Printed p. 344 gives base 2 and p. 346 supplies the fixed-base extension. A2’s narrower working range suffices. The frozen correction also repairs the supporting shell endpoint and treats bounded \(u\) separately. [Published theorem](https://math.dartmouth.edu/~carlp/PDF/paper128.pdf#page=7) · [Frozen correction](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L54) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

与原文在这些前提下的推论等价。[A2 原文 PDF 第 8 页 L56–66（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8)。给定同一引理 8、(I.3) 的算术收敛和 (N) 推出 density(E)=0。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 8 页 L56–66 原文摘录</summary>

~~~~text
56 | PROVED. 引理 8：smooth‑order primes 的 harmonic tail 一致有界
57 |
58 | 对固定 b ≥ 2，存在 Kb < ∞，使所有 y ≥ 2 满足
59 |                                                           X           1
60 |                                         Mb (y) :=                       ≤ Kb .                                      (9)
61 |                                                                       p
62 |                                                         p>y, p-b
63 |                                                      P + (ordp b)≤y
64 |
65 |
66 | 约定 P + (1) = 1。
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`、`AC.Small.mask_test`。

## F8 · `AC.Tail.from_tail`

[`A303656lean/T9.lean` L96](A303656lean/T9.lean#L96)

```lean
theorem from_tail (hB : PrimeTail B) (hv : I3) (old : OldCertificate)
    (tail : TailCondition) : DensityZero
```

```text
@AC.Tail.from_tail : ∀ {B : ℝ},
  AC.Tail.PrimeTail B → AC.Limit.I3 → AC.OldCertificate → AC.TailCondition → AC.Limit.DensityZero
```

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/wave3/R2/card.md` L10–10](../../../analysis/wave3/R2/card.md#L10-L10)

~~~~text
| **Smooth-order input** | **FIXABLE.** Pomerance–Shparlinski’s Theorem 3 has lower endpoint \(\exp\sqrt{\log x\,\log\log x}\). Printed p. 344 gives base 2 and p. 346 supplies the fixed-base extension. A2’s narrower working range suffices. The frozen correction also repairs the supporting shell endpoint and treats bounded \(u\) separately. [Published theorem](https://math.dartmouth.edu/~carlp/PDF/paper128.pdf#page=7) · [Frozen correction](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L54) |
~~~~

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L46–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L46-L54)

~~~~text
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

与原文在这些前提下的推论等价。[A2 原文 PDF 第 8 页 L56–66（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8)。给定引理 8 的同一特例和 V 算术收敛，以旧证书和全称尾条件替换 (N)。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 8 页 L56–66 原文摘录</summary>

~~~~text
56 | PROVED. 引理 8：smooth‑order primes 的 harmonic tail 一致有界
57 |
58 | 对固定 b ≥ 2，存在 Kb < ∞，使所有 y ≥ 2 满足
59 |                                                           X           1
60 |                                         Mb (y) :=                       ≤ Kb .                                      (9)
61 |                                                                       p
62 |                                                         p>y, p-b
63 |                                                      P + (ordp b)≤y
64 |
65 |
66 | 约定 P + (1) = 1。
~~~~

</details>

实例见 `AC.Small.orders7`、`AC.Small.sample_tail`、`AC.Small.frozen147`、`AC.Small.mask_test`。

## F8 · `AC.Limit.empirical_mixed`

[`A303656lean/VMoments.lean` L30](A303656lean/VMoments.lean#L30)

```lean
theorem empirical_mixed (u : ℕ → ℝ) (q : ℕ+) (X : ℕ) :
    empirical (fun n => u n * profile q n) X =
      ∑ a, empirical (progression u q a) X * residue q a
```

```text
AC.Limit.empirical_mixed : ∀ (u : ℕ → ℝ) (q : ℕ+) (X : ℕ),
  AC.Limit.empirical (fun n => u n * AC.Limit.profile q n) X =
    ∑ a, AC.Limit.empirical (AC.Limit.progression u q a) X * AC.Limit.residue q a
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

比原文所需的这一步更强。[原文 PDF 第 19 页 L4–20（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。原文将所述固定模数余类一阶矩乘 f_q(a) 求和。这里对任意实权重、任意 X 给出该有限恒等式。闭区间端点和分母不变。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L4–20 原文摘录</summary>

~~~~text
 4 | 对每个 shift s ≤ X/2，在两个 endpoints 相减。Error 对所用全部 shifts 一致；平均 over
 5 | shifts 不放大它。于是对每个 residue a mod q，
 6 |                                       q X
 7 |                                 lim       ZB,X (n) = fq (a).
 8 |                                  X    X
 9 |                                            n∈IX
10 |                                           n≡a (q)
11 |
12 |
13 | 这里先固定 q，再令 X → ∞；eventual‑periodic exponent error 为 Oq (L−1   −1
14 |                                                          3 + L5 )。故
15 |
16 |                                 lim EX ZB,X (n)fq (n) = kfq k22 ,
17 |                                  X
18 |
19 | 而 periodicity 给出 EX fq (n)2 → kfq k22 。与(15)合并，展开 square，得到(12) 的 rectangle 版
20 | 本。
~~~~

</details>

实例见 `AC.Small.window120`。

## F8 · `AC.Limit.first_mixed`

[`A303656lean/VMoments.lean` L44](A303656lean/VMoments.lean#L44)

```lean
theorem first_mixed (h : FirstAt u q) :
    Tendsto (empirical (fun n => u n * profile q n)) atTop (𝓝 (second q))
```

```text
@AC.Limit.first_mixed : ∀ {u : ℕ → ℝ} {q : ℕ+},
  AC.Limit.FirstAt u q →
    Filter.Tendsto (AC.Limit.empirical fun n => u n * AC.Limit.profile q n) Filter.atTop (nhds (AC.Limit.second q))
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

比原文所需的这一步更强。[原文 PDF 第 19 页 L4–20（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。原文的 q/X 归一化改写为 1/X 及极限 f_q(a)/q，q 正故等价。由逐类极限推出混合矩，任意序列适用。未在此处证明原文的算术输入。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L4–20 原文摘录</summary>

~~~~text
 4 | 对每个 shift s ≤ X/2，在两个 endpoints 相减。Error 对所用全部 shifts 一致；平均 over
 5 | shifts 不放大它。于是对每个 residue a mod q，
 6 |                                       q X
 7 |                                 lim       ZB,X (n) = fq (a).
 8 |                                  X    X
 9 |                                            n∈IX
10 |                                           n≡a (q)
11 |
12 |
13 | 这里先固定 q，再令 X → ∞；eventual‑periodic exponent error 为 Oq (L−1   −1
14 |                                                          3 + L5 )。故
15 |
16 |                                 lim EX ZB,X (n)fq (n) = kfq k22 ,
17 |                                  X
18 |
19 | 而 periodicity 给出 EX fq (n)2 → kfq k22 。与(15)合并，展开 square，得到(12) 的 rectangle 版
20 | 本。
~~~~

</details>

实例见 `AC.Small.window120`。

## F8 · `AC.Limit.second_periodic`

[`A303656lean/VMoments.lean` L55](A303656lean/VMoments.lean#L55)

```lean
theorem second_periodic (q : ℕ+) :
    Tendsto (empirical (fun n => (profile q n)^2)) atTop (𝓝 (second q))
```

```text
AC.Limit.second_periodic : ∀ (q : ℕ+),
  Filter.Tendsto (AC.Limit.empirical fun n => AC.Limit.profile q n ^ 2) Filter.atTop (nhds (AC.Limit.second q))
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

[原文 PDF 第 19 页 L4–20（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。与文中周期性一步等价，使用完整 f_q 和真实 Haar 二阶矩。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L4–20 原文摘录</summary>

~~~~text
 4 | 对每个 shift s ≤ X/2，在两个 endpoints 相减。Error 对所用全部 shifts 一致；平均 over
 5 | shifts 不放大它。于是对每个 residue a mod q，
 6 |                                       q X
 7 |                                 lim       ZB,X (n) = fq (a).
 8 |                                  X    X
 9 |                                            n∈IX
10 |                                           n≡a (q)
11 |
12 |
13 | 这里先固定 q，再令 X → ∞；eventual‑periodic exponent error 为 Oq (L−1   −1
14 |                                                          3 + L5 )。故
15 |
16 |                                 lim EX ZB,X (n)fq (n) = kfq k22 ,
17 |                                  X
18 |
19 | 而 periodicity 给出 EX fq (n)2 → kfq k22 。与(15)合并，展开 square，得到(12) 的 rectangle 版
20 | 本。
~~~~

</details>

实例见 `AC.Small.window120`。

## F8 · `AC.Limit.expand_error`

[`A303656lean/VMoments.lean` L61](A303656lean/VMoments.lean#L61)

```lean
theorem expand_error (u : ℕ → ℝ) (q : ℕ+) (X : ℕ) :
    empirical (errorAt u q) X = empirical (fun n => (u n)^2) X -
      2 * empirical (fun n => u n * profile q n) X +
        empirical (fun n => (profile q n)^2) X
```

```text
AC.Limit.expand_error : ∀ (u : ℕ → ℝ) (q : ℕ+) (X : ℕ),
  AC.Limit.empirical (AC.Limit.errorAt u q) X =
    AC.Limit.empirical (fun n => u n ^ 2) X - 2 * AC.Limit.empirical (fun n => u n * AC.Limit.profile q n) X +
      AC.Limit.empirical (fun n => AC.Limit.profile q n ^ 2) X
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

比原文所需的这一步更强。[原文 PDF 第 19 页 L4–20（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。逐个 X 展开式 (12) 左边，适用于任意实序列。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L4–20 原文摘录</summary>

~~~~text
 4 | 对每个 shift s ≤ X/2，在两个 endpoints 相减。Error 对所用全部 shifts 一致；平均 over
 5 | shifts 不放大它。于是对每个 residue a mod q，
 6 |                                       q X
 7 |                                 lim       ZB,X (n) = fq (a).
 8 |                                  X    X
 9 |                                            n∈IX
10 |                                           n≡a (q)
11 |
12 |
13 | 这里先固定 q，再令 X → ∞；eventual‑periodic exponent error 为 Oq (L−1   −1
14 |                                                          3 + L5 )。故
15 |
16 |                                 lim EX ZB,X (n)fq (n) = kfq k22 ,
17 |                                  X
18 |
19 | 而 periodicity 给出 EX fq (n)2 → kfq k22 。与(15)合并，展开 square，得到(12) 的 rectangle 版
20 | 本。
~~~~

</details>

实例见 `AC.Small.window120`。

## F8 · `AC.Limit.error_iff_second`

[`A303656lean/VMoments.lean` L68](A303656lean/VMoments.lean#L68)

```lean
theorem error_iff_second (h : FirstAt u q) (c : ℝ) :
    Tendsto (empirical (errorAt u q)) atTop (𝓝 (c - second q)) ↔
      Tendsto (empirical (fun n => (u n)^2)) atTop (𝓝 c)
```

```text
@AC.Limit.error_iff_second : ∀ {u : ℕ → ℝ} {q : ℕ+},
  AC.Limit.FirstAt u q →
    ∀ (c : ℝ),
      Filter.Tendsto (AC.Limit.empirical (AC.Limit.errorAt u q)) Filter.atTop (nhds (c - AC.Limit.second q)) ↔
        Filter.Tendsto (AC.Limit.empirical fun n => u n ^ 2) Filter.atTop (nhds c)
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

比原文所需的这一步更强。[原文 PDF 第 19 页 L4–20（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。给定逐类一阶矩，均方差的极限是 c−‖f_q‖² 当且仅当二阶矩极限为 c。原文使用正向的充分性，此处另证必要性。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L4–20 原文摘录</summary>

~~~~text
 4 | 对每个 shift s ≤ X/2，在两个 endpoints 相减。Error 对所用全部 shifts 一致；平均 over
 5 | shifts 不放大它。于是对每个 residue a mod q，
 6 |                                       q X
 7 |                                 lim       ZB,X (n) = fq (a).
 8 |                                  X    X
 9 |                                            n∈IX
10 |                                           n≡a (q)
11 |
12 |
13 | 这里先固定 q，再令 X → ∞；eventual‑periodic exponent error 为 Oq (L−1   −1
14 |                                                          3 + L5 )。故
15 |
16 |                                 lim EX ZB,X (n)fq (n) = kfq k22 ,
17 |                                  X
18 |
19 | 而 periodicity 给出 EX fq (n)2 → kfq k22 。与(15)合并，展开 square，得到(12) 的 rectangle 版
20 | 本。
~~~~

</details>

实例见 `AC.Small.window120`。

## F8 · `AC.Limit.first_profile`

[`A303656lean/VMoments.lean` L83](A303656lean/VMoments.lean#L83)

```lean
theorem first_profile (hd : d.val ∣ q.val) : FirstAt (profile q) d
```

```text
@AC.Limit.first_profile : ∀ {q d : ℕ+}, ↑d ∣ ↑q → AC.Limit.FirstAt (AC.Limit.profile q) d
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

仅核验周期情形，未涉及 W 的算术估计。[原文 PDF 第 18 页 L29–42（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18) 与 [原文 PDF 第 19 页 L4–20（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。用周期函数 f_q 测试模 d 的逐类一阶矩，d∣q 时无条件成立。这只是周期权重的检验。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L29–42 原文摘录</summary>

~~~~text
29 | Step 3: exact conditional expectation. 若 q ′ = kq，每个 (u, v) mod q 有 k 2 个 lifts，故
30 |                                    1     X
31 |                                                    βq′ (a′ ) = βq (a).
32 |                                    k
33 |                                        a′ ≡a (q)
34 |
35 | 结合 µq′ 的 pushforward 为 µq ，
36 |
37 |                                    EH (fq′ | n mod q) = fq .                                     (18)
38 |               P
39 | fq ≥ 0，且 q −1 a fq (a) = π。因此 fj! 是 L2 ‑bounded martingale。由 martingale conver‑
40 | gence theorem，它在 L2 与 a.e. 收敛到非负 f∞ ；L1 convergence 保持 mean，L2 conver‑
41 | gence 保持 norm，结合(17)得到所述 π 和 C。因为 factorial sigma‑fields 生成 profinite
42 | Borel sigma‑field，没有遗留的 finite‑modulus coordinate。
~~~~

</details>

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L4–20 原文摘录</summary>

~~~~text
 4 | 对每个 shift s ≤ X/2，在两个 endpoints 相减。Error 对所用全部 shifts 一致；平均 over
 5 | shifts 不放大它。于是对每个 residue a mod q，
 6 |                                       q X
 7 |                                 lim       ZB,X (n) = fq (a).
 8 |                                  X    X
 9 |                                            n∈IX
10 |                                           n≡a (q)
11 |
12 |
13 | 这里先固定 q，再令 X → ∞；eventual‑periodic exponent error 为 Oq (L−1   −1
14 |                                                          3 + L5 )。故
15 |
16 |                                 lim EX ZB,X (n)fq (n) = kfq k22 ,
17 |                                  X
18 |
19 | 而 periodicity 给出 EX fq (n)2 → kfq k22 。与(15)合并，展开 square，得到(12) 的 rectangle 版
20 | 本。
~~~~

</details>

实例见 `AC.Small.window120`。

## F8 · `AC.Limit.profile_error`

[`A303656lean/VMoments.lean` L100](A303656lean/VMoments.lean#L100)

```lean
theorem profile_error (hd : d.val ∣ q.val) :
    Tendsto (empirical (errorAt (profile q) d)) atTop (𝓝 (second q - second d))
```

```text
@AC.Limit.profile_error : ∀ {q d : ℕ+},
  ↑d ∣ ↑q →
    Filter.Tendsto (AC.Limit.empirical (AC.Limit.errorAt (AC.Limit.profile q) d)) Filter.atTop
      (nhds (AC.Limit.second q - AC.Limit.second d))
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

仅核验周期情形，未涉及 W 的算术估计。[原文 PDF 第 29 页 L53–56（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29)。在真实周期函数 f_q 与它的投影 f_d 上无条件验证相应的极限差公式，适用于每个 d∣q。未用周期函数替换 (I.3) 陈述中的 W。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 29 页 L53–56 原文摘录</summary>

~~~~text
53 | 所以对每个 fixed q，
54 |
55 |                    lim kW − fq k22,X = kF − fq k2L2 (H) = kF k22 − kfq k22 .                       (I.3)
56 |                     X
~~~~

</details>

实例见 `AC.Small.window120`。

## F8 · `AC.Limit.I3_iff_second`

[`A303656lean/VMoments.lean` L104](A303656lean/VMoments.lean#L104)

```lean
theorem I3_iff_second (h : First) : I3 ↔ Second
```

```text
AC.Limit.I3_iff_second : AC.Limit.First → (AC.Limit.I3 ↔ AC.Limit.Second)
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

[原文 PDF 第 19 页 L40–59（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19) 与 [原文 PDF 第 29 页 L53–56（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29)。保留 W 的固定剩余类一阶矩为前提。在这一前提下原文 (I.3) 与 W 的窗口二阶矩极限 C 等价，反推只用模 1。原文中从矩形到 W 的带权转移尚未形式化。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L40–59 原文摘录</summary>

~~~~text
40 | Theorem A+ ：single full‑domain sequence. [PROVED]
41 | 定义
42 |                                  1         X
43 |                      W (n) =                         r2 (n − 3c − 5d ),       n > 1.                 (20)
44 |                                |D(n)|
45 |                                         (c,d)∈D(n)
46 |
47 | 则 W (n) = 0 ⇐⇒ R(n) = 0，且一致于 n ∈ IX 的 domain‑size comparison 与 Minkowski
48 | 给出
49 |                         kW − ZX k2,X
50 |  (log X)−1/2 .                (21)
51 |
52 | 具体地，令 B = |D(2X) \ HX |，由 nonnegativity，
53 |
54 |                                           B               1               X
55 |                    |W (n) − ZX (n)| ≤          ZX (n) +                         ge (n).
56 |                                          |HX |          |HX |
57 |                                                                   e∈D(2X)\HX
58 |                                         p
59 | 第一项的 L2 norm 为 O(1/ log X)；第二项为 O(1/     log X)。因此(12)、(13) 对 W 同样成立。
~~~~

</details>

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 29 页 L53–56 原文摘录</summary>

~~~~text
53 | 所以对每个 fixed q，
54 |
55 |                    lim kW − fq k22,X = kF − fq k2L2 (H) = kF k22 − kfq k22 .                       (I.3)
56 |                     X
~~~~

</details>

实例见 `AC.Small.window120`。

## F8 · `AC.Limit.V_by_moments`

[`A303656lean/VMoments.lean` L109](A303656lean/VMoments.lean#L109)

```lean
theorem V_by_moments (h₁ : First) (h₂ : Second) : V
```

```text
AC.Limit.V_by_moments : AC.Limit.First → AC.Limit.Second → AC.Limit.V
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

[原文 PDF 第 19 页 L40–59（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19) 与 [原文 PDF 第 29 页 L53–56（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29)。由 W 的逐类一阶矩和全局二阶矩推出 R1 的窗口结论。两项都是尚待证明的显式算术假设，故比无条件 V 弱。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L40–59 原文摘录</summary>

~~~~text
40 | Theorem A+ ：single full‑domain sequence. [PROVED]
41 | 定义
42 |                                  1         X
43 |                      W (n) =                         r2 (n − 3c − 5d ),       n > 1.                 (20)
44 |                                |D(n)|
45 |                                         (c,d)∈D(n)
46 |
47 | 则 W (n) = 0 ⇐⇒ R(n) = 0，且一致于 n ∈ IX 的 domain‑size comparison 与 Minkowski
48 | 给出
49 |                         kW − ZX k2,X
50 |  (log X)−1/2 .                (21)
51 |
52 | 具体地，令 B = |D(2X) \ HX |，由 nonnegativity，
53 |
54 |                                           B               1               X
55 |                    |W (n) − ZX (n)| ≤          ZX (n) +                         ge (n).
56 |                                          |HX |          |HX |
57 |                                                                   e∈D(2X)\HX
58 |                                         p
59 | 第一项的 L2 norm 为 O(1/ log X)；第二项为 O(1/     log X)。因此(12)、(13) 对 W 同样成立。
~~~~

</details>

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 29 页 L53–56 原文摘录</summary>

~~~~text
53 | 所以对每个 fixed q，
54 |
55 |                    lim kW − fq k22,X = kF − fq k2L2 (H) = kF k22 − kfq k22 .                       (I.3)
56 |                     X
~~~~

</details>

实例见 `AC.Small.window120`。

## F8 · `AC.Limit.from_inputs`

[`A303656lean/VMoments.lean` L112](A303656lean/VMoments.lean#L112)

```lean
theorem from_inputs {B : ℝ} (hB : Tail.PrimeTail B) (h₁ : First) (h₂ : Second)
    (old : OldCertificate) (tail : TailCondition) : DensityZero
```

```text
@AC.Limit.from_inputs : ∀ {B : ℝ},
  AC.Tail.PrimeTail B → AC.Limit.First → AC.Limit.Second → AC.OldCertificate → AC.TailCondition → AC.Limit.DensityZero
```

[`analysis/wave3/R1/card.md` L17–21](../../../analysis/wave3/R1/card.md#L17-L21)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
Thus \(f_\infty>0\) Haar-almost everywhere suffices for density one. For \(u=\log\log X\), \(Y=\lfloor u/(16\log2)\rfloor\), and \(q_X=2^{\lceil\log_2Y\rceil}\operatorname{lcm}\{d\le Y:d\text{ odd}\}\), (Q.15) gives
~~~~

[`analysis/wave4/_seed/01_PROBLEM_DOSSIER.md` L46–54](../../../analysis/wave4/_seed/01_PROBLEM_DOSSIER.md#L46-L54)

~~~~text
Notation: `f_q` is the eventual-power local density profile at level `q`, and
`f_∞` its profinite limit. LP means `f_q(a) > 0` for every `q` and every
`a mod q`. POS means `f_∞ > 0` Haar-almost everywhere.

| Step | Statement | Review status |
|---|---|---|
| V | `limsup_{X→∞} X⁻¹ #(E ∩ [X, 2X]) ≤ H(f_∞ = 0)`; hence POS ⇒ density(E) = 0 | AI-refereed (wave 3 R1: ACCEPT) |
| A2 | `{f_∞ = 0} = ∪_q {f_q = 0}` Haar-a.e.; hence POS ⇔ LP | AI-refereed (wave 3 R2: ACCEPT with corrected literature scope; uses Pomerance–Shparlinski smooth orders). Deepest step; human review recommended |
| P1, forward direction | `f_q(a) = 0` ⇒ some parity class that is not killed by the 2-adic and prime-3 conditions is covered by inert fibres. Hence (N) ⇒ LP, without C21 | PROVED (wave 3 R4: ACCEPT). The single-class converse is **UNJUSTIFIED** (not false); see §2.4 |
~~~~

[`analysis/wave3/R2/card.md` L9–9](../../../analysis/wave3/R2/card.md#L9-L9)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
~~~~

[`analysis/persistent/n-tail-20261213/TARGET.md` L46–54](../../../analysis/persistent/n-tail-20261213/TARGET.md#L46-L54)

~~~~text
 \Psi_{V,k}=\sum_{p\in V\cap R_k}\frac{I(J_p)\bar w_p}{L_p}
 +\sum_{\substack{p,q\in V\cap R_k\\p\ne q}} I(J_p\cup J_q) C_{pq},\qquad
 B_V=\sum_{k=1}^n\frac{\Psi_{V,k}}{4\delta_k(1-\delta_k)} .
$$
**T · UNRESOLVED**，§10 最后一条 CONDITIONAL 的假设逐字为

> 对每个只含 $p>10^7$ 的有限惰性素数集 $V$，在 schedule C 下令 $\bar w_p=1/H_p$，仅以 $V$ 的对角线与 $V$ 内有序异素数 pair 按 (9) 计费，所得 $\sum_k\Psi_{V,k}/[4\delta_k(1-\delta_k)]<0.044$。

$V=\varnothing$ 费用为零。并入旧面板不会改变任何一项。截断按 $p$ 的值实施，所有 top 均计，包括 $\ell=3$。同轮 pair 在 Haar 上条件于共同低位后计算两个比例的乘积，只对支撑并集付一次 inflation。§§3–4 用全部先前新旧 targets 决定的自适应 $P_{k-1}$，以 (4) 回到 Haar，不在 $P_{k-1}$ 内假设独立。不得丢掉 P-z0 的整线或由 P-proj 误推投影界。
~~~~

与原文在这些前提下的推论等价。[A2 原文 PDF 第 8 页 L56–66（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8)、[原文 PDF 第 19 页 L40–59（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19) 与 [原文 PDF 第 29 页 L53–56（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=29)。把实际函数 W 的两个矩、底数 5 的引理 8、旧证书及全称尾条件合成例外集密度结论。此条件推论未给出五项输入的证明。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 8 页 L56–66 原文摘录</summary>

~~~~text
56 | PROVED. 引理 8：smooth‑order primes 的 harmonic tail 一致有界
57 |
58 | 对固定 b ≥ 2，存在 Kb < ∞，使所有 y ≥ 2 满足
59 |                                                           X           1
60 |                                         Mb (y) :=                       ≤ Kb .                                      (9)
61 |                                                                       p
62 |                                                         p>y, p-b
63 |                                                      P + (ordp b)≤y
64 |
65 |
66 | 约定 P + (1) = 1。
~~~~

</details>

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L40–59 原文摘录</summary>

~~~~text
40 | Theorem A+ ：single full‑domain sequence. [PROVED]
41 | 定义
42 |                                  1         X
43 |                      W (n) =                         r2 (n − 3c − 5d ),       n > 1.                 (20)
44 |                                |D(n)|
45 |                                         (c,d)∈D(n)
46 |
47 | 则 W (n) = 0 ⇐⇒ R(n) = 0，且一致于 n ∈ IX 的 domain‑size comparison 与 Minkowski
48 | 给出
49 |                         kW − ZX k2,X
50 |  (log X)−1/2 .                (21)
51 |
52 | 具体地，令 B = |D(2X) \ HX |，由 nonnegativity，
53 |
54 |                                           B               1               X
55 |                    |W (n) − ZX (n)| ≤          ZX (n) +                         ge (n).
56 |                                          |HX |          |HX |
57 |                                                                   e∈D(2X)\HX
58 |                                         p
59 | 第一项的 L2 norm 为 O(1/ log X)；第二项为 O(1/     log X)。因此(12)、(13) 对 W 同样成立。
~~~~

</details>

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 29 页 L53–56 原文摘录</summary>

~~~~text
53 | 所以对每个 fixed q，
54 |
55 |                    lim kW − fq k22,X = kF − fq k2L2 (H) = kF k22 − kfq k22 .                       (I.3)
56 |                     X
~~~~

</details>

实例见 `AC.Small.window120`、`AC.Small.sample_tail`、`AC.Small.frozen147`、`AC.Small.mask_test`。

## 第二轮 · G1 的已发表输入与定义

以上 407 项保留第一轮的陈述和当时的进度说明。第二轮仍使用 F8 作为隔离分组。本轮状态与现有输入见 [STATUS.md](STATUS.md) 和 [REPORT.md](REPORT.md)。

`A303656lean/Dickman.lean` [L20](A303656lean/Dickman.lean#L20)、[L22](A303656lean/Dickman.lean#L22)、[L24](A303656lean/Dickman.lean#L24)、[L60](A303656lean/Dickman.lean#L60)

```lean
def slope (f : ℝ → ℝ) (t : ℝ) := f (t-1) / max 1 t

def step (f : ℝ → ℝ) (x : ℝ) := 1 - ∫ t in (1:ℝ)..max 1 x, slope f t

def approx : ℕ → ℝ → ℝ
  | 0 => fun _ => 1
  | n+1 => step (approx n)

def rho (x : ℝ) := approx ⌈x⌉₊ x
```

`A303656lean/PS02.lean` [L20](A303656lean/PS02.lean#L20)、[L23](A303656lean/PS02.lean#L23)、[L31](A303656lean/PS02.lean#L31)、[L37](A303656lean/PS02.lean#L37)

```lean
def psPrimes (x y : ℝ) := (Nat.primesLE ⌊x⌋₊).filter fun p =>
  ¬ p ∣ 5 ∧ ∀ l ∈ (orderOf (5 : ZMod p)).primeFactors, (l:ℝ) ≤ y

def psMain (x y : ℝ) : ℝ :=
  let u := log x / log y
  (u * Dickman.rho (u/2) / log (2*u)) * Nat.primeCounting ⌊x⌋₊

def PSBound (A x₀ : ℝ) : Prop :=
  ∀ x ≥ x₀, ∀ y ≥ (2:ℝ), exp (√(log x * log (log x))) ≤ y → y ≤ x →
    ((psPrimes x y).card : ℝ) ≤ A * psMain x y

def PS02 : Prop := ∃ A > 0, ∃ x₀ : ℝ, PSBound A x₀
```

固定底数 5。π(x) 取 Nat.primeCounting ⌊x⌋₊。ρ 在非负半轴用连续初值及延迟微分方程唯一刻画，负半轴为实现方便延为 1，PS02 中 u/2 ≥ 1/2。x、y 取实数。A 与 x₀ 展开原文的 ≪，在整个规定范围内统一。y≥2 保证 log y 正，对足够大的 x 自动成立。p 不整除 5 和光滑阶直接在有限素数集上筛选。若阶为 1，素因子集为空。引文逐字取自仓库修正稿 (PS)，印刷页号据该稿及 R2，未宣称独立下载原版。

## F8 · `AC.Dickman.renewal`

[`A303656lean/Dickman.lean` L94](A303656lean/Dickman.lean#L94)

```lean
theorem renewal {x : ℝ} (hx : 1 ≤ x) :
    x * rho x = ∫ t in x-1..x, rho t
```

```text
@AC.Dickman.renewal : ∀ {x : ℝ}, 1 ≤ x → x * AC.Dickman.rho x = ∫ (t : ℝ) in x - 1..x, AC.Dickman.rho t
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L117–126](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L117-L126)

~~~~text
因此 (PS)、\(\pi(x)\ll x/\log x\) 与 partial summation 给出

\[
 \sum_{\substack{y<p\le X_0\\P^+(\operatorname{ord}_p b)\le y}}\frac1p
 \ll_b1+\int_y^{X_0}\rho\!\left(\frac{\log t}{2L}\right)\frac{dt}{tL}
 \le O_b(1)+2\int_{1/2}^{\infty}\rho(v)\,dv
 \ll_b1.
\]

最后的积分有限，例如 \(n\rho(n)\le\rho(n-1)\) 递推给出 factorial decay。
~~~~

[原文 PDF 第 9 页 L28–32（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=9)。从积分迭代构造而非假设 Dickman ρ。证明递推稳定、连续、初值、延迟微分方程、积分恒等式，以及非负半轴上满足初值和微分方程的连续解唯一。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 9 页 L28–32 原文摘录</summary>

~~~~text
28 |                                        ≤ Cb       1+2           ϱ(v) dv       < ∞.
29 |                                                           1/2
30 |                                                           Ru
31 | 所用 Dickman integrability 可从单调性和 uϱ(u) =                    u−1 ϱ(v) dv ≤ ϱ(u − 1) 推出 ϱ(k) ≤ 1/k!。至
32 | 此仍只使用了 finite‑range theorem。
~~~~

</details>

实例见 `AC.Small.dickman_two`。

## F8 · `AC.Dickman.unique`

[`A303656lean/Dickman.lean` L195](A303656lean/Dickman.lean#L195)

```lean
theorem unique {f : ℝ → ℝ} (hc : ContinuousOn f (Set.Ici 0))
    (h₀ : ∀ x ∈ Set.Icc (0:ℝ) 1, f x = 1)
    (hd : ∀ x > 1, HasDerivAt f (-(f (x-1) / x)) x) :
    Set.EqOn f rho (Set.Ici 0)
```

```text
@AC.Dickman.unique : ∀ {f : ℝ → ℝ},
  ContinuousOn f (Set.Ici 0) →
    (∀ x ∈ Set.Icc 0 1, f x = 1) → (∀ x > 1, HasDerivAt f (-(f (x - 1) / x)) x) → Set.EqOn f AC.Dickman.rho (Set.Ici 0)
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L117–126](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L117-L126)

~~~~text
因此 (PS)、\(\pi(x)\ll x/\log x\) 与 partial summation 给出

\[
 \sum_{\substack{y<p\le X_0\\P^+(\operatorname{ord}_p b)\le y}}\frac1p
 \ll_b1+\int_y^{X_0}\rho\!\left(\frac{\log t}{2L}\right)\frac{dt}{tL}
 \le O_b(1)+2\int_{1/2}^{\infty}\rho(v)\,dv
 \ll_b1.
\]

最后的积分有限，例如 \(n\rho(n)\le\rho(n-1)\) 递推给出 factorial decay。
~~~~

[原文 PDF 第 9 页 L28–32（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=9)。从积分迭代构造而非假设 Dickman ρ。证明递推稳定、连续、初值、延迟微分方程、积分恒等式，以及非负半轴上满足初值和微分方程的连续解唯一。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 9 页 L28–32 原文摘录</summary>

~~~~text
28 |                                        ≤ Cb       1+2           ϱ(v) dv       < ∞.
29 |                                                           1/2
30 |                                                           Ru
31 | 所用 Dickman integrability 可从单调性和 uϱ(u) =                    u−1 ϱ(v) dv ≤ ϱ(u − 1) 推出 ϱ(k) ≤ 1/k!。至
32 | 此仍只使用了 finite‑range theorem。
~~~~

</details>

实例见 `AC.Small.dickman_two`。

## F8 · `AC.Dickman.pos`

[`A303656lean/Dickman.lean` L140](A303656lean/Dickman.lean#L140)

```lean
theorem pos (x : ℝ) : 0 < rho x
```

```text
AC.Dickman.pos : ∀ (x : ℝ), 0 < AC.Dickman.rho x
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L52–57](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L52-L57)

~~~~text
其中使用 \((v-1)\rho(v-1)\le\rho(v-2)\)。区间 \(1\le u\le2\) 直接用 \(\pi(x,y)\le\pi(x)\)；不把大参数 asymptotic 声称为 bounded \(u\) 的一致渐近式。

### 2.2 Theorem 3 的内部参数

先对 \(1\le u\le4\) 使用 trivial bound：连续正函数
\(u\rho(u/2)/\log(2u)\) 在此 compact interval 上有正下界。
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L126–126](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L126-L126)

~~~~text
最后的积分有限，例如 \(n\rho(n)\le\rho(n-1)\) 递推给出 factorial decay。
~~~~

[原文 PDF 第 9 页 L28–32（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=9)。用单位区间的积分公式先证明非负性、正性和单调性。只迭代两次得到 u²ρ(u/2)≤16，已足够作分段求和，不依赖阶乘衰减的外部引用。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 9 页 L28–32 原文摘录</summary>

~~~~text
28 |                                        ≤ Cb       1+2           ϱ(v) dv       < ∞.
29 |                                                           1/2
30 |                                                           Ru
31 | 所用 Dickman integrability 可从单调性和 uϱ(u) =                    u−1 ϱ(v) dv ≤ ϱ(u − 1) 推出 ϱ(k) ≤ 1/k!。至
32 | 此仍只使用了 finite‑range theorem。
~~~~

</details>

实例见 `AC.Small.dickman_two`。

## F8 · `AC.Dickman.decreasing`

[`A303656lean/Dickman.lean` L159](A303656lean/Dickman.lean#L159)

```lean
theorem decreasing : Antitone rho
```

```text
AC.Dickman.decreasing : Antitone AC.Dickman.rho
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L52–57](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L52-L57)

~~~~text
其中使用 \((v-1)\rho(v-1)\le\rho(v-2)\)。区间 \(1\le u\le2\) 直接用 \(\pi(x,y)\le\pi(x)\)；不把大参数 asymptotic 声称为 bounded \(u\) 的一致渐近式。

### 2.2 Theorem 3 的内部参数

先对 \(1\le u\le4\) 使用 trivial bound：连续正函数
\(u\rho(u/2)/\log(2u)\) 在此 compact interval 上有正下界。
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L126–126](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L126-L126)

~~~~text
最后的积分有限，例如 \(n\rho(n)\le\rho(n-1)\) 递推给出 factorial decay。
~~~~

[原文 PDF 第 9 页 L28–32（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=9)。用单位区间的积分公式先证明非负性、正性和单调性。只迭代两次得到 u²ρ(u/2)≤16，已足够作分段求和，不依赖阶乘衰减的外部引用。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 9 页 L28–32 原文摘录</summary>

~~~~text
28 |                                        ≤ Cb       1+2           ϱ(v) dv       < ∞.
29 |                                                           1/2
30 |                                                           Ru
31 | 所用 Dickman integrability 可从单调性和 uϱ(u) =                    u−1 ϱ(v) dv ≤ ϱ(u − 1) 推出 ϱ(k) ≤ 1/k!。至
32 | 此仍只使用了 finite‑range theorem。
~~~~

</details>

实例见 `AC.Small.dickman_two`。

## F8 · `AC.Dickman.decay`

[`A303656lean/Dickman.lean` L183](A303656lean/Dickman.lean#L183)

```lean
theorem decay {u : ℝ} (h : 1 ≤ u) : u^2 * rho (u/2) ≤ 16
```

```text
@AC.Dickman.decay : ∀ {u : ℝ}, 1 ≤ u → u ^ 2 * AC.Dickman.rho (u / 2) ≤ 16
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L52–57](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L52-L57)

~~~~text
其中使用 \((v-1)\rho(v-1)\le\rho(v-2)\)。区间 \(1\le u\le2\) 直接用 \(\pi(x,y)\le\pi(x)\)；不把大参数 asymptotic 声称为 bounded \(u\) 的一致渐近式。

### 2.2 Theorem 3 的内部参数

先对 \(1\le u\le4\) 使用 trivial bound：连续正函数
\(u\rho(u/2)/\log(2u)\) 在此 compact interval 上有正下界。
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L126–126](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L126-L126)

~~~~text
最后的积分有限，例如 \(n\rho(n)\le\rho(n-1)\) 递推给出 factorial decay。
~~~~

[原文 PDF 第 9 页 L28–32（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=9)。用单位区间的积分公式先证明非负性、正性和单调性。只迭代两次得到 u²ρ(u/2)≤16，已足够作分段求和，不依赖阶乘衰减的外部引用。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 9 页 L28–32 原文摘录</summary>

~~~~text
28 |                                        ≤ Cb       1+2           ϱ(v) dv       < ∞.
29 |                                                           1/2
30 |                                                           Ru
31 | 所用 Dickman integrability 可从单调性和 uϱ(u) =                    u−1 ϱ(v) dv ≤ ϱ(u − 1) 推出 ϱ(k) ≤ 1/k!。至
32 | 此仍只使用了 finite‑range theorem。
~~~~

</details>

实例见 `AC.Small.dickman_two`。

## F8 · `AC.Tail.axis_prime`

[`A303656lean/PS02.lean` L39](A303656lean/PS02.lean#L39)

```lean
theorem axis_prime {p : ℕ} (hp : p.Prime) (h : ¬p ∣ 5) :
    axis p 5 = orderOf (5 : ZMod p)
```

```text
@AC.Tail.axis_prime : ∀ {p : ℕ}, Nat.Prime p → ¬p ∣ 5 → AC.Local.axis p 5 = orderOf 5
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L7–27](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L27)

~~~~text
Primary source 为 Carl Pomerance–Igor E. Shparlinski, *Smooth Orders and Cryptographic Applications*, ANTS-V, LNCS 2369 (2002), 338–348：<https://math.dartmouth.edu/~carlp/PDF/paper128.pdf>。Theorem 3 在 printed p. 344；fixed integer base 扩展在 printed p. 346。原 PDF 已重读，并已用页面截图核对根号跨度。

## 一、可替换原引用的最小段落

固定整数 \(b\ge2\)，令

\[
 L_b(x,y)=\#\{p\le x:p\nmid b,\ P^+(\operatorname{ord}_p b)\le y\},
 \qquad u=\frac{\log x}{\log y}.
\]

Pomerance–Shparlinski Theorem 3（原文先写 \(b=2\)，printed p. 346 明确允许 fixed integer base）给出

\[
 L_b(x,y)\ll_b \frac{u\rho(u/2)}{\log(2u)}\pi(x),
 \qquad \exp\!\sqrt{\log x\,\log\log x}\le y\le x.
 \tag{PS}
\]

这里根号覆盖整个 \(\log x\,\log\log x\)。若本文仅在较窄的
\(y\ge\exp(\sqrt{\log x}\,\log\log x)\) 范围使用它，则这个使用仍然有效，但必须称为原定理的 corollary，不能把较窄范围误写成原文范围。所有 \(\ll_b\) 常数只依赖固定的 \(b\)。
~~~~

原文对固定底数的计数取 b=5。对 p∤5，项目中的最终周期严格等于 ZMod p 上的乘法阶。把 y=n+5 代入计数定义得到与原引理逐素数相同的光滑条件。

实例见 `AC.Small.ps_seven`、`AC.Small.orders7`。

## F8 · `AC.Tail.mem_ps`

[`A303656lean/PS02.lean` L46](A303656lean/PS02.lean#L46)

```lean
theorem mem_ps {x : ℝ} {p n : ℕ} (hx : 0 ≤ x) :
    p ∈ psPrimes x (↑(n+5:ℕ)) ↔
    p.Prime ∧ (p:ℝ) ≤ x ∧ ¬p ∣ 5 ∧ Smooth n (axis p 5)
```

```text
@AC.Tail.mem_ps : ∀ {x : ℝ} {p n : ℕ},
  0 ≤ x → (p ∈ AC.Tail.psPrimes x ↑(n + 5) ↔ Nat.Prime p ∧ ↑p ≤ x ∧ ¬p ∣ 5 ∧ AC.Tail.Smooth n (AC.Local.axis p 5))
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L7–27](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L27)

~~~~text
Primary source 为 Carl Pomerance–Igor E. Shparlinski, *Smooth Orders and Cryptographic Applications*, ANTS-V, LNCS 2369 (2002), 338–348：<https://math.dartmouth.edu/~carlp/PDF/paper128.pdf>。Theorem 3 在 printed p. 344；fixed integer base 扩展在 printed p. 346。原 PDF 已重读，并已用页面截图核对根号跨度。

## 一、可替换原引用的最小段落

固定整数 \(b\ge2\)，令

\[
 L_b(x,y)=\#\{p\le x:p\nmid b,\ P^+(\operatorname{ord}_p b)\le y\},
 \qquad u=\frac{\log x}{\log y}.
\]

Pomerance–Shparlinski Theorem 3（原文先写 \(b=2\)，printed p. 346 明确允许 fixed integer base）给出

\[
 L_b(x,y)\ll_b \frac{u\rho(u/2)}{\log(2u)}\pi(x),
 \qquad \exp\!\sqrt{\log x\,\log\log x}\le y\le x.
 \tag{PS}
\]

这里根号覆盖整个 \(\log x\,\log\log x\)。若本文仅在较窄的
\(y\ge\exp(\sqrt{\log x}\,\log\log x)\) 范围使用它，则这个使用仍然有效，但必须称为原定理的 corollary，不能把较窄范围误写成原文范围。所有 \(\ll_b\) 常数只依赖固定的 \(b\)。
~~~~

原文对固定底数的计数取 b=5。对 p∤5，项目中的最终周期严格等于 ZMod p 上的乘法阶。把 y=n+5 代入计数定义得到与原引理逐素数相同的光滑条件。

实例见 `AC.Small.ps_seven`、`AC.Small.orders7`。

## F8 · `AC.Tail.pi_upper`

[`A303656lean/PS02.lean` L60](A303656lean/PS02.lean#L60)

```lean
theorem pi_upper {x : ℝ} (hx : 1 < x) :
    (Nat.primeCounting ⌊x⌋₊ : ℝ) ≤ 8*x/log x
```

```text
@AC.Tail.pi_upper : ∀ {x : ℝ}, 1 < x → ↑⌊x⌋₊.primeCounting ≤ 8 * x / Real.log x
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L11–24](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L11-L24)

~~~~text
固定整数 \(b\ge2\)，令

\[
 L_b(x,y)=\#\{p\le x:p\nmid b,\ P^+(\operatorname{ord}_p b)\le y\},
 \qquad u=\frac{\log x}{\log y}.
\]

Pomerance–Shparlinski Theorem 3（原文先写 \(b=2\)，printed p. 346 明确允许 fixed integer base）给出

\[
 L_b(x,y)\ll_b \frac{u\rho(u/2)}{\log(2u)}\pi(x),
 \qquad \exp\!\sqrt{\log x\,\log\log x}\le y\le x.
 \tag{PS}
\]
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L117–126](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L117-L126)

~~~~text
因此 (PS)、\(\pi(x)\ll x/\log x\) 与 partial summation 给出

\[
 \sum_{\substack{y<p\le X_0\\P^+(\operatorname{ord}_p b)\le y}}\frac1p
 \ll_b1+\int_y^{X_0}\rho\!\left(\frac{\log t}{2L}\right)\frac{dt}{tL}
 \le O_b(1)+2\int_{1/2}^{\infty}\rho(v)\,dv
 \ll_b1.
\]

最后的积分有限，例如 \(n\rho(n)\le\rho(n-1)\) 递推给出 factorial decay。
~~~~

由 Mathlib 的 Chebyshev.pi_le_log4_mul_div 和 Dickman 衰减给出 π(x)≤8x/log x 及原主项 ≤256x log y/(log x)²。此处还未用 PS02。

实例见 `AC.Small.ps_seven`。

## F8 · `AC.Tail.psMain_upper`

[`A303656lean/PS02.lean` L75](A303656lean/PS02.lean#L75)

```lean
theorem psMain_upper {x y : ℝ} (hy : 1 < y) (hxy : y ≤ x) :
    psMain x y ≤ 256 * x * log y / (log x)^2
```

```text
@AC.Tail.psMain_upper : ∀ {x y : ℝ}, 1 < y → y ≤ x → AC.Tail.psMain x y ≤ 256 * x * Real.log y / Real.log x ^ 2
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L11–24](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L11-L24)

~~~~text
固定整数 \(b\ge2\)，令

\[
 L_b(x,y)=\#\{p\le x:p\nmid b,\ P^+(\operatorname{ord}_p b)\le y\},
 \qquad u=\frac{\log x}{\log y}.
\]

Pomerance–Shparlinski Theorem 3（原文先写 \(b=2\)，printed p. 346 明确允许 fixed integer base）给出

\[
 L_b(x,y)\ll_b \frac{u\rho(u/2)}{\log(2u)}\pi(x),
 \qquad \exp\!\sqrt{\log x\,\log\log x}\le y\le x.
 \tag{PS}
\]
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L117–126](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L117-L126)

~~~~text
因此 (PS)、\(\pi(x)\ll x/\log x\) 与 partial summation 给出

\[
 \sum_{\substack{y<p\le X_0\\P^+(\operatorname{ord}_p b)\le y}}\frac1p
 \ll_b1+\int_y^{X_0}\rho\!\left(\frac{\log t}{2L}\right)\frac{dt}{tL}
 \le O_b(1)+2\int_{1/2}^{\infty}\rho(v)\,dv
 \ll_b1.
\]

最后的积分有限，例如 \(n\rho(n)\le\rho(n-1)\) 递推给出 factorial decay。
~~~~

由 Mathlib 的 Chebyshev.pi_le_log4_mul_div 和 Dickman 衰减给出 π(x)≤8x/log x 及原主项 ≤256x log y/(log x)²。此处还未用 PS02。

实例见 `AC.Small.ps_seven`。

## F8 · `AC.Tail.ps_range`

[`A303656lean/PSRange.lean` L34](A303656lean/PSRange.lean#L34)

```lean
theorem ps_range {L z : ℝ} (hL : exp 10 ≤ L) (hl : L ≤ z)
    (hu : z ≤ 8 * L * log L + 1) :
    exp (√(log (exp z) * log (log (exp z)))) ≤ exp L
```

```text
@AC.Tail.ps_range : ∀ {L z : ℝ},
  Real.exp 10 ≤ L →
    L ≤ z →
      z ≤ 8 * L * Real.log L + 1 → Real.exp √(Real.log (Real.exp z) * Real.log (Real.log (Real.exp z))) ≤ Real.exp L
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L102–126](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L102-L126)

~~~~text
### 3.2 PS 的实际合法截断

对充分大的 \(y\)，令 \(L=\log y\) 和

\[
 X_0=y^{8\log\log y}=\exp(8L\log L).
\]

PS 的实际 range 在整个 \(y\le x\le X_0\) 成立，因为

\[
 \log X_0\log\log X_0
 =8L\log L\cdot\log(8L\log L)=o(L^2).
\]

因此 (PS)、\(\pi(x)\ll x/\log x\) 与 partial summation 给出

\[
 \sum_{\substack{y<p\le X_0\\P^+(\operatorname{ord}_p b)\le y}}\frac1p
 \ll_b1+\int_y^{X_0}\rho\!\left(\frac{\log t}{2L}\right)\frac{dt}{tL}
 \le O_b(1)+2\int_{1/2}^{\infty}\rho(v)\,dv
 \ll_b1.
\]

最后的积分有限，例如 \(n\rho(n)\le\rho(n-1)\) 递推给出 factorial decay。
~~~~

[原文 PDF 第 9 页 L14–32（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=9)。L=log y，L≥exp(10)。单位 log 区间的末端可能比 log X₀ 大 1，也证明了这个放大后的范围。用 ρ 的二次衰减代替因子更小的阶乘衰减，每段对上界的贡献由 768A·(L/(L+k)−L/(L+k+1)) 控制。上端求和 ≤768A，不要求换序或极限。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 9 页 L14–32 原文摘录</summary>

~~~~text
14 | 第二步：文献范围内的区间。 对充分大的 y，取
15 |                                    X0 = y 8 log log y .
16 |  p                                 p
17 | 有 log X0 log log X0 = o(log y)。 函数 log t log log t 最终单调，故 (7) 对所有 y ≤ t ≤ X0 同
18 | 时成立。由 (8)、 π(t)
19 |  t/ log t 与 partial summation，
20 |                           X              Z X0
21 |                                 1               ϱ(log t/(2 log y))
22 |
23 | b 1 +                           dt
24 |                                 p         y             t log y
25 |                          y<p≤X0
26 |                       P + (ordp b)≤y
27 |                                                           Z ∞             !
28 |                                        ≤ Cb       1+2           ϱ(v) dv       < ∞.
29 |                                                           1/2
30 |                                                           Ru
31 | 所用 Dickman integrability 可从单调性和 uϱ(u) =                    u−1 ϱ(v) dv ≤ ϱ(u − 1) 推出 ϱ(k) ≤ 1/k!。至
32 | 此仍只使用了 finite‑range theorem。
~~~~

</details>

实例见 `AC.Small.band7`、`AC.Small.ps_seven`。

## F8 · `AC.Tail.ps_near`

[`A303656lean/PSRange.lean` L141](A303656lean/PSRange.lean#L141)

```lean
theorem ps_near {A x₀ L : ℝ} {n : ℕ} (ha : 0 < A) (hps : PSBound A x₀)
    (hL : exp 10 ≤ L) (hn : exp L = ↑(n+5:ℕ)) (hx : x₀ ≤ exp L)
    (s : Finset ℕ) (hs : ∀ p ∈ s, goodPrime n p ∧ log p ≤ 8*L*log L) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ 768 * A
```

```text
@AC.Tail.ps_near : ∀ {A x₀ L : ℝ} {n : ℕ},
  0 < A →
    AC.Tail.PSBound A x₀ →
      Real.exp 10 ≤ L →
        Real.exp L = ↑(n + 5) →
          x₀ ≤ Real.exp L →
            ∀ (s : Finset ℕ),
              (∀ p ∈ s, AC.Tail.goodPrime n p ∧ Real.log ↑p ≤ 8 * L * Real.log L) → ∑ p ∈ s, 1 / ↑p ≤ 768 * A
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L102–126](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L102-L126)

~~~~text
### 3.2 PS 的实际合法截断

对充分大的 \(y\)，令 \(L=\log y\) 和

\[
 X_0=y^{8\log\log y}=\exp(8L\log L).
\]

PS 的实际 range 在整个 \(y\le x\le X_0\) 成立，因为

\[
 \log X_0\log\log X_0
 =8L\log L\cdot\log(8L\log L)=o(L^2).
\]

因此 (PS)、\(\pi(x)\ll x/\log x\) 与 partial summation 给出

\[
 \sum_{\substack{y<p\le X_0\\P^+(\operatorname{ord}_p b)\le y}}\frac1p
 \ll_b1+\int_y^{X_0}\rho\!\left(\frac{\log t}{2L}\right)\frac{dt}{tL}
 \le O_b(1)+2\int_{1/2}^{\infty}\rho(v)\,dv
 \ll_b1.
\]

最后的积分有限，例如 \(n\rho(n)\le\rho(n-1)\) 递推给出 factorial decay。
~~~~

[原文 PDF 第 9 页 L14–32（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=9)。L=log y，L≥exp(10)。单位 log 区间的末端可能比 log X₀ 大 1，也证明了这个放大后的范围。用 ρ 的二次衰减代替因子更小的阶乘衰减，每段对上界的贡献由 768A·(L/(L+k)−L/(L+k+1)) 控制。上端求和 ≤768A，不要求换序或极限。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 9 页 L14–32 原文摘录</summary>

~~~~text
14 | 第二步：文献范围内的区间。 对充分大的 y，取
15 |                                    X0 = y 8 log log y .
16 |  p                                 p
17 | 有 log X0 log log X0 = o(log y)。 函数 log t log log t 最终单调，故 (7) 对所有 y ≤ t ≤ X0 同
18 | 时成立。由 (8)、 π(t)
19 |  t/ log t 与 partial summation，
20 |                           X              Z X0
21 |                                 1               ϱ(log t/(2 log y))
22 |
23 | b 1 +                           dt
24 |                                 p         y             t log y
25 |                          y<p≤X0
26 |                       P + (ordp b)≤y
27 |                                                           Z ∞             !
28 |                                        ≤ Cb       1+2           ϱ(v) dv       < ∞.
29 |                                                           1/2
30 |                                                           Ru
31 | 所用 Dickman integrability 可从单调性和 uϱ(u) =                    u−1 ϱ(v) dv ≤ ϱ(u − 1) 推出 ϱ(k) ≤ 1/k!。至
32 | 此仍只使用了 finite‑range theorem。
~~~~

</details>

实例见 `AC.Small.band7`、`AC.Small.ps_seven`。

## F8 · `AC.Tail.prime_count_product`

[`A303656lean/ExactOrders.lean` L15](A303656lean/ExactOrders.lean#L15)

```lean
theorem prime_count_product {N u : ℕ} (hn : 0 < N) (hu : N ≤ 5^u)
    (s : Finset ℕ) (hs : ∀ p ∈ s, Nat.Prime p ∧ p ∣ N) :
    (s.card:ℝ) ≤ 3*u
```

```text
@AC.Tail.prime_count_product : ∀ {N u : ℕ},
  0 < N → N ≤ 5 ^ u → ∀ (s : Finset ℕ), (∀ p ∈ s, Nat.Prime p ∧ p ∣ N) → ↑s.card ≤ 3 * ↑u
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L88–100](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L88-L100)

~~~~text
### 3.1 Exact-order harmonic estimate

固定 \(t\ge2\)，把 order 恰为 \(t\) 的 primes 排为 \(p_1<\cdots<p_J\)。因为 \(p_j\equiv1\pmod t\)，所以 \(p_j\ge jt+1\)；又因 \(\prod_jp_j\mid b^t-1\)，所以
\(J\log(t+1)\le t\log b\)。因此

\[
 \sum_{\operatorname{ord}_p b=t}\frac1p
 \le\frac{1+\log(\max(1,J))}{t}
 \ll_b\frac{\log(2t)}t.
 \tag{E}
\]

\(t=1\) 只涉及 \(b-1\) 的有限 prime factors，可另吸收。
~~~~

[原文 PDF 第 9 页 L4–13（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=9)。有限素数集上由 ∑log p≤t log 5 得个数≤3t。p≤t² 时注入 j=(p−1)/t∈[1,t]，其余直接用个数界，总和≤(4+log t)/t。t=1 也覆盖。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 9 页 L4–13 原文摘录</summary>

~~~~text
 4 | 证明的第一步：exact order。 对 t ≥ 2，将 ordp (b) = t 的 primes 排为 p1 < · · · < pJ 。 因 pj ≡ 1
 5 | (mod t)，有 pj ≥ jt + 1；又这些 distinct primes 的积整除 bt − 1，所以 J log(t + 1) ≤ t log b。
 6 | 于是
 7 |                             X 1       HJ    log(2t)
 8 |                                     ≤
 9 | b         .                        (10)
10 |                                  p     t       t
11 |                                   ordp b=t
12 |
13 | t = 1 的 primes 均整除 b − 1，吸收入 fixed‑base constant。
~~~~

</details>

实例见 `AC.Small.exact31`、`AC.Small.orders7`。

## F8 · `AC.Tail.exact_reciprocals`

[`A303656lean/ExactOrders.lean` L95](A303656lean/ExactOrders.lean#L95)

```lean
theorem exact_reciprocals {n t : ℕ} (ht : 0 < t) (s : Finset ℕ)
    (hs : ∀ p ∈ s, goodPrime n p ∧ axis p 5 = t) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ (4 + log t) / t
```

```text
@AC.Tail.exact_reciprocals : ∀ {n t : ℕ},
  0 < t →
    ∀ (s : Finset ℕ),
      (∀ p ∈ s, AC.Tail.goodPrime n p ∧ AC.Local.axis p 5 = t) → ∑ p ∈ s, 1 / ↑p ≤ (4 + Real.log ↑t) / ↑t
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L88–100](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L88-L100)

~~~~text
### 3.1 Exact-order harmonic estimate

固定 \(t\ge2\)，把 order 恰为 \(t\) 的 primes 排为 \(p_1<\cdots<p_J\)。因为 \(p_j\equiv1\pmod t\)，所以 \(p_j\ge jt+1\)；又因 \(\prod_jp_j\mid b^t-1\)，所以
\(J\log(t+1)\le t\log b\)。因此

\[
 \sum_{\operatorname{ord}_p b=t}\frac1p
 \le\frac{1+\log(\max(1,J))}{t}
 \ll_b\frac{\log(2t)}t.
 \tag{E}
\]

\(t=1\) 只涉及 \(b-1\) 的有限 prime factors，可另吸收。
~~~~

[原文 PDF 第 9 页 L4–13（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=9)。有限素数集上由 ∑log p≤t log 5 得个数≤3t。p≤t² 时注入 j=(p−1)/t∈[1,t]，其余直接用个数界，总和≤(4+log t)/t。t=1 也覆盖。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 9 页 L4–13 原文摘录</summary>

~~~~text
 4 | 证明的第一步：exact order。 对 t ≥ 2，将 ordp (b) = t 的 primes 排为 p1 < · · · < pJ 。 因 pj ≡ 1
 5 | (mod t)，有 pj ≥ jt + 1；又这些 distinct primes 的积整除 bt − 1，所以 J log(t + 1) ≤ t log b。
 6 | 于是
 7 |                             X 1       HJ    log(2t)
 8 |                                     ≤
 9 | b         .                        (10)
10 |                                  p     t       t
11 |                                   ordp b=t
12 |
13 | t = 1 的 primes 均整除 b − 1，吸收入 fixed‑base constant。
~~~~

</details>

实例见 `AC.Small.exact31`、`AC.Small.orders7`。

## F8 · `AC.Tail.far_low`

[`A303656lean/ExactOrders.lean` L117](A303656lean/ExactOrders.lean#L117)

```lean
theorem far_low {n : ℕ} {z : ℝ} (s : Finset ℕ)
    (hs : ∀ p ∈ s, goodPrime n p ∧ exp (2*z) < p ∧ (axis p 5:ℝ) ≤ exp z) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ 3
```

```text
@AC.Tail.far_low : ∀ {n : ℕ} {z : ℝ} (s : Finset ℕ),
  (∀ p ∈ s, AC.Tail.goodPrime n p ∧ Real.exp (2 * z) < ↑p ∧ ↑(AC.Local.axis p 5) ≤ Real.exp z) → ∑ p ∈ s, 1 / ↑p ≤ 3
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L128–136](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L128-L136)

~~~~text
### 3.3 \(p>X_0\) 的两段

若 \(\operatorname{ord}_p b=t\le\sqrt{X_0}\)，则 prime-product bound 给出这些 \(p>X_0\) 的个数至多 \(t\log b/\log X_0\)。不使用 smoothness 即得

\[
 \sum_{\substack{p>X_0\\\operatorname{ord}_p b\le\sqrt{X_0}}}\frac1p
 \le\frac{\log b}{X_0\log X_0}\sum_{t\le\sqrt{X_0}}t
 \ll_b\frac1{\log X_0}.
\]
~~~~

[原文 PDF 第 9 页 L33–43（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=9)。所有小阶素数均整除 ∏_{j≤T}(5ʲ−1)，T=⌊√X₀⌋。用乘积≤5^(T²) 和 log p≥log 2 得常数 3。较原文的 1/log X₀ 弱，足够一致有界。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 9 页 L33–43 原文摘录</summary>

~~~~text
33 |                                          √
34 | 第三步：p > X0 且 order 不大。 若 t = ordp (b) ≤ X0 ，所有这样的 p 均整除 bt − 1，且各
35 | p > X0 。 因此对每个 t，数量至多 t log b/ log X0 ，故
36 |                     X    1       log b  X         1
37 |                            ≤               t
38 | b        .
39 |                          p    X0 log X0 √       log X0
40 |                           p>X√0                           t≤ X0
41 |                        ordp b≤ X0
42 |
43 | 这一步不需要 smoothness。
~~~~

</details>

实例见 `AC.Small.far31`、`AC.Small.far5`。

## F8 · `AC.Tail.prime_log`

[`A303656lean/PrimeLog.lean` L30](A303656lean/PrimeLog.lean#L30)

```lean
theorem prime_log {y : ℕ} (hy : 0 < y) (s : Finset ℕ)
    (hs : ∀ p ∈ s, p.Prime ∧ p ≤ y) : ∑ p ∈ s, log p / p ≤ 2 * log y
```

```text
@AC.Tail.prime_log : ∀ {y : ℕ},
  0 < y → ∀ (s : Finset ℕ), (∀ p ∈ s, Nat.Prime p ∧ p ≤ y) → ∑ p ∈ s, Real.log ↑p / ↑p ≤ 2 * Real.log ↑y
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L144–154](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L144-L154)

~~~~text
取 \(\varepsilon=1/L,\sigma=1-\varepsilon\ge1/2\)，并令
\(Z_y(s)=\prod_{\ell\le y}(1-\ell^{-s})^{-1}\)。对 \(\sigma\le s\le1\)，

\[
 -\frac{d}{ds}\log Z_y(s)
 =\sum_{\ell\le y}\frac{\log\ell}{\ell^s-1}
 \ll\sum_{\ell\le y}\frac{\log\ell}{\ell}
 \ll L,
\]

因为 \(\ell^{1-s}\le e\) 且 \(1-\ell^{-s}\ge1-2^{-1/2}\)。用 \(Z_y(1)\ll L\)，在长度 \(1/L\) 的区间积分可得 \(Z_y(\sigma)\ll L\)，进而 \(-Z_y'(\sigma)\ll L^2\)。Rankin 因而给出
~~~~

[原文 PDF 第 9 页 L51–66（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=9)。用 Legendre 阶乘赋值和 y!≤yʸ 得 ∑_{p≤y} log p/p≤2log y。用有限除数和、剥去一个素因子后的单射和对数矩控制，代替 Euler 乘积微分。ε=1/(2L)，对任意有限子集不漏素数幂。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 9 页 L51–66 原文摘录</summary>

~~~~text
51 | 令 ε = 1/ log y、σ = 1 − ε，并取 y 大到 σ ≥ 1/2。 对 finite Euler product Zy (s) = ℓ≤y (1 −
52 | ℓ−s )−1 ，有
53 |                   d             X log ℓ
54 |                 − log Zy (s) =
55 |  log y (1 − 1/ log y ≤ s ≤ 1).
56 |                   ds                 ℓs − 1
57 |                                 ℓ≤y
58 |                                                                             P
59 | 这个估计的常数是 absolute：ℓ1−s ≤ e， (1 − ℓ−s )−1 ≤ (1 − 2−1/2 )−1 ，再用 ℓ≤y log ℓ/ℓ
60 |
61 | log y。 积分长度为 1/ log y，配合 Mertens product bound，得到
62 |                                             X
63 |                      Zy (σ)
64 |  log y,            log(2t)t−σ
65 |  (log y)2 .
66 |                                               P + (t)≤y
~~~~

</details>

实例见 `AC.Small.order257`、`AC.Small.far257`、`AC.Small.tilt45`。

## F8 · `AC.Tail.tilt_log_le`

[`A303656lean/Tilt.lean` L91](A303656lean/Tilt.lean#L91)

```lean
theorem tilt_log_le {N y : ℕ} (hy : 1 < y)
    (hs : ∀ p ∈ N.primeFactors, p ≤ y) :
    tiltLog (log y) N ≤ 28 * log y * mass (log y) N
```

```text
@AC.Tail.tilt_log_le : ∀ {N y : ℕ},
  1 < y →
    (∀ p ∈ N.primeFactors, p ≤ y) → AC.Tail.tiltLog (Real.log ↑y) N ≤ 28 * Real.log ↑y * AC.Tail.mass (Real.log ↑y) N
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L144–154](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L144-L154)

~~~~text
取 \(\varepsilon=1/L,\sigma=1-\varepsilon\ge1/2\)，并令
\(Z_y(s)=\prod_{\ell\le y}(1-\ell^{-s})^{-1}\)。对 \(\sigma\le s\le1\)，

\[
 -\frac{d}{ds}\log Z_y(s)
 =\sum_{\ell\le y}\frac{\log\ell}{\ell^s-1}
 \ll\sum_{\ell\le y}\frac{\log\ell}{\ell}
 \ll L,
\]

因为 \(\ell^{1-s}\le e\) 且 \(1-\ell^{-s}\ge1-2^{-1/2}\)。用 \(Z_y(1)\ll L\)，在长度 \(1/L\) 的区间积分可得 \(Z_y(\sigma)\ll L\)，进而 \(-Z_y'(\sigma)\ll L^2\)。Rankin 因而给出
~~~~

[原文 PDF 第 9 页 L51–66（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=9)。用 Legendre 阶乘赋值和 y!≤yʸ 得 ∑_{p≤y} log p/p≤2log y。用有限除数和、剥去一个素因子后的单射和对数矩控制，代替 Euler 乘积微分。ε=1/(2L)，对任意有限子集不漏素数幂。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 9 页 L51–66 原文摘录</summary>

~~~~text
51 | 令 ε = 1/ log y、σ = 1 − ε，并取 y 大到 σ ≥ 1/2。 对 finite Euler product Zy (s) = ℓ≤y (1 −
52 | ℓ−s )−1 ，有
53 |                   d             X log ℓ
54 |                 − log Zy (s) =
55 |  log y (1 − 1/ log y ≤ s ≤ 1).
56 |                   ds                 ℓs − 1
57 |                                 ℓ≤y
58 |                                                                             P
59 | 这个估计的常数是 absolute：ℓ1−s ≤ e， (1 − ℓ−s )−1 ≤ (1 − 2−1/2 )−1 ，再用 ℓ≤y log ℓ/ℓ
60 |
61 | log y。 积分长度为 1/ log y，配合 Mertens product bound，得到
62 |                                             X
63 |                      Zy (σ)
64 |  log y,            log(2t)t−σ
65 |  (log y)2 .
66 |                                               P + (t)≤y
~~~~

</details>

实例见 `AC.Small.order257`、`AC.Small.far257`、`AC.Small.tilt45`。

## F8 · `AC.Tail.mass_bound`

[`A303656lean/Rankin.lean` L15](A303656lean/Rankin.lean#L15)

```lean
theorem mass_bound {N y : ℕ} (hy : 1 < y) (hL : 1 ≤ log y)
    (hs : ∀ p ∈ N.primeFactors, p ≤ y) :
    mass (log y) N ≤ 114 * exp 28 * log y
```

```text
@AC.Tail.mass_bound : ∀ {N y : ℕ},
  1 < y →
    1 ≤ Real.log ↑y → (∀ p ∈ N.primeFactors, p ≤ y) → AC.Tail.mass (Real.log ↑y) N ≤ 114 * Real.exp 28 * Real.log ↑y
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L144–154](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L144-L154)

~~~~text
取 \(\varepsilon=1/L,\sigma=1-\varepsilon\ge1/2\)，并令
\(Z_y(s)=\prod_{\ell\le y}(1-\ell^{-s})^{-1}\)。对 \(\sigma\le s\le1\)，

\[
 -\frac{d}{ds}\log Z_y(s)
 =\sum_{\ell\le y}\frac{\log\ell}{\ell^s-1}
 \ll\sum_{\ell\le y}\frac{\log\ell}{\ell}
 \ll L,
\]

因为 \(\ell^{1-s}\le e\) 且 \(1-\ell^{-s}\ge1-2^{-1/2}\)。用 \(Z_y(1)\ll L\)，在长度 \(1/L\) 的区间积分可得 \(Z_y(\sigma)\ll L\)，进而 \(-Z_y'(\sigma)\ll L^2\)。Rankin 因而给出
~~~~

[原文 PDF 第 9 页 L51–66（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=9)。用 Legendre 阶乘赋值和 y!≤yʸ 得 ∑_{p≤y} log p/p≤2log y。用有限除数和、剥去一个素因子后的单射和对数矩控制，代替 Euler 乘积微分。ε=1/(2L)，对任意有限子集不漏素数幂。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 9 页 L51–66 原文摘录</summary>

~~~~text
51 | 令 ε = 1/ log y、σ = 1 − ε，并取 y 大到 σ ≥ 1/2。 对 finite Euler product Zy (s) = ℓ≤y (1 −
52 | ℓ−s )−1 ，有
53 |                   d             X log ℓ
54 |                 − log Zy (s) =
55 |  log y (1 − 1/ log y ≤ s ≤ 1).
56 |                   ds                 ℓs − 1
57 |                                 ℓ≤y
58 |                                                                             P
59 | 这个估计的常数是 absolute：ℓ1−s ≤ e， (1 − ℓ−s )−1 ≤ (1 − 2−1/2 )−1 ，再用 ℓ≤y log ℓ/ℓ
60 |
61 | log y。 积分长度为 1/ log y，配合 Mertens product bound，得到
62 |                                             X
63 |                      Zy (σ)
64 |  log y,            log(2t)t−σ
65 |  (log y)2 .
66 |                                               P + (t)≤y
~~~~

</details>

实例见 `AC.Small.order257`、`AC.Small.far257`、`AC.Small.tilt45`。

## F8 · `AC.Tail.smooth_rankin`

[`A303656lean/Rankin.lean` L68](A303656lean/Rankin.lean#L68)

```lean
theorem smooth_rankin {y : ℕ} (hy : 1 < y) (hL : 1 ≤ log y) (s : Finset ℕ)
    (hs : ∀ d ∈ s, exp (4*log y*log (log y)) < d ∧ ∀ p ∈ d.primeFactors, p ≤ y) :
    ∑ d ∈ s, (4 + log d)/d ≤ 3648 * exp 28
```

```text
@AC.Tail.smooth_rankin : ∀ {y : ℕ},
  1 < y →
    1 ≤ Real.log ↑y →
      ∀ (s : Finset ℕ),
        (∀ d ∈ s, Real.exp (4 * Real.log ↑y * Real.log (Real.log ↑y)) < ↑d ∧ ∀ p ∈ d.primeFactors, p ≤ y) →
          ∑ d ∈ s, (4 + Real.log ↑d) / ↑d ≤ 3648 * Real.exp 28
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L138–163](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L138-L163)

~~~~text
其余使用 (E)，归结为

\[
 \sum_{\substack{t>\sqrt{X_0}\\P^+(t)\le y}}\frac{\log(2t)}t.
\]

取 \(\varepsilon=1/L,\sigma=1-\varepsilon\ge1/2\)，并令
\(Z_y(s)=\prod_{\ell\le y}(1-\ell^{-s})^{-1}\)。对 \(\sigma\le s\le1\)，

\[
 -\frac{d}{ds}\log Z_y(s)
 =\sum_{\ell\le y}\frac{\log\ell}{\ell^s-1}
 \ll\sum_{\ell\le y}\frac{\log\ell}{\ell}
 \ll L,
\]

因为 \(\ell^{1-s}\le e\) 且 \(1-\ell^{-s}\ge1-2^{-1/2}\)。用 \(Z_y(1)\ll L\)，在长度 \(1/L\) 的区间积分可得 \(Z_y(\sigma)\ll L\)，进而 \(-Z_y'(\sigma)\ll L^2\)。Rankin 因而给出

\[
 \sum_{\substack{t>\sqrt{X_0}\\P^+(t)\le y}}\frac{\log(2t)}t
 \le X_0^{-\varepsilon/2}
 \sum_{P^+(t)\le y}\frac{\log(2t)}{t^\sigma}
 \ll L^{-4}L^2=L^{-2}.
\]

这证明 (H) 对大 \(y\) 一致成立。Bounded \(y\) 只有有限多个 smooth-prime sets；各自有限 Euler product 在 \(s=1\) 的值和 derivative 均有限，再用 (E) 即可统一吸收。没有把 finite-range PS estimate 直接延伸至全部 \(p\)。
~~~~

[原文 PDF 第 9 页 L44–78（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=9)。有限阶集合嵌入其乘积的除数集，保留所有重数。t>exp(4L log L) 时 exp(log t/(2L))≥L²。取原文一半的指数，只得到常数量级，仍得统一常数 3648 exp(28)。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 9 页 L44–78 原文摘录</summary>

~~~~text
44 | 第四步：p > X0 且 order 很大。 利用 (10)，剩余部分至多
45 |                               X log(2t)
46 |                           Cb            .
47 |                                √   t
48 |                                               t> X0
49 |                                              P + (t)≤y
50 |                                                                               Q
51 | 令 ε = 1/ log y、σ = 1 − ε，并取 y 大到 σ ≥ 1/2。 对 finite Euler product Zy (s) = ℓ≤y (1 −
52 | ℓ−s )−1 ，有
53 |                   d             X log ℓ
54 |                 − log Zy (s) =
55 |  log y (1 − 1/ log y ≤ s ≤ 1).
56 |                   ds                 ℓs − 1
57 |                                 ℓ≤y
58 |                                                                             P
59 | 这个估计的常数是 absolute：ℓ1−s ≤ e， (1 − ℓ−s )−1 ≤ (1 − 2−1/2 )−1 ，再用 ℓ≤y log ℓ/ℓ
60 |
61 | log y。 积分长度为 1/ log y，配合 Mertens product bound，得到
62 |                                             X
63 |                      Zy (σ)
64 |  log y,            log(2t)t−σ
65 |  (log y)2 .
66 |                                               P + (t)≤y
67 |
68 | Rankin 因而给
69 |                      X        log(2t)    −ε/2
70 |                                       ≤ X0    O((log y)2 ) = O((log y)−2 ).
71 |                         √        t
72 |                      t> X0
73 |                       +
74 |                     P (t)≤y
75 |
76 | 四部分均 uniform in y。对剩余的 bounded y，允许的 smooth‑prime 集合只有有限种； 每种
77 | 集合的 (10) 和由 finite Euler product 及其导数收敛，取有限个常数最大值即可。 这完成全部
78 | y ≥ 2 的证明。                                                  □
~~~~

</details>

实例见 `AC.Small.far257`、`AC.Small.far5`。

## F8 · `AC.Tail.far_high`

[`A303656lean/LemmaEight.lean` L18](A303656lean/LemmaEight.lean#L18)

```lean
theorem far_high {n : ℕ} (hL : 1 ≤ log (↑(n+5:ℕ))) (s : Finset ℕ)
    (hs : ∀ p ∈ s, goodPrime n p ∧
      exp (4*log (↑(n+5:ℕ))*log (log (↑(n+5:ℕ)))) < axis p 5) :
    ∑ p ∈ s, 1/(p:ℝ) ≤ 3648 * exp 28
```

```text
@AC.Tail.far_high : ∀ {n : ℕ},
  1 ≤ Real.log ↑(n + 5) →
    ∀ (s : Finset ℕ),
      (∀ p ∈ s,
          AC.Tail.goodPrime n p ∧
            Real.exp (4 * Real.log ↑(n + 5) * Real.log (Real.log ↑(n + 5))) < ↑(AC.Local.axis p 5)) →
        ∑ p ∈ s, 1 / ↑p ≤ 3648 * Real.exp 28
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L138–163](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L138-L163)

~~~~text
其余使用 (E)，归结为

\[
 \sum_{\substack{t>\sqrt{X_0}\\P^+(t)\le y}}\frac{\log(2t)}t.
\]

取 \(\varepsilon=1/L,\sigma=1-\varepsilon\ge1/2\)，并令
\(Z_y(s)=\prod_{\ell\le y}(1-\ell^{-s})^{-1}\)。对 \(\sigma\le s\le1\)，

\[
 -\frac{d}{ds}\log Z_y(s)
 =\sum_{\ell\le y}\frac{\log\ell}{\ell^s-1}
 \ll\sum_{\ell\le y}\frac{\log\ell}{\ell}
 \ll L,
\]

因为 \(\ell^{1-s}\le e\) 且 \(1-\ell^{-s}\ge1-2^{-1/2}\)。用 \(Z_y(1)\ll L\)，在长度 \(1/L\) 的区间积分可得 \(Z_y(\sigma)\ll L\)，进而 \(-Z_y'(\sigma)\ll L^2\)。Rankin 因而给出

\[
 \sum_{\substack{t>\sqrt{X_0}\\P^+(t)\le y}}\frac{\log(2t)}t
 \le X_0^{-\varepsilon/2}
 \sum_{P^+(t)\le y}\frac{\log(2t)}{t^\sigma}
 \ll L^{-4}L^2=L^{-2}.
\]

这证明 (H) 对大 \(y\) 一致成立。Bounded \(y\) 只有有限多个 smooth-prime sets；各自有限 Euler product 在 \(s=1\) 的值和 derivative 均有限，再用 (E) 即可统一吸收。没有把 finite-range PS estimate 直接延伸至全部 \(p\)。
~~~~

[原文 PDF 第 9 页 L44–78（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=9)。有限阶集合嵌入其乘积的除数集，保留所有重数。t>exp(4L log L) 时 exp(log t/(2L))≥L²。取原文一半的指数，只得到常数量级，仍得统一常数 3648 exp(28)。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 9 页 L44–78 原文摘录</summary>

~~~~text
44 | 第四步：p > X0 且 order 很大。 利用 (10)，剩余部分至多
45 |                               X log(2t)
46 |                           Cb            .
47 |                                √   t
48 |                                               t> X0
49 |                                              P + (t)≤y
50 |                                                                               Q
51 | 令 ε = 1/ log y、σ = 1 − ε，并取 y 大到 σ ≥ 1/2。 对 finite Euler product Zy (s) = ℓ≤y (1 −
52 | ℓ−s )−1 ，有
53 |                   d             X log ℓ
54 |                 − log Zy (s) =
55 |  log y (1 − 1/ log y ≤ s ≤ 1).
56 |                   ds                 ℓs − 1
57 |                                 ℓ≤y
58 |                                                                             P
59 | 这个估计的常数是 absolute：ℓ1−s ≤ e， (1 − ℓ−s )−1 ≤ (1 − 2−1/2 )−1 ，再用 ℓ≤y log ℓ/ℓ
60 |
61 | log y。 积分长度为 1/ log y，配合 Mertens product bound，得到
62 |                                             X
63 |                      Zy (σ)
64 |  log y,            log(2t)t−σ
65 |  (log y)2 .
66 |                                               P + (t)≤y
67 |
68 | Rankin 因而给
69 |                      X        log(2t)    −ε/2
70 |                                       ≤ X0    O((log y)2 ) = O((log y)−2 ).
71 |                         √        t
72 |                      t> X0
73 |                       +
74 |                     P (t)≤y
75 |
76 | 四部分均 uniform in y。对剩余的 bounded y，允许的 smooth‑prime 集合只有有限种； 每种
77 | 集合的 (10) 和由 finite Euler product 及其导数收敛，取有限个常数最大值即可。 这完成全部
78 | y ≥ 2 的证明。                                                  □
~~~~

</details>

实例见 `AC.Small.far257`、`AC.Small.far5`。

## F8 · `AC.Tail.primeTail_of_bound`

[`A303656lean/LemmaEight.lean` L70](A303656lean/LemmaEight.lean#L70)

```lean
theorem primeTail_of_bound {A x₀ : ℝ} (ha : 0 < A) (hps : PSBound A x₀) :
    PrimeTail (witnessB A x₀)
```

```text
@AC.Tail.primeTail_of_bound : ∀ {A x₀ : ℝ}, 0 < A → AC.Tail.PSBound A x₀ → AC.Tail.PrimeTail (AC.Tail.witnessB A x₀)
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L78–86](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L78-L86)

~~~~text
## 三、uniform harmonic tail 的完整常数检查

目标为

\[
 M_b(y)=\sum_{\substack{p>y,\ p\nmid b\\P^+(\operatorname{ord}_p b)\le y}}\frac1p\ll_b1
 \qquad(y\ge2).
 \tag{H}
\]
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L102–117](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L102-L117)

~~~~text
### 3.2 PS 的实际合法截断

对充分大的 \(y\)，令 \(L=\log y\) 和

\[
 X_0=y^{8\log\log y}=\exp(8L\log L).
\]

PS 的实际 range 在整个 \(y\le x\le X_0\) 成立，因为

\[
 \log X_0\log\log X_0
 =8L\log L\cdot\log(8L\log L)=o(L^2).
\]

因此 (PS)、\(\pi(x)\ll x/\log x\) 与 partial summation 给出
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L154–163](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L154-L163)

~~~~text
因为 \(\ell^{1-s}\le e\) 且 \(1-\ell^{-s}\ge1-2^{-1/2}\)。用 \(Z_y(1)\ll L\)，在长度 \(1/L\) 的区间积分可得 \(Z_y(\sigma)\ll L\)，进而 \(-Z_y'(\sigma)\ll L^2\)。Rankin 因而给出

\[
 \sum_{\substack{t>\sqrt{X_0}\\P^+(t)\le y}}\frac{\log(2t)}t
 \le X_0^{-\varepsilon/2}
 \sum_{P^+(t)\le y}\frac{\log(2t)}{t^\sigma}
 \ll L^{-4}L^2=L^{-2}.
\]

这证明 (H) 对大 \(y\) 一致成立。Bounded \(y\) 只有有限多个 smooth-prime sets；各自有限 Euler product 在 \(s=1\) 的值和 derivative 均有限，再用 (E) 即可统一吸收。没有把 finite-range PS estimate 直接延伸至全部 \(p\)。
~~~~

[原文 PDF 第 8 页 L56–66（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8)。对底数 5 和整数 y=n+5 证明所有有限子和统一有界。B 由 witnessB 给出。小 y 升至统一锚点，漏出的前缀以全部整数的调和和支付，覆盖了 PS 的未知起点 x₀。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 8 页 L56–66 原文摘录</summary>

~~~~text
56 | PROVED. 引理 8：smooth‑order primes 的 harmonic tail 一致有界
57 |
58 | 对固定 b ≥ 2，存在 Kb < ∞，使所有 y ≥ 2 满足
59 |                                                           X           1
60 |                                         Mb (y) :=                       ≤ Kb .                                      (9)
61 |                                                                       p
62 |                                                         p>y, p-b
63 |                                                      P + (ordp b)≤y
64 |
65 |
66 | 约定 P + (1) = 1。
~~~~

</details>

实例见 `AC.Small.small_B`、`AC.Small.ps_seven`、`AC.Small.far31`、`AC.Small.far257`、`AC.Small.far5`。

## F8 · `AC.Tail.primeTail_of_PS02`

[`A303656lean/LemmaEight.lean` L92](A303656lean/LemmaEight.lean#L92)

```lean
theorem primeTail_of_PS02 (h : PS02) : ∃ B, PrimeTail B
```

```text
AC.Tail.primeTail_of_PS02 : AC.Tail.PS02 → ∃ B, AC.Tail.PrimeTail B
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L78–86](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L78-L86)

~~~~text
## 三、uniform harmonic tail 的完整常数检查

目标为

\[
 M_b(y)=\sum_{\substack{p>y,\ p\nmid b\\P^+(\operatorname{ord}_p b)\le y}}\frac1p\ll_b1
 \qquad(y\ge2).
 \tag{H}
\]
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L102–117](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L102-L117)

~~~~text
### 3.2 PS 的实际合法截断

对充分大的 \(y\)，令 \(L=\log y\) 和

\[
 X_0=y^{8\log\log y}=\exp(8L\log L).
\]

PS 的实际 range 在整个 \(y\le x\le X_0\) 成立，因为

\[
 \log X_0\log\log X_0
 =8L\log L\cdot\log(8L\log L)=o(L^2).
\]

因此 (PS)、\(\pi(x)\ll x/\log x\) 与 partial summation 给出
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L154–163](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L154-L163)

~~~~text
因为 \(\ell^{1-s}\le e\) 且 \(1-\ell^{-s}\ge1-2^{-1/2}\)。用 \(Z_y(1)\ll L\)，在长度 \(1/L\) 的区间积分可得 \(Z_y(\sigma)\ll L\)，进而 \(-Z_y'(\sigma)\ll L^2\)。Rankin 因而给出

\[
 \sum_{\substack{t>\sqrt{X_0}\\P^+(t)\le y}}\frac{\log(2t)}t
 \le X_0^{-\varepsilon/2}
 \sum_{P^+(t)\le y}\frac{\log(2t)}{t^\sigma}
 \ll L^{-4}L^2=L^{-2}.
\]

这证明 (H) 对大 \(y\) 一致成立。Bounded \(y\) 只有有限多个 smooth-prime sets；各自有限 Euler product 在 \(s=1\) 的值和 derivative 均有限，再用 (E) 即可统一吸收。没有把 finite-range PS estimate 直接延伸至全部 \(p\)。
~~~~

[原文 PDF 第 8 页 L56–66（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=8)。对底数 5 和整数 y=n+5 证明所有有限子和统一有界。B 由 witnessB 给出。小 y 升至统一锚点，漏出的前缀以全部整数的调和和支付，覆盖了 PS 的未知起点 x₀。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 8 页 L56–66 原文摘录</summary>

~~~~text
56 | PROVED. 引理 8：smooth‑order primes 的 harmonic tail 一致有界
57 |
58 | 对固定 b ≥ 2，存在 Kb < ∞，使所有 y ≥ 2 满足
59 |                                                           X           1
60 |                                         Mb (y) :=                       ≤ Kb .                                      (9)
61 |                                                                       p
62 |                                                         p>y, p-b
63 |                                                      P + (ordp b)≤y
64 |
65 |
66 | 约定 P + (1) = 1。
~~~~

</details>

实例见 `AC.Small.small_B`、`AC.Small.ps_seven`、`AC.Small.far31`、`AC.Small.far257`、`AC.Small.far5`。

## F8 · `AC.Tail.A2_of_PS02`

[`A303656lean/LemmaEight.lean` L96](A303656lean/LemmaEight.lean#L96)

```lean
theorem A2_of_PS02 (h : PS02) : A2
```

```text
AC.Tail.A2_of_PS02 : AC.Tail.PS02 → AC.Limit.A2
```

[`analysis/wave3/R2/card.md` L9–10](../../../analysis/wave3/R2/card.md#L9-L10)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
| **Smooth-order input** | **FIXABLE.** Pomerance–Shparlinski’s Theorem 3 has lower endpoint \(\exp\sqrt{\log x\,\log\log x}\). Printed p. 344 gives base 2 and p. 346 supplies the fixed-base extension. A2’s narrower working range suffices. The frozen correction also repairs the supporting shell endpoint and treats bounded \(u\) separately. [Published theorem](https://math.dartmouth.edu/~carlp/PDF/paper128.pdf#page=7) · [Frozen correction](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L54) |
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L7–27](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L27)

~~~~text
Primary source 为 Carl Pomerance–Igor E. Shparlinski, *Smooth Orders and Cryptographic Applications*, ANTS-V, LNCS 2369 (2002), 338–348：<https://math.dartmouth.edu/~carlp/PDF/paper128.pdf>。Theorem 3 在 printed p. 344；fixed integer base 扩展在 printed p. 346。原 PDF 已重读，并已用页面截图核对根号跨度。

## 一、可替换原引用的最小段落

固定整数 \(b\ge2\)，令

\[
 L_b(x,y)=\#\{p\le x:p\nmid b,\ P^+(\operatorname{ord}_p b)\le y\},
 \qquad u=\frac{\log x}{\log y}.
\]

Pomerance–Shparlinski Theorem 3（原文先写 \(b=2\)，printed p. 346 明确允许 fixed integer base）给出

\[
 L_b(x,y)\ll_b \frac{u\rho(u/2)}{\log(2u)}\pi(x),
 \qquad \exp\!\sqrt{\log x\,\log\log x}\le y\le x.
 \tag{PS}
\]

这里根号覆盖整个 \(\log x\,\log\log x\)。若本文仅在较窄的
\(y\ge\exp(\sqrt{\log x}\,\log\log x)\) 范围使用它，则这个使用仍然有效，但必须称为原定理的 corollary，不能把较窄范围误写成原文范围。所有 \(\ll_b\) 常数只依赖固定的 \(b\)。
~~~~

[原文 PDF 第 12 页 L36–49（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12) 与 [原文 PDF 第 13 页 L31–42（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。在 PS02 条件下调用原有底数 5 的引理 8 接口。零集等式为 Haar 几乎处处等式，两方向都保留原 LP 的全称量词。未给出 LP 的无条件证明。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L36–49 原文摘录</summary>

~~~~text
36 | PROVED. 定理 12：没有 finite‑prime 层看不见的正测零集
37 |
38 |                                          [
39 |                        {F = 0} =             {F≤P = 0}        mod H‑null.                  (19)
40 |                                      P ≥5
41 |
42 |                            T
43 | 证明。 置 A = {F > 0}、B =          P ≥5 {F≤P > 0}。 非负性给 A ⊂ B modulo null sets。定理 11
44 | 给
45 |                                EH [1A | FP ] ≥ C0−1 1{F≤P >0} .
46 | 这里只需整数 P ≥ 5，所以所有 exceptional null sets 的并仍为 null。 FP 增大生成 G 的全部
47 | Borel sigma‑field，Lévy upward theorem 给 EH [1A | FP ] → 1A a.e.。 在 B 上，左侧每一步
48 | 至少为 C0−1 ，故其极限不可能为 0。 所以 B ⊂ A modulo null，得证。 此处常数独立于 P 是关
49 | 键；只有每个固定 P 的有限界并不够。                                                        □
~~~~

</details>

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L31–42 原文摘录</summary>

~~~~text
31 | PROVED. 主定理 A 的完成
32 |
33 | 对 P = {p : p ≤ P }，命题 13 把定理 12 的每个零集变成 finite quotient zero‑cylinders。反
34 | 向，若 Fq (a) = 0，取 P 含 q 的所有 prime factors，则 非负 continuous function F≤P 在该
35 | cylinder 上的积分为 0，故在其中处处为 0。 因此
36 |                       [             [
37 |                          {F≤P = 0} = {Fq (x mod q) = 0}.
38 |                            P               q
39 |
40 | 每个右侧 cylinder 是 open 且 ρ‑null，所以在 supp ρ 之外。 反过来，support 外的点有一个
41 | ρ‑null finite cylinder 邻域，故属于右侧。 配合 (19) 得 (1)。 最后，G \ K open；非空 open set
42 | 的 Haar measure 严格正， 所以 H(G \ K) = 0 当且仅当 K = G，得到 (2)。                 □
~~~~

</details>

实例见 `AC.Small.ps_seven`、`AC.Small.small_B`、`AC.Small.frozen147`、`AC.Small.profinite120`。

## F8 · `AC.Tail.POS_iff_LP_of_PS02`

[`A303656lean/LemmaEight.lean` L100](A303656lean/LemmaEight.lean#L100)

```lean
theorem POS_iff_LP_of_PS02 (h : PS02) : POS ↔ LP
```

```text
AC.Tail.POS_iff_LP_of_PS02 : AC.Tail.PS02 → (AC.Limit.POS ↔ AC.Local.LP)
```

[`analysis/wave3/R2/card.md` L9–10](../../../analysis/wave3/R2/card.md#L9-L10)

~~~~text
| **A2 zero set and POS iff LP** | **VERIFIED.** Let \(H\) be Haar probability on \(\widehat{\mathbb Z}\), \(\rho=FH\) the eventual output law, \(K=\operatorname{supp}\rho\), and \(F_q(r)=q\rho(r+q\widehat{\mathbb Z})\). Then \(\bigcup_q\{F_q=0\}=K^c\) **pointwise**, while \(\{F=0\}=K^c\) **\(H\)-almost everywhere**. Hence \(H(F=0)=0\iff K=\widehat{\mathbb Z}\iff\forall q\ge1\,\forall r\bmod q,\ F_q(r)>0\). The relative conditional second moment detects a.e. zeros on finitely many **complete prime coordinates**. Proposition 13 supplies the separate finite-precision step by proving local constancy of each such marginal. [A2, Theorems 10–12 and Proposition 13](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=11) |
| **Smooth-order input** | **FIXABLE.** Pomerance–Shparlinski’s Theorem 3 has lower endpoint \(\exp\sqrt{\log x\,\log\log x}\). Printed p. 344 gives base 2 and p. 346 supplies the fixed-base extension. A2’s narrower working range suffices. The frozen correction also repairs the supporting shell endpoint and treats bounded \(u\) separately. [Published theorem](https://math.dartmouth.edu/~carlp/PDF/paper128.pdf#page=7) · [Frozen correction](https://github.com/Samsen879/a303656/blob/21ca85cc4eb2058ea165ceedabeb60425532a54d/analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L54) |
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md` L7–27](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/a2_agent__ps02_minimal_correction.md#L7-L27)

~~~~text
Primary source 为 Carl Pomerance–Igor E. Shparlinski, *Smooth Orders and Cryptographic Applications*, ANTS-V, LNCS 2369 (2002), 338–348：<https://math.dartmouth.edu/~carlp/PDF/paper128.pdf>。Theorem 3 在 printed p. 344；fixed integer base 扩展在 printed p. 346。原 PDF 已重读，并已用页面截图核对根号跨度。

## 一、可替换原引用的最小段落

固定整数 \(b\ge2\)，令

\[
 L_b(x,y)=\#\{p\le x:p\nmid b,\ P^+(\operatorname{ord}_p b)\le y\},
 \qquad u=\frac{\log x}{\log y}.
\]

Pomerance–Shparlinski Theorem 3（原文先写 \(b=2\)，printed p. 346 明确允许 fixed integer base）给出

\[
 L_b(x,y)\ll_b \frac{u\rho(u/2)}{\log(2u)}\pi(x),
 \qquad \exp\!\sqrt{\log x\,\log\log x}\le y\le x.
 \tag{PS}
\]

这里根号覆盖整个 \(\log x\,\log\log x\)。若本文仅在较窄的
\(y\ge\exp(\sqrt{\log x}\,\log\log x)\) 范围使用它，则这个使用仍然有效，但必须称为原定理的 corollary，不能把较窄范围误写成原文范围。所有 \(\ll_b\) 常数只依赖固定的 \(b\)。
~~~~

[原文 PDF 第 12 页 L36–49（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=12) 与 [原文 PDF 第 13 页 L31–42（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf#page=13)。在 PS02 条件下调用原有底数 5 的引理 8 接口。零集等式为 Haar 几乎处处等式，两方向都保留原 LP 的全称量词。未给出 LP 的无条件证明。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 12 页 L36–49 原文摘录</summary>

~~~~text
36 | PROVED. 定理 12：没有 finite‑prime 层看不见的正测零集
37 |
38 |                                          [
39 |                        {F = 0} =             {F≤P = 0}        mod H‑null.                  (19)
40 |                                      P ≥5
41 |
42 |                            T
43 | 证明。 置 A = {F > 0}、B =          P ≥5 {F≤P > 0}。 非负性给 A ⊂ B modulo null sets。定理 11
44 | 给
45 |                                EH [1A | FP ] ≥ C0−1 1{F≤P >0} .
46 | 这里只需整数 P ≥ 5，所以所有 exceptional null sets 的并仍为 null。 FP 增大生成 G 的全部
47 | Borel sigma‑field，Lévy upward theorem 给 EH [1A | FP ] → 1A a.e.。 在 B 上，左侧每一步
48 | 至少为 C0−1 ，故其极限不可能为 0。 所以 B ⊂ A modulo null，得证。 此处常数独立于 P 是关
49 | 键；只有每个固定 P 的有限界并不够。                                                        □
~~~~

</details>

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_a2_report.pdf 第 13 页 L31–42 原文摘录</summary>

~~~~text
31 | PROVED. 主定理 A 的完成
32 |
33 | 对 P = {p : p ≤ P }，命题 13 把定理 12 的每个零集变成 finite quotient zero‑cylinders。反
34 | 向，若 Fq (a) = 0，取 P 含 q 的所有 prime factors，则 非负 continuous function F≤P 在该
35 | cylinder 上的积分为 0，故在其中处处为 0。 因此
36 |                       [             [
37 |                          {F≤P = 0} = {Fq (x mod q) = 0}.
38 |                            P               q
39 |
40 | 每个右侧 cylinder 是 open 且 ρ‑null，所以在 supp ρ 之外。 反过来，support 外的点有一个
41 | ρ‑null finite cylinder 邻域，故属于右侧。 配合 (19) 得 (1)。 最后，G \ K open；非空 open set
42 | 的 Haar measure 严格正， 所以 H(G \ K) = 0 当且仅当 K = G，得到 (2)。                 □
~~~~

</details>

实例见 `AC.Small.ps_seven`、`AC.Small.small_B`、`AC.Small.frozen147`、`AC.Small.profinite120`。

## F8 · `AC.Disk.tiles_volume`

[`A303656lean/Tiles.lean` L130](A303656lean/Tiles.lean#L130)

```lean
theorem tiles_volume (q : ℕ+) (a : Residues q) (Y : ℕ) :
    volume (tiles q a Y) = ((coset q a Y).card:ℝ≥0∞)*q.val^2
```

```text
AC.Disk.tiles_volume : ∀ (q : ℕ+) (a : AC.Disk.Residues q) (Y : ℕ),
  MeasureTheory.volume (AC.Disk.tiles q a Y) = ↑(AC.Disk.coset q a Y).card * ↑↑q ^ 2
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L28–28](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L28-L28)

~~~~text
6. β_q first moments 由 fixed-q lattice count 给出，无需 primes-in-progressions theorem。Martingale norm C 与 integer second moment C 相同，混合矩因此产生 exact variance identity。
~~~~

[原文 PDF 第 18 页 L47–57（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18)。按每个坐标的模 q 剩余类铺半开正方形。用 Complex.volume_preserving_equiv_real_prod 和圆盘面积，内球半径 max(0,√Y−2q)，外闭球半径 √Y+2q。对每个 Y≤2X，将格点数乘 q² 后的绝对误差 ≤π(4q√(2X)+4q²)。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L47–57 原文摘录</summary>

~~~~text
47 | Step 4: progression first moment. 对 fixed q、a mod q、Y ≥ 0，
48 |                           X                    πY              √
49 |                                   r2 (m) =        βq (a) + Oq ( Y + 1).                          (19)
50 |                                                 q
51 |                         0≤m≤Y
52 |                         m≡a (q)
53 |
54 | 证明是把 disk 内的 lattice points 按 (u, v) mod q 分组。每个 coset 的 count 为 area/q 2 加
55 |     √
56 | Oq ( Y + 1)；allowed cosets 的数目为 qβq (a)。该 estimate 不需要任何 prime‑distribution
57 | input。
~~~~

</details>

实例见 `AC.Small.disk9`。

## F8 · `AC.Disk.coset_error`

[`A303656lean/DiskCount.lean` L36](A303656lean/DiskCount.lean#L36)

```lean
theorem coset_error (a : Residues q) (hy : Y ≤ 2*X) :
    |((coset q a Y).card:ℝ)*q.val^2 - π*Y| ≤ err q X
```

```text
@AC.Disk.coset_error : ∀ {q : ℕ+} {X Y : ℕ} (a : AC.Disk.Residues q),
  Y ≤ 2 * X → |↑(AC.Disk.coset q a Y).card * ↑↑q ^ 2 - Real.pi * ↑Y| ≤ AC.Disk.err q X
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L28–28](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L28-L28)

~~~~text
6. β_q first moments 由 fixed-q lattice count 给出，无需 primes-in-progressions theorem。Martingale norm C 与 integer second moment C 相同，混合矩因此产生 exact variance identity。
~~~~

[原文 PDF 第 18 页 L47–57（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18)。按每个坐标的模 q 剩余类铺半开正方形。用 Complex.volume_preserving_equiv_real_prod 和圆盘面积，内球半径 max(0,√Y−2q)，外闭球半径 √Y+2q。对每个 Y≤2X，将格点数乘 q² 后的绝对误差 ≤π(4q√(2X)+4q²)。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L47–57 原文摘录</summary>

~~~~text
47 | Step 4: progression first moment. 对 fixed q、a mod q、Y ≥ 0，
48 |                           X                    πY              √
49 |                                   r2 (m) =        βq (a) + Oq ( Y + 1).                          (19)
50 |                                                 q
51 |                         0≤m≤Y
52 |                         m≡a (q)
53 |
54 | 证明是把 disk 内的 lattice points 按 (u, v) mod q 分组。每个 coset 的 count 为 area/q 2 加
55 |     √
56 | Oq ( Y + 1)；allowed cosets 的数目为 qβq (a)。该 estimate 不需要任何 prime‑distribution
57 | input。
~~~~

</details>

实例见 `AC.Small.disk9`。

## F8 · `AC.Disk.prefix_cosets`

[`A303656lean/DiskCount.lean` L66](A303656lean/DiskCount.lean#L66)

```lean
theorem prefix_cosets (q : ℕ+) (b : ZMod q.val) (Y : ℕ) :
    countTo q b Y = ∑ a ∈ sol q b, ((coset q a Y).card:ℝ)
```

```text
AC.Disk.prefix_cosets : ∀ (q : ℕ+) (b : ZMod ↑q) (Y : ℕ),
  AC.Disk.countTo q b Y = ∑ a ∈ AC.Disk.sol q b, ↑(AC.Disk.coset q a Y).card
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L28–28](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L28-L28)

~~~~text
6. β_q first moments 由 fixed-q lattice count 给出，无需 primes-in-progressions theorem。Martingale norm C 与 integer second moment C 相同，混合矩因此产生 exact variance identity。
~~~~

[原文 PDF 第 18 页 L45–57（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18)。等式 (19) 的带常数版。先按 m 分组再按两个坐标分组，允许的格点类数严格等于 qβ_q(a)。整数 Y≥0，包含 m=0，误差与剩余类无关。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L45–57 原文摘录</summary>

~~~~text
45 | 4.3   Mixed moments：fixed‑modulus lattice count
46 |
47 | Step 4: progression first moment. 对 fixed q、a mod q、Y ≥ 0，
48 |                           X                    πY              √
49 |                                   r2 (m) =        βq (a) + Oq ( Y + 1).                          (19)
50 |                                                 q
51 |                         0≤m≤Y
52 |                         m≡a (q)
53 |
54 | 证明是把 disk 内的 lattice points 按 (u, v) mod q 分组。每个 coset 的 count 为 area/q 2 加
55 |     √
56 | Oq ( Y + 1)；allowed cosets 的数目为 qβq (a)。该 estimate 不需要任何 prime‑distribution
57 | input。
~~~~

</details>

实例见 `AC.Small.disk9`。

## F8 · `AC.Disk.prefix_bound`

[`A303656lean/DiskCount.lean` L99](A303656lean/DiskCount.lean#L99)

```lean
theorem prefix_bound (q : ℕ+) (b : ZMod q.val) (hy : Y ≤ 2*X) :
    |countTo q b Y - Y * (π * beta b / q.val)| ≤ err q X
```

```text
@AC.Disk.prefix_bound : ∀ {X Y : ℕ} (q : ℕ+) (b : ZMod ↑q),
  Y ≤ 2 * X → |AC.Disk.countTo q b Y - ↑Y * (Real.pi * AC.Local.beta b / ↑↑q)| ≤ AC.Disk.err q X
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L28–28](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L28-L28)

~~~~text
6. β_q first moments 由 fixed-q lattice count 给出，无需 primes-in-progressions theorem。Martingale norm C 与 integer second moment C 相同，混合矩因此产生 exact variance identity。
~~~~

[原文 PDF 第 18 页 L45–57（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18)。等式 (19) 的带常数版。先按 m 分组再按两个坐标分组，允许的格点类数严格等于 qβ_q(a)。整数 Y≥0，包含 m=0，误差与剩余类无关。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L45–57 原文摘录</summary>

~~~~text
45 | 4.3   Mixed moments：fixed‑modulus lattice count
46 |
47 | Step 4: progression first moment. 对 fixed q、a mod q、Y ≥ 0，
48 |                           X                    πY              √
49 |                                   r2 (m) =        βq (a) + Oq ( Y + 1).                          (19)
50 |                                                 q
51 |                         0≤m≤Y
52 |                         m≡a (q)
53 |
54 | 证明是把 disk 内的 lattice points 按 (u, v) mod q 分组。每个 coset 的 count 为 area/q 2 加
55 |     √
56 | Oq ( Y + 1)；allowed cosets 的数目为 qβq (a)。该 estimate 不需要任何 prime‑distribution
57 | input。
~~~~

</details>

实例见 `AC.Small.disk9`。

## F8 · `AC.Window.domain_bounds`

[`A303656lean/Rectangles.lean` L96](A303656lean/Rectangles.lean#L96)

```lean
theorem domain_bounds {n X : ℕ} (hn : n ∈ Icc X (2*X)) :
    box X ⊆ domain n ∧ domain n ⊆ frame X
```

```text
@AC.Window.domain_bounds : ∀ {n X : ℕ},
  n ∈ Finset.Icc X (2 * X) → AC.Window.box X ⊆ AC.Limit.domain n ∧ AC.Limit.domain n ⊆ AC.Window.frame X
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L29–29](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L29-L29)

~~~~text
7. Curved domain 与 full D(n) 只有 O(log X) 条额外指数对。每条 shifted r2 的 normalized L² norm O(sqrt(log X))，除以 M≈log²X，Minkowski 给出 O((log X)^−1/2)。这实际控制了weight，不只比较unweighted symmetric difference。
~~~~

[原文 PDF 第 19 页 L23–37（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19) 与 [原文 PDF 第 19 页 L40–59（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。内矩形的两边分别选为 max(0,⌊log_b(2X)⌋−2)，b=3、5。外矩形各延长 3，所有 n∈[X,2X] 的 domain 夹在其间。内层平移 2s≤X。外层点数至多 9(L₅+3)，内层至少 L₅²。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L23–37 原文摘录</summary>

~~~~text
23 | 4.4   Curved domain 与完整 domain 的 weighted transfer
24 |
25 | Step 5: weighted domain transfer. 写 h = |HX |、b = h − NX = O(log X)，ge (n) = r2 (n −
26 | s(e))。由 diagonal bound，每个 s(e) ≤ 2X 都满足
27 |                                            q
28 |                                  kge k2,X
29 |  log X.
30 |
31 | 因此 Minkowski 给出
32 |                                       b
33 |                    kZX − ZB,X k2,X ≤ 2 max kge k2,X
34 |  (log X)−1/2 → 0.
35 |                                       h e
36 | Rectangle norms 已有界，所以 second moments 和 mixed moments 一并转移，证明 The‑
37 | orem A。仅说 symmetric difference 占比趋零是不充分的；这里已经实际控制 weights。
~~~~

</details>

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L40–59 原文摘录</summary>

~~~~text
40 | Theorem A+ ：single full‑domain sequence. [PROVED]
41 | 定义
42 |                                  1         X
43 |                      W (n) =                         r2 (n − 3c − 5d ),       n > 1.                 (20)
44 |                                |D(n)|
45 |                                         (c,d)∈D(n)
46 |
47 | 则 W (n) = 0 ⇐⇒ R(n) = 0，且一致于 n ∈ IX 的 domain‑size comparison 与 Minkowski
48 | 给出
49 |                         kW − ZX k2,X
50 |  (log X)−1/2 .                (21)
51 |
52 | 具体地，令 B = |D(2X) \ HX |，由 nonnegativity，
53 |
54 |                                           B               1               X
55 |                    |W (n) − ZX (n)| ≤          ZX (n) +                         ge (n).
56 |                                          |HX |          |HX |
57 |                                                                   e∈D(2X)\HX
58 |                                         p
59 | 第一项的 L2 norm 为 O(1/ log X)；第二项为 O(1/     log X)。因此(12)、(13) 对 W 同样成立。
~~~~

</details>

实例见 `AC.Small.rect125`。

## F8 · `AC.Window.strip_ratio`

[`A303656lean/Rectangles.lean` L116](A303656lean/Rectangles.lean#L116)

```lean
theorem strip_ratio :
    Tendsto (fun X => ((strip X).card:ℝ)/(box X).card) atTop (𝓝 0)
```

```text
AC.Window.strip_ratio : Filter.Tendsto (fun X => ↑(AC.Window.strip X).card / ↑(AC.Window.box X).card) Filter.atTop
  (nhds 0)
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L29–29](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L29-L29)

~~~~text
7. Curved domain 与 full D(n) 只有 O(log X) 条额外指数对。每条 shifted r2 的 normalized L² norm O(sqrt(log X))，除以 M≈log²X，Minkowski 给出 O((log X)^−1/2)。这实际控制了weight，不只比较unweighted symmetric difference。
~~~~

[原文 PDF 第 19 页 L23–37（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19) 与 [原文 PDF 第 19 页 L40–59（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。内矩形的两边分别选为 max(0,⌊log_b(2X)⌋−2)，b=3、5。外矩形各延长 3，所有 n∈[X,2X] 的 domain 夹在其间。内层平移 2s≤X。外层点数至多 9(L₅+3)，内层至少 L₅²。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L23–37 原文摘录</summary>

~~~~text
23 | 4.4   Curved domain 与完整 domain 的 weighted transfer
24 |
25 | Step 5: weighted domain transfer. 写 h = |HX |、b = h − NX = O(log X)，ge (n) = r2 (n −
26 | s(e))。由 diagonal bound，每个 s(e) ≤ 2X 都满足
27 |                                            q
28 |                                  kge k2,X
29 |  log X.
30 |
31 | 因此 Minkowski 给出
32 |                                       b
33 |                    kZX − ZB,X k2,X ≤ 2 max kge k2,X
34 |  (log X)−1/2 → 0.
35 |                                       h e
36 | Rectangle norms 已有界，所以 second moments 和 mixed moments 一并转移，证明 The‑
37 | orem A。仅说 symmetric difference 占比趋零是不充分的；这里已经实际控制 weights。
~~~~

</details>

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L40–59 原文摘录</summary>

~~~~text
40 | Theorem A+ ：single full‑domain sequence. [PROVED]
41 | 定义
42 |                                  1         X
43 |                      W (n) =                         r2 (n − 3c − 5d ),       n > 1.                 (20)
44 |                                |D(n)|
45 |                                         (c,d)∈D(n)
46 |
47 | 则 W (n) = 0 ⇐⇒ R(n) = 0，且一致于 n ∈ IX 的 domain‑size comparison 与 Minkowski
48 | 给出
49 |                         kW − ZX k2,X
50 |  (log X)−1/2 .                (21)
51 |
52 | 具体地，令 B = |D(2X) \ HX |，由 nonnegativity，
53 |
54 |                                           B               1               X
55 |                    |W (n) − ZX (n)| ≤          ZX (n) +                         ge (n).
56 |                                          |HX |          |HX |
57 |                                                                   e∈D(2X)\HX
58 |                                         p
59 | 第一项的 L2 norm 为 O(1/ log X)；第二项为 O(1/     log X)。因此(12)、(13) 对 W 同样成立。
~~~~

</details>

实例见 `AC.Small.rect125`。

## F8 · `AC.Window.short_shift`

[`A303656lean/Rectangles.lean` L89](A303656lean/Rectangles.lean#L89)

```lean
theorem short_shift {t : ℕ × ℕ} {X : ℕ} (ht : t ∈ box X) : 2*shift t ≤ X
```

```text
@AC.Window.short_shift : ∀ {t : ℕ × ℕ} {X : ℕ}, t ∈ AC.Window.box X → 2 * AC.Limit.shift t ≤ X
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L29–29](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L29-L29)

~~~~text
7. Curved domain 与 full D(n) 只有 O(log X) 条额外指数对。每条 shifted r2 的 normalized L² norm O(sqrt(log X))，除以 M≈log²X，Minkowski 给出 O((log X)^−1/2)。这实际控制了weight，不只比较unweighted symmetric difference。
~~~~

[原文 PDF 第 19 页 L23–37（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19) 与 [原文 PDF 第 19 页 L40–59（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。内矩形的两边分别选为 max(0,⌊log_b(2X)⌋−2)，b=3、5。外矩形各延长 3，所有 n∈[X,2X] 的 domain 夹在其间。内层平移 2s≤X。外层点数至多 9(L₅+3)，内层至少 L₅²。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L23–37 原文摘录</summary>

~~~~text
23 | 4.4   Curved domain 与完整 domain 的 weighted transfer
24 |
25 | Step 5: weighted domain transfer. 写 h = |HX |、b = h − NX = O(log X)，ge (n) = r2 (n −
26 | s(e))。由 diagonal bound，每个 s(e) ≤ 2X 都满足
27 |                                            q
28 |                                  kge k2,X
29 |  log X.
30 |
31 | 因此 Minkowski 给出
32 |                                       b
33 |                    kZX − ZB,X k2,X ≤ 2 max kge k2,X
34 |  (log X)−1/2 → 0.
35 |                                       h e
36 | Rectangle norms 已有界，所以 second moments 和 mixed moments 一并转移，证明 The‑
37 | orem A。仅说 symmetric difference 占比趋零是不充分的；这里已经实际控制 weights。
~~~~

</details>

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L40–59 原文摘录</summary>

~~~~text
40 | Theorem A+ ：single full‑domain sequence. [PROVED]
41 | 定义
42 |                                  1         X
43 |                      W (n) =                         r2 (n − 3c − 5d ),       n > 1.                 (20)
44 |                                |D(n)|
45 |                                         (c,d)∈D(n)
46 |
47 | 则 W (n) = 0 ⇐⇒ R(n) = 0，且一致于 n ∈ IX 的 domain‑size comparison 与 Minkowski
48 | 给出
49 |                         kW − ZX k2,X
50 |  (log X)−1/2 .                (21)
51 |
52 | 具体地，令 B = |D(2X) \ HX |，由 nonnegativity，
53 |
54 |                                           B               1               X
55 |                    |W (n) − ZX (n)| ≤          ZX (n) +                         ge (n).
56 |                                          |HX |          |HX |
57 |                                                                   e∈D(2X)\HX
58 |                                         p
59 | 第一项的 L2 norm 为 O(1/ log X)；第二项为 O(1/     log X)。因此(12)、(13) 对 W 同样成立。
~~~~

</details>

实例见 `AC.Small.rect125`。

## F8 · `AC.Window.powers`

[`A303656lean/WindowLaw.lean` L80](A303656lean/WindowLaw.lean#L80)

```lean
theorem powers (q : ℕ+) {b : ℕ} (hb : 1 < b) :
    Matches (fun X => range (width b X)) (fun i => (b:ZMod q.val)^i)
      (fun i : ZMod (axis q.val b) => powerAt q b i.val)
```

```text
AC.Window.powers : ∀ (q : ℕ+) {b : ℕ},
  1 < b →
    AC.Window.Matches (fun X => Finset.range (AC.Window.width b X)) (fun i => ↑b ^ i) fun i =>
      AC.Limit.powerAt q b i.val
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L27–28](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L27-L28)

~~~~text
5. β_q compatible；μ_q 由完整 eventual powers 的 joint pushforward 给出 compatible marginals。它通常不按 primes factor。Local autocorrelation kernel 是 β_q 的 Fourier squared magnitude；odd-prime positive divisor expansion 和 2-adic factor与Chamizo main term一致。
6. β_q first moments 由 fixed-q lattice count 给出，无需 primes-in-progressions theorem。Martingale norm C 与 integer second moment C 相同，混合矩因此产生 exact variance identity。
~~~~

[原文 PDF 第 19 页 L4–16（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。对固定 q，先去掉每个底数的有限前段，再在两个完整轴周期上作有限平均。同一底数的各个素幂分量用同一指数。这里只证极限，无需原文给的速率。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L4–16 原文摘录</summary>

~~~~text
 4 | 对每个 shift s ≤ X/2，在两个 endpoints 相减。Error 对所用全部 shifts 一致；平均 over
 5 | shifts 不放大它。于是对每个 residue a mod q，
 6 |                                       q X
 7 |                                 lim       ZB,X (n) = fq (a).
 8 |                                  X    X
 9 |                                            n∈IX
10 |                                           n≡a (q)
11 |
12 |
13 | 这里先固定 q，再令 X → ∞；eventual‑periodic exponent error 为 Oq (L−1   −1
14 |                                                          3 + L5 )。故
15 |
16 |                                 lim EX ZB,X (n)fq (n) = kfq k22 ,
~~~~

</details>

实例见 `AC.Small.rect125`、`AC.Small.profinite120`。

## F8 · `AC.Window.shifts`

[`A303656lean/WindowLaw.lean` L92](A303656lean/WindowLaw.lean#L92)

```lean
theorem shifts (q : ℕ+) :
    Matches box (fun t => (shift t : ZMod q.val)) (shiftAt q)
```

```text
AC.Window.shifts : ∀ (q : ℕ+), AC.Window.Matches AC.Window.box (fun t => ↑(AC.Limit.shift t)) (AC.Quad.shiftAt q)
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L27–28](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L27-L28)

~~~~text
5. β_q compatible；μ_q 由完整 eventual powers 的 joint pushforward 给出 compatible marginals。它通常不按 primes factor。Local autocorrelation kernel 是 β_q 的 Fourier squared magnitude；odd-prime positive divisor expansion 和 2-adic factor与Chamizo main term一致。
6. β_q first moments 由 fixed-q lattice count 给出，无需 primes-in-progressions theorem。Martingale norm C 与 integer second moment C 相同，混合矩因此产生 exact variance identity。
~~~~

[原文 PDF 第 19 页 L4–16（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。对固定 q，先去掉每个底数的有限前段，再在两个完整轴周期上作有限平均。同一底数的各个素幂分量用同一指数。这里只证极限，无需原文给的速率。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L4–16 原文摘录</summary>

~~~~text
 4 | 对每个 shift s ≤ X/2，在两个 endpoints 相减。Error 对所用全部 shifts 一致；平均 over
 5 | shifts 不放大它。于是对每个 residue a mod q，
 6 |                                       q X
 7 |                                 lim       ZB,X (n) = fq (a).
 8 |                                  X    X
 9 |                                            n∈IX
10 |                                           n≡a (q)
11 |
12 |
13 | 这里先固定 q，再令 X → ∞；eventual‑periodic exponent error 为 Oq (L−1   −1
14 |                                                          3 + L5 )。故
15 |
16 |                                 lim EX ZB,X (n)fq (n) = kfq k22 ,
~~~~

</details>

实例见 `AC.Small.rect125`、`AC.Small.profinite120`。

## F8 · `AC.Window.first_box`

[`A303656lean/WindowLaw.lean` L99](A303656lean/WindowLaw.lean#L99)

```lean
theorem first_box (q : ℕ+) (a : ZMod q.val) :
    Tendsto (fun X => mean (box X) (fun t =>
      Real.pi * beta (a - (shift t:ZMod q.val)) / q.val)) atTop (𝓝 (residue q a/q.val))
```

```text
AC.Window.first_box : ∀ (q : ℕ+) (a : ZMod ↑q),
  Filter.Tendsto
    (fun X => AC.Window.mean (AC.Window.box X) fun t => Real.pi * AC.Local.beta (a - ↑(AC.Limit.shift t)) / ↑↑q)
    Filter.atTop (nhds (AC.Limit.residue q a / ↑↑q))
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L27–28](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L27-L28)

~~~~text
5. β_q compatible；μ_q 由完整 eventual powers 的 joint pushforward 给出 compatible marginals。它通常不按 primes factor。Local autocorrelation kernel 是 β_q 的 Fourier squared magnitude；odd-prime positive divisor expansion 和 2-adic factor与Chamizo main term一致。
6. β_q first moments 由 fixed-q lattice count 给出，无需 primes-in-progressions theorem。Martingale norm C 与 integer second moment C 相同，混合矩因此产生 exact variance identity。
~~~~

[原文 PDF 第 19 页 L4–16（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。对固定 q，先去掉每个底数的有限前段，再在两个完整轴周期上作有限平均。同一底数的各个素幂分量用同一指数。这里只证极限，无需原文给的速率。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L4–16 原文摘录</summary>

~~~~text
 4 | 对每个 shift s ≤ X/2，在两个 endpoints 相减。Error 对所用全部 shifts 一致；平均 over
 5 | shifts 不放大它。于是对每个 residue a mod q，
 6 |                                       q X
 7 |                                 lim       ZB,X (n) = fq (a).
 8 |                                  X    X
 9 |                                            n∈IX
10 |                                           n≡a (q)
11 |
12 |
13 | 这里先固定 q，再令 X → ∞；eventual‑periodic exponent error 为 Oq (L−1   −1
14 |                                                          3 + L5 )。故
15 |
16 |                                 lim EX ZB,X (n)fq (n) = kfq k22 ,
~~~~

</details>

实例见 `AC.Small.rect125`、`AC.Small.profinite120`。

## F8 · `AC.Window.kernel_box`

[`A303656lean/WindowLaw.lean` L106](A303656lean/WindowLaw.lean#L106)

```lean
theorem kernel_box (q : ℕ+) :
    Tendsto (fun X => mean (box X ×ˢ box X) (fun t =>
      Real.pi^2 * kernel q (shift t.1) (shift t.2))) atTop (𝓝 (second q))
```

```text
AC.Window.kernel_box : ∀ (q : ℕ+),
  Filter.Tendsto
    (fun X =>
      AC.Window.mean (AC.Window.box X ×ˢ AC.Window.box X) fun t =>
        Real.pi ^ 2 * AC.Quad.kernel q ↑(AC.Limit.shift t.1) ↑(AC.Limit.shift t.2))
    Filter.atTop (nhds (AC.Limit.second q))
```

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L27–28](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L27-L28)

~~~~text
5. β_q compatible；μ_q 由完整 eventual powers 的 joint pushforward 给出 compatible marginals。它通常不按 primes factor。Local autocorrelation kernel 是 β_q 的 Fourier squared magnitude；odd-prime positive divisor expansion 和 2-adic factor与Chamizo main term一致。
6. β_q first moments 由 fixed-q lattice count 给出，无需 primes-in-progressions theorem。Martingale norm C 与 integer second moment C 相同，混合矩因此产生 exact variance identity。
~~~~

[原文 PDF 第 17 页 L58–65（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=17) 与 [原文 PDF 第 18 页 L9–15（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=18)。对两个指数对的乘积经验分布使用相同极限定理，并结合 V (16)。只在固定 q 下使用。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 17 页 L58–65 原文摘录</summary>

~~~~text
58 | 要把右边送到(11)，先截 divisor sum 到 fixed Y ，并用 K2a 逼近 κ2 。此时 integrand 是 mod‑
59 | ulus
60 |                         2a lcm{d ≤ Y : d odd}
61 |
62 | 上的 bounded periodic function，故由 fixed‑modulus shift‑law convergence，其 empir‑
63 | ical expectation 收敛到 µ ⊗ µ expectation。删除 t = 0 pairs 在这个 fixed truncation 上仅改
64 |         −1
65 | 变 OY (NX   )。不能把 infinite divisor sum 先代入 t = 0。
~~~~

</details>

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 18 页 L9–15 原文摘录</summary>

~~~~text
 9 | Step 2: finite local norms converge to the same C. 有限群上的 convolution identity 给出
10 |
11 |                               kfq k22 = π 2 Eµ⊗µ Kq (S − S ′ ).                                  (16)
12 |
13 | 由 positive expansion，
14 |
15 |                          0 ≤ Kq (T ) ≤ 2V (T ),               EV (T ) < ∞.
~~~~

</details>

实例见 `AC.Small.profinite120`、`AC.Small.window120`。

## F8 · `AC.Window.prog_prefix`

[`A303656lean/ShiftWindow.lean` L32](A303656lean/ShiftWindow.lean#L32)

```lean
theorem prog_prefix (q : ℕ+) (a : ZMod q.val) (X s : ℕ) (hs : s < X) :
    progSum q a X s = countTo q (a-(s:ZMod q.val)) (2*X-s) - countTo q (a-(s:ZMod q.val)) (X-s-1)
```

```text
AC.Window.prog_prefix : ∀ (q : ℕ+) (a : ZMod ↑q) (X s : ℕ),
  s < X → AC.Window.progSum q a X s = AC.Disk.countTo q (a - ↑s) (2 * X - s) - AC.Disk.countTo q (a - ↑s) (X - s - 1)
```

[`analysis/wave3/R1/card.md` L17–20](../../../analysis/wave3/R1/card.md#L17-L20)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L28–28](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L28-L28)

~~~~text
6. β_q first moments 由 fixed-q lattice count 给出，无需 primes-in-progressions theorem。Martingale norm C 与 integer second moment C 相同，混合矩因此产生 exact variance identity。
~~~~

[原文 PDF 第 19 页 L4–19（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。对每个 s<X 取两个前缀 2X−s 和 X−s−1，主项长度为 X+1。分母保留 X，余下的单项至多 π。对所有内层平移统一成立。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L4–19 原文摘录</summary>

~~~~text
 4 | 对每个 shift s ≤ X/2，在两个 endpoints 相减。Error 对所用全部 shifts 一致；平均 over
 5 | shifts 不放大它。于是对每个 residue a mod q，
 6 |                                       q X
 7 |                                 lim       ZB,X (n) = fq (a).
 8 |                                  X    X
 9 |                                            n∈IX
10 |                                           n≡a (q)
11 |
12 |
13 | 这里先固定 q，再令 X → ∞；eventual‑periodic exponent error 为 Oq (L−1   −1
14 |                                                          3 + L5 )。故
15 |
16 |                                 lim EX ZB,X (n)fq (n) = kfq k22 ,
17 |                                  X
18 |
19 | 而 periodicity 给出 EX fq (n)2 → kfq k22 。与(15)合并，展开 square，得到(12) 的 rectangle 版
~~~~

</details>

实例见 `AC.Small.disk9`、`AC.Small.first_three`。

## F8 · `AC.Window.prog_error`

[`A303656lean/ShiftWindow.lean` L51](A303656lean/ShiftWindow.lean#L51)

```lean
theorem prog_error (q : ℕ+) (a : ZMod q.val) {X s : ℕ} (hs : s < X) :
    |progSum q a X s - X * (π * beta (a-(s:ZMod q.val)) / q.val)| ≤ 2 * err q X + π
```

```text
AC.Window.prog_error : ∀ (q : ℕ+) (a : ZMod ↑q) {X s : ℕ},
  s < X → |AC.Window.progSum q a X s - ↑X * (Real.pi * AC.Local.beta (a - ↑s) / ↑↑q)| ≤ 2 * AC.Disk.err q X + Real.pi
```

[`analysis/wave3/R1/card.md` L17–20](../../../analysis/wave3/R1/card.md#L17-L20)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L28–28](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L28-L28)

~~~~text
6. β_q first moments 由 fixed-q lattice count 给出，无需 primes-in-progressions theorem。Martingale norm C 与 integer second moment C 相同，混合矩因此产生 exact variance identity。
~~~~

[原文 PDF 第 19 页 L4–19（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。对每个 s<X 取两个前缀 2X−s 和 X−s−1，主项长度为 X+1。分母保留 X，余下的单项至多 π。对所有内层平移统一成立。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L4–19 原文摘录</summary>

~~~~text
 4 | 对每个 shift s ≤ X/2，在两个 endpoints 相减。Error 对所用全部 shifts 一致；平均 over
 5 | shifts 不放大它。于是对每个 residue a mod q，
 6 |                                       q X
 7 |                                 lim       ZB,X (n) = fq (a).
 8 |                                  X    X
 9 |                                            n∈IX
10 |                                           n≡a (q)
11 |
12 |
13 | 这里先固定 q，再令 X → ∞；eventual‑periodic exponent error 为 Oq (L−1   −1
14 |                                                          3 + L5 )。故
15 |
16 |                                 lim EX ZB,X (n)fq (n) = kfq k22 ,
17 |                                  X
18 |
19 | 而 periodicity 给出 EX fq (n)2 → kfq k22 。与(15)合并，展开 square，得到(12) 的 rectangle 版
~~~~

</details>

实例见 `AC.Small.disk9`、`AC.Small.first_three`。

## F8 · `AC.Window.boxFirst_limit`

[`A303656lean/ShiftWindow.lean` L122](A303656lean/ShiftWindow.lean#L122)

```lean
theorem boxFirst_limit (q : ℕ+) (a : ZMod q.val) :
    Tendsto (boxFirst q a) atTop (𝓝 (residue q a/q.val))
```

```text
AC.Window.boxFirst_limit : ∀ (q : ℕ+) (a : ZMod ↑q),
  Filter.Tendsto (AC.Window.boxFirst q a) Filter.atTop (nhds (AC.Limit.residue q a / ↑↑q))
```

[`analysis/wave3/R1/card.md` L17–20](../../../analysis/wave3/R1/card.md#L17-L20)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L28–28](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L28-L28)

~~~~text
6. β_q first moments 由 fixed-q lattice count 给出，无需 primes-in-progressions theorem。Martingale norm C 与 integer second moment C 相同，混合矩因此产生 exact variance identity。
~~~~

[原文 PDF 第 19 页 L4–19（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。对每个 s<X 取两个前缀 2X−s 和 X−s−1，主项长度为 X+1。分母保留 X，余下的单项至多 π。对所有内层平移统一成立。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L4–19 原文摘录</summary>

~~~~text
 4 | 对每个 shift s ≤ X/2，在两个 endpoints 相减。Error 对所用全部 shifts 一致；平均 over
 5 | shifts 不放大它。于是对每个 residue a mod q，
 6 |                                       q X
 7 |                                 lim       ZB,X (n) = fq (a).
 8 |                                  X    X
 9 |                                            n∈IX
10 |                                           n≡a (q)
11 |
12 |
13 | 这里先固定 q，再令 X → ∞；eventual‑periodic exponent error 为 Oq (L−1   −1
14 |                                                          3 + L5 )。故
15 |
16 |                                 lim EX ZB,X (n)fq (n) = kfq k22 ,
17 |                                  X
18 |
19 | 而 periodicity 给出 EX fq (n)2 → kfq k22 。与(15)合并，展开 square，得到(12) 的 rectangle 版
~~~~

</details>

实例见 `AC.Small.disk9`、`AC.Small.first_three`。

## F8 · `AC.Window.block_bounds`

[`A303656lean/WindowFirst.lean` L34](A303656lean/WindowFirst.lean#L34)

```lean
theorem block_bounds {n X : ℕ} (hx : 0 < width 5 X) (hn : n ∈ Icc X (2*X)) :
    ((box X).card:ℝ) / (frame X).card * block (box X) X n ≤ W n ∧
    W n ≤ block (box X) X n + block (strip X) X n
```

```text
@AC.Window.block_bounds : ∀ {n X : ℕ},
  0 < AC.Window.width 5 X →
    n ∈ Finset.Icc X (2 * X) →
      ↑(AC.Window.box X).card / ↑(AC.Window.frame X).card * AC.Window.block (AC.Window.box X) X n ≤ AC.Limit.W n ∧
        AC.Limit.W n ≤ AC.Window.block (AC.Window.box X) X n + AC.Window.block (AC.Window.strip X) X n
```

[`analysis/wave3/R1/card.md` L17–20](../../../analysis/wave3/R1/card.md#L17-L20)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L28–29](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L28-L29)

~~~~text
6. β_q first moments 由 fixed-q lattice count 给出，无需 primes-in-progressions theorem。Martingale norm C 与 integer second moment C 相同，混合矩因此产生 exact variance identity。
7. Curved domain 与 full D(n) 只有 O(log X) 条额外指数对。每条 shifted r2 的 normalized L² norm O(sqrt(log X))，除以 M≈log²X，Minkowski 给出 O((log X)^−1/2)。这实际控制了weight，不只比较unweighted symmetric difference。
~~~~

[原文 PDF 第 19 页 L40–59（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。对原 W 从逐点夹逼开始，再按非负权在剩余类上求和。外层平移即使大于 X，仍可由半径 √(2X) 的圆盘估计总贡献，故 G2 不调用平移相关或二阶矩。结论就是原定义 First，未改变 a、q 的量词。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L40–59 原文摘录</summary>

~~~~text
40 | Theorem A+ ：single full‑domain sequence. [PROVED]
41 | 定义
42 |                                  1         X
43 |                      W (n) =                         r2 (n − 3c − 5d ),       n > 1.                 (20)
44 |                                |D(n)|
45 |                                         (c,d)∈D(n)
46 |
47 | 则 W (n) = 0 ⇐⇒ R(n) = 0，且一致于 n ∈ IX 的 domain‑size comparison 与 Minkowski
48 | 给出
49 |                         kW − ZX k2,X
50 |  (log X)−1/2 .                (21)
51 |
52 | 具体地，令 B = |D(2X) \ HX |，由 nonnegativity，
53 |
54 |                                           B               1               X
55 |                    |W (n) − ZX (n)| ≤          ZX (n) +                         ge (n).
56 |                                          |HX |          |HX |
57 |                                                                   e∈D(2X)\HX
58 |                                         p
59 | 第一项的 L2 norm 为 O(1/ log X)；第二项为 O(1/     log X)。因此(12)、(13) 对 W 同样成立。
~~~~

</details>

实例见 `AC.Small.rect125`、`AC.Small.first_three`。

## F8 · `AC.Window.first_sandwich`

[`A303656lean/WindowFirst.lean` L67](A303656lean/WindowFirst.lean#L67)

```lean
theorem first_sandwich (q : ℕ+) (a : ZMod q.val) {X : ℕ}
    (hp : 0 < X) (hx : 0 < width 5 X) :
    ((box X).card:ℝ)/(frame X).card * boxFirst q a X ≤ empirical (progression W q a) X ∧
    empirical (progression W q a) X ≤ boxFirst q a X +
      (strip X).card / ((box X).card:ℝ) * (2*π + err q X / X)
```

```text
AC.Window.first_sandwich : ∀ (q : ℕ+) (a : ZMod ↑q) {X : ℕ},
  0 < X →
    0 < AC.Window.width 5 X →
      ↑(AC.Window.box X).card / ↑(AC.Window.frame X).card * AC.Window.boxFirst q a X ≤
          AC.Limit.empirical (AC.Limit.progression AC.Limit.W q a) X ∧
        AC.Limit.empirical (AC.Limit.progression AC.Limit.W q a) X ≤
          AC.Window.boxFirst q a X +
            ↑(AC.Window.strip X).card / ↑(AC.Window.box X).card * (2 * Real.pi + AC.Disk.err q X / ↑X)
```

[`analysis/wave3/R1/card.md` L17–20](../../../analysis/wave3/R1/card.md#L17-L20)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L28–29](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L28-L29)

~~~~text
6. β_q first moments 由 fixed-q lattice count 给出，无需 primes-in-progressions theorem。Martingale norm C 与 integer second moment C 相同，混合矩因此产生 exact variance identity。
7. Curved domain 与 full D(n) 只有 O(log X) 条额外指数对。每条 shifted r2 的 normalized L² norm O(sqrt(log X))，除以 M≈log²X，Minkowski 给出 O((log X)^−1/2)。这实际控制了weight，不只比较unweighted symmetric difference。
~~~~

[原文 PDF 第 19 页 L40–59（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。对原 W 从逐点夹逼开始，再按非负权在剩余类上求和。外层平移即使大于 X，仍可由半径 √(2X) 的圆盘估计总贡献，故 G2 不调用平移相关或二阶矩。结论就是原定义 First，未改变 a、q 的量词。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L40–59 原文摘录</summary>

~~~~text
40 | Theorem A+ ：single full‑domain sequence. [PROVED]
41 | 定义
42 |                                  1         X
43 |                      W (n) =                         r2 (n − 3c − 5d ),       n > 1.                 (20)
44 |                                |D(n)|
45 |                                         (c,d)∈D(n)
46 |
47 | 则 W (n) = 0 ⇐⇒ R(n) = 0，且一致于 n ∈ IX 的 domain‑size comparison 与 Minkowski
48 | 给出
49 |                         kW − ZX k2,X
50 |  (log X)−1/2 .                (21)
51 |
52 | 具体地，令 B = |D(2X) \ HX |，由 nonnegativity，
53 |
54 |                                           B               1               X
55 |                    |W (n) − ZX (n)| ≤          ZX (n) +                         ge (n).
56 |                                          |HX |          |HX |
57 |                                                                   e∈D(2X)\HX
58 |                                         p
59 | 第一项的 L2 norm 为 O(1/ log X)；第二项为 O(1/     log X)。因此(12)、(13) 对 W 同样成立。
~~~~

</details>

实例见 `AC.Small.rect125`、`AC.Small.first_three`。

## F8 · `AC.Limit.first_W`

[`A303656lean/WindowFirst.lean` L105](A303656lean/WindowFirst.lean#L105)

```lean
theorem first_W : First
```

```text
AC.Limit.first_W : AC.Limit.First
```

[`analysis/wave3/R1/card.md` L17–20](../../../analysis/wave3/R1/card.md#L17-L20)

~~~~text
**V scope and (Q.15).** The accepted source is the reconstruction on frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. V uses **integer** \(X\), the **closed** window \([X,2X]\cap\mathbb Z\), and denominator \(X\) for its \(X+1\) terms. It proves
\[
\limsup_{X\to\infty}X^{-1}\#(E\cap[X,2X])\le\lambda(f_\infty=0).
\]
~~~~

[`analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md` L28–29](../../../analysis/triage_wave_2026_11_14/source/triage_packet/proofs/v_agent__review.md#L28-L29)

~~~~text
6. β_q first moments 由 fixed-q lattice count 给出，无需 primes-in-progressions theorem。Martingale norm C 与 integer second moment C 相同，混合矩因此产生 exact variance identity。
7. Curved domain 与 full D(n) 只有 O(log X) 条额外指数对。每条 shifted r2 的 normalized L² norm O(sqrt(log X))，除以 M≈log²X，Minkowski 给出 O((log X)^−1/2)。这实际控制了weight，不只比较unweighted symmetric difference。
~~~~

[原文 PDF 第 19 页 L40–59（按 pdftotext -layout 逐页计行）](../../../analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf#page=19)。对原 W 从逐点夹逼开始，再按非负权在剩余类上求和。外层平移即使大于 X，仍可由半径 √(2X) 的圆盘估计总贡献，故 G2 不调用平移相关或二阶矩。结论就是原定义 First，未改变 a、q 的量词。

<details><summary>analysis/triage_wave_2026_11_14/source/full_reports/a303656_lane_v_audit_20261112.pdf 第 19 页 L40–59 原文摘录</summary>

~~~~text
40 | Theorem A+ ：single full‑domain sequence. [PROVED]
41 | 定义
42 |                                  1         X
43 |                      W (n) =                         r2 (n − 3c − 5d ),       n > 1.                 (20)
44 |                                |D(n)|
45 |                                         (c,d)∈D(n)
46 |
47 | 则 W (n) = 0 ⇐⇒ R(n) = 0，且一致于 n ∈ IX 的 domain‑size comparison 与 Minkowski
48 | 给出
49 |                         kW − ZX k2,X
50 |  (log X)−1/2 .                (21)
51 |
52 | 具体地，令 B = |D(2X) \ HX |，由 nonnegativity，
53 |
54 |                                           B               1               X
55 |                    |W (n) − ZX (n)| ≤          ZX (n) +                         ge (n).
56 |                                          |HX |          |HX |
57 |                                                                   e∈D(2X)\HX
58 |                                         p
59 | 第一项的 L2 norm 为 O(1/ log X)；第二项为 O(1/     log X)。因此(12)、(13) 对 W 同样成立。
~~~~

</details>

实例见 `AC.Small.rect125`、`AC.Small.first_three`。

### G1 · 一致常数的构造

见 (PS) 修正稿第 78–163 行及上面逐项摘录。令 L=log y。在 L≥exp(10)、y≥x₀ 时，合法范围给出 768A，远端分别给出 3 和 3648 exp(28)。对任何其余 y=n+5，先支付截止到 anchor x₀+5 的全整数倒数和，再把光滑条件放宽到 max n (anchor x₀)+5。由此见 B 不依赖 n 或所选有限素数集。B 的表达式依赖 PS02 的未知常数，不给出其数值证书。

`A303656lean/PSRange.lean` [L56](A303656lean/PSRange.lean#L56)、[L58](A303656lean/PSRange.lean#L58)、[L79](A303656lean/PSRange.lean#L79)

```lean
def shell (L : ℝ) (p : ℕ) := ⌊log p - L⌋₊

def gap (L : ℝ) (k : ℕ) : ℝ := L/(L+k) - L/(L+(↑(k+1:ℕ):ℝ))

def goodPrime (n p : ℕ) := p.Prime ∧ n+5 < p ∧ Smooth n (axis p 5)
```

`A303656lean/Tilt.lean` [L15](A303656lean/Tilt.lean#L15)、[L17](A303656lean/Tilt.lean#L17)、[L19](A303656lean/Tilt.lean#L19)、[L22](A303656lean/Tilt.lean#L22)

```lean
def tilt (L : ℝ) (d : ℕ) : ℝ := exp (log d / (2*L)) / d

def mass (L : ℝ) (N : ℕ) := ∑ d ∈ N.divisors, tilt L d

def tiltVal (L : ℝ) (N p : ℕ) :=
  ∑ d ∈ N.divisors, (d.factorization p:ℝ) * tilt L d

def tiltLog (L : ℝ) (N : ℕ) := ∑ d ∈ N.divisors, log d * tilt L d
```

`A303656lean/LemmaEight.lean` [L35](A303656lean/LemmaEight.lean#L35)、[L66](A303656lean/LemmaEight.lean#L66)、[L68](A303656lean/LemmaEight.lean#L68)

```lean
def largeCharge (A : ℝ) := 768 * A + (3 + 3648 * exp 28)

def anchor (x₀ : ℝ) : ℕ := ⌈max x₀ (exp (exp 10))⌉₊

def witnessB (A x₀ : ℝ) := 1 + log (↑(anchor x₀+5:ℕ)) + largeCharge A
```

### G2 · 圆盘、指数矩形与完整窗口

沿用 Weight、Periodic、VMoments 中的原定义。L₃、L₅ 在下列实现中记为 width 3 X、width 5 X。原点的贡献由 move 的非严格分支和 r₂(0)=1 保留。令 a、q 固定，内层平移产生的归一化误差至多 (2 err q X + π)/X，外层贡献上界为外层点数除以内层点数再乘 (2π + err q X/X)。两者都趋于 0。无需额外未证输入。

`A303656lean/Tiles.lean` [L23](A303656lean/Tiles.lean#L23)、[L25](A303656lean/Tiles.lean#L25)、[L29](A303656lean/Tiles.lean#L29)、[L33](A303656lean/Tiles.lean#L33)

```lean
def points (Y : ℕ) := (range (Y+1)).biUnion pairs

def coset (q : ℕ+) (a : Residues q) (Y : ℕ) := (points Y).filter fun u => reduce q u = a

def tile (q : ℕ+) (u : Lattice) : Set ℂ :=
  Complex.measurableEquivRealProd ⁻¹'
    (Set.Ico (u.1:ℝ) (u.1+q.val) ×ˢ Set.Ico (u.2:ℝ) (u.2+q.val))

def tiles (q : ℕ+) (a : Residues q) (Y : ℕ) := ⋃ u ∈ coset q a Y, tile q u
```

`A303656lean/DiskCount.lean` [L18](A303656lean/DiskCount.lean#L18)、[L58](A303656lean/DiskCount.lean#L58)

```lean
def err (q : ℕ+) (X : ℕ) := π * (4*q.val*√(2*(X:ℝ)) + 4*(q.val:ℝ)^2)

def countTo (q : ℕ+) (b : ZMod q.val) (Y : ℕ) :=
  ∑ m ∈ range (Y+1), (r2 m:ℝ)*bit ((m:ZMod q.val)=b)
```

`A303656lean/Rectangles.lean` [L15](A303656lean/Rectangles.lean#L15)、[L16](A303656lean/Rectangles.lean#L16)、[L17](A303656lean/Rectangles.lean#L17)、[L18](A303656lean/Rectangles.lean#L18)

```lean
def width (b X : ℕ) := Nat.log b (2*X) - 2

def box (X : ℕ) := range (width 3 X) ×ˢ range (width 5 X)

def frame (X : ℕ) := range (width 3 X + 3) ×ˢ range (width 5 X + 3)

def strip (X : ℕ) := frame X \ box X
```

`A303656lean/WindowLaw.lean` [L18](A303656lean/WindowLaw.lean#L18)、[L35](A303656lean/WindowLaw.lean#L35)

```lean
def mean (s : Finset α) (f : α → ℝ) : ℝ := (∑ x ∈ s, f x)/s.card

def Matches [Fintype β] (s : ℕ → Finset α) (u : α → U) (v : β → U) : Prop :=
  ∀ f : U → ℝ, Tendsto (fun X => mean (s X) (fun a => f (u a))) atTop
    (𝓝 (avg (fun b => f (v b))))
```

`A303656lean/ShiftWindow.lean` [L16](A303656lean/ShiftWindow.lean#L16)、[L20](A303656lean/ShiftWindow.lean#L20)、[L103](A303656lean/ShiftWindow.lean#L103)、[L105](A303656lean/ShiftWindow.lean#L105)

```lean
def move (s n : ℕ) : ℝ := if s ≤ n then (r2 (n-s):ℝ) else 0

def progSum (q : ℕ+) (a : ZMod q.val) (X s : ℕ) :=
  ∑ n ∈ Icc X (2*X), progression (move s) q a n

def row (q : ℕ+) (a : ZMod q.val) (X : ℕ) (t : ℕ × ℕ) :=
  progSum q a X (shift t) / X

def boxFirst (q : ℕ+) (a : ZMod q.val) (X : ℕ) := mean (box X) (row q a X)
```

`A303656lean/WindowFirst.lean` [L16](A303656lean/WindowFirst.lean#L16)、[L18](A303656lean/WindowFirst.lean#L18)

```lean
def num (s : Finset (ℕ × ℕ)) (n : ℕ) := ∑ t ∈ s, move (shift t) n

def block (s : Finset (ℕ × ℕ)) (X n : ℕ) := num s n / (box X).card
```
