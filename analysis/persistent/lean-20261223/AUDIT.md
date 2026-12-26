# 公理与实例审计

在项目目录执行 `lake build && python3 -B code/audit.py --check`。下列文本直接来自 Lean 的 `#print axioms`，含传递依赖。脚本只接受 `propext`、`Classical.choice`、`Quot.sound` 或空集，并扫描项目 Lean 源文件。

共 2 个主定理条目，连同实例共检查 3 个不同声明。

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
