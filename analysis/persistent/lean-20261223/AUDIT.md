# 公理与实例审计

在项目目录执行 `lake build && python3 -B code/audit.py --check`。下列文本直接来自 Lean 的 `#print axioms`，含传递依赖。脚本只接受 `propext`、`Classical.choice`、`Quot.sound` 或空集，并扫描项目 Lean 源文件。

共 27 个主定理条目，连同实例共检查 35 个不同声明。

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

## F1 · `AC.P_step`

```text
#print axioms AC.P_step
'AC.P_step' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两轮都代入 x = (false, true)，该路径的点质量依次为 2/3 和 2/3。

[`AC.Coin.coinAtom`](A303656lean/Coin32.lean#L53)

```text
AC.Coin.coinAtom : (AC.P AC.Coin.bad AC.Coin.δ (AC.through false) fun i => i) = 2 / 3 ∧
  (AC.P AC.Coin.bad AC.Coin.δ (AC.through true) fun i => i) = 2 / 3 ∧
    ∑ y, AC.P AC.Coin.bad AC.Coin.δ (AC.through true) (Function.update (fun i => i) true y) = 2 / 3 ∧
      (AC.mass AC.Coin.bad AC.Coin.δ (AC.through true) fun x => ∀ i ∈ AC.through true, x i = i) = 2 / 3
#print axioms AC.Coin.coinAtom
'AC.Coin.coinAtom' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F1 · `AC.P_marginal`

```text
#print axioms AC.P_marginal
'AC.P_marginal' depends on axioms: [propext, Classical.choice, Quot.sound]
```

第二轮两个子点求和，得到第一轮未命中状态的质量 2/3。

共用前文实例 `AC.Coin.coinAtom`。

## F1 · `AC.prefix_atom`

```text
#print axioms AC.prefix_atom
'AC.prefix_atom' depends on axioms: [propext, Classical.choice, Quot.sound]
```

同一个点分别用前缀点质量和全空间事件两种方法计算。

共用前文实例 `AC.Coin.coinAtom`。

## F1 · `AC.final_mass`

```text
#print axioms AC.final_mass
'AC.final_mass' depends on axioms: [propext, Classical.choice, Quot.sound]
```

第二个事件读取第一个坐标，真实坏质量分别为 1/3 和 0。

[`AC.Coin.twoCoins`](A303656lean/Coin32.lean#L37)

```text
AC.Coin.twoCoins : AC.Schedule AC.Coin.δ ∧
  AC.Adapted AC.Coin.bad ∧
    ∑ k,
          (AC.E AC.Coin.bad AC.Coin.δ (AC.past k) fun x => AC.alpha AC.Coin.bad k x ^ 2) /
            (4 * AC.Coin.δ k * (1 - AC.Coin.δ k)) =
        7 / 12 ∧
      AC.mass AC.Coin.bad AC.Coin.δ (AC.through false) (AC.Coin.bad false) = 1 / 3 ∧
        AC.mass AC.Coin.bad AC.Coin.δ (AC.through true) (AC.Coin.bad true) = 0 ∧
          2 / 3 ≤ AC.mass AC.Coin.bad AC.Coin.δ Finset.univ (AC.uncovered AC.Coin.bad) ∧
            (∃ x, ∀ (k : Bool), ¬AC.Coin.bad k x) ∧ ∃ x, AC.Coin.bad false x ∧ AC.Coin.bad true x
#print axioms AC.Coin.twoCoins
'AC.Coin.twoCoins' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F1 · `AC.lemma32`

```text
#print axioms AC.lemma32
'AC.lemma32' depends on axioms: [propext, Classical.choice, Quot.sound]
```

取 δ = (1/4, 1/2)，两个非空事件依次为第一位为真、两位相等。二阶费用为 7/12，实际费用为 1/3，未覆盖质量至少为 2/3。

共用前文实例 `AC.Coin.twoCoins`。

## F1 · `AC.exists_uncovered`

```text
#print axioms AC.exists_uncovered
'AC.exists_uncovered' depends on axioms: [propext, Classical.choice, Quot.sound]
```

同一实例从 7/12 < 1 调用本定理得到避点，另外给出同时落入两个坏集的点。

共用前文实例 `AC.Coin.twoCoins`。

## F2 · `AC.inflate`

```text
#print axioms AC.inflate
'AC.inflate' depends on axioms: [propext, Classical.choice, Quot.sound]
```

第一位为假的指标函数只读第一位，后加一轮也仍有均匀均值 1/2、自适应均值 2/3。事件版由本函数版推出。

[`AC.Coin.coinInflation`](A303656lean/CoinInflation.lean#L18)

```text
AC.Coin.coinInflation : AC.Coin.J ⊂ Finset.univ ∧
  AC.uniformMass AC.Coin.firstGood = 1 / 2 ∧
    AC.infl AC.Coin.δ AC.Coin.J = 4 / 3 ∧
      (AC.mass AC.Coin.bad AC.Coin.δ Finset.univ fun x => (fun j => x ↑j) ∈ AC.Coin.firstGood) = 2 / 3 ∧
        (AC.mass AC.Coin.bad AC.Coin.δ Finset.univ fun x => (fun j => x ↑j) ∈ AC.Coin.firstGood) ≤
          AC.infl AC.Coin.δ AC.Coin.J * AC.uniformMass AC.Coin.firstGood
#print axioms AC.Coin.coinInflation
'AC.Coin.coinInflation' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F2 · `AC.density_inflation`

```text
#print axioms AC.density_inflation
'AC.density_inflation' depends on axioms: [propext, Classical.choice, Quot.sound]
```

J 是两个坐标的真子集。该事件的质量为 2/3，恰等于 (4/3)·(1/2)，不需要再乘第二轮的因子 2。

共用前文实例 `AC.Coin.coinInflation`。

## F3 · `AC.Grid.split_bij`

```text
#print axioms AC.Grid.split_bij
'AC.Grid.split_bij' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两轴模 15，主坐标为 3、5，非平凡共同低位有 9 个状态。

[`AC.Lines.linesEquation`](A303656lean/PairExample.lean#L93)

```text
AC.Lines.linesEquation : (∀ (z : AC.Lines.M.Torus), ¬(AC.Lines.F false z ∧ AC.Lines.F true z)) ∧
  (AC.Lines.M.shared AC.Lines.M 5).size = 9 ∧ 0 < AC.Lines.tracePair ∧ AC.Lines.tracePair ≤ 1 / 75
#print axioms AC.Lines.linesEquation
'AC.Lines.linesEquation' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F3 · `AC.Grid.Fits.trace_count`

```text
#print axioms AC.Grid.Fits.trace_count
'AC.Grid.Fits.trace_count' depends on axioms: [propext, Classical.choice, Quot.sound]
```

用同一低位上的两条线检验独立新块的计数，包含非空和空切片。

共用前文实例 `AC.Lines.linesEquation`。

## F3 · `AC.Grid.Fits.trace_avg`

```text
#print axioms AC.Grid.Fits.trace_avg
'AC.Grid.Fits.trace_avg' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 15 线族的权重界和二阶费用。

[`AC.Lines.linesMoment`](A303656lean/PairExample.lean#L114)

```text
AC.Lines.linesMoment : (∀ (i : Bool), AC.Matching (AC.Lines.F i)) ∧
  AC.Psi (fun x => AC.Lines.M) Finset.univ (fun x => 1 / 2) (fun x => 1 / 15) ↑AC.Lines.k = 8 / 75 ∧
    (AC.E AC.Lines.twoEvents (AC.onGrid AC.Lines.M fun x => 1 / 2) (AC.past AC.Lines.k) fun x =>
        AC.alpha AC.Lines.twoEvents AC.Lines.k x ^ 2) ≤
      8 / 75
#print axioms AC.Lines.linesMoment
'AC.Lines.linesMoment' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F3 · `AC.Grid.pair_identity`

```text
#print axioms AC.Grid.pair_identity
'AC.Grid.pair_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两条互不相交的线具有正的 trace 乘积期望。选取共同剩余类 (0,0)，两个 K 都严格为正。

共用前文实例 `AC.Lines.linesEquation`。

## F3 · `AC.Grid.pair_le`

```text
#print axioms AC.Grid.pair_le
'AC.Grid.pair_le' depends on axioms: [propext, Classical.choice, Quot.sound]
```

D=9，两个 H_{p|d} 均为 5，W=W′=1/15。证明 0 < 期望 ≤ 1/75。

共用前文实例 `AC.Lines.linesEquation`。

## F3 · `AC.second_le_phi`

```text
#print axioms AC.second_le_phi
'AC.second_le_phi' depends on axioms: [propext, Classical.choice, Quot.sound]
```

不相交的两线均有正的 trace，测试含两种顺序的配对。

共用前文实例 `AC.Lines.linesMoment`。

## F3 · `AC.phi_le_psi`

```text
#print axioms AC.phi_le_psi
'AC.phi_le_psi' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两条线给出两条对角项和两条有序交叉项，合计 8/75。

共用前文实例 `AC.Lines.linesMoment`。

## F3 · `AC.subfamily_second`

```text
#print axioms AC.subfamily_second
'AC.subfamily_second' depends on axioms: [propext, Classical.choice, Quot.sound]
```

把完整律特化为线族生成的律，验证本定理的推论。

共用前文实例 `AC.Lines.linesMoment`。

## F3 · `AC.second_le_psi`

```text
#print axioms AC.second_le_psi
'AC.second_le_psi' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 15 两线在第 5 块同时计费，δ=1/2，J={3}，Ψ=8/75。第二个实例排除了把比例乘积误换成同点相交。

共用前文实例 `AC.Lines.linesMoment`。

共用前文实例 `AC.Lines.linesEquation`。

## F4 · `AC.IP.v2`

```text
#print axioms AC.IP.v2
'AC.IP.v2' depends on axioms: [propext, Classical.choice, Quot.sound]
```

核验 31−1 的 2 进指数等于 1。

[`AC.Small.inertExamples`](A303656lean/SmallPrimes.lean#L53)

```text
AC.Small.inertExamples : (AC.Small.p7.h = 3 ∧ AC.Small.p7.g = 3) ∧
  (AC.Small.p19.h = 9 ∧ AC.Small.p19.g = 9) ∧
    (AC.Small.p31.h = 15 ∧ AC.Small.p31.g = 3) ∧
      (AC.Small.p43.h = 21 ∧ AC.Small.p43.g = 21) ∧
        Odd AC.Small.p31.h ∧
          Odd AC.Small.p31.g ∧
            AC.Small.p31.h ∣ 15 ∧
              AC.Small.p31.g ∣ 15 ∧
                AC.Small.p31.grid.primes.Nonempty ∧
                  (∀ j ∈ AC.Small.p31.grid.primes, Odd j) ∧
                    (↑AC.Small.p31 - 1).factorization 2 = 1 ∧ AC.value 7 (0, 1) 2 2 = 0
#print axioms AC.Small.inertExamples
'AC.Small.inertExamples' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F4 · `AC.IP.periods`

```text
#print axioms AC.IP.periods
'AC.IP.periods' depends on axioms: [propext, Classical.choice, Quot.sound]
```

以有限个正指数检验最小性，内核计算 7、19、31、43 的周期，结果依次为 (3,3)、(9,9)、(15,3)、(21,21)。

共用前文实例 `AC.Small.inertExamples`。

## F4 · `AC.IP.support_nonempty`

```text
#print axioms AC.IP.support_nonempty
'AC.IP.support_nonempty' depends on axioms: [propext, Classical.choice, Quot.sound]
```

31 的两轴深度不同，在其支撑上验证非空与逐个奇性。

共用前文实例 `AC.Small.inertExamples`。

## F4 · `AC.value_exp`

```text
#print axioms AC.value_exp
'AC.value_exp' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7、c=(0,1)、a=b=2 时值为零。

共用前文实例 `AC.Small.inertExamples`。
