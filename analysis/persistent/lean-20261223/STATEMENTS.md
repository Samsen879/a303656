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
