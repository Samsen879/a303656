# 主定理逐项对照

源文件摘录保留 Lean 原文。其下的 `#check @…` 给出包含节变量的完整类型。原文行号对应基准提交 `746e4ff051208df29c8ecaf2069cc1875ced14c8`。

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

这是定义中的依赖性引理。固定新坐标 y 后，切片只读严格小于 k 的坐标。对任意线性序均成立。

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

给出 (2) 条件质量的标量部分。该恒等式只需 d > 0。在 d = 1 的总化除法上也成立，但概率使用时始终有 d ≤ 1/2。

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

(2) 取期望前的逐点不等式。结论对任意实数 a 成立，用 4d(a−d) ≤ (d+(a−d))² 证明。

实例见 `AC.kernelEdges`。

## F2 的 F1 前置引理 · `AC.r_le`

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

表中每个乘数均不超过 1/(1−δ)。证明包括事件为空的一侧，对任意实数 a 成立。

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

函数版与原文同义。S 是已使用核的指标集，J ⊆ S。对任意 S 都成立，取前缀 S 得原文 P_m。证明对不在 J 的坐标用质量保存，对在 J 的坐标才乘一次 1/(1−δ)。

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

原式 (4) 的事件版，允许任意 S 而不限于前缀。D 在真实子积 (∀ j : J, G j) 上。uniformMass 是均匀平均，AC.uniformMass_eq 将它化为基数之比。J 可空，无须各块至少有两个点。

实例见 `AC.Coin.coinInflation`。
