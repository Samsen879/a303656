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
