# 公理与实例审计

在项目目录执行 `lake build && python3 -B code/audit.py --check`。下列文本直接来自 Lean 的 `#print axioms`，含传递依赖。脚本只接受 `propext`、`Classical.choice`、`Quot.sound` 或空集，并扫描项目 Lean 源文件。

共 6 个主定理条目，连同实例共检查 8 个不同声明。

## F1 · `AC.adapted_iff`

```text
#print axioms AC.adapted_iff
'AC.adapted_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两个二元坐标。第一轮看第一位，第二轮判断两位是否相等。实例还给出第二轮命中与未命中的两个点。

[`AC.Coin.coinPrefix`](A303656lean/Coin.lean#L24)

```text
AC.Coin.coinPrefix : (∀ (k : Bool), ∃ D, ∀ (x : AC.Point AC.Coin.G), AC.Coin.bad k x ↔ D fun i => x ↑i) ∧
  DependsOn (fun x => AC.Coin.bad true (Function.update x true false)) {i | i < true} ∧
    (AC.Coin.bad true fun x => false) ∧ ¬AC.Coin.bad true fun i => i
#print axioms AC.Coin.coinPrefix
'AC.Coin.coinPrefix' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F1 · `AC.adapted_slice`

```text
#print axioms AC.adapted_slice
'AC.adapted_slice' depends on axioms: [propext, Classical.choice, Quot.sound]
```

最后一位固定为 false 后，事件由第一位确定。

共用前文实例 `AC.Coin.coinPrefix`。

## F1 · `AC.normalize`

```text
#print axioms AC.normalize
'AC.normalize' depends on axioms: [propext, Classical.choice, Quot.sound]
```

取 δ = 1/2，在 α = 0、1/2、1 三处检验实际会用到的权数。

[`AC.kernelEdges`](A303656lean/Kernel.lean#L132)

```text
AC.kernelEdges : AC.r 0 (1 / 2) False = 1 ∧
  AC.r (1 / 2) (1 / 2) True = 0 ∧
    AC.r 1 (1 / 2) True = 1 ∧
      AC.charge 1 (1 / 2) = 1 ∧ AC.charge (1 / 2) (1 / 2) = 0 ∧ 1 ≤ 1 ^ 2 / (4 * (1 / 2) * (1 - 1 / 2))
#print axioms AC.kernelEdges
'AC.kernelEdges' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F1 · `AC.badFactor_mass`

```text
#print axioms AC.badFactor_mass
'AC.badFactor_mass' depends on axioms: [propext, Classical.choice, Quot.sound]
```

α = 1 时费用为 1，α = δ 时费用为 0。

共用前文实例 `AC.kernelEdges`。

## F1 · `AC.charge_le`

```text
#print axioms AC.charge_le
'AC.charge_le' depends on axioms: [propext, Classical.choice, Quot.sound]
```

α = 1、δ = 1/2 时正部费用为 1，并用该引理检验上界。

共用前文实例 `AC.kernelEdges`。

## F2 的 F1 前置引理 · `AC.r_le`

```text
#print axioms AC.r_le
'AC.r_le' depends on axioms: [propext, Classical.choice, Quot.sound]
```

核表首行、分界点和末行各有计算。

共用前文实例 `AC.kernelEdges`。
