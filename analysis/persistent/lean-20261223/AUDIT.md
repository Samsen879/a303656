# 公理与实例审计

在项目目录执行 `lake build && python3 -B code/audit.py --check`。下列文本直接来自 Lean 的 `#print axioms`，含传递依赖。脚本只接受 `propext`、`Classical.choice`、`Quot.sound` 或空集，并扫描项目 Lean 源文件。

共 550 个主定理条目，连同实例共检查 715 个不同声明。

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

## F1 · `AC.r_le`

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

## F1 · `AC.alpha_card`

```text
#print axioms AC.alpha_card
'AC.alpha_card' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两个布尔坐标中每一轮的覆盖比例均为 1/2，第二轮依赖第一轮。

[`AC.Coin.half`](A303656lean/Coin32.lean#L20)

```text
AC.Coin.half : ∀ (k : Bool) (x : AC.Point AC.Coin.G), AC.alpha AC.Coin.bad k x = 1 / 2
#print axioms AC.Coin.half
'AC.Coin.half' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F1 · `AC.preserve`

```text
#print axioms AC.preserve
'AC.preserve' depends on axioms: [propext, Classical.choice, Quot.sound]
```

前缀原子质量为 2/3，在带前缀依赖的第二轮后仍为 2/3。

共用前文实例 `AC.Coin.coinAtom`。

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

## F1 · `AC.E_restrict`

```text
#print axioms AC.E_restrict
'AC.E_restrict' depends on axioms: [propext, Classical.choice, Quot.sound]
```

第二轮依赖前缀。第一轮的好事件在两轮结束后仍有质量 2/3。

共用前文实例 `AC.Coin.twoCoins`。

共用前文实例 `AC.Coin.coinInflation`。

## F2 · `AC.inflate`

```text
#print axioms AC.inflate
'AC.inflate' depends on axioms: [propext, Classical.choice, Quot.sound]
```

第一位为假的指标函数只读第一位，后加一轮也仍有均匀均值 1/2、自适应均值 2/3。事件版由本函数版推出。

共用前文实例 `AC.Coin.coinInflation`。

## F2 · `AC.density_inflation`

```text
#print axioms AC.density_inflation
'AC.density_inflation' depends on axioms: [propext, Classical.choice, Quot.sound]
```

J 是两个坐标的真子集。该事件的质量为 2/3，恰等于 (4/3)·(1/2)，不需要再乘第二轮的因子 2。

共用前文实例 `AC.Coin.coinInflation`。

## F2 · `AC.uniformMass_eq`

```text
#print axioms AC.uniformMass_eq
'AC.uniformMass_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两坐标的真子积上只保留一个值，均匀质量 1/2，最终质量 2/3。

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

## F3 · `AC.frac_union`

```text
#print axioms AC.frac_union
'AC.frac_union' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两条平移不同的线以及真实的 7、19 同轮纤维。后者的两个比例是 2/9、4/81，并集为 7/27。

共用前文实例 `AC.Lines.linesMoment`。

[`AC.Small.fractions`](A303656lean/OneRound.lean#L84)

```text
AC.Small.fractions : ∀ (x : (AC.ambient AC.Small.both).States),
  AC.alpha (AC.Small.demo AC.Small.old) AC.Small.k3 x = 2 / 9 ∧
    AC.alpha (AC.Small.demo AC.Small.fresh) AC.Small.k3 x = 4 / 81 ∧
      AC.alpha (AC.Small.demo AC.Small.both) AC.Small.k3 x = 7 / 27
#print axioms AC.Small.fractions
'AC.Small.fractions' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F3 · `AC.one_sample`

```text
#print axioms AC.one_sample
'AC.one_sample' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7、c=01、z=0，任何低位延拓的新块条件比例均为 1/3。

[`AC.Small.seven_trace`](A303656lean/FibreExample.lean#L71)

```text
AC.Small.seven_trace : (∀ (u : (AC.Small.p7.grid.low 3).Torus),
    AC.Small.p7.N (0, 1) 0 3 u = min (AC.Small.p7.grid.primary 3).h (AC.Small.p7.grid.primary 3).g) ∧
  (∀ (x : AC.Small.p7.grid.States), ⋯.tau AC.Small.k7 (AC.Small.p7.fibre (0, 1) 0) x = 1 / 3) ∧
    AC.avg (⋯.tau AC.Small.k7 (AC.Small.p7.fibre (0, 1) 0)) = 1 / 3 ∧
      (AC.avg fun x => AC.bit (⋯.event (AC.Small.p7.fibre (0, 1) 0) x)) = 1 / 3
#print axioms AC.Small.seven_trace
'AC.Small.seven_trace' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F3 · `AC.two_samples`

```text
#print axioms AC.two_samples
'AC.two_samples' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两条线在同一个点互斥，但比例乘积的 Haar 均值严格为正。

共用前文实例 `AC.Lines.linesEquation`。

## F3 · `AC.Grid.Fits.replace`

```text
#print axioms AC.Grid.Fits.replace
'AC.Grid.Fits.replace' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7 的网格在自身及更大的 15×15 环面上检验完整投影。

共用前文实例 `AC.Small.seven_trace`。

[`AC.Small.seven_lift`](A303656lean/FibreExample.lean#L84)

```text
AC.Small.seven_lift : have M :=
  { h := 15, g := 15, hpos := AC.Small.seven_lift._proof_1, gpos := AC.Small.seven_lift._proof_1 };
∃ (h : AC.Small.p7.grid.Fits M),
  AC.Small.p7.grid.size < M.size ∧ (AC.avg fun x => AC.bit (h.event (AC.Small.p7.fibre (0, 1) 0) x)) = 1 / 3
#print axioms AC.Small.seven_lift
'AC.Small.seven_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F3 · `AC.Grid.Fits.trace_le`

```text
#print axioms AC.Grid.Fits.trace_le
'AC.Grid.Fits.trace_le' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7、c=01、z=0 时整线恰有 3 个点，比例 1/3 达到上界。

共用前文实例 `AC.Small.seven_trace`。

## F3 · `AC.Grid.grid_hits_le`

```text
#print axioms AC.Grid.grid_hits_le
'AC.Grid.grid_hits_le' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 7 的零目标给出满长切片，模 15 的两条线给出有 9 个共同低位的情形。

共用前文实例 `AC.Small.seven_trace`。

共用前文实例 `AC.Lines.linesEquation`。

## F3 · `AC.Grid.shared_lift`

```text
#print axioms AC.Grid.shared_lift
'AC.Grid.shared_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两条模 15 的线具有共同的模 3 低位，trace 乘积均值严格为正。

共用前文实例 `AC.Lines.linesEquation`。

## F3 · `AC.psi_onGrid`

```text
#print axioms AC.psi_onGrid
'AC.psi_onGrid' depends on axioms: [propext, Classical.choice, Quot.sound]
```

δ=1/2 的模 15 线对例给出 Ψ=8/75，schedule C 下 7 和 19 的总费用为 64/243。

共用前文实例 `AC.Lines.linesMoment`。

[`AC.Small.both_criterion`](A303656lean/CriterionExample.lean#L31)

```text
AC.Small.both_criterion : AC.ambient AC.Small.both = AC.Small.square9 ∧
  AC.tailBill AC.Small.both = 64 / 243 ∧
    AC.value ↑AC.Small.p7 (0, 0) 0 2 = AC.Small.targets AC.Small.p7 ∧
      AC.value ↑AC.Small.p19 (0, 0) 1 6 = AC.Small.targets AC.Small.p19 ∧
        (∀ p ∈ AC.Small.both, AC.value ↑p (0, 0) 0 0 ≠ AC.Small.targets p) ∧
          AC.Avoids (0, 0) AC.Small.both AC.Small.targets
#print axioms AC.Small.both_criterion
'AC.Small.both_criterion' depends on axioms: [propext, Classical.choice, Quot.sound]
```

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

## F4 · `AC.IP.fibre_nat`

```text
#print axioms AC.IP.fibre_nat
'AC.IP.fibre_nat' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7、c=(0,1)、z=0 时三点 (0,1)、(1,0)、(2,2) 都在纤维中，(0,0) 不在。第 0 行在自然数中恰为 b≡1 (mod 3)。

[`AC.Small.seven_line`](A303656lean/FibreExample.lean#L38)

```text
AC.Small.seven_line : AC.Small.p7.fibre (0, 1) 0 (0, 1) ∧
  AC.Small.p7.fibre (0, 1) 0 (1, 0) ∧
    AC.Small.p7.fibre (0, 1) 0 (2, 2) ∧
      ¬AC.Small.p7.fibre (0, 1) 0 (0, 0) ∧
        (∀ (a : ZMod AC.Small.p7.grid.h) (b b' : ZMod AC.Small.p7.grid.g),
            AC.Small.p7.fibre (0, 1) 0 (a, b) → AC.Small.p7.fibre (0, 1) 0 (a, b') → b = b') ∧
          ∀ (b : ℕ), AC.value 7 (0, 1) 0 b = 0 ↔ ↑b = 1
#print axioms AC.Small.seven_line
'AC.Small.seven_line' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F4 · `AC.IP.partition`

```text
#print axioms AC.IP.partition
'AC.IP.partition' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7、c=(0,1)、z=0 时三点 (0,1)、(1,0)、(2,2) 都在纤维中，(0,0) 不在。第 0 行在自然数中恰为 b≡1 (mod 3)。

共用前文实例 `AC.Small.seven_line`。

## F4 · `AC.IP.row_formula`

```text
#print axioms AC.IP.row_formula
'AC.IP.row_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7、c=(0,1)、z=0 时三点 (0,1)、(1,0)、(2,2) 都在纤维中，(0,0) 不在。第 0 行在自然数中恰为 b≡1 (mod 3)。

共用前文实例 `AC.Small.seven_line`。

## F4 · `AC.IP.fibre_matching`

```text
#print axioms AC.IP.fibre_matching
'AC.IP.fibre_matching' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7、c=(0,1)、z=0 时三点 (0,1)、(1,0)、(2,2) 都在纤维中，(0,0) 不在。第 0 行在自然数中恰为 b≡1 (mod 3)。

共用前文实例 `AC.Small.seven_line`。

## F4 · `AC.IP.row_class`

```text
#print axioms AC.IP.row_class
'AC.IP.row_class' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7、c=(0,1)、z=0 时三点 (0,1)、(1,0)、(2,2) 都在纤维中，(0,0) 不在。第 0 行在自然数中恰为 b≡1 (mod 3)。

共用前文实例 `AC.Small.seven_line`。

## F4 · `AC.IP.weight_eq`

```text
#print axioms AC.IP.weight_eq
'AC.IP.weight_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7 下 c=(0,1) 的权重为 1/3，c=(0,0) 则为 2/9。

[`AC.Small.seven_weight`](A303656lean/FibreExample.lean#L55)

```text
AC.Small.seven_weight : AC.Small.p7.omega (0, 1) 0 = 1 / 3 ∧
  AC.Small.p7.weight (0, 1) = 1 / 3 ∧
    AC.Small.p7.weight (0, 0) = 2 / 9 ∧ AC.Small.p7.weight (0, 1) = 1 / ↑AC.Small.p7.grid.H
#print axioms AC.Small.seven_weight
'AC.Small.seven_weight' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F4 · `AC.IP.weight_bound`

```text
#print axioms AC.IP.weight_bound
'AC.IP.weight_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

分别验证取等和严格不等的 parity class。

共用前文实例 `AC.Small.seven_weight`。

## F4 · `AC.IP.lifted_density`

```text
#print axioms AC.IP.lifted_density
'AC.IP.lifted_density' depends on axioms: [propext, Classical.choice, Quot.sound]
```

将 3 × 3 环面的零目标整线提升到 15 × 15，概率仍为 1/3。

共用前文实例 `AC.Small.seven_lift`。

## F4 · `AC.Grid.sliceCard_eq`

```text
#print axioms AC.Grid.sliceCard_eq
'AC.Grid.sliceCard_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

3 × 3 切片枚举对实际纤维得到 3 个点。

共用前文实例 `AC.Small.seven_trace`。

[`AC.Small.seven_count`](A303656lean/FibreExample.lean#L65)

```text
AC.Small.seven_count : ∀ (u : (AC.Small.p7.grid.low 3).Torus), AC.Small.p7.N (0, 1) 0 3 u = 3
#print axioms AC.Small.seven_count
'AC.Small.seven_count' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F4 · `AC.IP.count_bound`

```text
#print axioms AC.IP.count_bound
'AC.IP.count_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

3 × 3 切片包含整线，计数恰为 min(3,3)。

共用前文实例 `AC.Small.seven_trace`。

共用前文实例 `AC.Small.seven_count`。

## F4 · `AC.IP.trace_one`

```text
#print axioms AC.IP.trace_one
'AC.IP.trace_one' depends on axioms: [propext, Classical.choice, Quot.sound]
```

7 的唯一轮在所有状态上的 trace 均为 1/3，均值亦为 1/3。

共用前文实例 `AC.Small.seven_trace`。

共用前文实例 `AC.Small.seven_count`。

## F5 · `AC.avoids_iff`

```text
#print axioms AC.avoids_iff
'AC.avoids_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7,19 的固定 targets 分别为 3,1，c=00。两纤维分别含 (0,2)、(1,6)。两轴 lcm 均为 9，含两个有序交叉项的费用为 64/243。由判据得到避点，另证 (0,0) 实际可用。

共用前文实例 `AC.Small.both_criterion`。

## F5 · `AC.bill_eq`

```text
#print axioms AC.bill_eq
'AC.bill_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两素数面板的所有轮总和为 64/243；用完整历史对只含 19 的子面板计费，界仍为 4/243。

[`AC.Small.both_bill`](A303656lean/CriterionExample.lean#L25)

```text
AC.Small.both_bill : ∑ k, AC.κ (AC.schedC ↑k) * AC.Psi AC.IP.grid AC.Small.both AC.schedC AC.periodWeight ↑k = 64 / 243
#print axioms AC.Small.both_bill
'AC.Small.both_bill' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.both_history`](A303656lean/CriterionExample.lean#L54)

```text
AC.Small.both_history : have B := AC.rounds (AC.ambient AC.Small.both) (0, 0) AC.Small.both AC.Small.targets;
have δ := AC.onGrid (AC.ambient AC.Small.both) AC.schedC;
(∀ (k : (AC.ambient AC.Small.both).Ix),
    (AC.E B δ (AC.past k) fun x => AC.alpha B k x ^ 2) ≤
      AC.Phi (AC.ambient AC.Small.both) (0, 0) AC.Small.both AC.Small.targets AC.schedC k) ∧
  ∑ k,
      (AC.E B δ (AC.past k) fun x =>
          AC.alpha (AC.rounds (AC.ambient AC.Small.both) (0, 0) {AC.Small.p19} AC.Small.targets) k x ^ 2) /
        (4 * δ k * (1 - δ k)) ≤
    4 / 243
#print axioms AC.Small.both_history
'AC.Small.both_history' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F5 · `AC.second_le_Phi`

```text
#print axioms AC.second_le_Phi
'AC.second_le_Phi' depends on axioms: [propext, Classical.choice, Quot.sound]
```

7 与 19 在一个实际 lcm 环面上，先用全族历史证明 Φ 界，再取 19 的子族。

共用前文实例 `AC.Small.both_history`。

## F5 · `AC.Phi_le_Psi`

```text
#print axioms AC.Phi_le_Psi
'AC.Phi_le_Psi' depends on axioms: [propext, Classical.choice, Quot.sound]
```

以周期上界逐轮控制 Φ，得归一化 Φ 总和不超过 64/243。

[`AC.Small.both_phi`](A303656lean/CriterionExample.lean#L39)

```text
AC.Small.both_phi : ∑ k,
      AC.Phi (AC.ambient AC.Small.both) (0, 0) AC.Small.both AC.Small.targets AC.schedC k /
        (4 * AC.schedC ↑k * (1 - AC.schedC ↑k)) ≤
    64 / 243 ∧
  AC.Avoids (0, 0) AC.Small.both AC.Small.targets
#print axioms AC.Small.both_phi
'AC.Small.both_phi' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F5 · `AC.dcrit_phi`

```text
#print axioms AC.dcrit_phi
'AC.dcrit_phi' depends on axioms: [propext, Classical.choice, Quot.sound]
```

同轮的两个实际素数由 (6) 得共同避点，既有非空纤维也有严格余量。

共用前文实例 `AC.Small.both_phi`。

## F5 · `AC.subpanel_bound`

```text
#print axioms AC.subpanel_bound
'AC.subpanel_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

固定 7、19 的全体 targets 后，只用 19 的 Ψ 控制它自身的二阶费用。

共用前文实例 `AC.Small.both_history`。

## F5 · `AC.dcrit`

```text
#print axioms AC.dcrit
'AC.dcrit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7,19 的固定 targets 分别为 3,1，c=00。两纤维分别含 (0,2)、(1,6)。两轴 lcm 均为 9，含两个有序交叉项的费用为 64/243。由判据得到避点，另证 (0,0) 实际可用。

共用前文实例 `AC.Small.both_criterion`。

## F5 · `AC.dcrit_period`

```text
#print axioms AC.dcrit_period
'AC.dcrit_period' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7,19 的固定 targets 分别为 3,1，c=00。两纤维分别含 (0,2)、(1,6)。两轴 lcm 均为 9，含两个有序交叉项的费用为 64/243。由判据得到避点，另证 (0,0) 实际可用。

共用前文实例 `AC.Small.both_criterion`。

## F5 · `AC.finite_certificate`

```text
#print axioms AC.finite_certificate
'AC.finite_certificate' depends on axioms: [propext, Classical.choice, Quot.sound]
```

小截断 L=7 的前提在 Lean 中由 4/27 ≤ 0.892035 确认。未以此验证 L=10^7。

[`AC.Small.certificate7`](A303656lean/Prices.lean#L112)

```text
AC.Small.certificate7 : AC.tailBill (AC.initial 7) ≤ 892035 / 1000000 ∧ AC.Avoids (0, 0) {AC.Small.p7} AC.Small.targets
#print axioms AC.Small.certificate7
'AC.Small.certificate7' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F5 · `AC.extension12`

```text
#print axioms AC.extension12
'AC.extension12' depends on axioms: [propext, Classical.choice, Quot.sound]
```

旧 7、新 19 均在第 3 轮，两个平方根内分别为 4/27、4/243。

[`AC.Small.demo12`](A303656lean/ExtensionExample.lean#L13)

```text
AC.Small.demo12 : AC.secondBill (AC.Small.demo AC.Small.both) AC.Small.δ3 (AC.alpha (AC.Small.demo AC.Small.both)) ≤
  (√(4 / 27) + √(4 / 243)) ^ 2
#print axioms AC.Small.demo12
'AC.Small.demo12' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F5 · `AC.extension12_period`

```text
#print axioms AC.extension12_period
'AC.extension12_period' depends on axioms: [propext, Classical.choice, Quot.sound]
```

用两个真实的非空纤维核验不同的二阶费用上界。

共用前文实例 `AC.Small.demo12`。

## F5 · `AC.pos_split`

```text
#print axioms AC.pos_split
'AC.pos_split' depends on axioms: [propext, Classical.choice, Quot.sound]
```

在新旧真实覆盖比例上应用 l=78/100 的拆分。

[`AC.Small.demo14`](A303656lean/ExtensionExample.lean#L30)

```text
AC.Small.demo14 : ∑ k,
      AC.mass (AC.Small.demo AC.Small.both) AC.Small.δ3 (AC.through k) (AC.Small.demo AC.Small.both k) ≤
    798137 / 1000000 + 4 / 243 / (1 - 78 / 100) ∧
  798137 / 1000000 + 4 / 243 / (1 - 78 / 100) < 1 ∧ AC.Avoids (0, 0) (AC.Small.old ∪ AC.Small.fresh) AC.Small.targets
#print axioms AC.Small.demo14
'AC.Small.demo14' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F5 · `AC.extension14`

```text
#print axioms AC.extension14
'AC.extension14' depends on axioms: [propext, Classical.choice, Quot.sound]
```

O={7},V={19}。由旧组自身费用给出满足要求的 K，完整历史下总坏质量上界严格小于 1。

共用前文实例 `AC.Small.demo14`。

## F5 · `AC.extension44`

```text
#print axioms AC.extension44
'AC.extension44' depends on axioms: [propext, Classical.choice, Quot.sound]
```

旧、新均非空，旧证书由 4/27 除以 0.78 控制，新费用 4/243 < 0.044。

共用前文实例 `AC.Small.demo14`。

## F5 · `AC.from_tail`

```text
#print axioms AC.from_tail
'AC.from_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
```

L=7，所要求的面板为 {7,19}，所有 parity 与 targets 的两项前提和结论都已证。

[`AC.Small.restricted_tail`](A303656lean/ExtensionExample.lean#L50)

```text
AC.Small.restricted_tail : (∀ (c : AC.Parity) (z : AC.Targets),
    AC.oldCharge (AC.ambient (AC.initial 7 ∪ AC.afterCut 7 AC.Small.both)) c z (AC.initial 7)
        (AC.afterCut 7 AC.Small.both) AC.schedC (78 / 100) ≤
      798137 / 1000000) ∧
  AC.tailBill (AC.afterCut 7 AC.Small.both) < 44 / 1000 ∧
    ∀ (c : AC.Parity) (U : AC.Panel) (z : AC.Targets), U = AC.Small.both → AC.Avoids c U z
#print axioms AC.Small.restricted_tail
'AC.Small.restricted_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F5 · `AC.tail_implies_N`

```text
#print axioms AC.tail_implies_N
'AC.tail_implies_N' depends on axioms: [propext, Classical.choice, Quot.sound]
```

这条闭合的条件命题不另作无条件结果。非空性实例对其参数化定理 from_tail 取 L=7、面板 {7,19}。验证全称特化的全部前提会要求解开放的 T，未作此断言。

共用前文实例 `AC.Small.restricted_tail`。

## F5 · `AC.first_fraction`

```text
#print axioms AC.first_fraction
'AC.first_fraction' depends on axioms: [propext, Classical.choice, Quot.sound]
```

直接内核计算 9 × 9 的三个覆盖数 18,4,21。

共用前文实例 `AC.Small.fractions`。

## F5 · `AC.Small.fractions`

```text
#print axioms AC.Small.fractions
'AC.Small.fractions' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两子面板各自覆盖率为 2/9 与 4/81，并集为 7/27。

[`AC.Small.adaptive_values`](A303656lean/OneRound.lean#L98)

```text
AC.Small.adaptive_values : AC.mass (AC.Small.demo AC.Small.old) AC.Small.δ3 (AC.through AC.Small.k3)
      (AC.Small.demo AC.Small.old AC.Small.k3) =
    0 ∧
  AC.mass (AC.Small.demo AC.Small.both) AC.Small.δ3 (AC.through AC.Small.k3) (AC.Small.demo AC.Small.both AC.Small.k3) =
      1 / 81 ∧
    AC.secondBill (AC.Small.demo AC.Small.both) AC.Small.δ3 (AC.alpha (AC.Small.demo AC.Small.fresh)) = 64 / 19683 ∧
      64 / 19683 < 1 / 81
#print axioms AC.Small.adaptive_values
'AC.Small.adaptive_values' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F5 · `AC.Small.adaptive_values`

```text
#print axioms AC.Small.adaptive_values
'AC.Small.adaptive_values' depends on axioms: [propext, Classical.choice, Quot.sound]
```

旧坏质量为 0，并集坏质量 1/81，严格大于新组二阶费用 64/19683。

共用前文实例 `AC.Small.fractions`。

## F6 · `AC.Grid.C_eq_star`

```text
#print axioms AC.Grid.C_eq_star
'AC.Grid.C_eq_star' depends on axioms: [propext, Classical.choice, Quot.sound]
```

7 与 19 的同轮交叉项为 1/27，自配对 7 的费用在乘 κ 前为 1/9。

[`AC.Small.price719`](A303656lean/CellExample.lean#L50)

```text
AC.Small.price719 : AC.Small.p7.grid.C AC.Small.p19.grid 3 (1 / ↑AC.Small.p7.grid.H) (1 / ↑AC.Small.p19.grid.H) =
    1 / 27 ∧
  AC.Small.p7.grid.star AC.Small.p19.grid 3 = 1 / 27 ∧
    AC.Small.p7.grid.star AC.Small.p7.grid 3 = 1 / 9 ∧ AC.Small.p7.grid.core AC.Small.p7.grid 3 = 1 / 9
#print axioms AC.Small.price719
'AC.Small.price719' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Grid.star_diag`

```text
#print axioms AC.Grid.star_diag
'AC.Grid.star_diag' depends on axioms: [propext, Classical.choice, Quot.sound]
```

7 与 19 的同轮交叉项为 1/27，自配对 7 的费用在乘 κ 前为 1/9。

共用前文实例 `AC.Small.price719`。

## F6 · `AC.Grid.D_decompose`

```text
#print axioms AC.Grid.D_decompose
'AC.Grid.D_decompose' depends on axioms: [propext, Classical.choice, Quot.sound]
```

7 与 19 的同轮交叉项为 1/27，自配对 7 的费用在乘 κ 前为 1/9。

共用前文实例 `AC.Small.price719`。

## F6 · `AC.round_E4`

```text
#print axioms AC.round_E4
'AC.round_E4' depends on axioms: [propext, Classical.choice, Quot.sound]
```

有限面板从 {7} 扩张到 {7,19}，费用由 4/27 严格增至 64/243。

[`AC.Small.strict719`](A303656lean/CellExample.lean#L61)

```text
AC.Small.strict719 : AC.Beyond 3 AC.Small.both ∧
  AC.tailBill {AC.Small.p7} = 4 / 27 ∧
    AC.tailBill AC.Small.both = 64 / 243 ∧
      AC.tailBill {AC.Small.p7} < AC.tailBill AC.Small.both ∧
        AC.tailBill AC.Small.both = AC.cellBill (AC.cells 9) (AC.multiplicity AC.Small.both) ∧
          ∀ (M : ℕ), 9 ≤ M → AC.Small.both ⊆ AC.jointCut 3 M
#print axioms AC.Small.strict719
'AC.Small.strict719' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.tailBill_pairs`

```text
#print axioms AC.tailBill_pairs
'AC.tailBill_pairs' depends on axioms: [propext, Classical.choice, Quot.sound]
```

有限面板从 {7} 扩张到 {7,19}，费用由 4/27 严格增至 64/243。

共用前文实例 `AC.Small.strict719`。

## F6 · `AC.group_cells`

```text
#print axioms AC.group_cells
'AC.group_cells' depends on axioms: [propext, Classical.choice, Quot.sound]
```

有限面板从 {7} 扩张到 {7,19}，费用由 4/27 严格增至 64/243。

共用前文实例 `AC.Small.strict719`。

## F6 · `AC.self_cell`

```text
#print axioms AC.self_cell
'AC.self_cell' depends on axioms: [propext, Classical.choice, Quot.sound]
```

取形式格 (3,3) 和重数 2，得到四倍单次费用。此模型重数未主张来自两个实际素数。

[`AC.Small.duplicate_cell`](A303656lean/CellExample.lean#L83)

```text
AC.Small.duplicate_cell : 2 * 2 * AC.Small.square3.edge AC.Small.square3 = 4 * (4 / 27)
#print axioms AC.Small.duplicate_cell
'AC.Small.duplicate_cell' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.tailBill_strict`

```text
#print axioms AC.tailBill_strict
'AC.tailBill_strict' depends on axioms: [propext, Classical.choice, Quot.sound]
```

有限面板从 {7} 扩张到 {7,19}，费用由 4/27 严格增至 64/243。

共用前文实例 `AC.Small.strict719`。

## F6 · `AC.inert_above`

```text
#print axioms AC.inert_above
'AC.inert_above' depends on axioms: [propext, Classical.choice, Quot.sound]
```

19 是严格大于 7 的新惰性素数。

共用前文实例 `AC.Small.strict719`。

## F6 · `AC.strict_iff_weak`

```text
#print axioms AC.strict_iff_weak
'AC.strict_iff_weak' depends on axioms: [propext, Classical.choice, Quot.sound]
```

截断 L=3、M=3 恰含 7，唯一非空格 (3,3) 的精确计数为 1，总费用 4/27。取 b=4/27，较大截断会使两种全称界都失效。

[`AC.Small.cut_example`](A303656lean/CellExample.lean#L73)

```text
AC.Small.cut_example : AC.jointCut 3 3 = {AC.Small.p7} ∧
  AC.nativeCount 3 AC.Small.square3 = 1 ∧
    AC.cellBill (AC.cells 3) (AC.nativeCount 3) = 4 / 27 ∧
      ¬AC.TailBound 3 (4 / 27) ∧ ¬∀ (M : ℕ), 1 ≤ M → AC.cellBill (AC.cells M) (AC.nativeCount 3) ≤ 4 / 27
#print axioms AC.Small.cut_example
'AC.Small.cut_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.mem_dividing`

```text
#print axioms AC.mem_dividing
'AC.mem_dividing' depends on axioms: [propext, Classical.choice, Quot.sound]
```

截断 L=3、M=3 恰含 7，唯一非空格 (3,3) 的精确计数为 1，总费用 4/27。

共用前文实例 `AC.Small.cut_example`。

## F6 · `AC.mem_jointCut`

```text
#print axioms AC.mem_jointCut
'AC.mem_jointCut' depends on axioms: [propext, Classical.choice, Quot.sound]
```

截断 L=3、M=3 恰含 7，唯一非空格 (3,3) 的精确计数为 1，总费用 4/27。

共用前文实例 `AC.Small.cut_example`。

## F6 · `AC.jointCut_bill`

```text
#print axioms AC.jointCut_bill
'AC.jointCut_bill' depends on axioms: [propext, Classical.choice, Quot.sound]
```

截断 L=3、M=3 恰含 7，唯一非空格 (3,3) 的精确计数为 1，总费用 4/27。

共用前文实例 `AC.Small.cut_example`。

## F6 · `AC.tail_iff_joint`

```text
#print axioms AC.tail_iff_joint
'AC.tail_iff_joint' depends on axioms: [propext, Classical.choice, Quot.sound]
```

截断 L=3、M=3 恰含 7，唯一非空格 (3,3) 的精确计数为 1，总费用 4/27。并验证 b=4/27 时等价两侧均为假。

共用前文实例 `AC.Small.cut_example`。

## F6 · `AC.sum_orders`

```text
#print axioms AC.sum_orders
'AC.sum_orders' depends on axioms: [propext, Classical.choice, Quot.sound]
```

gcd(9⁹−1,25⁹−1)=1064，其中 7 与 19 都被 W 计入。精确阶 (9,9) 只保留 19，Möbius 和为 1。

[`AC.Small.inversion9`](A303656lean/NativeExample.lean#L52)

```text
AC.Small.inversion9 : AC.jointGcd 9 9 = 1064 ∧
  AC.Wcount 3 9 9 = 2 ∧
    AC.E1 3 AC.Small.square9 = 1 ∧
      AC.cycloCell 3 9 9 = {AC.Small.p19} ∧
        ∑ a ∈ Nat.divisors 9, ∑ b ∈ Nat.divisors 9, AC.mu (9 / a) * AC.mu (9 / b) * AC.Wcount 3 a b = 1
#print axioms AC.Small.inversion9
'AC.Small.inversion9' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.E1_exact`

```text
#print axioms AC.E1_exact
'AC.E1_exact' depends on axioms: [propext, Classical.choice, Quot.sound]
```

gcd(9⁹−1,25⁹−1)=1064，其中 7 与 19 都被 W 计入。精确阶 (9,9) 只保留 19，Möbius 和为 1。

共用前文实例 `AC.Small.inversion9`。

## F6 · `AC.dvd_cyclo_iff`

```text
#print axioms AC.dvd_cyclo_iff
'AC.dvd_cyclo_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

gcd(9⁹−1,25⁹−1)=1064，其中 7 与 19 都被 W 计入。精确阶 (9,9) 只保留 19，Möbius 和为 1。

共用前文实例 `AC.Small.inversion9`。

## F6 · `AC.E1_cyclo`

```text
#print axioms AC.E1_cyclo
'AC.E1_cyclo' depends on axioms: [propext, Classical.choice, Quot.sound]
```

gcd(9⁹−1,25⁹−1)=1064，其中 7 与 19 都被 W 计入。精确阶 (9,9) 只保留 19，Möbius 和为 1。

共用前文实例 `AC.Small.inversion9`。

## F6 · `AC.stair_square`

```text
#print axioms AC.stair_square
'AC.stair_square' depends on axioms: [propext, Classical.choice, Quot.sound]
```

三个断点 3、2、2，系数 1、2、2。平方阶梯积分为 2·25+1·1=51。

[`AC.Small.stair_example`](A303656lean/EnergyExample.lean#L19)

```text
AC.Small.stair_example : (AC.stepIntegral (Finset.image AC.Small.heights Finset.univ) fun z =>
    (∑ i, AC.Small.weights i * AC.bit (z ≤ AC.Small.heights i)) ^ 2) =
  51
#print axioms AC.Small.stair_example
'AC.Small.stair_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.cancel_axis`

```text
#print axioms AC.cancel_axis
'AC.cancel_axis' depends on axioms: [propext, Classical.choice, Quot.sound]
```

u=9 取 d=3 或 9，两个和分别为 0、1。r=3、de=1、M=15 时剩余和为 3/4。

[`AC.Small.cancellation_example`](A303656lean/EnergyExample.lean#L49)

```text
AC.Small.cancellation_example : (∑ a ∈ AC.upto 9, if a * 3 ∣ 9 then AC.mu a else 0) = 0 ∧
  (∑ a ∈ AC.upto 9, if a * 9 ∣ 9 then AC.mu a else 0) = 1 ∧
    (1 / AC.I 1 * ∑ f ∈ AC.upto 15, if f ∣ 3 then if f.Coprime 1 then AC.mu f * AC.deltaProd f else 0 else 0) = 3 / 4
#print axioms AC.Small.cancellation_example
'AC.Small.cancellation_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.cancel_shared`

```text
#print axioms AC.cancel_shared
'AC.cancel_shared' depends on axioms: [propext, Classical.choice, Quot.sound]
```

u=9 取 d=3 或 9，两个和分别为 0、1。r=3、de=1、M=15 时剩余和为 3/4。

共用前文实例 `AC.Small.cancellation_example`。

## F6 · `AC.Energy.collapse`

```text
#print axioms AC.Energy.collapse
'AC.Energy.collapse' depends on axioms: [propext, Classical.choice, Quot.sound]
```

水平 15 × 5 与垂直 5 × 15 的形式阶格在 k=5 时同轴 gcd 均为 1，公共低位仍含素数 3。五重和精确得到 4/675。

[`AC.Small.opposite_axes`](A303656lean/EnergyExample.lean#L41)

```text
AC.Small.opposite_axes : (AC.Small.horizontal.shared AC.Small.vertical 5).size = 1 ∧
  (AC.Small.horizontal.remD 5).gcd (AC.Small.vertical.remD 5) = 3 ∧
    AC.Energy.sum5 15 (AC.Energy.packet AC.Small.horizontal AC.Small.vertical (fun x => 1) 5) = 4 / 675
#print axioms AC.Small.opposite_axes
'AC.Small.opposite_axes' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Energy.signed_pair`

```text
#print axioms AC.Energy.signed_pair
'AC.Energy.signed_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
```

水平 15 × 5 与垂直 5 × 15 的形式阶格在 k=5 时同轴 gcd 均为 1，公共低位仍含素数 3。五重和精确得到 4/675。

共用前文实例 `AC.Small.opposite_axes`。

## F6 · `AC.Energy.integral_square`

```text
#print axioms AC.Energy.integral_square
'AC.Energy.integral_square' depends on axioms: [propext, Classical.choice, Quot.sound]
```

先验证重复断点，再把同一条恒等式用于真实周期面板。

共用前文实例 `AC.Small.stair_example`。

[`AC.Small.E2_example`](A303656lean/EnergyExample.lean#L58)

```text
AC.Small.E2_example : AC.Energy.J 9 (AC.multiplicity AC.Small.both) = 64 / 243 ∧
  AC.Energy.J 3 (AC.E1 3) = 4 / 27 ∧ ¬AC.Energy.EqualCondition 3 (4 / 27)
#print axioms AC.Small.E2_example
'AC.Small.E2_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Energy.J_eq`

```text
#print axioms AC.Energy.J_eq
'AC.Energy.J_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

面板 {7,19} 取 M=9 得 64/243。下截断 3 取 M=3 得 4/27。另证较大的 M 会使阈值 4/27 失效。

共用前文实例 `AC.Small.E2_example`。

## F6 · `AC.Energy.E2_finite`

```text
#print axioms AC.Energy.E2_finite
'AC.Energy.E2_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
```

面板 {7,19} 取 M=9 得 64/243。下截断 3 取 M=3 得 4/27。另证较大的 M 会使阈值 4/27 失效。另取 p=10000019，核验证明其在实际尾部、费用为正且两式相等。

共用前文实例 `AC.Small.E2_example`。

[`AC.Small.actual_tail_nonempty`](A303656lean/EnergyExample.lean#L70)

```text
AC.Small.actual_tail_nonempty : AC.Beyond (10 ^ 7) {AC.Small.large} ∧
  0 < AC.tailBill {AC.Small.large} ∧
    AC.Energy.J AC.Small.large.grid.D (AC.multiplicity {AC.Small.large}) = AC.tailBill {AC.Small.large}
#print axioms AC.Small.actual_tail_nonempty
'AC.Small.actual_tail_nonempty' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Energy.P05`

```text
#print axioms AC.Energy.P05
'AC.Energy.P05' depends on axioms: [propext, Classical.choice, Quot.sound]
```

面板 {7,19} 取 M=9 得 64/243。下截断 3 取 M=3 得 4/27。另证较大的 M 会使阈值 4/27 失效。

共用前文实例 `AC.Small.E2_example`。

## F6 · `AC.Energy.T_iff_equal`

```text
#print axioms AC.Energy.T_iff_equal
'AC.Energy.T_iff_equal' depends on axioms: [propext, Classical.choice, Quot.sound]
```

参数化版本有已知数值的小面板实例，原截断下还直接验证惰性素数 10000019 给出的非空面板有正费用且符合 (E2)。

共用前文实例 `AC.Small.E2_example`。

共用前文实例 `AC.Small.actual_tail_nonempty`。

## F6 · `AC.Positive.b_pos`

```text
#print axioms AC.Positive.b_pos
'AC.Positive.b_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
```

核对 b(3,3) 的角项及 b(2,1)、b(9,15)、b(37,1) 的正性。

[`AC.Small.coeff_example`](A303656lean/PlusExample.lean#L14)

```text
AC.Small.coeff_example : AC.Positive.b 3 3 = 3 / 4 * (√3 - 1) ^ 2 + 1 / 4 ∧
  0 < AC.Positive.b 3 3 ∧ 0 < AC.Positive.b 2 1 ∧ 0 < AC.Positive.b 9 15 ∧ 0 < AC.Positive.b 37 1
#print axioms AC.Small.coeff_example
'AC.Small.coeff_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Positive.cap_bound`

```text
#print axioms AC.Positive.cap_bound
'AC.Positive.cap_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=31 时 h=15、g=3。单素数费用正且受正平方和控制。

[`AC.Small.nonSquare31`](A303656lean/PlusExample.lean#L35)

```text
AC.Small.nonSquare31 : AC.Small.p31.h ≠ AC.Small.p31.g ∧
  0 < AC.tailBill {AC.Small.p31} ∧
    AC.tailBill {AC.Small.p31} ≤ AC.Positive.Tplus 15 (AC.multiplicity {AC.Small.p31}) ∧
      AC.Positive.Z (AC.row (AC.cells 15) 5) (AC.multiplicity {AC.Small.p31}) 5 2 1 = 0
#print axioms AC.Small.nonSquare31
'AC.Small.nonSquare31' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Positive.cap_exact`

```text
#print axioms AC.Positive.cap_exact
'AC.Positive.cap_exact' depends on axioms: [propext, Classical.choice, Quot.sound]
```

{7,19} 的阶为 (3,3) 与 (9,9)，同一 top 包含两个交叉方向。

[`AC.Small.E3_example`](A303656lean/PlusExample.lean#L23)

```text
AC.Small.E3_example : AC.Positive.Tplus 9 (AC.multiplicity AC.Small.both) = 64 / 243 ∧
  AC.Positive.Tplus 3 (AC.E1 3) = 4 / 27 ∧
    AC.Positive.Tplus 3 (AC.E1 3) ≤ AC.Positive.Tplus 9 (AC.E1 3) ∧ ¬AC.Positive.PlusCondition 3 (4 / 27)
#print axioms AC.Small.E3_example
'AC.Small.E3_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Positive.Z_zero`

```text
#print axioms AC.Positive.Z_zero
'AC.Positive.Z_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
```

(d,e)=(2,1) 的 Z 在真实 p=31 所在截断行消失。

共用前文实例 `AC.Small.nonSquare31`。

## F6 · `AC.Positive.E3_bound`

```text
#print axioms AC.Positive.E3_bound
'AC.Positive.E3_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=31 的非等阶实例及超过 10⁷ 的真实 p=10000019 单点下界。

共用前文实例 `AC.Small.nonSquare31`。

[`AC.Small.positive_cut_example`](A303656lean/PlusExample.lean#L50)

```text
AC.Small.positive_cut_example : AC.Beyond (10 ^ 7) {AC.Small.large} ∧
  0 < AC.tailBill {AC.Small.large} ∧
    AC.tailBill {AC.Small.large} ≤ AC.Positive.Tplus AC.Small.large.grid.D (AC.E1 (10 ^ 7))
#print axioms AC.Small.positive_cut_example
'AC.Small.positive_cut_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Positive.E3_panel`

```text
#print axioms AC.Positive.E3_panel
'AC.Positive.E3_panel' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实不等阶面板的正费用及上界。

共用前文实例 `AC.Small.nonSquare31`。

## F6 · `AC.Positive.E3_equal_panel`

```text
#print axioms AC.Positive.E3_equal_panel
'AC.Positive.E3_equal_panel' depends on axioms: [propext, Classical.choice, Quot.sound]
```

{7,19} 与 L=3、M=3 的完整截断分别取 64/243 与 4/27。

共用前文实例 `AC.Small.E3_example`。

## F6 · `AC.Positive.E3_mono`

```text
#print axioms AC.Positive.E3_mono
'AC.Positive.E3_mono' depends on axioms: [propext, Classical.choice, Quot.sound]
```

L=3 时 M 从 3 增加到 9，核对单调性及 3 处的非零值。

共用前文实例 `AC.Small.E3_example`。

## F6 · `AC.Positive.plus_implies_equal`

```text
#print axioms AC.Positive.plus_implies_equal
'AC.Positive.plus_implies_equal' depends on axioms: [propext, Classical.choice, Quot.sound]
```

实证非空有限截断，L=3、t=4/27 的全称估计为假。未证明开放的全称 S₊ 前提。

共用前文实例 `AC.Small.E3_example`。

共用前文实例 `AC.Small.positive_cut_example`。

## F6 · `AC.Positive.plus_implies_T`

```text
#print axioms AC.Positive.plus_implies_T
'AC.Positive.plus_implies_T' depends on axioms: [propext, Classical.choice, Quot.sound]
```

以 p=10000019 证原门槛以上的实际非空截断。全称输入未解，实例只验证有限归约和小门槛反例。

共用前文实例 `AC.Small.positive_cut_example`。

共用前文实例 `AC.Small.E3_example`。

## F6 · `AC.Energy.E5_finite`

```text
#print axioms AC.Energy.E5_finite
'AC.Energy.E5_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
```

{7,19} 的同格费用严格正，且至多 64/243。

[`AC.Small.E5_example`](A303656lean/DiagonalExample.lean#L52)

```text
AC.Small.E5_example : ∑ A ∈ AC.cells 9, AC.Energy.selfCost A (AC.multiplicity AC.Small.both) ≤ 64 / 243 ∧
  0 < ∑ A ∈ AC.cells 9, AC.Energy.selfCost A (AC.multiplicity AC.Small.both)
#print axioms AC.Small.E5_example
'AC.Small.E5_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Energy.E5`

```text
#print axioms AC.Energy.E5
'AC.Energy.E5' depends on axioms: [propext, Classical.choice, Quot.sound]
```

有限面板下界及 N=405 的非空单格，未以实例声称证明全称 T。

共用前文实例 `AC.Small.E5_example`。

[`AC.Small.E7_example`](A303656lean/DiagonalExample.lean#L37)

```text
AC.Small.E7_example : AC.Small.p811 ∈ AC.nativeCell 3 (AC.Energy.square35 4) ∧
  AC.multiplicity {AC.Small.p811} (AC.Energy.square35 4) = 1 ∧
    AC.Energy.selfCost (AC.Energy.square35 4) (AC.multiplicity {AC.Small.p811}) < 11 / 250 ∧
      AC.multiplicity {AC.Small.p811} (AC.Energy.square35 4) <
        √(11 / 250 * ↑(5 * 3 ^ 4) * 5 / (AC.κ (AC.schedC 5) * AC.I 3))
#print axioms AC.Small.E7_example
'AC.Small.E7_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Energy.square35_lt`

```text
#print axioms AC.Energy.square35_lt
'AC.Energy.square35_lt' depends on axioms: [propext, Classical.choice, Quot.sound]
```

811 的 9、25 均有阶 405。单点计数为 1，在原阈值下验证单格费用及根号界。

共用前文实例 `AC.Small.E7_example`。

## F6 · `AC.Energy.E7`

```text
#print axioms AC.Energy.E7
'AC.Energy.E7' depends on axioms: [propext, Classical.choice, Quot.sound]
```

命题的条件性保留。有限例用 811 和计数 1 验证一般式 square35_lt，未假定该小素数超过 10⁷。

共用前文实例 `AC.Small.E7_example`。

## F6 · `AC.Positive.E8_finite`

```text
#print axioms AC.Positive.E8_finite
'AC.Positive.E8_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两单点面板的交叉界取等。

[`AC.Small.E8_example`](A303656lean/RemainderExample.lean#L12)

```text
AC.Small.E8_example : Disjoint {AC.Small.p7} {AC.Small.p19} ∧
  AC.Positive.Tplus 9 (AC.multiplicity {AC.Small.p7}) = 4 / 27 ∧
    AC.Positive.Tplus 9 (AC.multiplicity {AC.Small.p19}) = 4 / 243 ∧
      AC.tailBill AC.Small.both ≤ 4 / 27 + 2 * √(4 / 27 * (4 / 243)) + 4 / 243 ∧
        4 / 27 + 2 * √(4 / 27 * (4 / 243)) + 4 / 243 = AC.tailBill AC.Small.both ∧
          0 < (AC.E1 3 - AC.multiplicity {AC.Small.p7}) AC.Small.p19.grid
#print axioms AC.Small.E8_example
'AC.Small.E8_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Positive.E8_panels`

```text
#print axioms AC.Positive.E8_panels
'AC.Positive.E8_panels' depends on axioms: [propext, Classical.choice, Quot.sound]
```

U={7}、V={19}，β=η=4/27，ξ=4/243，右侧恰为 64/243。

共用前文实例 `AC.Small.E8_example`。

## F6 · `AC.Positive.E8`

```text
#print axioms AC.Positive.E8
'AC.Positive.E8' depends on axioms: [propext, Classical.choice, Quot.sound]
```

移除 p=7 后 19 所在格余量仍为正，实证有限拆分时 Cauchy 取等。没有假设剩余无限尾已获数值估计。

共用前文实例 `AC.Small.E8_example`。

## F6 · `AC.Grid.shape_unique`

```text
#print axioms AC.Grid.shape_unique
'AC.Grid.shape_unique' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实 p=31 时 (h,g)=(15,3)，对应 (a,b)=(1,5)、n=3。

[`AC.Small.Y1_example`](A303656lean/ShapeExample.lean#L29)

```text
AC.Small.Y1_example : AC.Small.p31 ∈ AC.Small.skew.Y1set 3 3 ∧
  AC.Small.p31.grid.shape = AC.Small.skew ∧
    AC.Small.p31.grid.n = 3 ∧ AC.Ratio.flat.C 3 9 = 1 ∧ AC.Small.p7 ∉ AC.Ratio.flat.Y1set 3 9
#print axioms AC.Small.Y1_example
'AC.Small.Y1_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Shape.Y1_mem`

```text
#print axioms AC.Shape.Y1_mem
'AC.Shape.Y1_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
```

31 落入 (1,5;3)，7 不在 (1,1;9)。

共用前文实例 `AC.Small.Y1_example`。

## F6 · `AC.Shape.Y1`

```text
#print axioms AC.Shape.Y1
'AC.Shape.Y1' depends on axioms: [propext, Classical.choice, Quot.sound]
```

C_(1,1)(9)=1，实际素数 19，排除阶只有 3 的 7。

共用前文实例 `AC.Small.Y1_example`。

## F6 · `AC.Grid.shape_axes`

```text
#print axioms AC.Grid.shape_axes
'AC.Grid.shape_axes' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=31，D=15，q=5，j=0，x=r=3。

[`AC.Small.shape31`](A303656lean/ShapeExample.lean#L17)

```text
AC.Small.shape31 : AC.Small.p31.grid.shape = AC.Small.skew ∧
  AC.Small.p31.grid.n = 3 ∧
    AC.Small.p31.grid.D = 15 ∧
      AC.Small.p31.grid.top = 5 ∧
        AC.Small.p31.grid.exponent 5 = 0 ∧ AC.Small.p31.grid.rest 5 = 3 ∧ AC.Small.p31.grid.remD 5 = 3
#print axioms AC.Small.shape31
'AC.Small.shape31' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Ratio.Y2`

```text
#print axioms AC.Ratio.Y2
'AC.Ratio.Y2' depends on axioms: [propext, Classical.choice, Quot.sound]
```

q=5、阶比 (1,5) 时 j=0 的权重 4/45。q=3、阶比 (1,1) 时 j=1 与 j=2 合并为 4/9。

[`AC.Small.Y2_example`](A303656lean/ShapeExample.lean#L61)

```text
AC.Small.Y2_example : 0 ∈ AC.Ratio.js AC.Small.skew 15 5 3 ∧
  AC.Ratio.W 15 5 (AC.Ratio.count (AC.multiplicity {AC.Small.p31})) AC.Small.skew 3 = 4 / 45 ∧
    1 ∈ AC.Ratio.js AC.Ratio.flat 9 3 1 ∧
      2 ∈ AC.Ratio.js AC.Ratio.flat 9 3 1 ∧
        AC.Ratio.W 9 3 (AC.Ratio.count (AC.multiplicity AC.Small.both)) AC.Ratio.flat 1 = 4 / 9
#print axioms AC.Small.Y2_example
'AC.Small.Y2_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Ratio.Y2_native`

```text
#print axioms AC.Ratio.Y2_native
'AC.Ratio.Y2_native' depends on axioms: [propext, Classical.choice, Quot.sound]
```

分别核验原生计数 1 和零指数、两种正指数的有限面板汇总。

共用前文实例 `AC.Small.Y1_example`。

共用前文实例 `AC.Small.Y2_example`。

## F6 · `AC.Ratio.numerator_shape`

```text
#print axioms AC.Ratio.numerator_shape
'AC.Ratio.numerator_shape' depends on axioms: [propext, Classical.choice, Quot.sound]
```

阶比 (1,5) 的真实格与等阶 (1,1) 两种非空情形。

共用前文实例 `AC.Small.shape31`。

[`AC.Small.E6_example`](A303656lean/EqualExample.lean#L12)

```text
AC.Small.E6_example : AC.Ratio.Acoef 9 3 (AC.Ratio.count (AC.multiplicity AC.Small.both)) 1 = 4 / 9 ∧
  AC.Ratio.scalar 9 (AC.Ratio.count (AC.multiplicity AC.Small.both)) = 64 / 243 ∧
    AC.Ratio.pairCost 9 3 (AC.Ratio.count (AC.multiplicity AC.Small.both)) AC.Ratio.flat AC.Ratio.flat = 16 / 81 ∧
      ∑ q ∈ AC.heads 9,
          AC.κ (AC.schedC q) *
            ∑ s ∈ AC.shapes 9,
              ∑ t ∈ AC.shapes 9, AC.Ratio.pairCost 9 q (AC.Ratio.count (AC.multiplicity AC.Small.both)) s t =
        64 / 243
#print axioms AC.Small.E6_example
'AC.Small.E6_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Ratio.cellBill_shapes`

```text
#print axioms AC.Ratio.cellBill_shapes
'AC.Ratio.cellBill_shapes' depends on axioms: [propext, Classical.choice, Quot.sound]
```

9 截断下的 7、19 面板，双线性费用恰为 64/243。

共用前文实例 `AC.Small.E6_example`。

## F6 · `AC.Ratio.E6_kernel`

```text
#print axioms AC.Ratio.E6_kernel
'AC.Ratio.E6_kernel' depends on axioms: [propext, Classical.choice, Quot.sound]
```

A₃,₁=4/9，对应 16/81 的平凡阶比核总和。

共用前文实例 `AC.Small.E6_example`。

## F6 · `AC.Ratio.E6_finite`

```text
#print axioms AC.Ratio.E6_finite
'AC.Ratio.E6_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
```

7、19 两个不同 j，共同 r=s=1，费用含两个交叉方向。

共用前文实例 `AC.Small.E6_example`。

## F6 · `AC.Ratio.E6_panel`

```text
#print axioms AC.Ratio.E6_panel
'AC.Ratio.E6_panel' depends on axioms: [propext, Classical.choice, Quot.sound]
```

{7,19} 的完整 scalar 与原费用相等。

共用前文实例 `AC.Small.E6_example`。

## F6 · `AC.Ratio.E6`

```text
#print axioms AC.Ratio.E6
'AC.Ratio.E6' depends on axioms: [propext, Classical.choice, Quot.sound]
```

实例验证有限等阶归约，不把全称 T 当作已证。

共用前文实例 `AC.Small.E6_example`。

## F6 · `AC.Ratio.split_low`

```text
#print axioms AC.Ratio.split_low
'AC.Ratio.split_low' depends on axioms: [propext, Classical.choice, Quot.sound]
```

S=9、q=5 时，21 的分解为 3·7。

[`AC.Small.split_example`](A303656lean/RatioExample.lean#L28)

```text
AC.Small.split_example : 21 ∈ AC.Ratio.lows 135 5 ∧
  3 ∈ AC.Ratio.smooth 135 9 ∧
    7 ∈ AC.Ratio.clean 135 9 5 ∧
      (∀ u ∈ AC.Ratio.smooth 135 9, ∀ z ∈ AC.Ratio.clean 135 9 5, u * z = 21 → u = 3 ∧ z = 7) ∧
        AC.Ratio.Gamma AC.Small.skew AC.Small.skew' 5 21 21 = 189 / 16
#print axioms AC.Small.split_example
'AC.Small.split_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Ratio.split_unique`

```text
#print axioms AC.Ratio.split_unique
'AC.Ratio.split_unique' depends on axioms: [propext, Classical.choice, Quot.sound]
```

验证 21 的所有合法分解均为 (3,7)。

共用前文实例 `AC.Small.split_example`。

## F6 · `AC.Ratio.Gamma_split`

```text
#print axioms AC.Ratio.Gamma_split
'AC.Ratio.Gamma_split' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实阶比 (1,5)、(9,5)，Γ(3,3)=9/4。形式值 21,21 给出 189/16。

共用前文实例 `AC.Small.split_example`。

[`AC.Small.skew_Gamma`](A303656lean/SkewPanel.lean#L58)

```text
AC.Small.skew_Gamma : AC.Ratio.Gamma AC.Small.skew AC.Small.skew' 5 3 3 = 9 / 4
#print axioms AC.Small.skew_Gamma
'AC.Small.skew_Gamma' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Ratio.J_local`

```text
#print axioms AC.Ratio.J_local
'AC.Ratio.J_local' depends on axioms: [propext, Classical.choice, Quot.sound]
```

算得 J(3)=5/4、J(9)=9/2、J(37)=35/2、J(27)=27/2。

[`AC.Small.coeff_single_example`](A303656lean/RatioExample.lean#L11)

```text
AC.Small.coeff_single_example : AC.Ratio.J 3 = 5 / 4 ∧
  AC.Ratio.J 9 = 9 / 2 ∧
    AC.Ratio.J 37 = 35 / 2 ∧ AC.Ratio.J 27 = 27 / 2 ∧ 0 < AC.Ratio.J 45 ∧ AC.Ratio.JS 9 3 = 2 ∧ AC.Ratio.JS 9 9 = 6
#print axioms AC.Small.coeff_single_example
'AC.Small.coeff_single_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Ratio.J_pos`

```text
#print axioms AC.Ratio.J_pos
'AC.Ratio.J_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
```

核对混合数 45 及两个 schedule 区段的素数。

共用前文实例 `AC.Small.coeff_single_example`。

## F6 · `AC.Ratio.X_expansion`

```text
#print axioms AC.Ratio.X_expansion
'AC.Ratio.X_expansion' depends on axioms: [propext, Classical.choice, Quot.sound]
```

在同 top 异阶比的 31、271 面板上，展开后的单方向费用为 4/405。

[`AC.Small.ratio_cross`](A303656lean/RatioExample.lean#L58)

```text
AC.Small.ratio_cross : ∀ (M : ℕ),
  135 ≤ M →
    AC.Ratio.Y3pair M 5 (AC.Ratio.count (AC.multiplicity AC.Small.uneven)) AC.Small.skew AC.Small.skew' = 4 / 405 ∧
      (∀ u ∈ AC.Ratio.smooth M (AC.Ratio.joint AC.Small.skew AC.Small.skew' 5),
          ∀ v ∈ AC.Ratio.smooth M (AC.Ratio.joint AC.Small.skew AC.Small.skew' 5),
            0 ≤
              AC.Ratio.outer M 5 (AC.Ratio.count (AC.multiplicity AC.Small.uneven)) AC.Small.skew AC.Small.skew' u v) ∧
        ∃ u ∈ AC.Ratio.smooth M (AC.Ratio.joint AC.Small.skew AC.Small.skew' 5),
          ∃ v ∈ AC.Ratio.smooth M (AC.Ratio.joint AC.Small.skew AC.Small.skew' 5),
            0 < AC.Ratio.outer M 5 (AC.Ratio.count (AC.multiplicity AC.Small.uneven)) AC.Small.skew AC.Small.skew' u v
#print axioms AC.Small.ratio_cross
'AC.Small.ratio_cross' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Ratio.outer_nonneg`

```text
#print axioms AC.Ratio.outer_nonneg
'AC.Ratio.outer_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
```

所有外层配对非负且存在严格正项，适用于任意 M≥135。

共用前文实例 `AC.Small.ratio_cross`。

## F6 · `AC.Ratio.Y3pair_eq`

```text
#print axioms AC.Ratio.Y3pair_eq
'AC.Ratio.Y3pair_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

(1,5) 到 (9,5) 单向费用 4/405，未乘 κ。

共用前文实例 `AC.Small.ratio_cross`。

## F6 · `AC.Ratio.Y3_finite`

```text
#print axioms AC.Ratio.Y3_finite
'AC.Ratio.Y3_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
```

31、271 的总费用为 128/2025。10000019 验证原门槛以上的真实非空情况。

[`AC.Small.Y3_example`](A303656lean/RatioExample.lean#L43)

```text
AC.Small.Y3_example : AC.Small.skew ≠ AC.Small.skew' ∧
  AC.Ratio.Y3 135 (AC.Ratio.count (AC.multiplicity AC.Small.uneven)) = 128 / 2025 ∧
    AC.Ratio.Y3 3 (AC.Ratio.native 3) = 4 / 27 ∧
      AC.Ratio.Y3 3 (AC.Ratio.native 3) ≤ AC.Ratio.Y3 9 (AC.Ratio.native 3) ∧ ¬AC.Ratio.RatioCondition 3 (4 / 27)
#print axioms AC.Small.Y3_example
'AC.Small.Y3_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.ratio_tail_nonempty`](A303656lean/RatioExample.lean#L51)

```text
AC.Small.ratio_tail_nonempty : AC.Beyond (10 ^ 7) {AC.Small.large} ∧
  0 < AC.Ratio.Y3 AC.Small.large.grid.D (AC.Ratio.count (AC.multiplicity {AC.Small.large})) ∧
    AC.Ratio.Y3 AC.Small.large.grid.D (AC.Ratio.count (AC.multiplicity {AC.Small.large})) ≤
      AC.Ratio.Y3 AC.Small.large.grid.D (AC.Ratio.native (10 ^ 7))
#print axioms AC.Small.ratio_tail_nonempty
'AC.Small.ratio_tail_nonempty' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Ratio.Y3_native`

```text
#print axioms AC.Ratio.Y3_native
'AC.Ratio.Y3_native' depends on axioms: [propext, Classical.choice, Quot.sound]
```

L=3、M=3 的原生截断费用为 4/27。

共用前文实例 `AC.Small.Y3_example`。

## F6 · `AC.Ratio.Y3_mono`

```text
#print axioms AC.Ratio.Y3_mono
'AC.Ratio.Y3_mono' depends on axioms: [propext, Classical.choice, Quot.sound]
```

验证原生 M=3 与 M=9 的比较。

共用前文实例 `AC.Small.Y3_example`。

## F6 · `AC.Ratio.P113`

```text
#print axioms AC.Ratio.P113
'AC.Ratio.P113' depends on axioms: [propext, Classical.choice, Quot.sound]
```

L=3、b=4/27 时全称条件不成立，真实非空例另核对 Y3_finite。

共用前文实例 `AC.Small.Y3_example`。

## F6 · `AC.Ratio.T_iff_ratio`

```text
#print axioms AC.Ratio.T_iff_ratio
'AC.Ratio.T_iff_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=10000019 的 (Y3) 严格正且包含于原门槛的完整截断，另有可逐项核验的低门槛实例。

共用前文实例 `AC.Small.ratio_tail_nonempty`。

共用前文实例 `AC.Small.Y3_example`。

## F6 · `AC.Ratio.JS_pos`

```text
#print axioms AC.Ratio.JS_pos
'AC.Ratio.JS_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
```

验证 JS 9 在 3、9 上分别等于 2、6。

共用前文实例 `AC.Small.coeff_single_example`。

## F6 · `AC.Ratio.JS_euler`

```text
#print axioms AC.Ratio.JS_euler
'AC.Ratio.JS_euler' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=3、S=9，以 Mathlib 的 Nat.totient 验证前两个素数幂。

共用前文实例 `AC.Small.coeff_single_example`。

## F6 · `AC.Ratio.same_Gamma`

```text
#print axioms AC.Ratio.same_Gamma
'AC.Ratio.same_Gamma' depends on axioms: [propext, Classical.choice, Quot.sound]
```

(1,1) 和 (9,5) 的实例，后者含非平凡 S。

[`AC.Small.Y4_example`](A303656lean/SameExample.lean#L21)

```text
AC.Small.Y4_example : AC.Ratio.Y4 9 3 (AC.Ratio.count (AC.multiplicity AC.Small.both)) AC.Ratio.flat = 16 / 81 ∧
  ∑ q ∈ AC.heads 9,
        AC.κ (AC.schedC q) * AC.Ratio.Y4 9 q (AC.Ratio.count (AC.multiplicity AC.Small.both)) AC.Ratio.flat =
      64 / 243 ∧
    ∀ (M : ℕ), 135 ≤ M → AC.Ratio.Y4 M 5 (AC.Ratio.count (AC.multiplicity {AC.Small.p271})) AC.Small.skew' = 4 / 405
#print axioms AC.Small.Y4_example
'AC.Small.Y4_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Ratio.Y4_finite`

```text
#print axioms AC.Ratio.Y4_finite
'AC.Ratio.Y4_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两种指数 j=1,2 的同阶面板得到 16/81，271 单点异轴子阵得到 4/405。

共用前文实例 `AC.Small.Y4_example`。

## F6 · `AC.Ratio.Y4_native`

```text
#print axioms AC.Ratio.Y4_native
'AC.Ratio.Y4_native' depends on axioms: [propext, Classical.choice, Quot.sound]
```

L=M=q=3、(a,b)=(1,1) 的 cyclotomic 计数给出 1/9。

[`AC.Small.Y4_cut`](A303656lean/SameExample.lean#L40)

```text
AC.Small.Y4_cut : AC.Ratio.Y4 3 3 (AC.Ratio.native 3) AC.Ratio.flat = 1 / 9 ∧ AC.Ratio.JS 9 9 = 6
#print axioms AC.Small.Y4_cut
'AC.Small.Y4_cut' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Ratio.E6_square`

```text
#print axioms AC.Ratio.E6_square
'AC.Ratio.E6_square' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两指数合并的原始 64/243 不变。

共用前文实例 `AC.Small.Y4_example`。

## F6 · `AC.Ratio.bucket_gcd`

```text
#print axioms AC.Ratio.bucket_gcd
'AC.Ratio.bucket_gcd' depends on axioms: [propext, Classical.choice, Quot.sound]
```

同一轮 31、271 的异阶比分桶以及 L=3 的原生截断。

[`AC.Small.Y5_example`](A303656lean/BucketExample.lean#L60)

```text
AC.Small.Y5_example : AC.Ratio.Y5array 135 5 (AC.Ratio.count (AC.multiplicity AC.Small.uneven)) AC.Small.p31.grid
      AC.Small.skew' =
    16 / 1215 ∧
  AC.Ratio.Y5array 3 3 (AC.Ratio.native 3) AC.Small.p7.grid AC.Ratio.flat = 4 / 27 ∧
    AC.Ratio.Y5 135 5 (AC.Ratio.count (AC.multiplicity AC.Small.uneven)) AC.Small.p31.grid AC.Small.skew' = 16 / 1215 ∧
      ∑ q ∈ AC.heads 135,
          ∑ s ∈ AC.shapes 135, ∑ t ∈ AC.shapes 135, AC.Ratio.direction 135 q (AC.multiplicity AC.Small.uneven) s t =
        128 / 2025
#print axioms AC.Small.Y5_example
'AC.Small.Y5_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Ratio.Y5_finite`

```text
#print axioms AC.Ratio.Y5_finite
'AC.Ratio.Y5_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
```

第一端 p=31 到 (9,5) 组的单向费用为 16/1215。

共用前文实例 `AC.Small.Y5_example`。

## F6 · `AC.Ratio.Y5_panel`

```text
#print axioms AC.Ratio.Y5_panel
'AC.Ratio.Y5_panel' depends on axioms: [propext, Classical.choice, Quot.sound]
```

同 top 的不同阶比情况，在有限面板上核对单向 (9)。

共用前文实例 `AC.Small.Y5_example`。

## F6 · `AC.Ratio.Y5_native`

```text
#print axioms AC.Ratio.Y5_native
'AC.Ratio.Y5_native' depends on axioms: [propext, Classical.choice, Quot.sound]
```

M=3、L=3 的唯一原生标签取 7，含自身对角的费用为 4/27。

共用前文实例 `AC.Small.Y5_example`。

## F6 · `AC.Sieve.pass_partial`

```text
#print axioms AC.Sieve.pass_partial
'AC.Sieve.pass_partial' depends on axioms: [propext, Classical.choice, Quot.sound]
```

r=45，在完成 5 的一趟后验证 3 的任意前缀，按 v₃ 包含 0、1、2 三层。

[`AC.Small.integer_sieve`](A303656lean/BucketExample.lean#L17)

```text
AC.Small.integer_sieve : AC.Sieve.initialArray AC.Small.labels (fun x => 1) 3 = 6 ∧
  AC.Sieve.compute 45 (AC.Sieve.initialArray AC.Small.labels fun x => 1) 3 = 1 ∧
    AC.Sieve.compute 45 (AC.Sieve.initialArray AC.Small.labels fun x => 1) 15 = 2 ∧
      AC.Sieve.compute 45 (AC.Sieve.initialArray AC.Small.labels fun x => 1) 45 = 2 ∧
        ∀ (i l : ℕ),
          l ∣ 45 →
            0 ≤
              AC.Sieve.sweep 45 3 (List.take i (AC.Sieve.order 45 3))
                (AC.Sieve.run 45 (AC.Sieve.initialArray AC.Small.labels fun x => 1) [5]) l
#print axioms AC.Small.integer_sieve
'AC.Small.integer_sieve' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Sieve.intermediate_nonneg`

```text
#print axioms AC.Sieve.intermediate_nonneg
'AC.Sieve.intermediate_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
```

整数数组在 r=45 时含两个素数，验证所有中间值非负。

共用前文实例 `AC.Small.integer_sieve`。

## F6 · `AC.Sieve.compute_eq`

```text
#print axioms AC.Sieve.compute_eq
'AC.Sieve.compute_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Z(3)=6，Y(3)=1、Y(15)=2、Y(45)=2。

共用前文实例 `AC.Small.integer_sieve`。

## F6 · `AC.Sieve.round_bounds`

```text
#print axioms AC.Sieve.round_bounds
'AC.Sieve.round_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两个同 y 标签各重 11/3，K=2 时数组区间 [14,16] 包含放大后质量 44/3。

[`AC.Small.duplicate_labels`](A303656lean/Rounding.lean#L60)

```text
AC.Small.duplicate_labels : have w := fun x => 11 / 3;
have y := fun x => 15;
have a := AC.Sieve.compute 45 (AC.Sieve.byLabel Finset.univ y fun i => ⌊2 * w i⌋) 15;
have n := AC.Sieve.compute 45 (AC.Sieve.byLabel Finset.univ y fun x => 1) 15;
a = 14 ∧ n = 2 ∧ ↑a ≤ 2 * ∑ i, w i ∧ 2 * ∑ i, w i ≤ ↑a + ↑n
#print axioms AC.Small.duplicate_labels
'AC.Small.duplicate_labels' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Ratio.array_panel`

```text
#print axioms AC.Ratio.array_panel
'AC.Ratio.array_panel' depends on axioms: [propext, Classical.choice, Quot.sound]
```

异阶比方向及原生单格的两项检查。

共用前文实例 `AC.Small.Y5_example`。

## F6 · `AC.Ratio.directions`

```text
#print axioms AC.Ratio.directions
'AC.Ratio.directions' depends on axioms: [propext, Classical.choice, Quot.sound]
```

不同阶比总费 32/1215，同阶比 (1,1) 总费 64/243。

[`AC.Small.directions_example`](A303656lean/BucketExample.lean#L76)

```text
AC.Small.directions_example : ∑ ij ∈ {(AC.Small.skew, AC.Small.skew'), (AC.Small.skew', AC.Small.skew)},
      AC.Ratio.direction 135 5 (AC.multiplicity AC.Small.uneven) ij.1 ij.2 =
    32 / 1215 ∧
  ∑ ij ∈ {(AC.Ratio.flat, AC.Ratio.flat), (AC.Ratio.flat, AC.Ratio.flat)},
      AC.Ratio.direction 9 3 (AC.multiplicity AC.Small.both) ij.1 ij.2 =
    64 / 243
#print axioms AC.Small.directions_example
'AC.Small.directions_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F6 · `AC.Ratio.via_array`

```text
#print axioms AC.Ratio.via_array
'AC.Ratio.via_array' depends on axioms: [propext, Classical.choice, Quot.sound]
```

31、271 的含全部方向与对角的总费 128/2025。

共用前文实例 `AC.Small.Y5_example`。

## F6 · `AC.interval_price`

```text
#print axioms AC.interval_price
'AC.interval_price' depends on axioms: [propext, Classical.choice, Quot.sound]
```

重复断点 3、2、2 的平方积分为 51。{7,19} 面板在 M=9 时的 (E2) 真积分为 64/243，L=3、M=3 的两种原生截断都为 4/27。另有 p=10000019 的实际尾部单点。

[`AC.Small.leb_example`](A303656lean/CutExample.lean#L15)

```text
AC.Small.leb_example : MeasureTheory.IntegrableOn
    (fun z => (∑ i, AC.Small.weights i * AC.bit (z ≤ AC.Small.heights i)) ^ 2) (Set.Ici 0) MeasureTheory.volume ∧
  ∫ (z : ℝ) in Set.Ici 0, (∑ i, AC.Small.weights i * AC.bit (z ≤ AC.Small.heights i)) ^ 2 = 51 ∧
    AC.Energy.Jreal 9 (AC.multiplicity AC.Small.both) = 64 / 243 ∧
      AC.Energy.Jreal 3 (AC.E1 3) = 4 / 27 ∧ AC.Ratio.Y3 3 (AC.Ratio.native 3) = 4 / 27
#print axioms AC.Small.leb_example
'AC.Small.leb_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.actual_tail_nonempty`。

## F6 · `AC.stair_lebesgue`

```text
#print axioms AC.stair_lebesgue
'AC.stair_lebesgue' depends on axioms: [propext, Classical.choice, Quot.sound]
```

重复断点 3、2、2 的平方积分为 51。{7,19} 面板在 M=9 时的 (E2) 真积分为 64/243，L=3、M=3 的两种原生截断都为 4/27。另有 p=10000019 的实际尾部单点。

共用前文实例 `AC.Small.leb_example`。

共用前文实例 `AC.Small.actual_tail_nonempty`。

## F6 · `AC.Energy.U_integral`

```text
#print axioms AC.Energy.U_integral
'AC.Energy.U_integral' depends on axioms: [propext, Classical.choice, Quot.sound]
```

重复断点 3、2、2 的平方积分为 51。{7,19} 面板在 M=9 时的 (E2) 真积分为 64/243，L=3、M=3 的两种原生截断都为 4/27。另有 p=10000019 的实际尾部单点。

共用前文实例 `AC.Small.leb_example`。

共用前文实例 `AC.Small.actual_tail_nonempty`。

## F6 · `AC.Energy.Jreal_eq`

```text
#print axioms AC.Energy.Jreal_eq
'AC.Energy.Jreal_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

重复断点 3、2、2 的平方积分为 51。{7,19} 面板在 M=9 时的 (E2) 真积分为 64/243，L=3、M=3 的两种原生截断都为 4/27。另有 p=10000019 的实际尾部单点。

共用前文实例 `AC.Small.leb_example`。

共用前文实例 `AC.Small.actual_tail_nonempty`。

## F6 · `AC.Energy.E2_lebesgue`

```text
#print axioms AC.Energy.E2_lebesgue
'AC.Energy.E2_lebesgue' depends on axioms: [propext, Classical.choice, Quot.sound]
```

重复断点 3、2、2 的平方积分为 51。{7,19} 面板在 M=9 时的 (E2) 真积分为 64/243，L=3、M=3 的两种原生截断都为 4/27。另有 p=10000019 的实际尾部单点。

共用前文实例 `AC.Small.leb_example`。

共用前文实例 `AC.Small.actual_tail_nonempty`。

## F6 · `AC.Energy.T_iff_integral`

```text
#print axioms AC.Energy.T_iff_integral
'AC.Energy.T_iff_integral' depends on axioms: [propext, Classical.choice, Quot.sound]
```

重复断点 3、2、2 的平方积分为 51。{7,19} 面板在 M=9 时的 (E2) 真积分为 64/243，L=3、M=3 的两种原生截断都为 4/27。另有 p=10000019 的实际尾部单点。

共用前文实例 `AC.Small.leb_example`。

共用前文实例 `AC.Small.actual_tail_nonempty`。

## F6 · `AC.cutoff_iff_limit`

```text
#print axioms AC.cutoff_iff_limit
'AC.cutoff_iff_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

在 {7,19} 上，(E2)、(E3)、(Y3) 三个序列的实极限都是 64/243。原生下限 L=3 时，(E3) 不存在 ≤4/27 的实极限。实例未声称解决原门槛下的无穷估计。

[`AC.Small.limit_both`](A303656lean/CutExample.lean#L25)

```text
AC.Small.limit_both : Filter.Tendsto (fun M => AC.Energy.Jreal M (AC.multiplicity AC.Small.both)) Filter.atTop
    (nhds (64 / 243)) ∧
  Filter.Tendsto (fun M => AC.Ratio.Y3 M (AC.Ratio.count (AC.multiplicity AC.Small.both))) Filter.atTop
      (nhds (64 / 243)) ∧
    Filter.Tendsto (fun M => AC.Positive.Tplus M (AC.multiplicity AC.Small.both)) Filter.atTop (nhds (64 / 243)) ∧
      ¬∃ l ≤ 4 / 27, Filter.Tendsto (fun M => AC.Positive.Tplus M (AC.E1 3)) Filter.atTop (nhds l)
#print axioms AC.Small.limit_both
'AC.Small.limit_both' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.leb_example`。

## F6 · `AC.Positive.E3_limit`

```text
#print axioms AC.Positive.E3_limit
'AC.Positive.E3_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

在 {7,19} 上，(E2)、(E3)、(Y3) 三个序列的实极限都是 64/243。原生下限 L=3 时，(E3) 不存在 ≤4/27 的实极限。实例未声称解决原门槛下的无穷估计。

共用前文实例 `AC.Small.limit_both`。

共用前文实例 `AC.Small.leb_example`。

## F6 · `AC.Positive.E3_limit_panel`

```text
#print axioms AC.Positive.E3_limit_panel
'AC.Positive.E3_limit_panel' depends on axioms: [propext, Classical.choice, Quot.sound]
```

在 {7,19} 上，(E2)、(E3)、(Y3) 三个序列的实极限都是 64/243。原生下限 L=3 时，(E3) 不存在 ≤4/27 的实极限。实例未声称解决原门槛下的无穷估计。

共用前文实例 `AC.Small.limit_both`。

共用前文实例 `AC.Small.leb_example`。

## F6 · `AC.E2_Y3`

```text
#print axioms AC.E2_Y3
'AC.E2_Y3' depends on axioms: [propext, Classical.choice, Quot.sound]
```

在 {7,19} 上，(E2)、(E3)、(Y3) 三个序列的实极限都是 64/243。原生下限 L=3 时，(E3) 不存在 ≤4/27 的实极限。实例未声称解决原门槛下的无穷估计。

共用前文实例 `AC.Small.limit_both`。

共用前文实例 `AC.Small.leb_example`。

## F6 · `AC.E2_Y3_panel`

```text
#print axioms AC.E2_Y3_panel
'AC.E2_Y3_panel' depends on axioms: [propext, Classical.choice, Quot.sound]
```

在 {7,19} 上，(E2)、(E3)、(Y3) 三个序列的实极限都是 64/243。原生下限 L=3 时，(E3) 不存在 ≤4/27 的实极限。实例未声称解决原门槛下的无穷估计。

共用前文实例 `AC.Small.limit_both`。

共用前文实例 `AC.Small.leb_example`。

## F6 · `AC.T_iff_limits`

```text
#print axioms AC.T_iff_limits
'AC.T_iff_limits' depends on axioms: [propext, Classical.choice, Quot.sound]
```

在 {7,19} 上，(E2)、(E3)、(Y3) 三个序列的实极限都是 64/243。原生下限 L=3 时，(E3) 不存在 ≤4/27 的实极限。实例未声称解决原门槛下的无穷估计。

共用前文实例 `AC.Small.limit_both`。

共用前文实例 `AC.Small.leb_example`。

## F7 · `AC.Local.beta_pos_iff`

```text
#print axioms AC.Local.beta_pos_iff
'AC.Local.beta_pos_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 8 余数 1 有 16 解，余数 3 无解。

[`AC.Small.two_counts`](A303656lean/TwoExample.lean#L16)

```text
AC.Small.two_counts : AC.Local.number 1 = 16 ∧ AC.Local.number 3 = 0 ∧ 0 < AC.Local.beta 1 ∧ AC.Local.beta 3 = 0
#print axioms AC.Small.two_counts
'AC.Small.two_counts' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.coset_beta`

```text
#print axioms AC.Local.coset_beta
'AC.Local.coset_beta' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 32 的四个相位给出 β 平均 2。

[`AC.Small.two_coset`](A303656lean/TwoExample.lean#L40)

```text
AC.Small.two_coset : (AC.avg fun b => AC.Local.beta (↑3 - AC.value (2 ^ 5) (0, 0) 1 b.val)) = 2 ∧
  (32 * AC.avg fun b => AC.bit (AC.value (2 ^ 5) (0, 0) 1 b.val = 10)) = 8
#print axioms AC.Small.two_coset
'AC.Small.two_coset' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.period9`

```text
#print axioms AC.Local.period9
'AC.Local.period9' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 64，9 的阶为 8。

[`AC.Small.two_periods`](A303656lean/TwoExample.lean#L11)

```text
AC.Small.two_periods : orderOf 9 = 8 ∧ orderOf 25 = 8 ∧ orderOf 25 = 27
#print axioms AC.Small.two_periods
'AC.Small.two_periods' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.period25_two`

```text
#print axioms AC.Local.period25_two
'AC.Local.period25_two' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 64，25 的阶为 8。

共用前文实例 `AC.Small.two_periods`。

## F7 · `AC.Local.two_uniform`

```text
#print axioms AC.Local.two_uniform
'AC.Local.two_uniform' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 32，c=(0,0)，a=1，z=10 的概率为 1/4。

共用前文实例 `AC.Small.two_coset`。

## F7 · `AC.Local.mass2_fixed`

```text
#print axioms AC.Local.mass2_fixed
'AC.Local.mass2_fixed' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 32，A=3，固定 a=1。

共用前文实例 `AC.Small.two_coset`。

## F7 · `AC.Local.L2_two`

```text
#print axioms AC.Local.L2_two
'AC.Local.L2_two' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 32 的 (0,0) 类对 A=3 质量为 2，对 A=5 质量为零。另列完整表。

[`AC.Local.centers`](A303656lean/TwoMass.lean#L27)

```text
AC.Local.centers : AC.Local.center 8 (0, 0) = 2 ∧
  AC.Local.center 8 (0, 1) = 6 ∧ AC.Local.center 8 (1, 0) = 4 ∧ AC.Local.center 8 (1, 1) = 0
#print axioms AC.Local.centers
'AC.Local.centers' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Local.table_eight`](A303656lean/NormTable.lean#L34)

```text
AC.Local.table_eight : (List.map (fun i => AC.Local.table8 i) do
      let a ← List.range 8
      pure ↑a) =
    [1, 2, 2, 0, 1, 2, 0, 0] ∧
  (List.map (fun i => AC.Local.table4 i) do
      let a ← List.range 4
      pure ↑a) =
    [1, 2, 1, 0]
#print axioms AC.Local.table_eight
'AC.Local.table_eight' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.two_high`](A303656lean/TwoExample.lean#L23)

```text
AC.Small.two_high : AC.Local.mass2 5 3 (0, 0) = 2 ∧
  AC.Local.Supports2 5 3 (0, 0) ∧ AC.Local.mass2 5 5 (0, 0) = 0 ∧ ¬AC.Local.Supports2 5 5 (0, 0)
#print axioms AC.Small.two_high
'AC.Small.two_high' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.L2_two_low`

```text
#print axioms AC.Local.L2_two_low
'AC.Local.L2_two_low' depends on axioms: [propext, Classical.choice, Quot.sound]
```

A=5 的 (0,0) 类在 k=1 存活、k=2 被排除。A=4 在 k=2 存活。

[`AC.Small.two_shallow`](A303656lean/TwoExample.lean#L34)

```text
AC.Small.two_shallow : AC.Local.Supports2 1 5 (0, 0) ∧ ¬AC.Local.Supports2 2 5 (0, 0) ∧ AC.Local.Supports2 2 4 (0, 0)
#print axioms AC.Small.two_shallow
'AC.Small.two_shallow' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Local.table_eight`。

## F7 · `AC.Local.two_pattern`

```text
#print axioms AC.Local.two_pattern
'AC.Local.two_pattern' depends on axioms: [propext, Classical.choice, Quot.sound]
```

A=5 杀掉第一坐标为 0 的行，A=4 只杀 (0,1)。

[`AC.Small.two_rows`](A303656lean/TwoExample.lean#L58)

```text
AC.Small.two_rows : (∀ (c : AC.Parity), ¬AC.Local.good8 (5 - AC.Local.center 8 c) ↔ c.1 = 0) ∧
  (∀ (c : AC.Parity), ¬AC.Local.good8 (4 - AC.Local.center 8 c) ↔ c = (0, 1)) ∧
    ∃ i, ∀ (k : ℕ), AC.Local.Supports2 k 5 (i, 1)
#print axioms AC.Small.two_rows
'AC.Small.two_rows' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.choose_two`

```text
#print axioms AC.Local.choose_two
'AC.Local.choose_two' depends on axioms: [propext, Classical.choice, Quot.sound]
```

取 A=5、j=1。

共用前文实例 `AC.Small.two_rows`。

## F7 · `AC.Local.support2_cylinder`

```text
#print axioms AC.Local.support2_cylinder
'AC.Local.support2_cylinder' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 32，A=3 的好相位沿模 4 的直积类保持。

[`AC.Small.two_cylinder`](A303656lean/TwoExample.lean#L53)

```text
AC.Small.two_cylinder : ∃ a₀ b₀,
  ∀ (a b : ℕ), a ≡ a₀ [MOD 4] → b ≡ b₀ [MOD 4] → 0 < AC.Local.beta (↑3 - AC.value (2 ^ 5) (0, 0) a b)
#print axioms AC.Small.two_cylinder
'AC.Small.two_cylinder' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.beta_unit`

```text
#print axioms AC.Local.beta_unit
'AC.Local.beta_unit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7、残差 −3，所有 k。

[`AC.Small.odd_lifts`](A303656lean/OddExample.lean#L15)

```text
AC.Small.odd_lifts : (∀ (k : ℕ), 0 < AC.Local.beta ↑(-3)) ∧
  (∀ (k : ℕ), 0 < AC.Local.beta ↑125) ∧ ∀ (k : ℕ), 0 < AC.Local.beta ↑49
#print axioms AC.Small.odd_lifts
'AC.Small.odd_lifts' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.beta_split`

```text
#print axioms AC.Local.beta_split
'AC.Local.beta_split' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=5、残差 125，所有 k。

共用前文实例 `AC.Small.odd_lifts`。

## F7 · `AC.Local.beta_inert`

```text
#print axioms AC.Local.beta_inert
'AC.Local.beta_inert' depends on axioms: [propext, Classical.choice, Quot.sound]
```

残差 27 在模 27 有解、模 81 无解，残差 0 在模 81 有解。残差 49 在所有 7 幂都有解。

[`AC.Small.odd_threshold`](A303656lean/OddExample.lean#L22)

```text
AC.Small.odd_threshold : 0 < AC.Local.beta ↑27 ∧ AC.Local.beta ↑27 = 0 ∧ 0 < AC.Local.beta ↑0
#print axioms AC.Small.odd_threshold
'AC.Small.odd_threshold' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.odd_lifts`。

## F7 · `AC.Local.bad_fibre`

```text
#print axioms AC.Local.bad_fibre
'AC.Local.bad_fibre' depends on axioms: [propext, Classical.choice, Quot.sound]
```

同一模 7 纤维中 A=9 和 A=51 在模 49 有不同的支撑。

[`AC.Small.seven_point`](A303656lean/OddExample.lean#L32)

```text
AC.Small.seven_point : AC.Local.beta (↑9 - AC.value (7 ^ 2) (0, 0) 0 0) = 0 ∧
  AC.Small.p7.fibre (0, 0) ↑9 (↑0, ↑0) ∧
    0 < AC.Local.beta (↑51 - AC.value (7 ^ 2) (0, 0) 0 0) ∧ AC.Small.p7.fibre (0, 0) ↑51 (↑0, ↑0)
#print axioms AC.Small.seven_point
'AC.Small.seven_point' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.period25_three`

```text
#print axioms AC.Local.period25_three
'AC.Local.period25_three' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 81 的 25 阶为 27。

共用前文实例 `AC.Small.two_periods`。

## F7 · `AC.Local.mass3_eq`

```text
#print axioms AC.Local.mass3_eq
'AC.Local.mass3_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 243 有两种安全情形，模 81 另验匹配类。

[`AC.Small.three_safe_examples`](A303656lean/ThreeExample.lean#L11)

```text
AC.Small.three_safe_examples : (∀ (b : ℕ), 0 < AC.Local.threeBeta 5 1 1 b) ∧
  AC.Local.mass3 5 1 1 = 4 / 3 ∧ (∀ (b : ℕ), 0 < AC.Local.threeBeta 5 3 0 b) ∧ AC.Local.mass3 5 3 0 = 4 / 3
#print axioms AC.Small.three_safe_examples
'AC.Small.three_safe_examples' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.three_deep`](A303656lean/ThreeExample.lean#L18)

```text
AC.Small.three_deep : AC.Local.badFraction3 4 25 0 = 20 / 27 ∧
  AC.Local.mass3 4 25 0 = 1 / 3 ∧
    AC.Local.threeBeta 4 25 0 0 = 0 ∧
      0 < AC.Local.threeBeta 4 25 0 1 ∧ 0 < AC.Local.threeBeta 4 25 0 4 ∧ AC.Local.threeBeta 4 25 0 10 = 0
#print axioms AC.Small.three_deep
'AC.Small.three_deep' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.L2_three_safe`

```text
#print axioms AC.Local.L2_three_safe
'AC.Local.L2_three_safe' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 243 检验 A=1、j=1 不匹配与 A=3、j=0 时的全支撑及 4/3 均值。

共用前文实例 `AC.Small.three_safe_examples`。

## F7 · `AC.Local.three_point`

```text
#print axioms AC.Local.three_point
'AC.Local.three_point' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 81，中心 b₀=1，b=0、10 失败，b=1、4 存活。含负差与零差。

共用前文实例 `AC.Small.three_deep`。

## F7 · `AC.Local.L2_three`

```text
#print axioms AC.Local.L2_three
'AC.Local.L2_three' depends on axioms: [propext, Classical.choice, Quot.sound]
```

k=1 时坏比例为零，k=4 为 20/27。两者质量都是 1/3。

[`AC.Small.three_first`](A303656lean/ThreeExample.lean#L32)

```text
AC.Small.three_first : AC.Local.badFraction3 1 1 0 = 0 ∧
  AC.Local.mass3 1 1 0 = 1 / 3 ∧ 0 < AC.Local.threeBeta 1 1 0 1 ∧ AC.Local.threeBeta 2 1 0 1 = 0
#print axioms AC.Small.three_first
'AC.Small.three_first' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.three_deep`。

## F7 · `AC.Local.f_congr`

```text
#print axioms AC.Local.f_congr
'AC.Local.f_congr' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 的 50 与 −70 得到同一个 profile 值。

[`AC.Small.witness120`](A303656lean/ModelExample.lean#L45)

```text
AC.Small.witness120 : AC.Local.f 120 50 = Real.pi * (7 / 15) ∧
  AC.Local.f 120 (-70) = AC.Local.f 120 50 ∧
    ∃ x y, ∀ p ∈ Nat.primeFactors 120, 0 < AC.Local.factor p ((Nat.factorization 120) p) 50 x y
#print axioms AC.Small.witness120
'AC.Small.witness120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.summand_mul`

```text
#print axioms AC.Local.summand_mul
'AC.Local.summand_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 按 8、3、5 分解后计算得到 7π/15，周期为 4、2。

共用前文实例 `AC.Small.witness120`。

[`AC.Small.periods120`](A303656lean/Profile120.lean#L22)

```text
AC.Small.periods120 : AC.Local.axis 120 3 = 4 ∧ AC.Local.axis 120 5 = 2
#print axioms AC.Small.periods120
'AC.Small.periods120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.f_pos_iff`

```text
#print axioms AC.Local.f_pos_iff
'AC.Local.f_pos_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

q=120、A=50 的值和共同见证，以及所有整数 A 的正性。

共用前文实例 `AC.Small.witness120`。

[`AC.Small.positive120`](A303656lean/ModelExample.lean#L39)

```text
AC.Small.positive120 : ∀ (A : ℤ), 0 < AC.Local.f 120 A
#print axioms AC.Small.positive120
'AC.Small.positive120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.LP_iff`

```text
#print axioms AC.Local.LP_iff
'AC.Local.LP_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

q=120 的全部整数目标均为正。

共用前文实例 `AC.Small.positive120`。

## F7 · `AC.Small.minimum120`

```text
#print axioms AC.Small.minimum120
'AC.Small.minimum120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

50 是取等余数，f=7π/15。

共用前文实例 `AC.Small.witness120`。

## F7 · `AC.Small.moments120`

```text
#print axioms AC.Small.moments120
'AC.Small.moments120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

全部 120 个计数之和与平方和分别为 14400、1926000。

[`AC.Small.raw120`](A303656lean/ModelExample.lean#L15)

```text
AC.Small.raw120 : (∀ (x : ZMod 120),
    56 ≤ AC.Small.num120 ↑x.val ∧ (AC.Small.num120 ↑x.val = 56 ↔ x.val ∈ {50, 70, 80, 100})) ∧
  ∑ x, AC.Small.num120 ↑x.val = 14400 ∧ ∑ x, AC.Small.num120 ↑x.val ^ 2 = 1926000
#print axioms AC.Small.raw120
'AC.Small.raw120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.InertMod.period_odd`

```text
#print axioms AC.Local.InertMod.period_odd
'AC.Local.InertMod.period_odd' depends on axioms: [propext, Classical.choice, Quot.sound]
```

m=1、49、19 的阶为 1、21、9，三进赋值为 0、1、2。

[`AC.Small.depths`](A303656lean/TrimExample.lean#L20)

```text
AC.Small.depths : (AC.Local.InertMod 1 ∧ AC.Local.periodM 1 = 1 ∧ AC.Local.depthM 1 = 0) ∧
  (AC.Local.InertMod 49 ∧ AC.Local.periodM 49 = 21 ∧ AC.Local.depthM 49 = 1) ∧
    AC.Local.InertMod 19 ∧ AC.Local.periodM 19 = 9 ∧ AC.Local.depthM 19 = 2
#print axioms AC.Small.depths
'AC.Small.depths' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.f_resample`

```text
#print axioms AC.Local.f_resample
'AC.Local.f_resample' depends on axioms: [propext, Classical.choice, Quot.sound]
```

m=49，2、3 的深度从 4、4 缩至 3、2，全部整数目标。

[`AC.Small.trim_power`](A303656lean/TrimExample.lean#L47)

```text
AC.Small.trim_power : ∀ (A : ℤ), AC.Local.f (2 ^ 4 * 3 ^ 4 * 49) A = AC.Local.f (2 ^ 3 * 3 ^ 2 * 49) A
#print axioms AC.Small.trim_power
'AC.Small.trim_power' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.L2_truncate`

```text
#print axioms AC.Local.L2_truncate
'AC.Local.L2_truncate' depends on axioms: [propext, Classical.choice, Quot.sound]
```

m=1、49、19，分别核验 3 处深度截到 1、2、3。

[`AC.Small.trim_empty`](A303656lean/TrimExample.lean#L53)

```text
AC.Small.trim_empty : ∀ (A : ℤ),
  AC.Local.f (2 ^ 5 * 3 ^ 3 * 1) A = AC.Local.f 24 A ∧ (0 < AC.Local.f (2 ^ 5 * 3 ^ 3 * 1) A ↔ 0 < AC.Local.f 8 A)
#print axioms AC.Small.trim_empty
'AC.Small.trim_empty' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.trim_power`。

[`AC.Small.trim_both`](A303656lean/TrimExample.lean#L37)

```text
AC.Small.trim_both : ∀ (A : ℤ),
  AC.Local.f (2 ^ 6 * 3 ^ 5 * 19) A = AC.Local.f (2 ^ 3 * 3 ^ 3 * 19) A ∧
    (0 < AC.Local.f (2 ^ 6 * 3 ^ 5 * 19) A ↔ 0 < AC.Local.f (2 ^ 3 * 3 ^ 2 * 19) A)
#print axioms AC.Small.trim_both
'AC.Small.trim_both' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.L2_truncate_pos`

```text
#print axioms AC.Local.L2_truncate_pos
'AC.Local.L2_truncate_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
```

m=1 时删掉 3 处，m=19 时从深度 5 截至 2，A=2 有明确正支撑。

共用前文实例 `AC.Small.trim_empty`。

共用前文实例 `AC.Small.trim_both`。

[`AC.Small.trim_witness`](A303656lean/TrimExample.lean#L61)

```text
AC.Small.trim_witness : 0 < AC.Local.f (2 ^ 6 * 3 ^ 5 * 19) 2
#print axioms AC.Small.trim_witness
'AC.Small.trim_witness' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.mem_active`

```text
#print axioms AC.Local.mem_active
'AC.Local.mem_active' depends on axioms: [propext, Classical.choice, Quot.sound]
```

2^5·3^3·5²·7²·19²·11 只留下 7、19。

[`AC.Small.panelQ`](A303656lean/PanelQ.lean#L17)

```text
AC.Small.panelQ : AC.Local.active AC.Small.testQ = AC.Small.both
#print axioms AC.Small.panelQ
'AC.Small.panelQ' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.glue`

```text
#print axioms AC.Local.glue
'AC.Local.glue' depends on axioms: [propext, Classical.choice, Quot.sound]
```

A=2，c=(0,0)，(0,0) 同时落入两个纤维，但存在一对避开两者且在模 32 存活的半指数。

[`AC.Small.jointQ`](A303656lean/PanelQ.lean#L49)

```text
AC.Small.jointQ : AC.Local.Safe 2 (0, 0) ∧
  (∀ p ∈ AC.Local.active AC.Small.testQ, AC.value ↑p (0, 0) 0 0 = AC.Local.output 2 p) ∧
    (∃ a b,
        0 < AC.Local.beta (↑2 - AC.value (2 ^ 5) (0, 0) a b) ∧
          ∀ p ∈ AC.Local.active AC.Small.testQ, AC.value ↑p (0, 0) a b ≠ AC.Local.output 2 p) ∧
      (∃ a b,
          ∀ p ∈ AC.Small.testQ.primeFactors,
            0 < AC.Local.factor p (AC.Small.testQ.factorization p) 2 (↑0 + 2 * a) (↑0 + 2 * b)) ∧
        0 < AC.Local.f AC.Small.testQ 2
#print axioms AC.Small.jointQ
'AC.Small.jointQ' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.synchronize`

```text
#print axioms AC.Local.synchronize
'AC.Local.synchronize' depends on axioms: [propext, Classical.choice, Quot.sound]
```

测试模数同时含 2、3、5、深层的 7 与 19 以及浅层的 11。

共用前文实例 `AC.Small.jointQ`。

## F7 · `AC.Local.P1_positive`

```text
#print axioms AC.Local.P1_positive
'AC.Local.P1_positive' depends on axioms: [propext, Classical.choice, Quot.sound]
```

上述非空活跃面板、A=2，验出严格正性。

共用前文实例 `AC.Small.jointQ`。

## F7 · `AC.Local.P1_alternative`

```text
#print axioms AC.Local.P1_alternative
'AC.Local.P1_alternative' depends on axioms: [propext, Classical.choice, Quot.sound]
```

在同一测试面板构造正支，任意 A。没有假设或构造真实零值。

共用前文实例 `AC.Small.jointQ`。

[`AC.Small.composeQ`](A303656lean/PanelQ.lean#L46)

```text
AC.Small.composeQ : ∀ (A : ℤ), 0 < AC.Local.f AC.Small.testQ A
#print axioms AC.Small.composeQ
'AC.Small.composeQ' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.P1`

```text
#print axioms AC.Local.P1
'AC.Local.P1' depends on axioms: [propext, Classical.choice, Quot.sound]
```

零值前提本身会排除 (N)，未找到也未声称有这样的实例。以等价的 P1_alternative 和 P1_positive 核验非空安全类与正支。

共用前文实例 `AC.Small.jointQ`。

共用前文实例 `AC.Small.composeQ`。

## F7 · `AC.Local.P1_panel`

```text
#print axioms AC.Local.P1_panel
'AC.Local.P1_panel' depends on axioms: [propext, Classical.choice, Quot.sound]
```

V={7,19}，由 F5 的非空旧、新面板例子得所有输出为正。

共用前文实例 `AC.Small.panelQ`。

共用前文实例 `AC.Small.composeQ`。

## F7 · `AC.Local.N_implies_LP`

```text
#print axioms AC.Local.N_implies_LP
'AC.Local.N_implies_LP' depends on axioms: [propext, Classical.choice, Quot.sound]
```

全称前提 (N) 是原开放命题。核验 P1_panel 针对真实非空面板及所有输出的实例，不把开放前提视作已证。

共用前文实例 `AC.Small.panelQ`。

共用前文实例 `AC.Small.composeQ`。

## F7 · `AC.Local.tail_implies_LP`

```text
#print axioms AC.Local.tail_implies_LP
'AC.Local.tail_implies_LP' depends on axioms: [propext, Classical.choice, Quot.sound]
```

使用同一个参数化拼接定理，在截断 7、面板 {7,19} 得到测试模数全部目标的正性。全称假设未验证。

共用前文实例 `AC.Small.restricted_tail`。

共用前文实例 `AC.Small.composeQ`。

## F7 · `AC.IntCRT.unique_class`

```text
#print axioms AC.IntCRT.unique_class
'AC.IntCRT.unique_class' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 49 取 9、模 361 取 23，合为模 17689 的 7604。

[`AC.Small.crt_numbers`](A303656lean/IntegerExample.lean#L17)

```text
AC.Small.crt_numbers : AC.IntCRT.modulus AC.Small.both = 17689 ∧
  AC.IntCRT.crtRep AC.Small.both AC.Small.sampleLifts = 7604 ∧ ∀ (n : ℤ), ↑n = 7604 ↔ ↑n = 9 ∧ ↑n = 23
#print axioms AC.Small.crt_numbers
'AC.Small.crt_numbers' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.IntCRT.obstruction_iff`

```text
#print axioms AC.IntCRT.obstruction_iff
'AC.IntCRT.obstruction_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

n=7604 时两个剩余类各排除一对指数。

共用前文实例 `AC.Small.crt_numbers`。

[`AC.Small.integer_pair_at_7604`](A303656lean/IntegerExample.lean#L56)

```text
AC.Small.integer_pair_at_7604 : (∀ (a b : ℤ), 7604 ≠ a ^ 2 + b ^ 2 + 3 ^ 0 + 5 ^ 0) ∧
  ∀ (a b : ℤ), 7604 ≠ a ^ 2 + b ^ 2 + 3 ^ 1 + 5 ^ 0
#print axioms AC.Small.integer_pair_at_7604
'AC.Small.integer_pair_at_7604' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.IntCRT.integer_point`

```text
#print axioms AC.IntCRT.integer_point
'AC.IntCRT.integer_point' depends on axioms: [propext, Classical.choice, Quot.sound]
```

具体验证 n=7604 下的指数对 (0,0)、(1,0)。

共用前文实例 `AC.Small.integer_pair_at_7604`。

## F7 · `AC.IntCRT.integer_CRT_for`

```text
#print axioms AC.IntCRT.integer_CRT_for
'AC.IntCRT.integer_CRT_for' depends on axioms: [propext, Classical.choice, Quot.sound]
```

S={(0,0),(1,0)}，两素数轮流给出障碍。明确证明 (0,1) 没有被这组 lifts 排除。

[`AC.Small.integer_pairs`](A303656lean/IntegerExample.lean#L50)

```text
AC.Small.integer_pairs : ∃ r < AC.IntCRT.modulus AC.Small.both,
  (∀ p ∈ AC.Small.both, ↑r = AC.Small.sampleLifts p) ∧
    ∀ (n : ℤ), ↑n = ↑r → ∀ (x y : ℕ), AC.Small.firstTwo x y → ∀ (a b : ℤ), n ≠ a ^ 2 + b ^ 2 + 3 ^ x + 5 ^ y
#print axioms AC.Small.integer_pairs
'AC.Small.integer_pairs' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.two_obstructions`](A303656lean/IntegerExample.lean#L40)

```text
AC.Small.two_obstructions : (∀ (x y : ℕ),
    AC.Small.firstTwo x y → ∃ p ∈ AC.Small.both, AC.IntCRT.obstructs p AC.Small.sampleLifts x y) ∧
  ∀ p ∈ AC.Small.both, ¬AC.IntCRT.obstructs p AC.Small.sampleLifts 0 1
#print axioms AC.Small.two_obstructions
'AC.Small.two_obstructions' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.IntCRT.integer_CRT`

```text
#print axioms AC.IntCRT.integer_CRT
'AC.IntCRT.integer_CRT' depends on axioms: [propext, Classical.choice, Quot.sound]
```

未给出全称覆盖实例，它本身将产生整数反例。非空实例核验同一参数化证明在两个实际指数对上的全部环节。

共用前文实例 `AC.Small.crt_numbers`。

共用前文实例 `AC.Small.integer_pairs`。

共用前文实例 `AC.Small.two_obstructions`。

## F7 · `AC.IntCRT.genuine_integer_CRT`

```text
#print axioms AC.IntCRT.genuine_integer_CRT
'AC.IntCRT.genuine_integer_CRT' depends on axioms: [propext, Classical.choice, Quot.sound]
```

原文没有给出已知 genuine 素数。实例使用 7 和 19 以及两个指数对，只核验强化版的 CRT 机制。未将其称为 genuine 或全称反例。

共用前文实例 `AC.Small.crt_numbers`。

共用前文实例 `AC.Small.integer_pairs`。

## F7 · `AC.IntCRT.raise_congr`

```text
#print axioms AC.IntCRT.raise_congr
'AC.IntCRT.raise_congr' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 49 的 9 与模 361 的 23 分别投影到模 7 的 2 和模 19 的 4。两个素数均非 jointNR。Lean 验证底数 3、5 在共同倍率 1729 下的幂同余条件，逐个指数对给出双向判据。

[`AC.Small.tame_panel`](A303656lean/LiftExample.lean#L20)

```text
AC.Small.tame_panel : AC.Small.reductions AC.Small.p7 = 2 ∧
  AC.Small.reductions AC.Small.p19 = 4 ∧
    ¬AC.IntCRT.jointNR AC.Small.p7 ∧
      ¬AC.IntCRT.jointNR AC.Small.p19 ∧
        ∀ p ∈ AC.Small.both,
          (∀ (a : ZMod ↑p),
              a ≠ 0 → AC.Small.sampleLifts p ≠ AC.IntCRT.tame p a + AC.IntCRT.tame p (AC.Small.reductions p - a)) ∧
            3 ^ 1729 = 3 ^ ↑p ∧ 5 ^ 1729 = 5 ^ ↑p
#print axioms AC.Small.tame_panel
'AC.Small.tame_panel' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.scaled_equivalence`](A303656lean/LiftExample.lean#L29)

```text
AC.Small.scaled_equivalence : (∀ p ∈ AC.Small.both,
    ∀ (x y : ℕ),
      AC.IntCRT.obstructs p AC.Small.sampleLifts (1729 * x) (1729 * y) ↔ 3 ^ x + 5 ^ y = AC.Small.reductions p) ∧
  ((∀ (x y : ℕ), ∃ p ∈ AC.Small.both, AC.IntCRT.obstructs p AC.Small.sampleLifts (1729 * x) (1729 * y)) ↔
    ∀ (c : AC.Parity), ¬AC.Avoids c AC.Small.both AC.Small.reductions)
#print axioms AC.Small.scaled_equivalence
'AC.Small.scaled_equivalence' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.IntCRT.tame_nat`

```text
#print axioms AC.IntCRT.tame_nat
'AC.IntCRT.tame_nat' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 49 的 9 与模 361 的 23 分别投影到模 7 的 2 和模 19 的 4。两个素数均非 jointNR。Lean 验证底数 3、5 在共同倍率 1729 下的幂同余条件，逐个指数对给出双向判据。

共用前文实例 `AC.Small.tame_panel`。

共用前文实例 `AC.Small.scaled_equivalence`。

## F7 · `AC.IntCRT.lift_counts`

```text
#print axioms AC.IntCRT.lift_counts
'AC.IntCRT.lift_counts' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 49 的 9 与模 361 的 23 分别投影到模 7 的 2 和模 19 的 4。两个素数均非 jointNR。Lean 验证底数 3、5 在共同倍率 1729 下的幂同余条件，逐个指数对给出双向判据。

共用前文实例 `AC.Small.tame_panel`。

共用前文实例 `AC.Small.scaled_equivalence`。

## F7 · `AC.IntCRT.spare`

```text
#print axioms AC.IntCRT.spare
'AC.IntCRT.spare' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 49 的 9 与模 361 的 23 分别投影到模 7 的 2 和模 19 的 4。两个素数均非 jointNR。Lean 验证底数 3、5 在共同倍率 1729 下的幂同余条件，逐个指数对给出双向判据。

共用前文实例 `AC.Small.tame_panel`。

共用前文实例 `AC.Small.scaled_equivalence`。

## F7 · `AC.IntCRT.exact_iff`

```text
#print axioms AC.IntCRT.exact_iff
'AC.IntCRT.exact_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 49 的 9 与模 361 的 23 分别投影到模 7 的 2 和模 19 的 4。两个素数均非 jointNR。Lean 验证底数 3、5 在共同倍率 1729 下的幂同余条件，逐个指数对给出双向判据。

共用前文实例 `AC.Small.tame_panel`。

共用前文实例 `AC.Small.scaled_equivalence`。

## F7 · `AC.IntCRT.tame_test`

```text
#print axioms AC.IntCRT.tame_test
'AC.IntCRT.tame_test' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 49 的 9 与模 361 的 23 分别投影到模 7 的 2 和模 19 的 4。两个素数均非 jointNR。Lean 验证底数 3、5 在共同倍率 1729 下的幂同余条件，逐个指数对给出双向判据。

共用前文实例 `AC.Small.tame_panel`。

共用前文实例 `AC.Small.scaled_equivalence`。

## F7 · `AC.IntCRT.tame_lift`

```text
#print axioms AC.IntCRT.tame_lift
'AC.IntCRT.tame_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 49 的 9 与模 361 的 23 分别投影到模 7 的 2 和模 19 的 4。两个素数均非 jointNR。Lean 验证底数 3、5 在共同倍率 1729 下的幂同余条件，逐个指数对给出双向判据。

共用前文实例 `AC.Small.tame_panel`。

共用前文实例 `AC.Small.scaled_equivalence`。

## F7 · `AC.IntCRT.scale_test`

```text
#print axioms AC.IntCRT.scale_test
'AC.IntCRT.scale_test' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 49 的 9 与模 361 的 23 分别投影到模 7 的 2 和模 19 的 4。两个素数均非 jointNR。Lean 验证底数 3、5 在共同倍率 1729 下的幂同余条件，逐个指数对给出双向判据。

共用前文实例 `AC.Small.tame_panel`。

共用前文实例 `AC.Small.scaled_equivalence`。

## F7 · `AC.IntCRT.L1_lift`

```text
#print axioms AC.IntCRT.L1_lift
'AC.IntCRT.L1_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 49 的 9 与模 361 的 23 分别投影到模 7 的 2 和模 19 的 4。两个素数均非 jointNR。Lean 验证底数 3、5 在共同倍率 1729 下的幂同余条件，逐个指数对给出双向判据。并证明每个 parity 都有未被排除的指数对。该例检验共用 lift 和 CRT 的有限部分，不提供 genuine 素数或全覆盖。

共用前文实例 `AC.Small.tame_panel`。

共用前文实例 `AC.Small.scaled_equivalence`。

[`AC.Small.tame_CRT`](A303656lean/LiftExample.lean#L40)

```text
AC.Small.tame_CRT : (∀ (n : ℤ),
    ↑n = 7604 →
      ∀ (x y : ℕ),
        3 ^ x + 5 ^ y = 2 ∨ 3 ^ x + 5 ^ y = 4 → ∀ (a b : ℤ), n ≠ a ^ 2 + b ^ 2 + 3 ^ (1729 * x) + 5 ^ (1729 * y)) ∧
  (∀ (c : AC.Parity),
      ∃ a b, ∀ p ∈ AC.Small.both, ¬AC.IntCRT.obstructs p AC.Small.sampleLifts (↑c.1 + 2 * a) (↑c.2 + 2 * b)) ∧
    ∀ (a b : ℤ), 7604 ≠ a ^ 2 + b ^ 2 + 3 ^ 1729 + 5 ^ 0
#print axioms AC.Small.tame_CRT
'AC.Small.tame_CRT' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.IntCRT.all_parities`

```text
#print axioms AC.IntCRT.all_parities
'AC.IntCRT.all_parities' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 49 的 9 与模 361 的 23 分别投影到模 7 的 2 和模 19 的 4。两个素数均非 jointNR。Lean 验证底数 3、5 在共同倍率 1729 下的幂同余条件，逐个指数对给出双向判据。并证明每个 parity 都有未被排除的指数对。该例检验共用 lift 和 CRT 的有限部分，不提供 genuine 素数或全覆盖。

共用前文实例 `AC.Small.tame_panel`。

共用前文实例 `AC.Small.scaled_equivalence`。

共用前文实例 `AC.Small.tame_CRT`。

## F7 · `AC.IntCRT.cover_iff`

```text
#print axioms AC.IntCRT.cover_iff
'AC.IntCRT.cover_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 49 的 9 与模 361 的 23 分别投影到模 7 的 2 和模 19 的 4。两个素数均非 jointNR。Lean 验证底数 3、5 在共同倍率 1729 下的幂同余条件，逐个指数对给出双向判据。并证明每个 parity 都有未被排除的指数对。该例检验共用 lift 和 CRT 的有限部分，不提供 genuine 素数或全覆盖。

共用前文实例 `AC.Small.tame_panel`。

共用前文实例 `AC.Small.scaled_equivalence`。

共用前文实例 `AC.Small.tame_CRT`。

## F7 · `AC.IntCRT.CRT_from_all_classes`

```text
#print axioms AC.IntCRT.CRT_from_all_classes
'AC.IntCRT.CRT_from_all_classes' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 49 的 9 与模 361 的 23 分别投影到模 7 的 2 和模 19 的 4。两个素数均非 jointNR。Lean 验证底数 3、5 在共同倍率 1729 下的幂同余条件，逐个指数对给出双向判据。并证明每个 parity 都有未被排除的指数对。该例检验共用 lift 和 CRT 的有限部分，不提供 genuine 素数或全覆盖。

共用前文实例 `AC.Small.tame_panel`。

共用前文实例 `AC.Small.scaled_equivalence`。

共用前文实例 `AC.Small.tame_CRT`。

## F7 · `AC.IntCRT.no_obstructions`

```text
#print axioms AC.IntCRT.no_obstructions
'AC.IntCRT.no_obstructions' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 49 的 9 与模 361 的 23 分别投影到模 7 的 2 和模 19 的 4。两个素数均非 jointNR。Lean 验证底数 3、5 在共同倍率 1729 下的幂同余条件，逐个指数对给出双向判据。并证明每个 parity 都有未被排除的指数对。该例检验共用 lift 和 CRT 的有限部分，不提供 genuine 素数或全覆盖。

共用前文实例 `AC.Small.tame_panel`。

共用前文实例 `AC.Small.scaled_equivalence`。

共用前文实例 `AC.Small.tame_CRT`。

## F7 · `AC.Local.depth_three`

```text
#print axioms AC.Local.depth_three
'AC.Local.depth_three' depends on axioms: [propext, Classical.choice, Quot.sound]
```

取 p=7、A=345、α=β=0，残差 343 同时在模 49 和模 343 有正支撑。

[`AC.Small.precision7`](A303656lean/R4Replay.lean#L46)

```text
AC.Small.precision7 : AC.IntCRT.residual 345 0 0 = 343 ∧
  345 = 3 ^ 0 + 5 ^ 0 ∧ 0 < AC.Local.beta 343 ∧ 0 < AC.Local.beta 343 ∧ AC.Local.beta 343 = 0
#print axioms AC.Small.precision7
'AC.Small.precision7' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Local.depth_four`

```text
#print axioms AC.Local.depth_four
'AC.Local.depth_four' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7 时 A=345，模 2401 的 β(343) 恰为 0。这里没有假定 7 是 joint-nonregular。

共用前文实例 `AC.Small.precision7`。

## F7 · `AC.Small.shared_phase`

```text
#print axioms AC.Small.shared_phase
'AC.Small.shared_phase' depends on axioms: [propext, Classical.choice, Quot.sound]
```

逐点核验 (0,195)、(54,45)、(27,59)，且后两点在 3 处无正支撑。

[`AC.Small.shared_numbers`](A303656lean/R4Replay.lean#L81)

```text
AC.Small.shared_numbers : (5 - 5 ^ 1 = 0 ∧ 3 ^ 19 + 5 ^ 1 = 195) ∧
  (5 - 5 ^ 19 = 54 ∧ 3 ^ 19 + 5 ^ 19 = 45) ∧
    (5 - 5 ^ 37 = 27 ∧ 3 ^ 19 + 5 ^ 37 = 59) ∧ 0 < AC.Small.phase3 1 ∧ ¬0 < AC.Small.phase3 19 ∧ ¬0 < AC.Small.phase3 37
#print axioms AC.Small.shared_numbers
'AC.Small.shared_numbers' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F7 · `AC.Small.F120`

```text
#print axioms AC.Small.F120
'AC.Small.F120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

余数 50 与整数 −70 的 f 相等，均为 7π/15。

共用前文实例 `AC.Small.witness120`。

## F7 · `AC.Small.raw120`

```text
#print axioms AC.Small.raw120
'AC.Small.raw120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

在 50 类取到整数表最小值 56，归一化后 f=7π/15。

共用前文实例 `AC.Small.witness120`。

## F8 · `AC.Limit.cylinder_mass`

```text
#print axioms AC.Limit.cylinder_mass
'AC.Limit.cylinder_mass' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 的余数 50 给出质量 1/120。

[`AC.Small.profinite120`](A303656lean/LimitExample.lean#L14)

```text
AC.Small.profinite120 : AC.Limit.H.real (AC.Limit.cylinder 120 50) = 1 / 120 ∧
  (∀ (x : AC.Limit.Zhat), 0 < AC.Limit.finite 120 x) ∧
    ∫ (x : AC.Limit.Zhat), AC.Limit.finite 120 x ∂AC.Limit.H = Real.pi ∧
      ∫ (x : AC.Limit.Zhat), AC.Limit.finite 120 x ^ 2 ∂AC.Limit.H = Real.pi ^ 2 * (107 / 96)
#print axioms AC.Small.profinite120
'AC.Small.profinite120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Limit.proj_integral`

```text
#print axioms AC.Limit.proj_integral
'AC.Limit.proj_integral' depends on axioms: [propext, Classical.choice, Quot.sound]
```

f₁₂₀ 的积分和二阶矩分别是 π 和 π²·107/96。

共用前文实例 `AC.Small.profinite120`。

## F8 · `AC.Limit.LP_iff_null`

```text
#print axioms AC.Limit.LP_iff_null
'AC.Limit.LP_iff_null' depends on axioms: [propext, Classical.choice, Quot.sound]
```

q=120 的全部有限剩余类为正，且每个圆柱都非零测。全称 LP 未假定为真。

共用前文实例 `AC.Small.profinite120`。

## F8 · `AC.Limit.POS_iff_LP`

```text
#print axioms AC.Limit.POS_iff_LP
'AC.Limit.POS_iff_LP' depends on axioms: [propext, Classical.choice, Quot.sound]
```

核验模 120 层的严格正性。原模型的 ZeroLaw 未获得独立实例。

共用前文实例 `AC.Small.profinite120`。

## F8 · `AC.Limit.density_of_windows`

```text
#print axioms AC.Limit.density_of_windows
'AC.Limit.density_of_windows' depends on axioms: [propext, Classical.choice, Quot.sound]
```

集合 {3,7} 的 X=2 窗口比率 1/2，之后上极限与自然密度为零。

[`AC.Small.sparse_window`](A303656lean/LimitExample.lean#L32)

```text
AC.Small.sparse_window : AC.Limit.windowOn AC.Small.twoPoints 2 = 1 / 2 ∧
  Filter.limsup (AC.Limit.windowOn AC.Small.twoPoints) Filter.atTop = 0 ∧
    Filter.Tendsto (AC.Limit.rateOn AC.Small.twoPoints) Filter.atTop (nhds 0)
#print axioms AC.Small.sparse_window
'AC.Small.sparse_window' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Limit.V_density`

```text
#print axioms AC.Limit.V_density
'AC.Limit.V_density' depends on axioms: [propext, Classical.choice, Quot.sound]
```

核验一般窗口引理的实例，不将原问题的 POS 当作已有事实。

共用前文实例 `AC.Small.sparse_window`。

## F8 · `AC.Limit.chain`

```text
#print axioms AC.Limit.chain
'AC.Limit.chain' depends on axioms: [propext, Classical.choice, Quot.sound]
```

分别验证非空活跃面板的全输出正性、有限柱集和任意集合的窗口推导。这不是三项全称前提同时成立的实例。

共用前文实例 `AC.Small.composeQ`。

共用前文实例 `AC.Small.profinite120`。

共用前文实例 `AC.Small.sparse_window`。

## F8 · `AC.Limit.finite_pos_project`

```text
#print axioms AC.Limit.finite_pos_project
'AC.Limit.finite_pos_project' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 全输出为正，投影到模 24、15 仍为正。−70 的前两级剩余类为 50、2。未声称存在真实有限零值或全称 POS 的实例。

共用前文实例 `AC.Small.profinite120`。

[`AC.Small.project120`](A303656lean/PersistenceExample.lean#L12)

```text
AC.Small.project120 : (AC.Limit.proj 120) (AC.Limit.embed (-70)) = 50 ∧
  (AC.Limit.proj 24) (AC.Limit.embed (-70)) = 2 ∧
    (∀ (x : AC.Limit.Zhat), 0 < AC.Limit.finite 24 x) ∧ ∀ (x : AC.Limit.Zhat), 0 < AC.Limit.finite 15 x
#print axioms AC.Small.project120
'AC.Small.project120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Limit.finite_zero_lift`

```text
#print axioms AC.Limit.finite_zero_lift
'AC.Limit.finite_zero_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 全输出为正，投影到模 24、15 仍为正。−70 的前两级剩余类为 50、2。未声称存在真实有限零值或全称 POS 的实例。

共用前文实例 `AC.Small.profinite120`。

共用前文实例 `AC.Small.project120`。

## F8 · `AC.Limit.finite_zero_limit`

```text
#print axioms AC.Limit.finite_zero_limit
'AC.Limit.finite_zero_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 全输出为正，投影到模 24、15 仍为正。−70 的前两级剩余类为 50、2。未声称存在真实有限零值或全称 POS 的实例。

共用前文实例 `AC.Small.profinite120`。

共用前文实例 `AC.Small.project120`。

## F8 · `AC.Limit.POS_implies_LP`

```text
#print axioms AC.Limit.POS_implies_LP
'AC.Limit.POS_implies_LP' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 全输出为正，投影到模 24、15 仍为正。−70 的前两级剩余类为 50、2。未声称存在真实有限零值或全称 POS 的实例。

共用前文实例 `AC.Small.profinite120`。

共用前文实例 `AC.Small.project120`。

## F8 · `AC.Limit.zeroLaw_iff`

```text
#print axioms AC.Limit.zeroLaw_iff
'AC.Limit.zeroLaw_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 全输出为正，投影到模 24、15 仍为正。−70 的前两级剩余类为 50、2。未声称存在真实有限零值或全称 POS 的实例。

共用前文实例 `AC.Small.profinite120`。

共用前文实例 `AC.Small.project120`。

## F8 · `AC.Limit.mem_pairs`

```text
#print axioms AC.Limit.mem_pairs
'AC.Limit.mem_pairs' depends on axioms: [propext, Classical.choice, Quot.sound]
```

核验 r₂(0)=1、r₂(1)=4，W(2)、W(3)、W(6) 依次为 1、4、3。n=2 的零余项确实给出表示。

[`AC.Small.W_values`](A303656lean/WeightExample.lean#L13)

```text
AC.Small.W_values : AC.Limit.r2 0 = 1 ∧
  AC.Limit.r2 1 = 4 ∧ AC.Limit.W 2 = 1 ∧ AC.Limit.W 3 = 4 ∧ AC.Limit.W 6 = 3 ∧ ¬AC.IntCRT.exceptional 2
#print axioms AC.Small.W_values
'AC.Small.W_values' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Limit.r2_pos`

```text
#print axioms AC.Limit.r2_pos
'AC.Limit.r2_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
```

核验 r₂(0)=1、r₂(1)=4，W(2)、W(3)、W(6) 依次为 1、4、3。n=2 的零余项确实给出表示。

共用前文实例 `AC.Small.W_values`。

## F8 · `AC.Limit.mem_domain`

```text
#print axioms AC.Limit.mem_domain
'AC.Limit.mem_domain' depends on axioms: [propext, Classical.choice, Quot.sound]
```

核验 r₂(0)=1、r₂(1)=4，W(2)、W(3)、W(6) 依次为 1、4、3。n=2 的零余项确实给出表示。

共用前文实例 `AC.Small.W_values`。

## F8 · `AC.Limit.W_pos`

```text
#print axioms AC.Limit.W_pos
'AC.Limit.W_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
```

核验 r₂(0)=1、r₂(1)=4，W(2)、W(3)、W(6) 依次为 1、4、3。n=2 的零余项确实给出表示。

共用前文实例 `AC.Small.W_values`。

## F8 · `AC.Limit.W_zero`

```text
#print axioms AC.Limit.W_zero
'AC.Limit.W_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
```

核验 r₂(0)=1、r₂(1)=4，W(2)、W(3)、W(6) 依次为 1、4、3。n=2 的零余项确实给出表示。

共用前文实例 `AC.Small.W_values`。

## F8 · `AC.Limit.full_period`

```text
#print axioms AC.Limit.full_period
'AC.Limit.full_period' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 3 的余数 1 指示函数在 X=2 时的平均是 1/2，X 趋于无穷时是 1/3。

[`AC.Small.closed_three`](A303656lean/WeightExample.lean#L29)

```text
AC.Small.closed_three : AC.Limit.empirical (fun n => AC.Small.oneModThree ↑n) 2 = 1 / 2 ∧
  Filter.Tendsto (AC.Limit.empirical fun n => AC.Small.oneModThree ↑n) Filter.atTop (nhds (1 / 3))
#print axioms AC.Small.closed_three
'AC.Small.closed_three' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Limit.window_error`

```text
#print axioms AC.Limit.window_error
'AC.Limit.window_error' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 3 的余数 1 指示函数在 X=2 时的平均是 1/2，X 趋于无穷时是 1/3。

共用前文实例 `AC.Small.closed_three`。

## F8 · `AC.Limit.periodic`

```text
#print axioms AC.Limit.periodic
'AC.Limit.periodic' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 3 的余数 1 指示函数在 X=2 时的平均是 1/2，X 趋于无穷时是 1/3。

共用前文实例 `AC.Small.closed_three`。

## F8 · `AC.Limit.small_frequency`

```text
#print axioms AC.Limit.small_frequency
'AC.Limit.small_frequency' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 的真实权重在最小值 7π/15 上有四个余类，质量 1/30。只在这四类把权重置零，以 7π/30 为阈值，定模均方误差为 (7π/15)²/30，I4a_fixed 给出 2/15，上极限实际为 1/30。

[`AC.Small.small120`](A303656lean/TransferExample.lean#L28)

```text
AC.Small.small120 : AC.Limit.H.real (AC.Limit.small 120 AC.Small.low) = 1 / 30 ∧
  AC.Limit.small 120 (AC.Small.low / 2) = ∅
#print axioms AC.Small.small120
'AC.Small.small120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.mask_error`](A303656lean/TransferExample.lean#L66)

```text
AC.Small.mask_error : Filter.Tendsto (AC.Limit.empirical (AC.Limit.errorAt AC.Small.masked 120)) Filter.atTop
  (nhds (AC.Small.low ^ 2 * (1 / 30)))
#print axioms AC.Small.mask_error
'AC.Small.mask_error' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.mask_test`](A303656lean/TransferExample.lean#L78)

```text
AC.Small.mask_test : Filter.limsup (AC.Limit.windowOn AC.Small.minimal) Filter.atTop = 1 / 30 ∧
  Filter.limsup (AC.Limit.windowOn AC.Small.minimal) Filter.atTop ≤ 2 / 15 ∧
    (MeasureTheory.eLpNorm (AC.Limit.finite 120) 2 AC.Limit.H).toReal ^ 2 = Real.pi ^ 2 * (107 / 96)
#print axioms AC.Small.mask_test
'AC.Small.mask_test' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Limit.I4a_fixed`

```text
#print axioms AC.Limit.I4a_fixed
'AC.Limit.I4a_fixed' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 的真实权重在最小值 7π/15 上有四个余类，质量 1/30。只在这四类把权重置零，以 7π/30 为阈值，定模均方误差为 (7π/15)²/30，I4a_fixed 给出 2/15，上极限实际为 1/30。

共用前文实例 `AC.Small.small120`。

共用前文实例 `AC.Small.mask_error`。

共用前文实例 `AC.Small.mask_test`。

## F8 · `AC.Limit.I4a`

```text
#print axioms AC.Limit.I4a
'AC.Limit.I4a' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 的真实权重在最小值 7π/15 上有四个余类，质量 1/30。只在这四类把权重置零，以 7π/30 为阈值，定模均方误差为 (7π/15)²/30，I4a_fixed 给出 2/15，上极限实际为 1/30。此例不声称原始 W 的 (I.3)。

共用前文实例 `AC.Small.mask_test`。

共用前文实例 `AC.Small.W_values`。

## F8 · `AC.Limit.integral_sq`

```text
#print axioms AC.Limit.integral_sq
'AC.Limit.integral_sq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

实际 f₁₂₀ 的范数平方为 π²·107/96。

共用前文实例 `AC.Small.mask_test`。

## F8 · `AC.Limit.energy_zero`

```text
#print axioms AC.Limit.energy_zero
'AC.Limit.energy_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
```

检验真实模 120 的 L² 范数、最小值集和非零定模误差模型。全称收敛和原始 W 的 I3 未作为已证实例。

共用前文实例 `AC.Small.profinite120`。

共用前文实例 `AC.Small.mask_test`。

## F8 · `AC.Limit.tail_mass`

```text
#print axioms AC.Limit.tail_mass
'AC.Limit.tail_mass' depends on axioms: [propext, Classical.choice, Quot.sound]
```

检验真实模 120 的 L² 范数、最小值集和非零定模误差模型。全称收敛和原始 W 的 I3 未作为已证实例。

共用前文实例 `AC.Small.profinite120`。

共用前文实例 `AC.Small.mask_test`。

## F8 · `AC.Limit.V_of_I3`

```text
#print axioms AC.Limit.V_of_I3
'AC.Limit.V_of_I3' depends on axioms: [propext, Classical.choice, Quot.sound]
```

检验真实模 120 的 L² 范数、最小值集和非零定模误差模型。全称收敛和原始 W 的 I3 未作为已证实例。

共用前文实例 `AC.Small.profinite120`。

共用前文实例 `AC.Small.mask_test`。

## F8 · `AC.Limit.chain_I3`

```text
#print axioms AC.Limit.chain_I3
'AC.Limit.chain_I3' depends on axioms: [propext, Classical.choice, Quot.sound]
```

检验真实模 120 的 L² 范数、最小值集和非零定模误差模型。全称收敛和原始 W 的 I3 未作为已证实例。

共用前文实例 `AC.Small.profinite120`。

共用前文实例 `AC.Small.mask_test`。

## F8 · `AC.Limit.splitSolution_bij`

```text
#print axioms AC.Limit.splitSolution_bij
'AC.Limit.splitSolution_bij' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 12 的同余 u²+v²=1 有 32 组解，β₁₂(1)=8/3=β₄(1)β₃(1)。

[`AC.Small.beta12`](A303656lean/OutputExample.lean#L12)

```text
AC.Small.beta12 : AC.Local.beta 1 = AC.Local.beta 1 * AC.Local.beta 1 ∧
  AC.Local.beta 1 = 8 / 3 ∧ ∏ p ∈ Nat.primeFactors 12, AC.Local.beta ((AC.Grid.red ⋯) 1) = 8 / 3
#print axioms AC.Small.beta12
'AC.Small.beta12' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Limit.beta_crt`

```text
#print axioms AC.Limit.beta_crt
'AC.Limit.beta_crt' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 12 的同余 u²+v²=1 有 32 组解，β₁₂(1)=8/3=β₄(1)β₃(1)。

共用前文实例 `AC.Small.beta12`。

## F8 · `AC.Limit.powerAt_project`

```text
#print axioms AC.Limit.powerAt_project
'AC.Limit.powerAt_project' depends on axioms: [propext, Classical.choice, Quot.sound]
```

α=0 时 3、5 的 eventual powers 分别是 81、25 mod 120，与普通的 1 不同。α=120 时与普通幂相等。

[`AC.Small.eventual120`](A303656lean/OutputExample.lean#L33)

```text
AC.Small.eventual120 : (AC.Limit.proj 120) (AC.Limit.eventualPower 3 (AC.Limit.embed 0)) = 81 ∧
  (AC.Limit.proj 120) (AC.Limit.eventualPower 5 (AC.Limit.embed 0)) = 25 ∧
    (AC.Limit.proj 120) (AC.Limit.eventualPower 3 (AC.Limit.embed 120)) = 3 ^ 120
#print axioms AC.Small.eventual120
'AC.Small.eventual120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Limit.powerAt_eventual`

```text
#print axioms AC.Limit.powerAt_eventual
'AC.Limit.powerAt_eventual' depends on axioms: [propext, Classical.choice, Quot.sound]
```

α=0 时 3、5 的 eventual powers 分别是 81、25 mod 120，与普通的 1 不同。α=120 时与普通幂相等。

共用前文实例 `AC.Small.eventual120`。

## F8 · `AC.Limit.continuous_eventualPower`

```text
#print axioms AC.Limit.continuous_eventualPower
'AC.Limit.continuous_eventualPower' depends on axioms: [propext, Classical.choice, Quot.sound]
```

α=0 时 3、5 的 eventual powers 分别是 81、25 mod 120，与普通的 1 不同。α=120 时与普通幂相等。

共用前文实例 `AC.Small.eventual120`。

## F8 · `AC.Limit.proj_power_large`

```text
#print axioms AC.Limit.proj_power_large
'AC.Limit.proj_power_large' depends on axioms: [propext, Classical.choice, Quot.sound]
```

α=0 时 3、5 的 eventual powers 分别是 81、25 mod 120，与普通的 1 不同。α=120 时与普通幂相等。

共用前文实例 `AC.Small.eventual120`。

## F8 · `AC.Limit.output_integral`

```text
#print axioms AC.Limit.output_integral
'AC.Limit.output_integral' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 柱集 50 的质量为 7/1800，任意模 120 柱集均为正测。四个零输入的输出在 K 中，模 120 等于 106，没有任何有限零见证。全称 LP 及其逆命题的实际反例均未知。

[`AC.Small.law120`](A303656lean/OutputExample.lean#L45)

```text
AC.Small.law120 : AC.Limit.rho.real (AC.Limit.cylinder 120 50) = 7 / 1800 ∧
  (∀ (x : AC.Limit.Zhat), 0 < AC.Limit.rho (AC.Limit.cylinder 120 ((AC.Limit.proj 120) x))) ∧
    ∃ x ∈ AC.Limit.K, (AC.Limit.proj 120) x = 106 ∧ x ∉ AC.Limit.finiteZeros
#print axioms AC.Small.law120
'AC.Small.law120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.eventual120`。

## F8 · `AC.Limit.summand_beta`

```text
#print axioms AC.Limit.summand_beta
'AC.Limit.summand_beta' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 柱集 50 的质量为 7/1800，任意模 120 柱集均为正测。四个零输入的输出在 K 中，模 120 等于 106，没有任何有限零见证。全称 LP 及其逆命题的实际反例均未知。

共用前文实例 `AC.Small.law120`。

共用前文实例 `AC.Small.eventual120`。

## F8 · `AC.Limit.finite_count`

```text
#print axioms AC.Limit.finite_count
'AC.Limit.finite_count' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 柱集 50 的质量为 7/1800，任意模 120 柱集均为正测。四个零输入的输出在 K 中，模 120 等于 106，没有任何有限零见证。全称 LP 及其逆命题的实际反例均未知。

共用前文实例 `AC.Small.law120`。

共用前文实例 `AC.Small.eventual120`。

## F8 · `AC.Limit.rho_cylinder`

```text
#print axioms AC.Limit.rho_cylinder
'AC.Limit.rho_cylinder' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 柱集 50 的质量为 7/1800，任意模 120 柱集均为正测。四个零输入的输出在 K 中，模 120 等于 106，没有任何有限零见证。全称 LP 及其逆命题的实际反例均未知。

共用前文实例 `AC.Small.law120`。

共用前文实例 `AC.Small.eventual120`。

## F8 · `AC.Limit.finite_eq_mass`

```text
#print axioms AC.Limit.finite_eq_mass
'AC.Limit.finite_eq_mass' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 柱集 50 的质量为 7/1800，任意模 120 柱集均为正测。四个零输入的输出在 K 中，模 120 等于 106，没有任何有限零见证。全称 LP 及其逆命题的实际反例均未知。

共用前文实例 `AC.Small.law120`。

共用前文实例 `AC.Small.eventual120`。

## F8 · `AC.Limit.finite_zero_iff`

```text
#print axioms AC.Limit.finite_zero_iff
'AC.Limit.finite_zero_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 柱集 50 的质量为 7/1800，任意模 120 柱集均为正测。四个零输入的输出在 K 中，模 120 等于 106，没有任何有限零见证。全称 LP 及其逆命题的实际反例均未知。

共用前文实例 `AC.Small.law120`。

共用前文实例 `AC.Small.eventual120`。

## F8 · `AC.Limit.K_eq_range`

```text
#print axioms AC.Limit.K_eq_range
'AC.Limit.K_eq_range' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 柱集 50 的质量为 7/1800，任意模 120 柱集均为正测。四个零输入的输出在 K 中，模 120 等于 106，没有任何有限零见证。全称 LP 及其逆命题的实际反例均未知。

共用前文实例 `AC.Small.law120`。

共用前文实例 `AC.Small.eventual120`。

## F8 · `AC.Limit.support_finite`

```text
#print axioms AC.Limit.support_finite
'AC.Limit.support_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 柱集 50 的质量为 7/1800，任意模 120 柱集均为正测。四个零输入的输出在 K 中，模 120 等于 106，没有任何有限零见证。全称 LP 及其逆命题的实际反例均未知。

共用前文实例 `AC.Small.law120`。

共用前文实例 `AC.Small.eventual120`。

## F8 · `AC.Limit.LP_iff_full`

```text
#print axioms AC.Limit.LP_iff_full
'AC.Limit.LP_iff_full' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 柱集 50 的质量为 7/1800，任意模 120 柱集均为正测。四个零输入的输出在 K 中，模 120 等于 106，没有任何有限零见证。全称 LP 及其逆命题的实际反例均未知。

共用前文实例 `AC.Small.law120`。

共用前文实例 `AC.Small.eventual120`。

## F8 · `AC.Limit.LP_iff_surjective`

```text
#print axioms AC.Limit.LP_iff_surjective
'AC.Limit.LP_iff_surjective' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 柱集 50 的质量为 7/1800，任意模 120 柱集均为正测。四个零输入的输出在 K 中，模 120 等于 106，没有任何有限零见证。全称 LP 及其逆命题的实际反例均未知。

共用前文实例 `AC.Small.law120`。

共用前文实例 `AC.Small.eventual120`。

## F8 · `AC.Limit.off_support_zero`

```text
#print axioms AC.Limit.off_support_zero
'AC.Limit.off_support_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 柱集 50 的质量为 7/1800，任意模 120 柱集均为正测。四个零输入的输出在 K 中，模 120 等于 106，没有任何有限零见证。全称 LP 及其逆命题的实际反例均未知。

共用前文实例 `AC.Small.law120`。

共用前文实例 `AC.Small.eventual120`。

## F8 · `AC.Limit.zeroLaw_on_K`

```text
#print axioms AC.Limit.zeroLaw_on_K
'AC.Limit.zeroLaw_on_K' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 柱集 50 的质量为 7/1800，任意模 120 柱集均为正测。四个零输入的输出在 K 中，模 120 等于 106，没有任何有限零见证。全称 LP 及其逆命题的实际反例均未知。

共用前文实例 `AC.Small.law120`。

共用前文实例 `AC.Small.eventual120`。

## F8 · `AC.Limit.test_dvd`

```text
#print axioms AC.Limit.test_dvd
'AC.Limit.test_dvd' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。

[`AC.Small.projection120`](A303656lean/MartingaleExample.lean#L15)

```text
AC.Small.projection120 : AC.Limit.H[AC.Limit.finite 120 | AC.Limit.classes 24] =ᵐ[AC.Limit.H] AC.Limit.finite 24 ∧
  AC.Limit.H[AC.Limit.along 5 | ↑AC.Limit.levels 4] =ᵐ[AC.Limit.H] AC.Limit.along 4 ∧
    ∫ (x : AC.Limit.Zhat) in AC.Limit.cylinder 120 50, AC.Limit.finite 720 x ∂AC.Limit.H = Real.pi * (7 / 1800) ∧
      AC.Limit.second 1 = Real.pi ^ 2 ∧
        ∫ (x : AC.Limit.Zhat), (AC.Limit.finite 120 x - AC.Limit.finite 1 x) ^ 2 ∂AC.Limit.H = Real.pi ^ 2 * (11 / 96)
#print axioms AC.Small.projection120
'AC.Small.projection120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.finite_mean`

```text
#print axioms AC.Limit.finite_mean
'AC.Limit.finite_mean' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.mixed`

```text
#print axioms AC.Limit.mixed
'AC.Limit.mixed' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.difference`

```text
#print axioms AC.Limit.difference
'AC.Limit.difference' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.second_mono`

```text
#print axioms AC.Limit.second_mono
'AC.Limit.second_mono' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.finite_setIntegral`

```text
#print axioms AC.Limit.finite_setIntegral
'AC.Limit.finite_setIntegral' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.cond_finite`

```text
#print axioms AC.Limit.cond_finite
'AC.Limit.cond_finite' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.residue_Borel`

```text
#print axioms AC.Limit.residue_Borel
'AC.Limit.residue_Borel' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.along_martingale`

```text
#print axioms AC.Limit.along_martingale
'AC.Limit.along_martingale' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.bounded_one`

```text
#print axioms AC.Limit.bounded_one
'AC.Limit.bounded_one' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.along_ae`

```text
#print axioms AC.Limit.along_ae
'AC.Limit.along_ae' depends on axioms: [propext, Classical.choice, Quot.sound]
```

原序列在模 120 余类 50 对应的最小值柱集内确实有收敛点。模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。该有限检验不证明全称二阶矩界或 I3。

共用前文实例 `AC.Small.projection120`。

[`AC.Small.convergence_point`](A303656lean/MartingaleExample.lean#L36)

```text
AC.Small.convergence_point : ∃ x,
  (AC.Limit.proj 120) x = 50 ∧
    AC.Limit.finite 120 x = AC.Small.low ∧
      Filter.Tendsto (fun j => AC.Limit.along j x) Filter.atTop (nhds (AC.Limit.limit x))
#print axioms AC.Small.convergence_point
'AC.Small.convergence_point' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.bound_iff`

```text
#print axioms AC.Limit.bound_iff
'AC.Limit.bound_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

原序列在模 120 余类 50 对应的最小值柱集内确实有收敛点。模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。该有限检验不证明全称二阶矩界或 I3。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.convergence_point`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.second_limit`

```text
#print axioms AC.Limit.second_limit
'AC.Limit.second_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

原序列在模 120 余类 50 对应的最小值柱集内确实有收敛点。模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。该有限检验不证明全称二阶矩界或 I3。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.convergence_point`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.energy_eq`

```text
#print axioms AC.Limit.energy_eq
'AC.Limit.energy_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

原序列在模 120 余类 50 对应的最小值柱集内确实有收敛点。模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。该有限检验不证明全称二阶矩界或 I3。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.convergence_point`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.convergence_iff`

```text
#print axioms AC.Limit.convergence_iff
'AC.Limit.convergence_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

原序列在模 120 余类 50 对应的最小值柱集内确实有收敛点。模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。该有限检验不证明全称二阶矩界或 I3。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.convergence_point`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.cond_limit`

```text
#print axioms AC.Limit.cond_limit
'AC.Limit.cond_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

原序列在模 120 余类 50 对应的最小值柱集内确实有收敛点。模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。该有限检验不证明全称二阶矩界或 I3。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.convergence_point`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.density_L2`

```text
#print axioms AC.Limit.density_L2
'AC.Limit.density_L2' depends on axioms: [propext, Classical.choice, Quot.sound]
```

原序列在模 120 余类 50 对应的最小值柱集内确实有收敛点。模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。该有限检验不证明全称二阶矩界或 I3。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.convergence_point`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.density_mean`

```text
#print axioms AC.Limit.density_mean
'AC.Limit.density_mean' depends on axioms: [propext, Classical.choice, Quot.sound]
```

原序列在模 120 余类 50 对应的最小值柱集内确实有收敛点。模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。该有限检验不证明全称二阶矩界或 I3。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.convergence_point`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.rho_withDensity`

```text
#print axioms AC.Limit.rho_withDensity
'AC.Limit.rho_withDensity' depends on axioms: [propext, Classical.choice, Quot.sound]
```

原序列在模 120 余类 50 对应的最小值柱集内确实有收敛点。模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。该有限检验不证明全称二阶矩界或 I3。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.convergence_point`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.rho_ac_support`

```text
#print axioms AC.Limit.rho_ac_support
'AC.Limit.rho_ac_support' depends on axioms: [propext, Classical.choice, Quot.sound]
```

原序列在模 120 余类 50 对应的最小值柱集内确实有收敛点。模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。该有限检验不证明全称二阶矩界或 I3。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.convergence_point`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.support_ac_iff`

```text
#print axioms AC.Limit.support_ac_iff
'AC.Limit.support_ac_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

原序列在模 120 余类 50 对应的最小值柱集内确实有收敛点。模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。该有限检验不证明全称二阶矩界或 I3。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.convergence_point`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.A2_iff_bound_zero`

```text
#print axioms AC.Limit.A2_iff_bound_zero
'AC.Limit.A2_iff_bound_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
```

原序列在模 120 余类 50 对应的最小值柱集内确实有收敛点。模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。该有限检验不证明全称二阶矩界或 I3。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.convergence_point`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.I4a_difference`

```text
#print axioms AC.Limit.I4a_difference
'AC.Limit.I4a_difference' depends on axioms: [propext, Classical.choice, Quot.sound]
```

原序列在模 120 余类 50 对应的最小值柱集内确实有收敛点。模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。该有限检验不证明全称二阶矩界或 I3。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.convergence_point`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Limit.V_of_bound`

```text
#print axioms AC.Limit.V_of_bound
'AC.Limit.V_of_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

原序列在模 120 余类 50 对应的最小值柱集内确实有收敛点。模 24、120 对应阶乘第 4、5 层。验证条件期望等式及从模 1 到模 120 的平方差 π²·11/96。模 720 在模 120 余类 50 上的积分为 π·7/1800。该有限检验不证明全称二阶矩界或 I3。

共用前文实例 `AC.Small.projection120`。

共用前文实例 `AC.Small.convergence_point`。

共用前文实例 `AC.Small.law120`。

## F8 · `AC.Romanoff.valuation_le`

```text
#print axioms AC.Romanoff.valuation_le
'AC.Romanoff.valuation_le' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 25、120 的周期为 1、2。验证模 120 指数 0 与 2 相同、与 1 不同，两个正项之和 53/1200，也是全级数下界。

[`AC.Small.axis_test`](A303656lean/RomanoffExample.lean#L12)

```text
AC.Small.axis_test : AC.Local.axis 25 5 = 1 ∧
  AC.Local.axis 120 5 = 2 ∧
    AC.Limit.powerAt 120 5 0 = AC.Limit.powerAt 120 5 2 ∧ AC.Limit.powerAt 120 5 0 ≠ AC.Limit.powerAt 120 5 1
#print axioms AC.Small.axis_test
'AC.Small.axis_test' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.series_test`](A303656lean/RomanoffExample.lean#L23)

```text
AC.Small.series_test : ∑ d ∈ {25, 120}, AC.Romanoff.term5 d = 53 / 1200 ∧
  53 / 1200 ≤ ∑' (d : ℕ), AC.Romanoff.term5 d ∧ 1 / 25 + 1 / 120 ≤ 150 ∧ 120 ∣ 5 ^ 120 * AC.Romanoff.aux 2
#print axioms AC.Small.series_test
'AC.Small.series_test' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Romanoff.log_weight`

```text
#print axioms AC.Romanoff.log_weight
'AC.Romanoff.log_weight' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 25、120 的周期为 1、2。验证模 120 指数 0 与 2 相同、与 1 不同，两个正项之和 53/1200，也是全级数下界。

共用前文实例 `AC.Small.axis_test`。

共用前文实例 `AC.Small.series_test`。

## F8 · `AC.Romanoff.weight_bound`

```text
#print axioms AC.Romanoff.weight_bound
'AC.Romanoff.weight_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 25、120 的周期为 1、2。验证模 120 指数 0 与 2 相同、与 1 不同，两个正项之和 53/1200，也是全级数下界。

共用前文实例 `AC.Small.axis_test`。

共用前文实例 `AC.Small.series_test`。

## F8 · `AC.Romanoff.prime_weight_bound`

```text
#print axioms AC.Romanoff.prime_weight_bound
'AC.Romanoff.prime_weight_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 25、120 的周期为 1、2。验证模 120 指数 0 与 2 相同、与 1 不同，两个正项之和 53/1200，也是全级数下界。

共用前文实例 `AC.Small.axis_test`。

共用前文实例 `AC.Small.series_test`。

## F8 · `AC.Romanoff.covers`

```text
#print axioms AC.Romanoff.covers
'AC.Romanoff.covers' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 25、120 的周期为 1、2。验证模 120 指数 0 与 2 相同、与 1 不同，两个正项之和 53/1200，也是全级数下界。

共用前文实例 `AC.Small.axis_test`。

共用前文实例 `AC.Small.series_test`。

## F8 · `AC.Romanoff.horizon`

```text
#print axioms AC.Romanoff.horizon
'AC.Romanoff.horizon' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 25、120 的周期为 1、2。验证模 120 指数 0 与 2 相同、与 1 不同，两个正项之和 53/1200，也是全级数下界。

共用前文实例 `AC.Small.axis_test`。

共用前文实例 `AC.Small.series_test`。

## F8 · `AC.Romanoff.partial_le`

```text
#print axioms AC.Romanoff.partial_le
'AC.Romanoff.partial_le' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 25、120 的周期为 1、2。验证模 120 指数 0 与 2 相同、与 1 不同，两个正项之和 53/1200，也是全级数下界。

共用前文实例 `AC.Small.axis_test`。

共用前文实例 `AC.Small.series_test`。

## F8 · `AC.Romanoff.summable5`

```text
#print axioms AC.Romanoff.summable5
'AC.Romanoff.summable5' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 25、120 的周期为 1、2。验证模 120 指数 0 与 2 相同、与 1 不同，两个正项之和 53/1200，也是全级数下界。

共用前文实例 `AC.Small.axis_test`。

共用前文实例 `AC.Small.series_test`。

## F8 · `AC.Romanoff.period_iff`

```text
#print axioms AC.Romanoff.period_iff
'AC.Romanoff.period_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 25、120 的周期为 1、2。验证模 120 指数 0 与 2 相同、与 1 不同，两个正项之和 53/1200，也是全级数下界。

共用前文实例 `AC.Small.axis_test`。

共用前文实例 `AC.Small.series_test`。

## F8 · `AC.Romanoff.axis_dvd_axis`

```text
#print axioms AC.Romanoff.axis_dvd_axis
'AC.Romanoff.axis_dvd_axis' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 25、120 的周期为 1、2。验证模 120 指数 0 与 2 相同、与 1 不同，两个正项之和 53/1200，也是全级数下界。

共用前文实例 `AC.Small.axis_test`。

共用前文实例 `AC.Small.series_test`。

## F8 · `AC.Romanoff.axis_order`

```text
#print axioms AC.Romanoff.axis_order
'AC.Romanoff.axis_order' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 25、120 的周期为 1、2。验证模 120 指数 0 与 2 相同、与 1 不同，两个正项之和 53/1200，也是全级数下界。

共用前文实例 `AC.Small.axis_test`。

共用前文实例 `AC.Small.series_test`。

## F8 · `AC.Romanoff.T1_summable`

```text
#print axioms AC.Romanoff.T1_summable
'AC.Romanoff.T1_summable' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 25、120 的周期为 1、2。验证模 120 指数 0 与 2 相同、与 1 不同，两个正项之和 53/1200，也是全级数下界。

共用前文实例 `AC.Small.axis_test`。

共用前文实例 `AC.Small.series_test`。

## F8 · `AC.Romanoff.T2_summable`

```text
#print axioms AC.Romanoff.T2_summable
'AC.Romanoff.T2_summable' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 25、120 的周期为 1、2。验证模 120 指数 0 与 2 相同、与 1 不同，两个正项之和 53/1200，也是全级数下界。

共用前文实例 `AC.Small.axis_test`。

共用前文实例 `AC.Small.series_test`。

## F8 · `AC.Quad.linear_atom`

```text
#print axioms AC.Quad.linear_atom
'AC.Quad.linear_atom' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 12，平移 (2,0)，右端 4。144 个点中 48 个给出这个差值，线性上界取等。

[`AC.Small.linear12`](A303656lean/ProfiniteExample.lean#L34)

```text
AC.Small.linear12 : AC.Quad.content (2, 0) = 2 ∧
  AC.Quad.entry (2, 0) 4 = 1 / 3 ∧ 12 * AC.Quad.entry (2, 0) 4 = 2 * ↑(AC.Quad.content (2, 0))
#print axioms AC.Small.linear12
'AC.Small.linear12' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Quad.entry_price`

```text
#print axioms AC.Quad.entry_price
'AC.Quad.entry_price' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 12，平移 (2,0)，右端 4。144 个点中 48 个给出这个差值，线性上界取等。

共用前文实例 `AC.Small.linear12`。

## F8 · `AC.Quad.pair_bound`

```text
#print axioms AC.Quad.pair_bound
'AC.Quad.pair_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 12，平移 (2,0)，右端 4。144 个点中 48 个给出这个差值，线性上界取等。

共用前文实例 `AC.Small.linear12`。

## F8 · `AC.Quad.kernel_identity`

```text
#print axioms AC.Quad.kernel_identity
'AC.Quad.kernel_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 3 的自相关核在差 0、1 分别为 11/9、8/9，检验非零差的上界。

[`AC.Small.kernel3`](A303656lean/ProfiniteExample.lean#L14)

```text
AC.Small.kernel3 : AC.Quad.kernel 3 0 0 = 11 / 9 ∧
  AC.Quad.kernel 3 0 1 = 8 / 9 ∧ AC.Quad.kernel 3 0 1 ≤ 2 * AC.Quad.divSum 3 (1 - 0)
#print axioms AC.Small.kernel3
'AC.Small.kernel3' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Quad.kernel_le`

```text
#print axioms AC.Quad.kernel_le
'AC.Quad.kernel_le' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 3 的自相关核在差 0、1 分别为 11/9、8/9，检验非零差的上界。

共用前文实例 `AC.Small.kernel3`。

## F8 · `AC.Quad.V16`

```text
#print axioms AC.Quad.V16
'AC.Quad.V16' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 3 的自相关核在差 0、1 分别为 11/9、8/9。模 120 实际二阶矩为 π²·107/96。

共用前文实例 `AC.Small.kernel3`。

共用前文实例 `AC.Small.profinite120`。

## F8 · `AC.Quad.power_atom`

```text
#print axioms AC.Quad.power_atom
'AC.Quad.power_atom' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 25 和 120 的底数 5 最终周期分别为 1、2。模 120 指数 0 和 2 碰撞，0 和 1 不碰撞。对应级数两项之和为 53/1200。

共用前文实例 `AC.Small.axis_test`。

共用前文实例 `AC.Small.series_test`。

## F8 · `AC.Quad.collision`

```text
#print axioms AC.Quad.collision
'AC.Quad.collision' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 25 和 120 的底数 5 最终周期分别为 1、2。模 120 指数 0 和 2 碰撞，0 和 1 不碰撞。对应级数两项之和为 53/1200。

共用前文实例 `AC.Small.axis_test`。

共用前文实例 `AC.Small.series_test`。

## F8 · `AC.Quad.mean_divSum`

```text
#print axioms AC.Quad.mean_divSum
'AC.Quad.mean_divSum' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 25 和 120 的底数 5 最终周期分别为 1、2。模 120 指数 0 和 2 碰撞，0 和 1 不碰撞。对应级数两项之和为 53/1200。

共用前文实例 `AC.Small.axis_test`。

共用前文实例 `AC.Small.series_test`。

## F8 · `AC.Quad.second_upper`

```text
#print axioms AC.Quad.second_upper
'AC.Quad.second_upper' depends on axioms: [propext, Classical.choice, Quot.sound]
```

25、120 两项之和为 53/1200。模 120 的二阶矩严格大于模 1。

共用前文实例 `AC.Small.series_test`。

共用前文实例 `AC.Small.profinite120`。

## F8 · `AC.Quad.bounded`

```text
#print axioms AC.Quad.bounded
'AC.Quad.bounded' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 1 和模 120 的二阶矩之差为 π²·11/96。

共用前文实例 `AC.Small.projection120`。

## F8 · `AC.Limit.convergence`

```text
#print axioms AC.Limit.convergence
'AC.Limit.convergence' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 的 50 类上 ∫f∞=π·7/1800，存在支集内极限严格为正的点，且 C≥π²·107/96。另有模 120 向模 24 的条件期望实例。

[`AC.Small.positive_on_50`](A303656lean/ProfiniteExample.lean#L47)

```text
AC.Small.positive_on_50 : ∫ (x : AC.Limit.Zhat) in AC.Limit.cylinder 120 50, AC.Limit.limit x ∂AC.Limit.H =
    Real.pi * (7 / 1800) ∧
  (∃ x ∈ AC.Limit.K, (AC.Limit.proj 120) x = 50 ∧ 0 < AC.Limit.limit x) ∧ Real.pi ^ 2 * (107 / 96) ≤ AC.Limit.C
#print axioms AC.Small.positive_on_50
'AC.Small.positive_on_50' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.projection120`。

## F8 · `AC.Limit.A2_density`

```text
#print axioms AC.Limit.A2_density
'AC.Limit.A2_density' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 的 50 类上 ∫f∞=π·7/1800，存在支集内极限严格为正的点，且 C≥π²·107/96。另有模 120 向模 24 的条件期望实例。

共用前文实例 `AC.Small.positive_on_50`。

共用前文实例 `AC.Small.projection120`。

## F8 · `AC.Limit.A2_projection`

```text
#print axioms AC.Limit.A2_projection
'AC.Limit.A2_projection' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 的 50 类上 ∫f∞=π·7/1800，存在支集内极限严格为正的点，且 C≥π²·107/96。另有模 120 向模 24 的条件期望实例。

共用前文实例 `AC.Small.positive_on_50`。

共用前文实例 `AC.Small.projection120`。

## F8 · `AC.Limit.A2_iff_support`

```text
#print axioms AC.Limit.A2_iff_support
'AC.Limit.A2_iff_support' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 的 50 类上 ∫f∞=π·7/1800，存在支集内极限严格为正的点，且 C≥π²·107/96。另有模 120 向模 24 的条件期望实例。

共用前文实例 `AC.Small.positive_on_50`。

共用前文实例 `AC.Small.projection120`。

## F8 · `AC.Limit.A2_iff_zero_on_support`

```text
#print axioms AC.Limit.A2_iff_zero_on_support
'AC.Limit.A2_iff_zero_on_support' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 的 50 类上 ∫f∞=π·7/1800，存在支集内极限严格为正的点，且 C≥π²·107/96。另有模 120 向模 24 的条件期望实例。

共用前文实例 `AC.Small.positive_on_50`。

共用前文实例 `AC.Small.projection120`。

## F8 · `AC.Limit.Aloc`

```text
#print axioms AC.Limit.Aloc
'AC.Limit.Aloc' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 的 50 类上 ∫f∞=π·7/1800，存在支集内极限严格为正的点，且 C≥π²·107/96。另有模 120 向模 24 的条件期望实例。

共用前文实例 `AC.Small.positive_on_50`。

共用前文实例 `AC.Small.projection120`。

## F8 · `AC.Limit.C_eq`

```text
#print axioms AC.Limit.C_eq
'AC.Limit.C_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 的 50 类上 ∫f∞=π·7/1800，存在支集内极限严格为正的点，且 C≥π²·107/96。另有模 120 向模 24 的条件期望实例。

共用前文实例 `AC.Small.positive_on_50`。

共用前文实例 `AC.Small.projection120`。

## F8 · `AC.Limit.I3_iff`

```text
#print axioms AC.Limit.I3_iff
'AC.Limit.I3_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

用模 120 在最小值类置零的受控权重检验定模转移，同时检验实际能量下界。未给出 W 的全模数算术估计。

共用前文实例 `AC.Small.mask_test`。

共用前文实例 `AC.Small.positive_on_50`。

## F8 · `AC.Limit.V_from_I3`

```text
#print axioms AC.Limit.V_from_I3
'AC.Limit.V_from_I3' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 的受控权重给出频率 1/30 和上界 2/15，实例只检验定模步骤。

共用前文实例 `AC.Small.mask_test`。

## F8 · `AC.Limit.checked_chain`

```text
#print axioms AC.Limit.checked_chain
'AC.Limit.checked_chain' depends on axioms: [propext, Classical.choice, Quot.sound]
```

检验真实模 120 柱集上的严格正性及受控定模权重，未假设已经验证全称 (N) 或两个无限前提。

共用前文实例 `AC.Small.mask_test`。

共用前文实例 `AC.Small.positive_on_50`。

## F8 · `AC.Limit.tail_density`

```text
#print axioms AC.Limit.tail_density
'AC.Limit.tail_density' depends on axioms: [propext, Classical.choice, Quot.sound]
```

检验模 120 的严格正性、频率和局部均方，不能代替 OldCertificate、TailCondition 和两个无限前提。

共用前文实例 `AC.Small.mask_test`。

共用前文实例 `AC.Small.positive_on_50`。

## F8 · `AC.Precision.axis_stride`

```text
#print axioms AC.Precision.axis_stride
'AC.Precision.axis_stride' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P={5} 时截断模数为 5，周期为 4、1。对一切 A 有 f₆₂₅(A)=f₅(A)，在 0、1 两类分别为 4π/5 与 21π/20。幂和在零类的质量为 0，加入两平方后为 4/25。P={2} 的截断模数为 8。

[`AC.Small.panel5`](A303656lean/PrecisionExample.lean#L16)

```text
AC.Small.panel5 : AC.Precision.depth {5} 5 = 1 ∧ AC.Precision.cutoff {5} = 5 ∧ AC.Precision.cutoff {2} = 8
#print axioms AC.Small.panel5
'AC.Small.panel5' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.periods5`](A303656lean/PrecisionExample.lean#L30)

```text
AC.Small.periods5 : AC.Local.axis 5 3 = 4 ∧ AC.Local.axis 5 5 = 1
#print axioms AC.Small.periods5
'AC.Small.periods5' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.stable5`](A303656lean/PrecisionExample.lean#L76)

```text
AC.Small.stable5 : (∀ (A : ℤ), AC.Local.f 625 A = AC.Local.f 5 A) ∧
  AC.Local.f 625 0 = Real.pi * (4 / 5) ∧
    AC.Local.f 625 1 = Real.pi * (21 / 20) ∧
      AC.Limit.rho.real (AC.Limit.cylinder 5 0) = 4 / 25 ∧
        AC.Precision.mu.real (AC.Limit.cylinder 5 0) = 0 ∧
          AC.Limit.H[AC.Limit.limit | AC.Precision.coordinates {5}] =ᵐ[AC.Limit.H] AC.Limit.finite 5
#print axioms AC.Small.stable5
'AC.Small.stable5' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Precision.local_period`

```text
#print axioms AC.Precision.local_period
'AC.Precision.local_period' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P={5} 时截断模数为 5，周期为 4、1。对一切 A 有 f₆₂₅(A)=f₅(A)，在 0、1 两类分别为 4π/5 与 21π/20。幂和在零类的质量为 0，加入两平方后为 4/25。P={2} 的截断模数为 8。

共用前文实例 `AC.Small.panel5`。

共用前文实例 `AC.Small.periods5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.cutoff_primes`

```text
#print axioms AC.Precision.cutoff_primes
'AC.Precision.cutoff_primes' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P={5} 时截断模数为 5，周期为 4、1。对一切 A 有 f₆₂₅(A)=f₅(A)，在 0、1 两类分别为 4π/5 与 21π/20。幂和在零类的质量为 0，加入两平方后为 4/25。P={2} 的截断模数为 8。

共用前文实例 `AC.Small.panel5`。

共用前文实例 `AC.Small.periods5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.cutoff_depth`

```text
#print axioms AC.Precision.cutoff_depth
'AC.Precision.cutoff_depth' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P={5} 时截断模数为 5，周期为 4、1。对一切 A 有 f₆₂₅(A)=f₅(A)，在 0、1 两类分别为 4π/5 与 21π/20。幂和在零类的质量为 0，加入两平方后为 4/25。P={2} 的截断模数为 8。

共用前文实例 `AC.Small.panel5`。

共用前文实例 `AC.Small.periods5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.spin_inj`

```text
#print axioms AC.Precision.spin_inj
'AC.Precision.spin_inj' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P={5} 时截断模数为 5，周期为 4、1。对一切 A 有 f₆₂₅(A)=f₅(A)，在 0、1 两类分别为 4π/5 与 21π/20。幂和在零类的质量为 0，加入两平方后为 4/25。P={2} 的截断模数为 8。

共用前文实例 `AC.Small.panel5`。

共用前文实例 `AC.Small.periods5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.spin_red`

```text
#print axioms AC.Precision.spin_red
'AC.Precision.spin_red' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P={5} 时截断模数为 5，周期为 4、1。对一切 A 有 f₆₂₅(A)=f₅(A)，在 0、1 两类分别为 4π/5 与 21π/20。幂和在零类的质量为 0，加入两平方后为 4/25。P={2} 的截断模数为 8。

共用前文实例 `AC.Small.panel5`。

共用前文实例 `AC.Small.periods5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.single_reduce`

```text
#print axioms AC.Precision.single_reduce
'AC.Precision.single_reduce' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P={5} 时截断模数为 5，周期为 4、1。对一切 A 有 f₆₂₅(A)=f₅(A)，在 0、1 两类分别为 4π/5 与 21π/20。幂和在零类的质量为 0，加入两平方后为 4/25。P={2} 的截断模数为 8。

共用前文实例 `AC.Small.panel5`。

共用前文实例 `AC.Small.periods5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.two_reduce`

```text
#print axioms AC.Precision.two_reduce
'AC.Precision.two_reduce' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P={5} 时截断模数为 5，周期为 4、1。对一切 A 有 f₆₂₅(A)=f₅(A)，在 0、1 两类分别为 4π/5 与 21π/20。幂和在零类的质量为 0，加入两平方后为 4/25。P={2} 的截断模数为 8。

共用前文实例 `AC.Small.panel5`。

共用前文实例 `AC.Small.periods5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.stabilize`

```text
#print axioms AC.Precision.stabilize
'AC.Precision.stabilize' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P={5} 时截断模数为 5，周期为 4、1。对一切 A 有 f₆₂₅(A)=f₅(A)，在 0、1 两类分别为 4π/5 与 21π/20。幂和在零类的质量为 0，加入两平方后为 4/25。P={2} 的截断模数为 8。

共用前文实例 `AC.Small.panel5`。

共用前文实例 `AC.Small.periods5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.finite_stable`

```text
#print axioms AC.Precision.finite_stable
'AC.Precision.finite_stable' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P={5} 时截断模数为 5，周期为 4、1。对一切 A 有 f₆₂₅(A)=f₅(A)，在 0、1 两类分别为 4π/5 与 21π/20。幂和在零类的质量为 0，加入两平方后为 4/25。P={2} 的截断模数为 8。

共用前文实例 `AC.Small.panel5`。

共用前文实例 `AC.Small.periods5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.f_stable`

```text
#print axioms AC.Precision.f_stable
'AC.Precision.f_stable' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P={5} 时截断模数为 5，周期为 4、1。对一切 A 有 f₆₂₅(A)=f₅(A)，在 0、1 两类分别为 4π/5 与 21π/20。幂和在零类的质量为 0，加入两平方后为 4/25。P={2} 的截断模数为 8。

共用前文实例 `AC.Small.panel5`。

共用前文实例 `AC.Small.periods5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.two_mass`

```text
#print axioms AC.Precision.two_mass
'AC.Precision.two_mass' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P={5} 时截断模数为 5，周期为 4、1。对一切 A 有 f₆₂₅(A)=f₅(A)，在 0、1 两类分别为 4π/5 与 21π/20。幂和在零类的质量为 0，加入两平方后为 4/25。P={2} 的截断模数为 8。

共用前文实例 `AC.Small.panel5`。

共用前文实例 `AC.Small.periods5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.law_trim`

```text
#print axioms AC.Precision.law_trim
'AC.Precision.law_trim' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P={5} 时截断模数为 5，周期为 4、1。对一切 A 有 f₆₂₅(A)=f₅(A)，在 0、1 两类分别为 4π/5 与 21π/20。幂和在零类的质量为 0，加入两平方后为 4/25。P={2} 的截断模数为 8。

共用前文实例 `AC.Small.panel5`。

共用前文实例 `AC.Small.periods5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.Prop13`

```text
#print axioms AC.Precision.Prop13
'AC.Precision.Prop13' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P={5} 时截断模数为 5，周期为 4、1。对一切 A 有 f₆₂₅(A)=f₅(A)，在 0、1 两类分别为 4π/5 与 21π/20。幂和在零类的质量为 0，加入两平方后为 4/25。P={2} 的截断模数为 8。

共用前文实例 `AC.Small.panel5`。

共用前文实例 `AC.Small.periods5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.cond_complete`

```text
#print axioms AC.Precision.cond_complete
'AC.Precision.cond_complete' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P={5} 时截断模数为 5，周期为 4、1。对一切 A 有 f₆₂₅(A)=f₅(A)，在 0、1 两类分别为 4π/5 与 21π/20。幂和在零类的质量为 0，加入两平方后为 4/25。P={2} 的截断模数为 8。

共用前文实例 `AC.Small.panel5`。

共用前文实例 `AC.Small.periods5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.past_full`

```text
#print axioms AC.Precision.past_full
'AC.Precision.past_full' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实非恒定 f₅ 对所有层的相对二阶矩系数均可取 1，且存在正值处条件正集概率至少为 1。f₅ 在 0、1 两类取不同值。此检查针对一般引理，未假设已证 f∞ 的一致相对估计。

[`AC.Small.relative5`](A303656lean/DetectionExample.lean#L22)

```text
AC.Small.relative5 : AC.Precision.RelativeBound (AC.Limit.finite 5) (fun x => AC.Limit.finite 5) 1 ∧
  AC.Precision.Inheritance (AC.Limit.finite 5) (fun x => AC.Limit.finite 5) 1 ∧
    AC.Limit.finite 5 (AC.Limit.embed 0) ≠ AC.Limit.finite 5 (AC.Limit.embed 1) ∧
      ∃ x, 0 < AC.Limit.finite 5 x ∧ AC.Limit.H[AC.Precision.mark (AC.Limit.finite 5) | ↑AC.Precision.past 0] x ≥ 1
#print axioms AC.Small.relative5
'AC.Small.relative5' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.low_cond`

```text
#print axioms AC.Precision.low_cond
'AC.Precision.low_cond' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实非恒定 f₅ 对所有层的相对二阶矩系数均可取 1，且存在正值处条件正集概率至少为 1。f₅ 在 0、1 两类取不同值。此检查针对一般引理，未假设已证 f∞ 的一致相对估计。

共用前文实例 `AC.Small.relative5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.low_zeros`

```text
#print axioms AC.Precision.low_zeros
'AC.Precision.low_zeros' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实非恒定 f₅ 对所有层的相对二阶矩系数均可取 1，且存在正值处条件正集概率至少为 1。f₅ 在 0、1 两类取不同值。此检查针对一般引理，未假设已证 f∞ 的一致相对估计。

共用前文实例 `AC.Small.relative5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.mark_limit`

```text
#print axioms AC.Precision.mark_limit
'AC.Precision.mark_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实非恒定 f₅ 对所有层的相对二阶矩系数均可取 1，且存在正值处条件正集概率至少为 1。f₅ 在 0、1 两类取不同值。此检查针对一般引理，未假设已证 f∞ 的一致相对估计。

共用前文实例 `AC.Small.relative5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.tangent`

```text
#print axioms AC.Precision.tangent
'AC.Precision.tangent' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实非恒定 f₅ 对所有层的相对二阶矩系数均可取 1，且存在正值处条件正集概率至少为 1。f₅ 在 0、1 两类取不同值。此检查针对一般引理，未假设已证 f∞ 的一致相对估计。

共用前文实例 `AC.Small.relative5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.relative_algebra`

```text
#print axioms AC.Precision.relative_algebra
'AC.Precision.relative_algebra' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实非恒定 f₅ 对所有层的相对二阶矩系数均可取 1，且存在正值处条件正集概率至少为 1。f₅ 在 0、1 两类取不同值。此检查针对一般引理，未假设已证 f∞ 的一致相对估计。

共用前文实例 `AC.Small.relative5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.inherit_bound`

```text
#print axioms AC.Precision.inherit_bound
'AC.Precision.inherit_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实非恒定 f₅ 对所有层的相对二阶矩系数均可取 1，且存在正值处条件正集概率至少为 1。f₅ 在 0、1 两类取不同值。此检查针对一般引理，未假设已证 f∞ 的一致相对估计。

共用前文实例 `AC.Small.relative5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.detect`

```text
#print axioms AC.Precision.detect
'AC.Precision.detect' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实非恒定 f₅ 对所有层的相对二阶矩系数均可取 1，且存在正值处条件正集概率至少为 1。f₅ 在 0、1 两类取不同值。此检查针对一般引理，未假设已证 f∞ 的一致相对估计。

共用前文实例 `AC.Small.relative5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.A2_17`

```text
#print axioms AC.Precision.A2_17
'AC.Precision.A2_17' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实非恒定 f₅ 对所有层的相对二阶矩系数均可取 1，且存在正值处条件正集概率至少为 1。f₅ 在 0、1 两类取不同值。此检查针对一般引理，未假设已证 f∞ 的一致相对估计。

共用前文实例 `AC.Small.relative5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.A2_19`

```text
#print axioms AC.Precision.A2_19
'AC.Precision.A2_19' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实非恒定 f₅ 对所有层的相对二阶矩系数均可取 1，且存在正值处条件正集概率至少为 1。f₅ 在 0、1 两类取不同值。此检查针对一般引理，未假设已证 f∞ 的一致相对估计。

共用前文实例 `AC.Small.relative5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.A2_from_relative`

```text
#print axioms AC.Precision.A2_from_relative
'AC.Precision.A2_from_relative' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实非恒定 f₅ 对所有层的相对二阶矩系数均可取 1，且存在正值处条件正集概率至少为 1。f₅ 在 0、1 两类取不同值。此检查针对一般引理，未假设已证 f∞ 的一致相对估计。

共用前文实例 `AC.Small.relative5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.positive_iff`

```text
#print axioms AC.Precision.positive_iff
'AC.Precision.positive_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实非恒定 f₅ 对所有层的相对二阶矩系数均可取 1，且存在正值处条件正集概率至少为 1。f₅ 在 0、1 两类取不同值。此检查针对一般引理，未假设已证 f∞ 的一致相对估计。

共用前文实例 `AC.Small.relative5`。

共用前文实例 `AC.Small.stable5`。

## F8 · `AC.Precision.density_from_relative`

```text
#print axioms AC.Precision.density_from_relative
'AC.Precision.density_from_relative' depends on axioms: [propext, Classical.choice, Quot.sound]
```

分别验证实际模 5 密度的相对二阶矩和受控模 120 权重的频率界，未声称已验证三个全称输入。

共用前文实例 `AC.Small.relative5`。

共用前文实例 `AC.Small.mask_test`。

## F8 · `AC.Tail.large_eq`

```text
#print axioms AC.Tail.large_eq
'AC.Tail.large_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

[`AC.Small.orders7`](A303656lean/TailExample.lean#L20)

```text
AC.Small.orders7 : AC.Tail.Rough 0 7 ∧
  AC.Tail.Rough 0 49 ∧
    AC.Local.axis 7 5 = 6 ∧
      AC.Local.axis 49 5 = 42 ∧
        AC.Tail.Smooth 0 (AC.Local.axis 7 5) ∧ AC.Tail.orderTail 0 7 = 1 ∧ AC.Tail.orderTail 0 49 = 7
#print axioms AC.Small.orders7
'AC.Small.orders7' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.sample_tail`](A303656lean/TailExample.lean#L61)

```text
AC.Small.sample_tail : ∑ d ∈ Nat.divisors 49, AC.Tail.term 0 d = 393 / 343 ∧
  AC.Tail.orderTail 0 49 = 7 ∧
    ∑ p ∈ {7}, 1 / ↑p = 1 / 7 ∧ AC.Romanoff.weight 49 ≤ Real.exp (2 / 7) * AC.Romanoff.weight 1
#print axioms AC.Small.sample_tail
'AC.Small.sample_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.frozen147`](A303656lean/TailExample.lean#L79)

```text
AC.Small.frozen147 : (∀ (a : ZMod ↑3),
    (AC.avg fun b => AC.Tail.blend 147 3 49 a b ^ 2) ≤ 2 * (393 / 343) * AC.Local.f 3 ↑a.val ^ 2) ∧
  (∀ (z : ZMod ↑147),
      AC.Local.f 147 ↑z.val =
        AC.Tail.blend 147 3 49 ((AC.Grid.red AC.Small.frozen147._proof_1) z)
          ((AC.Grid.red AC.Small.frozen147._proof_2) z)) ∧
    ∀ (a : ZMod 7),
      (AC.avg fun j =>
          AC.bit ((AC.Grid.red AC.Small.frozen147._proof_3) j = 0) *
            AC.bit ((AC.Grid.red AC.Small.frozen147._proof_4) j = a)) =
        1 / 14
#print axioms AC.Small.frozen147
'AC.Small.frozen147' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Tail.orderTail_eq`

```text
#print axioms AC.Tail.orderTail_eq
'AC.Tail.orderTail_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.smooth_axis`

```text
#print axioms AC.Tail.smooth_axis
'AC.Tail.smooth_axis' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.crt_atom`

```text
#print axioms AC.Tail.crt_atom
'AC.Tail.crt_atom' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.frozen_atom`

```text
#print axioms AC.Tail.frozen_atom
'AC.Tail.frozen_atom' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.weighted_collision`

```text
#print axioms AC.Tail.weighted_collision
'AC.Tail.weighted_collision' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.weighted_divSum`

```text
#print axioms AC.Tail.weighted_divSum
'AC.Tail.weighted_divSum' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.weighted_kernel`

```text
#print axioms AC.Tail.weighted_kernel
'AC.Tail.weighted_kernel' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.mix_eq`

```text
#print axioms AC.Tail.mix_eq
'AC.Tail.mix_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.blend_sq`

```text
#print axioms AC.Tail.blend_sq
'AC.Tail.blend_sq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.finite_local`

```text
#print axioms AC.Tail.finite_local
'AC.Tail.finite_local' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.finite_relative`

```text
#print axioms AC.Tail.finite_relative
'AC.Tail.finite_relative' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。实例检验有限部分，不是统一的无穷估计。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.test_relative`

```text
#print axioms AC.Tail.test_relative
'AC.Tail.test_relative' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。实例检验有限部分，不是统一的无穷估计。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.set_relative`

```text
#print axioms AC.Tail.set_relative
'AC.Tail.set_relative' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。实例检验有限部分，不是统一的无穷估计。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.set_limit`

```text
#print axioms AC.Tail.set_limit
'AC.Tail.set_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.on_event`

```text
#print axioms AC.Tail.on_event
'AC.Tail.on_event' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。实例检验有限部分，不是统一的无穷估计。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.stages_sup`

```text
#print axioms AC.Tail.stages_sup
'AC.Tail.stages_sup' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.relative_tail`

```text
#print axioms AC.Tail.relative_tail
'AC.Tail.relative_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。实例检验有限部分，不是统一的无穷估计。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.A2_16`

```text
#print axioms AC.Tail.A2_16
'AC.Tail.A2_16' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。实例检验有限部分，不是统一的无穷估计。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.A2_of_T9`

```text
#print axioms AC.Tail.A2_of_T9
'AC.Tail.A2_of_T9' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。实例检验有限部分，不是统一的无穷估计。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.equivalence_of_T9`

```text
#print axioms AC.Tail.equivalence_of_T9
'AC.Tail.equivalence_of_T9' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。实例检验有限部分，不是统一的无穷估计。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.density_of_T9`

```text
#print axioms AC.Tail.density_of_T9
'AC.Tail.density_of_T9' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。实例检验有限部分，不是统一的无穷估计。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

共用前文实例 `AC.Small.mask_test`。

## F8 · `AC.Tail.weight_drop`

```text
#print axioms AC.Tail.weight_drop
'AC.Tail.weight_drop' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.weight_small`

```text
#print axioms AC.Tail.weight_small
'AC.Tail.weight_small' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.weight_large`

```text
#print axioms AC.Tail.weight_large
'AC.Tail.weight_large' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.smooth_prime_order`

```text
#print axioms AC.Tail.smooth_prime_order
'AC.Tail.smooth_prime_order' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.tail_horizon`

```text
#print axioms AC.Tail.tail_horizon
'AC.Tail.tail_horizon' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。实例检验有限部分，不是统一的无穷估计。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.tail_band`

```text
#print axioms AC.Tail.tail_band
'AC.Tail.tail_band' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。实例检验有限部分，不是统一的无穷估计。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.T9`

```text
#print axioms AC.Tail.T9
'AC.Tail.T9' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。实例检验有限部分，不是统一的无穷估计。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.A2_of_L8`

```text
#print axioms AC.Tail.A2_of_L8
'AC.Tail.A2_of_L8' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。实例检验有限部分，不是统一的无穷估计。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.POS_iff_LP_of_L8`

```text
#print axioms AC.Tail.POS_iff_LP_of_L8
'AC.Tail.POS_iff_LP_of_L8' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。实例检验有限部分，不是统一的无穷估计。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

## F8 · `AC.Tail.density_of_L8`

```text
#print axioms AC.Tail.density_of_L8
'AC.Tail.density_of_L8' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。实例检验有限部分，不是统一的无穷估计。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

共用前文实例 `AC.Small.mask_test`。

## F8 · `AC.Tail.from_tail`

```text
#print axioms AC.Tail.from_tail
'AC.Tail.from_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
```

P=5 时，模 7 和 49 的阶是 6、42，删除小素因子后为 1、7。模 49 的除数和为 393/343。模 147 的小模 3、尾模 49 使用原始 f 和同一指数对，CRT 联合事件的质量为 1/14。实例检验有限部分，不是统一的无穷估计。

共用前文实例 `AC.Small.orders7`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

共用前文实例 `AC.Small.mask_test`。

## F8 · `AC.Limit.empirical_mixed`

```text
#print axioms AC.Limit.empirical_mixed
'AC.Limit.empirical_mixed' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实周期函数 f₁₂₀ 在模 24 的每个剩余类上满足一阶矩公式。在模 120 的 50 类，按 X 归一的和趋于 π·7/1800。二阶矩趋于 π²·107/96，和模 1 比较的均方差趋于 π²·11/96。该检验未假定 W 的极限。

[`AC.Small.window120`](A303656lean/VExample.lean#L14)

```text
AC.Small.window120 : AC.Limit.FirstAt (AC.Limit.profile 120) 24 ∧
  Filter.Tendsto (AC.Limit.empirical (AC.Limit.progression (AC.Limit.profile 120) 120 50)) Filter.atTop
      (nhds (Real.pi * (7 / 1800))) ∧
    Filter.Tendsto (AC.Limit.empirical fun n => AC.Limit.profile 120 n ^ 2) Filter.atTop
        (nhds (Real.pi ^ 2 * (107 / 96))) ∧
      Filter.Tendsto (AC.Limit.empirical (AC.Limit.errorAt (AC.Limit.profile 120) 1)) Filter.atTop
          (nhds (Real.pi ^ 2 * (11 / 96))) ∧
        0 < Real.pi ^ 2 * (11 / 96)
#print axioms AC.Small.window120
'AC.Small.window120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Limit.first_mixed`

```text
#print axioms AC.Limit.first_mixed
'AC.Limit.first_mixed' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实周期函数 f₁₂₀ 在模 24 的每个剩余类上满足一阶矩公式。在模 120 的 50 类，按 X 归一的和趋于 π·7/1800。二阶矩趋于 π²·107/96，和模 1 比较的均方差趋于 π²·11/96。该检验未假定 W 的极限。

共用前文实例 `AC.Small.window120`。

## F8 · `AC.Limit.second_periodic`

```text
#print axioms AC.Limit.second_periodic
'AC.Limit.second_periodic' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实周期函数 f₁₂₀ 在模 24 的每个剩余类上满足一阶矩公式。在模 120 的 50 类，按 X 归一的和趋于 π·7/1800。二阶矩趋于 π²·107/96，和模 1 比较的均方差趋于 π²·11/96。该检验未假定 W 的极限。

共用前文实例 `AC.Small.window120`。

## F8 · `AC.Limit.expand_error`

```text
#print axioms AC.Limit.expand_error
'AC.Limit.expand_error' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实周期函数 f₁₂₀ 在模 24 的每个剩余类上满足一阶矩公式。在模 120 的 50 类，按 X 归一的和趋于 π·7/1800。二阶矩趋于 π²·107/96，和模 1 比较的均方差趋于 π²·11/96。该检验未假定 W 的极限。

共用前文实例 `AC.Small.window120`。

## F8 · `AC.Limit.error_iff_second`

```text
#print axioms AC.Limit.error_iff_second
'AC.Limit.error_iff_second' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实周期函数 f₁₂₀ 在模 24 的每个剩余类上满足一阶矩公式。在模 120 的 50 类，按 X 归一的和趋于 π·7/1800。二阶矩趋于 π²·107/96，和模 1 比较的均方差趋于 π²·11/96。该检验未假定 W 的极限。

共用前文实例 `AC.Small.window120`。

## F8 · `AC.Limit.first_profile`

```text
#print axioms AC.Limit.first_profile
'AC.Limit.first_profile' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实周期函数 f₁₂₀ 在模 24 的每个剩余类上满足一阶矩公式。在模 120 的 50 类，按 X 归一的和趋于 π·7/1800。二阶矩趋于 π²·107/96，和模 1 比较的均方差趋于 π²·11/96。该检验未假定 W 的极限。

共用前文实例 `AC.Small.window120`。

## F8 · `AC.Limit.profile_error`

```text
#print axioms AC.Limit.profile_error
'AC.Limit.profile_error' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实周期函数 f₁₂₀ 在模 24 的每个剩余类上满足一阶矩公式。在模 120 的 50 类，按 X 归一的和趋于 π·7/1800。二阶矩趋于 π²·107/96，和模 1 比较的均方差趋于 π²·11/96。该检验未假定 W 的极限。

共用前文实例 `AC.Small.window120`。

## F8 · `AC.Limit.I3_iff_second`

```text
#print axioms AC.Limit.I3_iff_second
'AC.Limit.I3_iff_second' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实周期函数 f₁₂₀ 在模 24 的每个剩余类上满足一阶矩公式。在模 120 的 50 类，按 X 归一的和趋于 π·7/1800。二阶矩趋于 π²·107/96，和模 1 比较的均方差趋于 π²·11/96。该检验未假定 W 的极限。

共用前文实例 `AC.Small.window120`。

## F8 · `AC.Limit.V_by_moments`

```text
#print axioms AC.Limit.V_by_moments
'AC.Limit.V_by_moments' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实周期函数 f₁₂₀ 在模 24 的每个剩余类上满足一阶矩公式。在模 120 的 50 类，按 X 归一的和趋于 π·7/1800。二阶矩趋于 π²·107/96，和模 1 比较的均方差趋于 π²·11/96。该检验未假定 W 的极限。

共用前文实例 `AC.Small.window120`。

## F8 · `AC.Limit.from_inputs`

```text
#print axioms AC.Limit.from_inputs
'AC.Limit.from_inputs' depends on axioms: [propext, Classical.choice, Quot.sound]
```

真实周期函数 f₁₂₀ 在模 24 的每个剩余类上满足一阶矩公式。在模 120 的 50 类，按 X 归一的和趋于 π·7/1800。二阶矩趋于 π²·107/96，和模 1 比较的均方差趋于 π²·11/96。该检验未假定 W 的极限。另用模 7、49、147 核验引理 8 到相对二阶矩的有限步骤。

共用前文实例 `AC.Small.window120`。

共用前文实例 `AC.Small.sample_tail`。

共用前文实例 `AC.Small.frozen147`。

共用前文实例 `AC.Small.mask_test`。

## F8 · `AC.Dickman.renewal`

```text
#print axioms AC.Dickman.renewal
'AC.Dickman.renewal' depends on axioms: [propext, Classical.choice, Quot.sound]
```

ρ(2)=1−log 2>0，直接积分，代 u=4 验证衰减不等式为严格不等式。

[`AC.Small.dickman_two`](A303656lean/PSExample.lean#L14)

```text
AC.Small.dickman_two : 0 < AC.Dickman.rho 2 ∧ AC.Dickman.rho 2 = 1 - Real.log 2 ∧ 4 ^ 2 * AC.Dickman.rho (4 / 2) < 16
#print axioms AC.Small.dickman_two
'AC.Small.dickman_two' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Dickman.unique`

```text
#print axioms AC.Dickman.unique
'AC.Dickman.unique' depends on axioms: [propext, Classical.choice, Quot.sound]
```

ρ(2)=1−log 2>0，直接积分，代 u=4 验证衰减不等式为严格不等式。

共用前文实例 `AC.Small.dickman_two`。

## F8 · `AC.Dickman.pos`

```text
#print axioms AC.Dickman.pos
'AC.Dickman.pos' depends on axioms: [propext, Classical.choice, Quot.sound]
```

取 u=4，ρ(2)=1−log 2，验证取值严格正且 16ρ(2)<16。

共用前文实例 `AC.Small.dickman_two`。

## F8 · `AC.Dickman.decreasing`

```text
#print axioms AC.Dickman.decreasing
'AC.Dickman.decreasing' depends on axioms: [propext, Classical.choice, Quot.sound]
```

取 u=4，ρ(2)=1−log 2，验证取值严格正且 16ρ(2)<16。

共用前文实例 `AC.Small.dickman_two`。

## F8 · `AC.Dickman.decay`

```text
#print axioms AC.Dickman.decay
'AC.Dickman.decay' depends on axioms: [propext, Classical.choice, Quot.sound]
```

取 u=4，ρ(2)=1−log 2，验证取值严格正且 16ρ(2)<16。

共用前文实例 `AC.Small.dickman_two`。

## F8 · `AC.Tail.axis_prime`

```text
#print axioms AC.Tail.axis_prime
'AC.Tail.axis_prime' depends on axioms: [propext, Classical.choice, Quot.sound]
```

x=7、y=5 时，7 被计入，5 被排除，阶 6 是 5-smooth。原范围和 A=2 的单点估计均在 Lean 检查。此例不证明统一常数的存在。

[`AC.Small.ps_seven`](A303656lean/PSExample.lean#L32)

```text
AC.Small.ps_seven : Real.exp √(Real.log 7 * Real.log (Real.log 7)) ≤ 5 ∧
  7 ∈ AC.Tail.psPrimes 7 5 ∧
    5 ∉ AC.Tail.psPrimes 7 5 ∧
      ↑(AC.Tail.psPrimes 7 5).card ≤ 2 * AC.Tail.psMain 7 5 ∧ AC.Tail.psMain 7 5 ≤ 256 * 7 * Real.log 5 / Real.log 7 ^ 2
#print axioms AC.Small.ps_seven
'AC.Small.ps_seven' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.orders7`。

## F8 · `AC.Tail.mem_ps`

```text
#print axioms AC.Tail.mem_ps
'AC.Tail.mem_ps' depends on axioms: [propext, Classical.choice, Quot.sound]
```

x=7、y=5 时，7 被计入，5 被排除，阶 6 是 5-smooth。原范围和 A=2 的单点估计均在 Lean 检查。此例不证明统一常数的存在。

共用前文实例 `AC.Small.ps_seven`。

共用前文实例 `AC.Small.orders7`。

## F8 · `AC.Tail.pi_upper`

```text
#print axioms AC.Tail.pi_upper
'AC.Tail.pi_upper' depends on axioms: [propext, Classical.choice, Quot.sound]
```

x=7、y=5 时直接检查下端、非空计数、A=2 的局部上界和主项的上界。

共用前文实例 `AC.Small.ps_seven`。

## F8 · `AC.Tail.psMain_upper`

```text
#print axioms AC.Tail.psMain_upper
'AC.Tail.psMain_upper' depends on axioms: [propext, Classical.choice, Quot.sound]
```

x=7、y=5 时直接检查下端、非空计数、A=2 的局部上界和主项的上界。

共用前文实例 `AC.Small.ps_seven`。

## F8 · `AC.Tail.ps_range`

```text
#print axioms AC.Tail.ps_range
'AC.Tail.ps_range' depends on axioms: [propext, Classical.choice, Quot.sound]
```

用 L=exp 10、z=L+1 检验范围；另用 y=5、p=7 检验首段归类和 A=2 下单段的实际不等式。后者不要求大参数，未把它用于统一范围。

[`AC.Small.band7`](A303656lean/LemmaExample.lean#L87)

```text
AC.Small.band7 : AC.Tail.shell (Real.log 5) 7 = 0 ∧
  ∑ p ∈ {7}, 1 / ↑p ≤ 768 * 2 * AC.Tail.gap (Real.log 5) 0 ∧
    Real.exp √(Real.log (Real.exp (Real.exp 10 + 1)) * Real.log (Real.log (Real.exp (Real.exp 10 + 1)))) ≤
      Real.exp (Real.exp 10)
#print axioms AC.Small.band7
'AC.Small.band7' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.ps_seven`。

## F8 · `AC.Tail.ps_near`

```text
#print axioms AC.Tail.ps_near
'AC.Tail.ps_near' depends on axioms: [propext, Classical.choice, Quot.sound]
```

用 L=exp 10、z=L+1 检验范围；另用 y=5、p=7 检验首段归类和 A=2 下单段的实际不等式。后者不要求大参数，未把它用于统一范围。

共用前文实例 `AC.Small.band7`。

共用前文实例 `AC.Small.ps_seven`。

## F8 · `AC.Tail.prime_count_product`

```text
#print axioms AC.Tail.prime_count_product
'AC.Tail.prime_count_product' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=31 的阶为 3，检验大于 t² 的分支。p=7 的阶为 6，落在较小分支。

[`AC.Small.exact31`](A303656lean/LemmaExample.lean#L15)

```text
AC.Small.exact31 : AC.Tail.goodPrime 0 31 ∧ AC.Local.axis 31 5 = 3 ∧ 1 / 31 ≤ (4 + Real.log 3) / 3
#print axioms AC.Small.exact31
'AC.Small.exact31' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.orders7`。

## F8 · `AC.Tail.exact_reciprocals`

```text
#print axioms AC.Tail.exact_reciprocals
'AC.Tail.exact_reciprocals' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=31 的阶为 3，检验大于 t² 的分支。p=7 的阶为 6，落在较小分支。

共用前文实例 `AC.Small.exact31`。

共用前文实例 `AC.Small.orders7`。

## F8 · `AC.Tail.far_low`

```text
#print axioms AC.Tail.far_low
'AC.Tail.far_low' depends on axioms: [propext, Classical.choice, Quot.sound]
```

z=log 3、p=31，严格大于 exp(2z)=9，阶刚好等于 exp z，实际参与小阶和。同取 y=5 再验证 829、1171 都超过实际截断，阶 9 和 45 分处两侧。

[`AC.Small.far31`](A303656lean/LemmaExample.lean#L24)

```text
AC.Small.far31 : Real.exp (2 * Real.log 3) < 31 ∧ ↑(AC.Local.axis 31 5) ≤ Real.exp (Real.log 3) ∧ ∑ p ∈ {31}, 1 / ↑p ≤ 3
#print axioms AC.Small.far31
'AC.Small.far31' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.far5`](A303656lean/CutoffExample.lean#L96)

```text
AC.Small.far5 : (∀ p ∈ {829, 1171},
    AC.Tail.goodPrime 0 p ∧ Real.exp (2 * (4 * Real.log 5 * Real.log (Real.log 5))) < ↑p) ∧
  ∑ p ∈ {829}, 1 / ↑p ≤ 3 ∧ ∑ p ∈ {1171}, 1 / ↑p ≤ 3648 * Real.exp 28
#print axioms AC.Small.far5
'AC.Small.far5' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Tail.prime_log`

```text
#print axioms AC.Tail.prime_log
'AC.Tail.prime_log' depends on axioms: [propext, Classical.choice, Quot.sound]
```

256=2⁸，y=5 时有实际光滑阶 256，验证 p=257 的大阶段和其阈值。对 N=45 的全部除数，验证两个素因子均 ≤5、加权质量严格超过 1 以及三项估计。

[`AC.Small.order257`](A303656lean/LemmaExample.lean#L37)

```text
AC.Small.order257 : AC.Tail.goodPrime 0 257 ∧ AC.Local.axis 257 5 = 256
#print axioms AC.Small.order257
'AC.Small.order257' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.far257`](A303656lean/LemmaExample.lean#L45)

```text
AC.Small.far257 : Real.exp (4 * Real.log 5 * Real.log (Real.log 5)) < ↑(AC.Local.axis 257 5) ∧
  ∑ p ∈ {257}, 1 / ↑p ≤ 3648 * Real.exp 28
#print axioms AC.Small.far257
'AC.Small.far257' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.tilt45`](A303656lean/CutoffExample.lean#L117)

```text
AC.Small.tilt45 : 1 < AC.Tail.mass (Real.log 5) 45 ∧
  ∑ p ∈ Nat.primeFactors 45, Real.log ↑p / ↑p ≤ 2 * Real.log 5 ∧
    AC.Tail.tiltLog (Real.log 5) 45 ≤ 28 * Real.log 5 * AC.Tail.mass (Real.log 5) 45 ∧
      AC.Tail.mass (Real.log 5) 45 ≤ 114 * Real.exp 28 * Real.log 5
#print axioms AC.Small.tilt45
'AC.Small.tilt45' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Tail.tilt_log_le`

```text
#print axioms AC.Tail.tilt_log_le
'AC.Tail.tilt_log_le' depends on axioms: [propext, Classical.choice, Quot.sound]
```

256=2⁸，y=5 时有实际光滑阶 256，验证 p=257 的大阶段和其阈值。对 N=45 的全部除数，验证两个素因子均 ≤5、加权质量严格超过 1 以及三项估计。

共用前文实例 `AC.Small.order257`。

共用前文实例 `AC.Small.far257`。

共用前文实例 `AC.Small.tilt45`。

## F8 · `AC.Tail.mass_bound`

```text
#print axioms AC.Tail.mass_bound
'AC.Tail.mass_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

256=2⁸，y=5 时有实际光滑阶 256，验证 p=257 的大阶段和其阈值。对 N=45 的全部除数，验证两个素因子均 ≤5、加权质量严格超过 1 以及三项估计。

共用前文实例 `AC.Small.order257`。

共用前文实例 `AC.Small.far257`。

共用前文实例 `AC.Small.tilt45`。

## F8 · `AC.Tail.smooth_rankin`

```text
#print axioms AC.Tail.smooth_rankin
'AC.Tail.smooth_rankin' depends on axioms: [propext, Classical.choice, Quot.sound]
```

取 p=257，乘法阶为 256。验证 log 5 的界以及大阶阈值的严格不等式，代入非空单元素集合。同取 y=5 再验证 829、1171 都超过实际截断，阶 9 和 45 分处两侧。

共用前文实例 `AC.Small.far257`。

共用前文实例 `AC.Small.far5`。

## F8 · `AC.Tail.far_high`

```text
#print axioms AC.Tail.far_high
'AC.Tail.far_high' depends on axioms: [propext, Classical.choice, Quot.sound]
```

取 p=257，乘法阶为 256。验证 log 5 的界以及大阶阈值的严格不等式，代入非空单元素集合。同取 y=5 再验证 829、1171 都超过实际截断，阶 9 和 45 分处两侧。

共用前文实例 `AC.Small.far257`。

共用前文实例 `AC.Small.far5`。

## F8 · `AC.Tail.primeTail_of_bound`

```text
#print axioms AC.Tail.primeTail_of_bound
'AC.Tail.primeTail_of_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

A=2、x₀=7、y=5 时核对 {7,31,257} 全部成员及 B 的有限结论。另检验 PS 单点和两个非空阶分支。统一 PS02 仍为显式前提。同取 y=5 再验证 829、1171 都超过实际截断，阶 9 和 45 分处两侧。

[`AC.Small.small_B`](A303656lean/LemmaExample.lean#L72)

```text
AC.Small.small_B : (∀ p ∈ {7, 31, 257}, AC.Tail.goodPrime 0 p) ∧ ∑ p ∈ {7, 31, 257}, 1 / ↑p ≤ AC.Tail.witnessB 2 7
#print axioms AC.Small.small_B
'AC.Small.small_B' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.ps_seven`。

共用前文实例 `AC.Small.far31`。

共用前文实例 `AC.Small.far257`。

共用前文实例 `AC.Small.far5`。

## F8 · `AC.Tail.primeTail_of_PS02`

```text
#print axioms AC.Tail.primeTail_of_PS02
'AC.Tail.primeTail_of_PS02' depends on axioms: [propext, Classical.choice, Quot.sound]
```

A=2、x₀=7、y=5 时核对 {7,31,257} 全部成员及 B 的有限结论。另检验 PS 单点和两个非空阶分支。统一 PS02 仍为显式前提。同取 y=5 再验证 829、1171 都超过实际截断，阶 9 和 45 分处两侧。

共用前文实例 `AC.Small.small_B`。

共用前文实例 `AC.Small.ps_seven`。

共用前文实例 `AC.Small.far31`。

共用前文实例 `AC.Small.far257`。

共用前文实例 `AC.Small.far5`。

## F8 · `AC.Tail.A2_of_PS02`

```text
#print axioms AC.Tail.A2_of_PS02
'AC.Tail.A2_of_PS02' depends on axioms: [propext, Classical.choice, Quot.sound]
```

上游计数以 x=7、y=5 对照，尾和用实际 {7,31,257}，条件二阶矩取模 147，模 120 取实际投影和柱集质量。不能由有限例子断言统一的 PS02 假设。

共用前文实例 `AC.Small.ps_seven`。

共用前文实例 `AC.Small.small_B`。

共用前文实例 `AC.Small.frozen147`。

共用前文实例 `AC.Small.profinite120`。

## F8 · `AC.Tail.POS_iff_LP_of_PS02`

```text
#print axioms AC.Tail.POS_iff_LP_of_PS02
'AC.Tail.POS_iff_LP_of_PS02' depends on axioms: [propext, Classical.choice, Quot.sound]
```

上游计数以 x=7、y=5 对照，尾和用实际 {7,31,257}，条件二阶矩取模 147，模 120 取实际投影和柱集质量。不能由有限例子断言统一的 PS02 假设。

共用前文实例 `AC.Small.ps_seven`。

共用前文实例 `AC.Small.small_B`。

共用前文实例 `AC.Small.frozen147`。

共用前文实例 `AC.Small.profinite120`。

## F8 · `AC.Disk.tiles_volume`

```text
#print axioms AC.Disk.tiles_volume
'AC.Disk.tiles_volume' depends on axioms: [propext, Classical.choice, Quot.sound]
```

半径 3 的闭圆盘有 29 点，其中 (0,0) mod 3 的类恰有 5 点，包含四个边界点。

[`AC.Small.disk9`](A303656lean/FirstExample.lean#L15)

```text
AC.Small.disk9 : (AC.Disk.points 9).card = 29 ∧
  (AC.Disk.coset 3 (0, 0) 9).card = 5 ∧ AC.Disk.countTo 3 1 5 = 8 ∧ AC.Disk.countTo 3 0 0 = 1
#print axioms AC.Small.disk9
'AC.Small.disk9' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Disk.coset_error`

```text
#print axioms AC.Disk.coset_error
'AC.Disk.coset_error' depends on axioms: [propext, Classical.choice, Quot.sound]
```

半径 3 的闭圆盘有 29 点，其中 (0,0) mod 3 的类恰有 5 点，包含四个边界点。

共用前文实例 `AC.Small.disk9`。

## F8 · `AC.Disk.prefix_cosets`

```text
#print axioms AC.Disk.prefix_cosets
'AC.Disk.prefix_cosets' depends on axioms: [propext, Classical.choice, Quot.sound]
```

q=3，a=1，Y=5 时 r₂(1)+r₂(4)=8。另检验 Y=0 的零剩余类值为 1。

共用前文实例 `AC.Small.disk9`。

## F8 · `AC.Disk.prefix_bound`

```text
#print axioms AC.Disk.prefix_bound
'AC.Disk.prefix_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

q=3，a=1，Y=5 时 r₂(1)+r₂(4)=8。另检验 Y=0 的零剩余类值为 1。

共用前文实例 `AC.Small.disk9`。

## F8 · `AC.Window.domain_bounds`

```text
#print axioms AC.Window.domain_bounds
'AC.Window.domain_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=125，内层 3 个点，外层多 21 个点，对闭窗口中的每一个 n 检查两侧包含。

[`AC.Small.rect125`](A303656lean/FirstExample.lean#L28)

```text
AC.Small.rect125 : (AC.Window.box 125).card = 3 ∧
  (AC.Window.strip 125).card = 21 ∧
    (∀ n ∈ Finset.Icc 125 250, AC.Window.box 125 ⊆ AC.Limit.domain n ∧ AC.Limit.domain n ⊆ AC.Window.frame 125) ∧
      AC.Limit.powerAt 3 3 0 = 0 ∧ 3 ^ 0 ≠ 0
#print axioms AC.Small.rect125
'AC.Small.rect125' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Window.strip_ratio`

```text
#print axioms AC.Window.strip_ratio
'AC.Window.strip_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=125，内层 3 个点，外层多 21 个点，对闭窗口中的每一个 n 检查两侧包含。

共用前文实例 `AC.Small.rect125`。

## F8 · `AC.Window.short_shift`

```text
#print axioms AC.Window.short_shift
'AC.Window.short_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=125，内层 3 个点，外层多 21 个点，对闭窗口中的每一个 n 检查两侧包含。

共用前文实例 `AC.Small.rect125`。

## F8 · `AC.Window.powers`

```text
#print axioms AC.Window.powers
'AC.Window.powers' depends on axioms: [propext, Classical.choice, Quot.sound]
```

取 q=3，3⁰=1 但 powerAt 3 3 0=0。检验真实前段和周期项有别。模 120 用原有的联合局部平均。

共用前文实例 `AC.Small.rect125`。

共用前文实例 `AC.Small.profinite120`。

## F8 · `AC.Window.shifts`

```text
#print axioms AC.Window.shifts
'AC.Window.shifts' depends on axioms: [propext, Classical.choice, Quot.sound]
```

取 q=3，3⁰=1 但 powerAt 3 3 0=0。检验真实前段和周期项有别。模 120 用原有的联合局部平均。

共用前文实例 `AC.Small.rect125`。

共用前文实例 `AC.Small.profinite120`。

## F8 · `AC.Window.first_box`

```text
#print axioms AC.Window.first_box
'AC.Window.first_box' depends on axioms: [propext, Classical.choice, Quot.sound]
```

取 q=3，3⁰=1 但 powerAt 3 3 0=0。检验真实前段和周期项有别。模 120 用原有的联合局部平均。

共用前文实例 `AC.Small.rect125`。

共用前文实例 `AC.Small.profinite120`。

## F8 · `AC.Window.kernel_box`

```text
#print axioms AC.Window.kernel_box
'AC.Window.kernel_box' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 代入已有局部二阶矩和混合矩实例，所用指数在各个素幂分量中保持一致。

共用前文实例 `AC.Small.profinite120`。

共用前文实例 `AC.Small.window120`。

## F8 · `AC.Window.prog_prefix`

```text
#print axioms AC.Window.prog_prefix
'AC.Window.prog_prefix' depends on axioms: [propext, Classical.choice, Quot.sound]
```

同时检查两个前缀所用的格点定义，平移 4 在 n=3 时为 0，在 n=4 时计原点。X=2 时三类合起来计入三个 n。

共用前文实例 `AC.Small.disk9`。

[`AC.Small.first_three`](A303656lean/FirstExample.lean#L46)

```text
AC.Small.first_three : AC.Window.move 4 3 = 0 ∧
  AC.Window.move 4 4 = 1 ∧
    AC.Limit.empirical (AC.Limit.progression AC.Limit.W 3 0) 2 = 2 ∧
      AC.Limit.empirical (AC.Limit.progression AC.Limit.W 3 1) 2 = 5 / 4 ∧
        AC.Limit.empirical (AC.Limit.progression AC.Limit.W 3 2) 2 = 1 / 2 ∧ AC.Limit.FirstAt AC.Limit.W 3
#print axioms AC.Small.first_three
'AC.Small.first_three' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Window.prog_error`

```text
#print axioms AC.Window.prog_error
'AC.Window.prog_error' depends on axioms: [propext, Classical.choice, Quot.sound]
```

同时检查两个前缀所用的格点定义，平移 4 在 n=3 时为 0，在 n=4 时计原点。X=2 时三类合起来计入三个 n。

共用前文实例 `AC.Small.disk9`。

共用前文实例 `AC.Small.first_three`。

## F8 · `AC.Window.boxFirst_limit`

```text
#print axioms AC.Window.boxFirst_limit
'AC.Window.boxFirst_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

同时检查两个前缀所用的格点定义，平移 4 在 n=3 时为 0，在 n=4 时计原点。X=2 时三类合起来计入三个 n。

共用前文实例 `AC.Small.disk9`。

共用前文实例 `AC.Small.first_three`。

## F8 · `AC.Window.block_bounds`

```text
#print axioms AC.Window.block_bounds
'AC.Window.block_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
```

q=3 时无条件给出整个 FirstAt W 3。X=2 的三类经验值为 2、5/4、1/2，既保留闭区间右端，也保留值为 1 的原点项。另在非空内矩形验证分母夹逼。

共用前文实例 `AC.Small.rect125`。

共用前文实例 `AC.Small.first_three`。

## F8 · `AC.Window.first_sandwich`

```text
#print axioms AC.Window.first_sandwich
'AC.Window.first_sandwich' depends on axioms: [propext, Classical.choice, Quot.sound]
```

q=3 时无条件给出整个 FirstAt W 3。X=2 的三类经验值为 2、5/4、1/2，既保留闭区间右端，也保留值为 1 的原点项。另在非空内矩形验证分母夹逼。

共用前文实例 `AC.Small.rect125`。

共用前文实例 `AC.Small.first_three`。

## F8 · `AC.Limit.first_W`

```text
#print axioms AC.Limit.first_W
'AC.Limit.first_W' depends on axioms: [propext, Classical.choice, Quot.sound]
```

q=3 时无条件给出整个 FirstAt W 3。X=2 的三类经验值为 2、5/4、1/2，既保留闭区间右端，也保留值为 1 的原点项。另在非空内矩形验证分母夹逼。

共用前文实例 `AC.Small.rect125`。

共用前文实例 `AC.Small.first_three`。

## F8 · `AC.Corr.coeff_eq`

```text
#print axioms AC.Corr.coeff_eq
'AC.Corr.coeff_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

平移 1、2、4、8 的主系数为 8、4、10、13，奇平移 3 为 32/3。

[`AC.Small.parity_factor`](A303656lean/CorrExample.lean#L19)

```text
AC.Small.parity_factor : AC.Corr.coeff 1 = 8 ∧
  AC.Corr.coeff 2 = 4 ∧ AC.Corr.coeff 4 = 10 ∧ AC.Corr.coeff 8 = 13 ∧ AC.Corr.coeff 3 = 32 / 3
#print axioms AC.Small.parity_factor
'AC.Small.parity_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Corr.kappa_bounds`

```text
#print axioms AC.Corr.kappa_bounds
'AC.Corr.kappa_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
```

平移 1、2、4、8 的主系数为 8、4、10、13，奇平移 3 为 32/3。

共用前文实例 `AC.Small.parity_factor`。

## F8 · `AC.Corr.branches_le`

```text
#print axioms AC.Corr.branches_le
'AC.Corr.branches_le' depends on axioms: [propext, Classical.choice, Quot.sound]
```

x=m=1，S=20，E=12，验证第一支边界及 A=16、ε=1/96 的单点不等式。附录另检验四个区间，均不把有限样本当作一致假设的证明。

[`AC.Small.correlation_one`](A303656lean/CorrExample.lean#L35)

```text
AC.Small.correlation_one : AC.Corr.S 1 1 = 20 ∧
  AC.Corr.E 1 1 = 12 ∧
    1 ^ (-(1 / 96)) * |AC.Corr.E 1 1| ≤ 16 * AC.Corr.branches 1 1 ∧ AC.Corr.branches 1 1 ≤ 1 ^ (71 / 96)
#print axioms AC.Small.correlation_one
'AC.Small.correlation_one' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.parity_factor`。

## F8 · `AC.Corr.E3`

```text
#print axioms AC.Corr.E3
'AC.Corr.E3' depends on axioms: [propext, Classical.choice, Quot.sound]
```

x=m=1，S=20，E=12，验证第一支边界及 A=16、ε=1/96 的单点不等式。附录另检验四个区间，均不把有限样本当作一致假设的证明。

共用前文实例 `AC.Small.correlation_one`。

共用前文实例 `AC.Small.parity_factor`。

## F8 · `AC.Corr.specialize`

```text
#print axioms AC.Corr.specialize
'AC.Corr.specialize' depends on axioms: [propext, Classical.choice, Quot.sound]
```

x=m=1，S=20，E=12，验证第一支边界及 A=16、ε=1/96 的单点不等式。附录另检验四个区间，均不把有限样本当作一致假设的证明。

共用前文实例 `AC.Small.correlation_one`。

共用前文实例 `AC.Small.parity_factor`。

## F8 · `AC.Corr.corr_prefix`

```text
#print axioms AC.Corr.corr_prefix
'AC.Corr.corr_prefix' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=8，s=4，t=2。前缀为 S(3,2)=20、S(12,2)=52，两端误差为 8 和 4。两种次序的实际均值都是 4，减去含端点因子的主项为 −1/2。

[`AC.Small.endpoints8`](A303656lean/CorrExample.lean#L48)

```text
AC.Small.endpoints8 : AC.Corr.S 3 2 = 20 ∧
  AC.Corr.S 12 2 = 52 ∧
    AC.Corr.E 3 2 = 8 ∧
      AC.Corr.E 12 2 = 4 ∧
        AC.Corr.corr 8 4 2 = 4 ∧
          AC.Corr.corr 8 2 4 = 4 ∧ AC.Corr.corr 8 4 2 - AC.Corr.scale 8 * AC.Corr.coeff 2 = -1 / 2
#print axioms AC.Small.endpoints8
'AC.Small.endpoints8' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Corr.corr_identity`

```text
#print axioms AC.Corr.corr_identity
'AC.Corr.corr_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=8，s=4，t=2。前缀为 S(3,2)=20、S(12,2)=52，两端误差为 8 和 4。两种次序的实际均值都是 4，减去含端点因子的主项为 −1/2。

共用前文实例 `AC.Small.endpoints8`。

## F8 · `AC.Corr.corr_error_dist`

```text
#print axioms AC.Corr.corr_error_dist
'AC.Corr.corr_error_dist' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=8，s=4，t=2。前缀为 S(3,2)=20、S(12,2)=52，两端误差为 8 和 4。两种次序的实际均值都是 4，减去含端点因子的主项为 −1/2。

共用前文实例 `AC.Small.endpoints8`。

## F8 · `AC.Corr.rem_limit`

```text
#print axioms AC.Corr.rem_limit
'AC.Corr.rem_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=8，s=4，t=2。前缀为 S(3,2)=20、S(12,2)=52，两端误差为 8 和 4。两种次序的实际均值都是 4，减去含端点因子的主项为 −1/2。

共用前文实例 `AC.Small.endpoints8`。

## F8 · `AC.EqualNorm.cover_bound`

```text
#print axioms AC.EqualNorm.cover_bound
'AC.EqualNorm.cover_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Y=5 时等范数有序对恰 113 个，含 (0,0) 的自配对。另核验 X=2、平移 2 的闭窗口平方均值 33/2。

[`AC.Small.twins5`](A303656lean/TieExample.lean#L15)

```text
AC.Small.twins5 : (AC.EqualNorm.twins 5).card = 113 ∧
  ∑ m ∈ Finset.range 6, ↑(AC.Limit.r2 m) ^ 2 ≤ 1280 * 5 * (1 + Real.log (2 * 5)) ∧ AC.Corr.corr 2 2 2 = 33 / 2
#print axioms AC.Small.twins5
'AC.Small.twins5' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.EqualNorm.diagonal`

```text
#print axioms AC.EqualNorm.diagonal
'AC.EqualNorm.diagonal' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Y=5 时等范数有序对恰 113 个，含 (0,0) 的自配对。另核验 X=2、平移 2 的闭窗口平方均值 33/2。

共用前文实例 `AC.Small.twins5`。

## F8 · `AC.Corr.corr_le`

```text
#print axioms AC.Corr.corr_le
'AC.Corr.corr_le' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=64，(4,0) 在外层，n=82 恰好计入原点。外层的均方严格正，且服从本文估计。

[`AC.Small.strip64`](A303656lean/TieExample.lean#L25)

```text
AC.Small.strip64 : (4, 0) ∈ AC.Window.strip 64 ∧
  AC.Window.move (AC.Limit.shift (4, 0)) 82 = 1 ∧
    0 < AC.Corr.moment 64 (AC.Window.strip 64) ∧
      AC.Corr.moment 64 (AC.Window.strip 64) ≤ 1296 * AC.Corr.D / ↑(AC.Window.width 5 64)
#print axioms AC.Small.strip64
'AC.Small.strip64' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.twins5`。

## F8 · `AC.Corr.strip_limit`

```text
#print axioms AC.Corr.strip_limit
'AC.Corr.strip_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=64，(4,0) 在外层，n=82 恰好计入原点。外层的均方严格正，且服从本文估计。

共用前文实例 `AC.Small.strip64`。

共用前文实例 `AC.Small.twins5`。

## F8 · `AC.Corr.reconstruct_eq`

```text
#print axioms AC.Corr.reconstruct_eq
'AC.Corr.reconstruct_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

3¹+5²=3³+5⁰=28，两种次序均被计入。X=1563 的 5×3 矩形有 15 对相同指数，实际数值相等共 17 对。

[`AC.Small.tie28`](A303656lean/TieExample.lean#L44)

```text
AC.Small.tie28 : AC.Limit.shift (1, 2) = 28 ∧
  AC.Limit.shift (3, 0) = 28 ∧
    AC.Corr.reconstruct (2, 2) = ((1, 2), 3, 0) ∧
      ((1, 2), 3, 0) ∈ AC.Corr.ties 1563 ∧
        ((3, 0), 1, 2) ∈ AC.Corr.ties 1563 ∧
          (AC.Window.box 1563).card = 15 ∧
            (AC.Corr.ties 1563).card = 17 ∧ (AC.Corr.ties 1563).card ≤ 3 * (AC.Window.box 1563).card
#print axioms AC.Small.tie28
'AC.Small.tie28' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.twins5`。

## F8 · `AC.Corr.tie_count`

```text
#print axioms AC.Corr.tie_count
'AC.Corr.tie_count' depends on axioms: [propext, Classical.choice, Quot.sound]
```

3¹+5²=3³+5⁰=28，两种次序均被计入。X=1563 的 5×3 矩形有 15 对相同指数，实际数值相等共 17 对。

共用前文实例 `AC.Small.tie28`。

共用前文实例 `AC.Small.twins5`。

## F8 · `AC.Corr.tieMass_limit`

```text
#print axioms AC.Corr.tieMass_limit
'AC.Corr.tieMass_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

3¹+5²=3³+5⁰=28，两种次序均被计入。X=1563 的 5×3 矩形有 15 对相同指数，实际数值相等共 17 对。

共用前文实例 `AC.Small.tie28`。

共用前文实例 `AC.Small.twins5`。

## F8 · `AC.Corr.period_of_pow_eq`

```text
#print axioms AC.Corr.period_of_pow_eq
'AC.Corr.period_of_pow_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

D=120 的周期为 2，前九项中 4 个命中，j=0 不命中。在 X=7813 的矩形上代入得上界 3/4。

[`AC.Small.row120`](A303656lean/DivisorExample.lean#L15)

```text
AC.Small.row120 : AC.Local.axis 120 5 = 2 ∧
  ¬120 ∣ AC.Corr.gap ((0, 1), 0, 0) ∧
    {j ∈ Finset.range 9 | 120 ∣ AC.Corr.gap ((0, 1), 0, j)}.card = 4 ∧
      {j ∈ Finset.range 9 | 120 ∣ AC.Corr.gap ((0, 1), 0, j)}.card ≤ 9 / AC.Local.axis 120 5 + 1 ∧
        (AC.Window.mean (AC.Corr.pairBox 7813) fun z => AC.bit (120 ∣ AC.Corr.gap z)) ≤ 3 / 4
#print axioms AC.Small.row120
'AC.Small.row120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Corr.row_card`

```text
#print axioms AC.Corr.row_card
'AC.Corr.row_card' depends on axioms: [propext, Classical.choice, Quot.sound]
```

D=120 的周期为 2，前九项中 4 个命中，j=0 不命中。在 X=7813 的矩形上代入得上界 3/4。

共用前文实例 `AC.Small.row120`。

## F8 · `AC.Corr.congruence_mean`

```text
#print axioms AC.Corr.congruence_mean
'AC.Corr.congruence_mean' depends on axioms: [propext, Classical.choice, Quot.sound]
```

D=120 的周期为 2，前九项中 4 个命中，j=0 不命中。在 X=7813 的矩形上代入得上界 3/4。

共用前文实例 `AC.Small.row120`。

## F8 · `AC.Corr.prime_budget`

```text
#print axioms AC.Corr.prime_budget
'AC.Corr.prime_budget' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=7813、k=4，exp(2) 严格介于 5 和 15 之间。以 15|30 检验大除数界。

[`AC.Small.split30`](A303656lean/DivisorExample.lean#L25)

```text
AC.Small.split30 : AC.Corr.gap ((3, 1), 0, 0) = 30 ∧
  AC.Corr.tailMass 2 30 = 3 / 5 ∧
    3 ∈ AC.Corr.middle 2 4 ∧
      5 ∈ AC.Corr.middle 2 4 ∧
        15 ∉ AC.Corr.middle 2 4 ∧
          1 / 15 ≤ AC.Corr.largeErr 4 ∧
            (0 < AC.Window.mean (AC.Corr.pairBox 7813) fun z => AC.Corr.tailMass 2 (AC.Corr.gap z)) ∧
              (AC.Window.mean (AC.Corr.pairBox 7813) fun z => AC.Corr.tailMass 2 (AC.Corr.gap z)) ≤
                AC.Corr.leftover 2 + (1 + √4) / 4 + AC.Corr.largeErr 4
#print axioms AC.Small.split30
'AC.Small.split30' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Corr.large_divisors`

```text
#print axioms AC.Corr.large_divisors
'AC.Corr.large_divisors' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=7813、k=4，exp(2) 严格介于 5 和 15 之间。以 15|30 检验大除数界。

共用前文实例 `AC.Small.split30`。

## F8 · `AC.Corr.largeErr_limit`

```text
#print axioms AC.Corr.largeErr_limit
'AC.Corr.largeErr_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=7813、k=4，exp(2) 严格介于 5 和 15 之间。以 15|30 检验大除数界。

共用前文实例 `AC.Small.split30`。

## F8 · `AC.Corr.middle_bound`

```text
#print axioms AC.Corr.middle_bound
'AC.Corr.middle_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=7813 内平移 32 与 2 的差为 30。Y=2 的尾恰为 3/5，3 和 5 在中段，15 在大段，整个矩形的尾均值严格为正且满足估计。

共用前文实例 `AC.Small.split30`。

共用前文实例 `AC.Small.row120`。

## F8 · `AC.Corr.tail_bound`

```text
#print axioms AC.Corr.tail_bound
'AC.Corr.tail_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=7813 内平移 32 与 2 的差为 30。Y=2 的尾恰为 3/5，3 和 5 在中段，15 在大段，整个矩形的尾均值严格为正且满足估计。

共用前文实例 `AC.Small.split30`。

共用前文实例 `AC.Small.row120`。

## F8 · `AC.Corr.tail_small`

```text
#print axioms AC.Corr.tail_small
'AC.Corr.tail_small' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=7813 内平移 32 与 2 的差为 30。Y=2 的尾恰为 3/5，3 和 5 在中段，15 在大段，整个矩形的尾均值严格为正且满足估计。

共用前文实例 `AC.Small.split30`。

共用前文实例 `AC.Small.row120`。

## F8 · `AC.Quad.linear_lower`

```text
#print axioms AC.Quad.linear_lower
'AC.Quad.linear_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 12 向量 (2,0) 的 content 等于 2，差 4 的纤维给出 12·entry≥4。

[`AC.Small.primitive12`](A303656lean/LayerExample.lean#L26)

```text
AC.Small.primitive12 : AC.Quad.content (2, 0) = 2 ∧
  4 ≤ 12 * AC.Quad.entry (2, 0) 4 ∧
    AC.Quad.cell {3} 2 true false (2, 0) ∧
      (AC.avg fun a => AC.bit (AC.Quad.cell {3} 2 true false a)) = 1 / 18 ∧
        2 ≤ AC.avg fun a => Real.pi ^ 2 * 4 * AC.bit (AC.Quad.cell {3} 2 true false a)
#print axioms AC.Small.primitive12
'AC.Small.primitive12' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Quad.entry_lower`

```text
#print axioms AC.Quad.entry_lower
'AC.Quad.entry_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 12 向量 (2,0) 的 content 等于 2，差 4 的纤维给出 12·entry≥4。

共用前文实例 `AC.Small.primitive12`。

## F8 · `AC.Quad.sifted_sum`

```text
#print axioms AC.Quad.sifted_sum
'AC.Quad.sifted_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
```

去掉 2 和 3 的倍数后和为 π²/9，5 的项为 1/25，9 的项为 0。

[`AC.Small.sieve23`](A303656lean/LayerExample.lean#L14)

```text
AC.Small.sieve23 : AC.Quad.primitiveFactor {3} = 8 / 9 ∧
  8 ≤ Real.pi ^ 2 * AC.Quad.primitiveFactor {3} ∧
    HasSum (AC.Quad.sifted {2, 3}) (Real.pi ^ 2 / 9) ∧ AC.Quad.sifted {2, 3} 5 = 1 / 25 ∧ AC.Quad.sifted {2, 3} 9 = 0
#print axioms AC.Small.sieve23
'AC.Small.sieve23' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Quad.primitive_lower`

```text
#print axioms AC.Quad.primitive_lower
'AC.Quad.primitive_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
```

去掉 2 和 3 的倍数后和为 π²/9，5 的项为 1/25，9 的项为 0。

共用前文实例 `AC.Small.sieve23`。

## F8 · `AC.Quad.cell_avg`

```text
#print axioms AC.Quad.cell_avg
'AC.Quad.cell_avg' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 12，r=2 时奇偶类含向量 (2,0)，密度 1/18，每类下界 2。差 4 时两组相加。

共用前文实例 `AC.Small.primitive12`。

[`AC.Small.prices12`](A303656lean/LayerExample.lean#L56)

```text
AC.Small.prices12 : 8 / 3 ≤ AC.Quad.price 12 3 3 ∧
  4 ≤ AC.Quad.price 12 4 1 ∧ 6 ≤ AC.Quad.price 12 4 2 ∧ 10 ≤ Real.pi ^ 2 * AC.Quad.kernel 12 0 4
#print axioms AC.Small.prices12
'AC.Small.prices12' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Quad.cell_content`

```text
#print axioms AC.Quad.cell_content
'AC.Quad.cell_content' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 12，r=2 时奇偶类含向量 (2,0)，密度 1/18，每类下界 2。差 4 时两组相加。

共用前文实例 `AC.Small.primitive12`。

共用前文实例 `AC.Small.prices12`。

## F8 · `AC.Quad.cell_value`

```text
#print axioms AC.Quad.cell_value
'AC.Quad.cell_value' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 12，r=2 时奇偶类含向量 (2,0)，密度 1/18，每类下界 2。差 4 时两组相加。

共用前文实例 `AC.Small.primitive12`。

共用前文实例 `AC.Small.prices12`。

## F8 · `AC.Quad.price_lower`

```text
#print axioms AC.Quad.price_lower
'AC.Quad.price_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 12，r=2 时奇偶类含向量 (2,0)，密度 1/18，每类下界 2。差 4 时两组相加。

共用前文实例 `AC.Small.primitive12`。

共用前文实例 `AC.Small.prices12`。

## F8 · `AC.Quad.sum_price`

```text
#print axioms AC.Quad.sum_price
'AC.Quad.sum_price' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 12，r=2 时奇偶类含向量 (2,0)，密度 1/18，每类下界 2。差 4 时两组相加。

共用前文实例 `AC.Small.primitive12`。

共用前文实例 `AC.Small.prices12`。

## F8 · `AC.Quad.price_odd`

```text
#print axioms AC.Quad.price_odd
'AC.Quad.price_odd' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 12，差 3 在 r=3 的下界是 8/3，差 4 在 r=1、2 的下界分别是 4 和 6。

共用前文实例 `AC.Small.prices12`。

## F8 · `AC.Quad.price_first`

```text
#print axioms AC.Quad.price_first
'AC.Quad.price_first' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 12，差 3 在 r=3 的下界是 8/3，差 4 在 r=1、2 的下界分别是 4 和 6。

共用前文实例 `AC.Small.prices12`。

## F8 · `AC.Quad.price_later`

```text
#print axioms AC.Quad.price_later
'AC.Quad.price_later' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 12，差 3 在 r=3 的下界是 8/3，差 4 在 r=1、2 的下界分别是 4 和 6。

共用前文实例 `AC.Small.prices12`。

## F8 · `AC.Corr.even_sum`

```text
#print axioms AC.Corr.even_sum
'AC.Corr.even_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
```

差 12、a=4、d=3 时，各层价格之和至少 17/6。保留奇除数 1、3 后，模 96 的 π²K 至少 34/3。

[`AC.Small.diff12`](A303656lean/ComparisonExample.lean#L14)

```text
AC.Small.diff12 : AC.Corr.gap ((2, 1), 0, 0) = 12 ∧
  AC.Corr.kappa 12 = 5 / 4 ∧
    AC.Corr.coeff 12 = 40 / 3 ∧ AC.Corr.headMass 3 12 = 4 / 3 ∧ AC.Corr.tailMass 1 12 = 1 / 3 ∧ AC.Corr.loss 1 4 = 3 / 2
#print axioms AC.Small.diff12
'AC.Small.diff12' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.compare12`](A303656lean/ComparisonExample.lean#L33)

```text
AC.Small.compare12 : 17 / 6 ≤ ∑ j ∈ Finset.range 4, AC.Quad.price 96 12 (2 ^ j * 3) ∧
  34 / 3 ≤ Real.pi ^ 2 * AC.Quad.kernel 96 2 14 ∧
    40 / 3 ≤ AC.Corr.finiteMain (AC.Corr.modulus 1 4) ((2, 1), 0, 0) + 16 * (1 / 3) + 3 / 2 ∧
      40 / 3 ≤ AC.Corr.finiteMain (AC.Corr.modulus 1 4) ((0, 0), 2, 1) + 16 * (1 / 3) + 3 / 2
#print axioms AC.Small.compare12
'AC.Small.compare12' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Corr.price_sum`

```text
#print axioms AC.Corr.price_sum
'AC.Corr.price_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
```

差 12、a=4、d=3 时，各层价格之和至少 17/6。保留奇除数 1、3 后，模 96 的 π²K 至少 34/3。

共用前文实例 `AC.Small.diff12`。

共用前文实例 `AC.Small.compare12`。

## F8 · `AC.Corr.kernel_head`

```text
#print axioms AC.Corr.kernel_head
'AC.Corr.kernel_head' depends on axioms: [propext, Classical.choice, Quot.sound]
```

差 12、a=4、d=3 时，各层价格之和至少 17/6。保留奇除数 1、3 后，模 96 的 π²K 至少 34/3。

共用前文实例 `AC.Small.diff12`。

共用前文实例 `AC.Small.compare12`。

## F8 · `AC.Corr.loss_limit`

```text
#print axioms AC.Corr.loss_limit
'AC.Corr.loss_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

14 和 2 是实际平移。两种次序的差都取 12，κ₂=5/4，相关系数 40/3。用 Y=1,a=4 时还有 1/3 的奇除数尾和 3/2 的二进损失。

共用前文实例 `AC.Small.diff12`。

共用前文实例 `AC.Small.compare12`。

## F8 · `AC.Corr.compare_coeff`

```text
#print axioms AC.Corr.compare_coeff
'AC.Corr.compare_coeff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

14 和 2 是实际平移。两种次序的差都取 12，κ₂=5/4，相关系数 40/3。用 Y=1,a=4 时还有 1/3 的奇除数尾和 3/2 的二进损失。

共用前文实例 `AC.Small.diff12`。

共用前文实例 `AC.Small.compare12`。

## F8 · `AC.Corr.compare_gap`

```text
#print axioms AC.Corr.compare_gap
'AC.Corr.compare_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
```

14 和 2 是实际平移。两种次序的差都取 12，κ₂=5/4，相关系数 40/3。用 Y=1,a=4 时还有 1/3 的奇除数尾和 3/2 的二进损失。

共用前文实例 `AC.Small.diff12`。

共用前文实例 `AC.Small.compare12`。

## F8 · `AC.Corr.finiteMain_limit`

```text
#print axioms AC.Corr.finiteMain_limit
'AC.Corr.finiteMain_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

14 和 2 是实际平移。两种次序的差都取 12，κ₂=5/4，相关系数 40/3。用 Y=1,a=4 时还有 1/3 的奇除数尾和 3/2 的二进损失。

共用前文实例 `AC.Small.diff12`。

共用前文实例 `AC.Small.compare12`。

## F8 · `AC.Corr.main_bound`

```text
#print axioms AC.Corr.main_bound
'AC.Corr.main_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=64 时只有两种内平移，平均系数恰为 2。Y=1 时奇除数尾为零，a=5 的有限核均值至少 5/4。另核验 q=120 的实际收敛常数。

[`AC.Small.finite64`](A303656lean/MomentExample.lean#L51)

```text
AC.Small.finite64 : (AC.Window.mean (AC.Corr.pairBox 64) fun z => AC.Corr.tailMass 1 (AC.Corr.gap z)) = 0 ∧
  5 / 4 ≤ AC.Window.mean (AC.Corr.pairBox 64) (AC.Corr.finiteMain (AC.Corr.modulus 1 5)) ∧
    Filter.Tendsto (fun X => AC.Window.mean (AC.Corr.pairBox X) (AC.Corr.finiteMain 120)) Filter.atTop
      (nhds (Real.pi ^ 2 * (107 / 96)))
#print axioms AC.Small.finite64
'AC.Small.finite64' depends on axioms: [propext, Classical.choice, Quot.sound]
```

[`AC.Small.mean64`](A303656lean/MomentExample.lean#L19)

```text
AC.Small.mean64 : AC.Corr.mainAvg 64 = 2 ∧ AC.Corr.tieMass 64 = 15 ∧ AC.Corr.moment 64 (AC.Window.box 64) = 133 / 8
#print axioms AC.Small.mean64
'AC.Small.mean64' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Corr.second_le_C`

```text
#print axioms AC.Corr.second_le_C
'AC.Corr.second_le_C' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=64 时只有两种内平移，平均系数恰为 2。Y=1 时奇除数尾为零，a=5 的有限核均值至少 5/4。另核验 q=120 的实际收敛常数。

共用前文实例 `AC.Small.finite64`。

共用前文实例 `AC.Small.mean64`。

## F8 · `AC.Corr.main_upper`

```text
#print axioms AC.Corr.main_upper
'AC.Corr.main_upper' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=64 时只有两种内平移，平均系数恰为 2。Y=1 时奇除数尾为零，a=5 的有限核均值至少 5/4。另核验 q=120 的实际收敛常数。

共用前文实例 `AC.Small.finite64`。

共用前文实例 `AC.Small.mean64`。

## F8 · `AC.Corr.avg_error`

```text
#print axioms AC.Corr.avg_error
'AC.Corr.avg_error' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=64 的 65 项逐项用有序带符号整数对计数，异平移均值为 13/4，主项修正后为 65/16，误差恰为 13/16。等平移均值贡献 15，原矩形均方 133/8。

[`AC.Small.avg64`](A303656lean/MomentExample.lean#L34)

```text
AC.Small.avg64 : (∀ z ∈ AC.Corr.unequal 64,
    |AC.Corr.value 64 z - AC.Corr.scale 64 * AC.Corr.coeff (AC.Corr.gap z)| ≤ 13 / 16) ∧
  |AC.Corr.moment 64 (AC.Window.box 64) - AC.Corr.scale 64 * AC.Corr.mainAvg 64| ≤ AC.Corr.tieMass 64 + 13 / 16 ∧
    AC.Limit.empirical (fun n => AC.Limit.W n ^ 2) 64 ≤ 2 * (133 / 8) + 2 * AC.Corr.moment 64 (AC.Window.strip 64)
#print axioms AC.Small.avg64
'AC.Small.avg64' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.mean64`。

[`AC.Small.corr64_off`](A303656lean/Box64.lean#L46)

```text
AC.Small.corr64_off : AC.Corr.corr 64 4 2 = 13 / 4
#print axioms AC.Small.corr64_off
'AC.Small.corr64_off' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Corr.moment_error`

```text
#print axioms AC.Corr.moment_error
'AC.Corr.moment_error' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=64 的 65 项逐项用有序带符号整数对计数，异平移均值为 13/4，主项修正后为 65/16，误差恰为 13/16。等平移均值贡献 15，原矩形均方 133/8。

共用前文实例 `AC.Small.avg64`。

共用前文实例 `AC.Small.mean64`。

共用前文实例 `AC.Small.corr64_off`。

## F8 · `AC.Corr.box_upper`

```text
#print axioms AC.Corr.box_upper
'AC.Corr.box_upper' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=64 的 65 项逐项用有序带符号整数对计数，异平移均值为 13/4，主项修正后为 65/16，误差恰为 13/16。等平移均值贡献 15，原矩形均方 133/8。

共用前文实例 `AC.Small.avg64`。

共用前文实例 `AC.Small.mean64`。

共用前文实例 `AC.Small.corr64_off`。

## F8 · `AC.Corr.weighted_bound`

```text
#print axioms AC.Corr.weighted_bound
'AC.Corr.weighted_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=64 时取 t=1，以 133/8 和严格为正的外层均方控制 W²。外层含恰好贡献 r₂(0) 的点。

共用前文实例 `AC.Small.avg64`。

共用前文实例 `AC.Small.strip64`。

## F8 · `AC.Corr.W_upper`

```text
#print axioms AC.Corr.W_upper
'AC.Corr.W_upper' depends on axioms: [propext, Classical.choice, Quot.sound]
```

X=64 时取 t=1，以 133/8 和严格为正的外层均方控制 W²。外层含恰好贡献 r₂(0) 的点。

共用前文实例 `AC.Small.avg64`。

共用前文实例 `AC.Small.strip64`。

## F8 · `AC.Limit.mixed_lower`

```text
#print axioms AC.Limit.mixed_lower
'AC.Limit.mixed_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
```

W² 在 [2,4] 除以 2 的实测均值为 93/8。模 120 混合矩极限是 π²·107/96，故 energy 1>0 且 W² 的窗口均值最终严格超过 π²。

[`AC.Small.mixed2`](A303656lean/MomentExample.lean#L66)

```text
AC.Small.mixed2 : AC.Limit.empirical (fun n => AC.Limit.W n ^ 2) 2 = 93 / 8 ∧
  2 * AC.Limit.empirical (fun n => AC.Limit.W n * AC.Limit.profile 120 n) 2 -
        AC.Limit.empirical (fun n => AC.Limit.profile 120 n ^ 2) 2 ≤
      93 / 8 ∧
    Filter.Tendsto (AC.Limit.empirical fun n => AC.Limit.W n * AC.Limit.profile 120 n) Filter.atTop
        (nhds (Real.pi ^ 2 * (107 / 96))) ∧
      0 < AC.Limit.energy 1 ∧ ∀ᶠ (X : ℕ) in Filter.atTop, Real.pi ^ 2 < AC.Limit.empirical (fun n => AC.Limit.W n ^ 2) X
#print axioms AC.Small.mixed2
'AC.Small.mixed2' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Limit.W_lower`

```text
#print axioms AC.Limit.W_lower
'AC.Limit.W_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
```

W² 在 [2,4] 除以 2 的实测均值为 93/8。模 120 混合矩极限是 π²·107/96，故 energy 1>0 且 W² 的窗口均值最终严格超过 π²。

共用前文实例 `AC.Small.mixed2`。

## F8 · `AC.Limit.second_of_uniform`

```text
#print axioms AC.Limit.second_of_uniform
'AC.Limit.second_of_uniform' depends on axioms: [propext, Classical.choice, Quot.sound]
```

分别在闭窗口实际代入误差界、验证混合矩下界、以非恒定的模 120 profile 检验有限层误差极限，并用 X=8 交叉检查两个前缀。实例只验证相应有限假设，不把全称相关定理当作已证。

共用前文实例 `AC.Small.avg64`。

共用前文实例 `AC.Small.mixed2`。

共用前文实例 `AC.Small.window120`。

共用前文实例 `AC.Small.endpoints8`。

## F8 · `AC.Limit.second_of_Chamizo`

```text
#print axioms AC.Limit.second_of_Chamizo
'AC.Limit.second_of_Chamizo' depends on axioms: [propext, Classical.choice, Quot.sound]
```

分别在闭窗口实际代入误差界、验证混合矩下界、以非恒定的模 120 profile 检验有限层误差极限，并用 X=8 交叉检查两个前缀。实例只验证相应有限假设，不把全称相关定理当作已证。

共用前文实例 `AC.Small.avg64`。

共用前文实例 `AC.Small.mixed2`。

共用前文实例 `AC.Small.window120`。

共用前文实例 `AC.Small.endpoints8`。

## F8 · `AC.Limit.I3_of_Chamizo`

```text
#print axioms AC.Limit.I3_of_Chamizo
'AC.Limit.I3_of_Chamizo' depends on axioms: [propext, Classical.choice, Quot.sound]
```

分别在闭窗口实际代入误差界、验证混合矩下界、以非恒定的模 120 profile 检验有限层误差极限，并用 X=8 交叉检查两个前缀。实例只验证相应有限假设，不把全称相关定理当作已证。

共用前文实例 `AC.Small.avg64`。

共用前文实例 `AC.Small.mixed2`。

共用前文实例 `AC.Small.window120`。

共用前文实例 `AC.Small.endpoints8`。

## F8 · `AC.Limit.V_of_Chamizo`

```text
#print axioms AC.Limit.V_of_Chamizo
'AC.Limit.V_of_Chamizo' depends on axioms: [propext, Classical.choice, Quot.sound]
```

分别在闭窗口实际代入误差界、验证混合矩下界、以非恒定的模 120 profile 检验有限层误差极限，并用 X=8 交叉检查两个前缀。实例只验证相应有限假设，不把全称相关定理当作已证。

共用前文实例 `AC.Small.avg64`。

共用前文实例 `AC.Small.mixed2`。

共用前文实例 `AC.Small.window120`。

共用前文实例 `AC.Small.endpoints8`。

## F8 · `AC.Corr.inner_mixed`

```text
#print axioms AC.Corr.inner_mixed
'AC.Corr.inner_mixed' depends on axioms: [propext, Classical.choice, Quot.sound]
```

分别核对 X=64 内层各项、完整 W 的带权比较和非零混合矩，保留分母 X。

共用前文实例 `AC.Small.mean64`。

共用前文实例 `AC.Small.avg64`。

共用前文实例 `AC.Small.mixed2`。

## F8 · `AC.Corr.inner_lower`

```text
#print axioms AC.Corr.inner_lower
'AC.Corr.inner_lower' depends on axioms: [propext, Classical.choice, Quot.sound]
```

分别核对 X=64 内层各项、完整 W 的带权比较和非零混合矩，保留分母 X。

共用前文实例 `AC.Small.mean64`。

共用前文实例 `AC.Small.avg64`。

共用前文实例 `AC.Small.mixed2`。

## F8 · `AC.Corr.V14`

```text
#print axioms AC.Corr.V14
'AC.Corr.V14' depends on axioms: [propext, Classical.choice, Quot.sound]
```

分别核对 X=64 内层各项、完整 W 的带权比较和非零混合矩，保留分母 X。

共用前文实例 `AC.Small.mean64`。

共用前文实例 `AC.Small.avg64`。

共用前文实例 `AC.Small.mixed2`。

## F8 · `AC.Corr.V15`

```text
#print axioms AC.Corr.V15
'AC.Corr.V15' depends on axioms: [propext, Classical.choice, Quot.sound]
```

分别核对 X=64 内层各项、完整 W 的带权比较和非零混合矩，保留分母 X。

共用前文实例 `AC.Small.mean64`。

共用前文实例 `AC.Small.avg64`。

共用前文实例 `AC.Small.mixed2`。

## F8 · `AC.Corr.V21`

```text
#print axioms AC.Corr.V21
'AC.Corr.V21' depends on axioms: [propext, Classical.choice, Quot.sound]
```

分别核对 X=64 内层各项、完整 W 的带权比较和非零混合矩，保留分母 X。

共用前文实例 `AC.Small.mean64`。

共用前文实例 `AC.Small.avg64`。

共用前文实例 `AC.Small.mixed2`。

## F8 · `AC.Limit.I4a_of_Chamizo`

```text
#print axioms AC.Limit.I4a_of_Chamizo
'AC.Limit.I4a_of_Chamizo' depends on axioms: [propext, Classical.choice, Quot.sound]
```

q=120、τ=7π/15 时小值集合的实测度为 1/30，second=107π²/96。另有非恒定的无条件有限型掩码例子和实际 W 的混合矩验证。

[`AC.Small.threshold120`](A303656lean/DensityExample.lean#L17)

```text
AC.Small.threshold120 : AC.Corr.Chamizo2022 →
  0 < AC.Small.low ∧
    AC.Limit.H.real (AC.Limit.small 120 AC.Small.low) = 1 / 30 ∧
      Filter.limsup AC.Limit.window Filter.atTop ≤ 1 / 30 + (AC.Limit.C - Real.pi ^ 2 * (107 / 96)) / AC.Small.low ^ 2
#print axioms AC.Small.threshold120
'AC.Small.threshold120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.mask_test`。

共用前文实例 `AC.Small.mixed2`。

## F8 · `AC.Limit.density_zero_of_LP`

```text
#print axioms AC.Limit.density_zero_of_LP
'AC.Limit.density_zero_of_LP' depends on axioms: [propext, Classical.choice, Quot.sound]
```

联检两个有限解析样本与模 120 上的所有正值。实际初始段 [1,32] 例外率为零。另以非空稀疏集验证由窗口到前缀的转移。

[`AC.Small.finite_inputs`](A303656lean/DensityExample.lean#L44)

```text
AC.Small.finite_inputs : 7 ∈ AC.Tail.psPrimes 7 5 ∧
  ↑(AC.Tail.psPrimes 7 5).card ≤ 2 * AC.Tail.psMain 7 5 ∧
    1 ^ (-(1 / 96)) * |AC.Corr.E 1 1| ≤ 16 * AC.Corr.branches 1 1 ∧
      (∀ (c : AC.Parity) (z : AC.Targets), AC.Avoids c AC.Small.both z) ∧
        (∀ (A : ZMod 120), 0 < AC.Local.f 120 ↑A.val) ∧
          AC.Limit.empirical (fun n => AC.Limit.W n ^ 2) 2 = 93 / 8 ∧ AC.Limit.initialRate 32 = 0
#print axioms AC.Small.finite_inputs
'AC.Small.finite_inputs' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.profinite120`。

共用前文实例 `AC.Small.sparse_window`。

## F8 · `AC.Limit.density_zero_of_NoCover`

```text
#print axioms AC.Limit.density_zero_of_NoCover
'AC.Limit.density_zero_of_NoCover' depends on axioms: [propext, Classical.choice, Quot.sound]
```

原非空两素数面板的全部 parity 和 targets 通过 Avoids。另核对模 120 的 LP 截面和 [16,32] 中每个实际整数的表示。

共用前文实例 `AC.Small.finite_inputs`。

共用前文实例 `AC.Small.restricted_tail`。

共用前文实例 `AC.Small.panelQ`。

[`AC.Small.rate32`](A303656lean/DensityExample.lean#L26)

```text
AC.Small.rate32 : (∀ n ∈ Finset.Icc 2 32, 0 < AC.Limit.W n) ∧ AC.Limit.initialRate 32 = 0 ∧ AC.Limit.window 16 = 0
#print axioms AC.Small.rate32
'AC.Small.rate32' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Limit.density_zero`

```text
#print axioms AC.Limit.density_zero
'AC.Limit.density_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
```

PS 的 x=7、y=5，相关和的 x=m=1 和 X=64，原有面板阈值 7，实际 W 的初始段 [1,32]。有限例子不声称任何全称未证输入成立。

共用前文实例 `AC.Small.finite_inputs`。

共用前文实例 `AC.Small.restricted_tail`。

共用前文实例 `AC.Small.avg64`。

共用前文实例 `AC.Small.sparse_window`。

## F8 · `AC.Tail.ps_bounded`

```text
#print axioms AC.Tail.ps_bounded
'AC.Tail.ps_bounded' depends on axioms: [propext, Classical.choice, Quot.sound]
```

x=exp(80)、y=exp(20) 有 u=4，满足原下端且 7 在计数集合中。另以 x=7、y=5 检验计数和常数 2。

[`AC.Small.ps_endpoint`](A303656lean/BoundedExample.lean#L14)

```text
AC.Small.ps_endpoint : Real.log (Real.exp 80) / Real.log (Real.exp 20) = 4 ∧
  Real.exp √(Real.log (Real.exp 80) * Real.log (Real.log (Real.exp 80))) ≤ Real.exp 20 ∧
    7 ∈ AC.Tail.psPrimes (Real.exp 80) (Real.exp 20) ∧
      ↑(AC.Tail.psPrimes (Real.exp 80) (Real.exp 20)).card ≤ 7 * AC.Tail.psMain (Real.exp 80) (Real.exp 20)
#print axioms AC.Small.ps_endpoint
'AC.Small.ps_endpoint' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.ps_seven`。

## F8 · `AC.Tail.ps_four`

```text
#print axioms AC.Tail.ps_four
'AC.Tail.ps_four' depends on axioms: [propext, Classical.choice, Quot.sound]
```

x=exp(80)、y=exp(20) 有 u=4，满足原下端且 7 在计数集合中。另以 x=7、y=5 检验计数和常数 2。

共用前文实例 `AC.Small.ps_endpoint`。

共用前文实例 `AC.Small.ps_seven`。

## F8 · `AC.Tail.Sieve.ramanujan_inner`

```text
#print axioms AC.Tail.Sieve.ramanujan_inner
'AC.Tail.Sieve.ramanujan_inner' depends on axioms: [propext, Classical.choice, Quot.sound]
```

r=3 时，s=5 和 s=3 的未归一化二次型分别为 0 和 2。

[`AC.Small.diagonal35`](A303656lean/SieveExample.lean#L14)

```text
AC.Small.diagonal35 : ∑ d ∈ Nat.divisors 3,
      ∑ e ∈ Nat.divisors 5, ↑(ArithmeticFunction.moebius (3 / d)) * ↑(ArithmeticFunction.moebius (5 / e)) * ↑(d.gcd e) =
    0 ∧
  ∑ d ∈ Nat.divisors 3,
      ∑ e ∈ Nat.divisors 3, ↑(ArithmeticFunction.moebius (3 / d)) * ↑(ArithmeticFunction.moebius (3 / e)) * ↑(d.gcd e) =
    2
#print axioms AC.Small.diagonal35
'AC.Small.diagonal35' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Tail.Sieve.weight_main`

```text
#print axioms AC.Tail.Sieve.weight_main
'AC.Tail.Sieve.weight_main' depends on axioms: [propext, Classical.choice, Quot.sound]
```

r=3 时，s=5 和 s=3 的未归一化二次型分别为 0 和 2。

共用前文实例 `AC.Small.diagonal35`。

## F8 · `AC.Tail.Sieve.discrepancy`

```text
#print axioms AC.Tail.Sieve.discrepancy
'AC.Tail.Sieve.discrepancy' depends on axioms: [propext, Classical.choice, Quot.sound]
```

h=4、d=15、N=13，恰有 j=11，绝对误差 2/15。

[`AC.Small.discrepancy15`](A303656lean/SieveExample.lean#L23)

```text
AC.Small.discrepancy15 : {j ∈ Finset.range 13 | 15 ∣ AC.Tail.Sieve.progression 4 j} = {11} ∧
  |∑ j ∈ Finset.range 13, AC.bit (15 ∣ AC.Tail.Sieve.progression 4 j) - 13 / 15| = 2 / 15 ∧
    |∑ j ∈ Finset.range 13, AC.bit (15 ∣ AC.Tail.Sieve.progression 4 j) - 13 / 15| ≤ 1
#print axioms AC.Small.discrepancy15
'AC.Small.discrepancy15' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Tail.Sieve.square_sum`

```text
#print axioms AC.Tail.Sieve.square_sum
'AC.Tail.Sieve.square_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=2、z=6 留下 1、3、5，G=23/15。j<13 时，4j+1 是大于 6 的素数当且仅当 j=3、4、7、9、10。

[`AC.Small.sieve13`](A303656lean/SieveExample.lean#L35)

```text
AC.Small.sieve13 : AC.Tail.Sieve.levels 2 6 = {1, 3, 5} ∧
  AC.Tail.Sieve.normalizer (AC.Tail.Sieve.levels 2 6) = 23 / 15 ∧
    Real.log 7 ≤ 8 * (23 / 15) ∧
      {j ∈ Finset.range 13 | 6 < AC.Tail.Sieve.progression 4 j ∧ Nat.Prime (AC.Tail.Sieve.progression 4 j)} =
          {3, 4, 7, 9, 10} ∧
        5 * AC.Tail.Sieve.normalizer (AC.Tail.Sieve.levels 2 6) ^ 2 ≤ 13 * (23 / 15) + 6 ^ 4
#print axioms AC.Small.sieve13
'AC.Small.sieve13' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Tail.Sieve.sift_bound`

```text
#print axioms AC.Tail.Sieve.sift_bound
'AC.Tail.Sieve.sift_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=2、z=6 留下 1、3、5，G=23/15。j<13 时，4j+1 是大于 6 的素数当且仅当 j=3、4、7、9、10。

共用前文实例 `AC.Small.sieve13`。

## F8 · `AC.Tail.Sieve.levels_bound`

```text
#print axioms AC.Tail.Sieve.levels_bound
'AC.Tail.Sieve.levels_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=2、z=6 留下 1、3、5，G=23/15。j<13 时，4j+1 是大于 6 的素数当且仅当 j=3、4、7、9、10。

共用前文实例 `AC.Small.sieve13`。

## F8 · `AC.Tail.Sieve.sift_primes`

```text
#print axioms AC.Tail.Sieve.sift_primes
'AC.Tail.Sieve.sift_primes' depends on axioms: [propext, Classical.choice, Quot.sound]
```

x=49、ℓ^k=4，逐项检查完整集合 5、13、17、29、37、41，包括筛选时另计的小素数 5。

[`AC.Small.bt4`](A303656lean/SieveExample.lean#L52)

```text
AC.Small.bt4 : {n ∈ Nat.primesLE 49 | 4 ∣ n - 1} = {5, 13, 17, 29, 37, 41} ∧ 6 ≤ 264 * 49 / 4 / Real.log 49
#print axioms AC.Small.bt4
'AC.Small.bt4' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.sieve13`。

## F8 · `AC.Tail.Sieve.prime_progression`

```text
#print axioms AC.Tail.Sieve.prime_progression
'AC.Tail.Sieve.prime_progression' depends on axioms: [propext, Classical.choice, Quot.sound]
```

x=49、ℓ^k=4，逐项检查完整集合 5、13、17、29、37、41，包括筛选时另计的小素数 5。

共用前文实例 `AC.Small.bt4`。

共用前文实例 `AC.Small.sieve13`。

## F8 · `AC.Tail.Sieve.valuation_cap`

```text
#print axioms AC.Tail.Sieve.valuation_cap
'AC.Tail.Sieve.valuation_cap' depends on axioms: [propext, Classical.choice, Quot.sound]
```

x=p=17，d=16，ℓ=2 时 v₂(d)=4，K=2，只保留 2、4 两个幂。

[`AC.Small.power17`](A303656lean/OrderExample.lean#L44)

```text
AC.Small.power17 : AC.Tail.Sieve.height 17 2 = 2 ∧
  AC.Tail.Sieve.occurrences 17 2 17 = 2 ∧
    (Nat.factorization 16) 2 = 4 ∧
      ↑((Nat.factorization 16) 2) ≤ 3 * AC.Tail.Sieve.occurrences 17 2 17 ∧
        ∑ p ∈ AC.Tail.psPrimes 17 2, AC.Tail.Sieve.occurrences 17 2 p ≤ 528 * 17 / Real.log 17 / 2
#print axioms AC.Small.power17
'AC.Small.power17' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Tail.Sieve.valuation_charge`

```text
#print axioms AC.Tail.Sieve.valuation_charge
'AC.Tail.Sieve.valuation_charge' depends on axioms: [propext, Classical.choice, Quot.sound]
```

x=p=17，d=16，ℓ=2 时 v₂(d)=4，K=2，只保留 2、4 两个幂。

共用前文实例 `AC.Small.power17`。

## F8 · `AC.Tail.Sieve.total_occurrences`

```text
#print axioms AC.Tail.Sieve.total_occurrences
'AC.Tail.Sieve.total_occurrences' depends on axioms: [propext, Classical.choice, Quot.sound]
```

x=p=17，d=16，ℓ=2 时 v₂(d)=4，K=2，只保留 2、4 两个幂。

共用前文实例 `AC.Small.power17`。

## F8 · `AC.Tail.Sieve.smooth_log`

```text
#print axioms AC.Tail.Sieve.smooth_log
'AC.Tail.Sieve.smooth_log' depends on axioms: [propext, Classical.choice, Quot.sound]
```

x=17、y=2，集合内四个阶的对数和为 7 log 2。

[`AC.Small.log17`](A303656lean/OrderExample.lean#L67)

```text
AC.Small.log17 : ∑ p ∈ AC.Tail.psPrimes 17 2, Real.log ↑(AC.Local.axis p 5) = 7 * Real.log 2 ∧
  ∑ p ∈ AC.Tail.psPrimes 17 2, Real.log ↑(AC.Local.axis p 5) ≤ 3168 * 17 / Real.log 17 * Real.log 2 ∧
    4 ≤ 12800 * 17 * Real.log 2 / Real.log 17 ^ 2
#print axioms AC.Small.log17
'AC.Small.log17' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.power17`。

## F8 · `AC.Tail.Sieve.log_moment`

```text
#print axioms AC.Tail.Sieve.log_moment
'AC.Tail.Sieve.log_moment' depends on axioms: [propext, Classical.choice, Quot.sound]
```

x=17、y=2，集合内四个阶的对数和为 7 log 2。

共用前文实例 `AC.Small.log17`。

共用前文实例 `AC.Small.power17`。

## F8 · `AC.Tail.small_orders`

```text
#print axioms AC.Tail.small_orders
'AC.Tail.small_orders' depends on axioms: [propext, Classical.choice, Quot.sound]
```

⌊17^(1/4)⌋=2，p=2、3 的阶在下段，p=13、17 在上段。两个非空分支分别应用估计。

[`AC.Small.cut17`](A303656lean/OrderExample.lean#L90)

```text
AC.Small.cut17 : AC.Tail.orderCut 17 = 2 ∧
  {p ∈ AC.Tail.psPrimes 17 2 | AC.Local.axis p 5 ≤ AC.Tail.orderCut 17} = {2, 3} ∧
    2 * Real.log 17 ^ 2 ≤ 96 * 17 * Real.log 2 ∧
      {p ∈ AC.Tail.psPrimes 17 2 | ¬AC.Local.axis p 5 ≤ AC.Tail.orderCut 17} = {13, 17} ∧
        2 * Real.log 17 ^ 2 ≤ 12672 * 17 * Real.log 2
#print axioms AC.Small.cut17
'AC.Small.cut17' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Tail.small_charge`

```text
#print axioms AC.Tail.small_charge
'AC.Tail.small_charge' depends on axioms: [propext, Classical.choice, Quot.sound]
```

⌊17^(1/4)⌋=2，p=2、3 的阶在下段，p=13、17 在上段。两个非空分支分别应用估计。

共用前文实例 `AC.Small.cut17`。

## F8 · `AC.Tail.large_charge`

```text
#print axioms AC.Tail.large_charge
'AC.Tail.large_charge' depends on axioms: [propext, Classical.choice, Quot.sound]
```

⌊17^(1/4)⌋=2，p=2、3 的阶在下段，p=13、17 在上段。两个非空分支分别应用估计。

共用前文实例 `AC.Small.cut17`。

## F8 · `AC.Tail.weak_count`

```text
#print axioms AC.Tail.weak_count
'AC.Tail.weak_count' depends on axioms: [propext, Classical.choice, Quot.sound]
```

逐一验证 17 以内素数的阶并核对整集 {2,3,13,17} 及计数上界。这里 y=2 低于 (PS) 的原下端。

[`AC.Small.ps17`](A303656lean/OrderExample.lean#L25)

```text
AC.Small.ps17 : AC.Tail.psPrimes 17 2 = {2, 3, 13, 17}
#print axioms AC.Small.ps17
'AC.Small.ps17' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.log17`。

共用前文实例 `AC.Small.cut17`。

## F8 · `AC.Tail.weak_of_bound`

```text
#print axioms AC.Tail.weak_of_bound
'AC.Tail.weak_of_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

在原范围内 x=7、y=5，核对含 ρ 与弱上界两侧，并另给出实际满足 WeakBound 的整组参数。

共用前文实例 `AC.Small.ps_seven`。

[`AC.Small.weak_instance`](A303656lean/AlmostExample.lean#L17)

```text
AC.Small.weak_instance : AC.Tail.WeakBound 50 2 ∧
  7 ∈ AC.Tail.psPrimes 7 5 ∧
    ↑(AC.Tail.psPrimes 7 5).card ≤ 50 * (256 * 7 * Real.log 5 / Real.log 7 ^ 2) ∧
      AC.Tail.PrimeTail (AC.Tail.witnessB 50 2) ∧ AC.Limit.A2
#print axioms AC.Small.weak_instance
'AC.Small.weak_instance' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Tail.H_PS_of_PS02`

```text
#print axioms AC.Tail.H_PS_of_PS02
'AC.Tail.H_PS_of_PS02' depends on axioms: [propext, Classical.choice, Quot.sound]
```

在原范围内 x=7、y=5，核对含 ρ 与弱上界两侧，并另给出实际满足 WeakBound 的整组参数。

共用前文实例 `AC.Small.ps_seven`。

共用前文实例 `AC.Small.weak_instance`。

## F8 · `AC.Tail.weak_near`

```text
#print axioms AC.Tail.weak_near
'AC.Tail.weak_near' depends on axioms: [propext, Classical.choice, Quot.sound]
```

以真实 WeakBound 50 2 生成 PrimeTail (witnessB 50 2) 和 A2。另有合法外壳端点、远端及模 120 的例子。

共用前文实例 `AC.Small.weak_instance`。

共用前文实例 `AC.Small.band7`。

共用前文实例 `AC.Small.far257`。

[`AC.Small.support120`](A303656lean/AlmostExample.lean#L36)

```text
AC.Small.support120 : AC.Limit.H.real (AC.Limit.cylinder 120 50) = 1 / 120 ∧
  AC.Limit.rho.real (AC.Limit.cylinder 120 50) = 7 / 1800 ∧
    0 < AC.Limit.H (AC.Limit.cylinder 120 50 ∩ AC.Limit.K) ∧
      AC.Limit.H (AC.Limit.zeroSet ∩ (AC.Limit.cylinder 120 50 ∩ AC.Limit.K)) = 0 ∧
        (∀ (a : ZMod 120), 0 < AC.Local.f 120 ↑a.val) ∧ (AC.Limit.POS ↔ AC.Local.LP)
#print axioms AC.Small.support120
'AC.Small.support120' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## F8 · `AC.Tail.primeTail_of_weak`

```text
#print axioms AC.Tail.primeTail_of_weak
'AC.Tail.primeTail_of_weak' depends on axioms: [propext, Classical.choice, Quot.sound]
```

以真实 WeakBound 50 2 生成 PrimeTail (witnessB 50 2) 和 A2。另有合法外壳端点、远端及模 120 的例子。

共用前文实例 `AC.Small.weak_instance`。

共用前文实例 `AC.Small.band7`。

共用前文实例 `AC.Small.far257`。

共用前文实例 `AC.Small.support120`。

## F8 · `AC.Tail.primeTail_of_H_PS`

```text
#print axioms AC.Tail.primeTail_of_H_PS
'AC.Tail.primeTail_of_H_PS' depends on axioms: [propext, Classical.choice, Quot.sound]
```

以真实 WeakBound 50 2 生成 PrimeTail (witnessB 50 2) 和 A2。另有合法外壳端点、远端及模 120 的例子。

共用前文实例 `AC.Small.weak_instance`。

共用前文实例 `AC.Small.band7`。

共用前文实例 `AC.Small.far257`。

共用前文实例 `AC.Small.support120`。

## F8 · `AC.Tail.A2_of_H_PS`

```text
#print axioms AC.Tail.A2_of_H_PS
'AC.Tail.A2_of_H_PS' depends on axioms: [propext, Classical.choice, Quot.sound]
```

以真实 WeakBound 50 2 生成 PrimeTail (witnessB 50 2) 和 A2。另有合法外壳端点、远端及模 120 的例子。

共用前文实例 `AC.Small.weak_instance`。

共用前文实例 `AC.Small.band7`。

共用前文实例 `AC.Small.far257`。

共用前文实例 `AC.Small.support120`。

## F8 · `AC.Tail.weak_bound`

```text
#print axioms AC.Tail.weak_bound
'AC.Tail.weak_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
```

检查 x=7、y=5 及下端之外的 x=17、y=2。WeakBound 50 2 对正确的整个范围成立。

共用前文实例 `AC.Small.weak_instance`。

共用前文实例 `AC.Small.log17`。

## F8 · `AC.Tail.H_PS_proved`

```text
#print axioms AC.Tail.H_PS_proved
'AC.Tail.H_PS_proved' depends on axioms: [propext, Classical.choice, Quot.sound]
```

检查 x=7、y=5 及下端之外的 x=17、y=2。WeakBound 50 2 对正确的整个范围成立。

共用前文实例 `AC.Small.weak_instance`。

共用前文实例 `AC.Small.log17`。

## F8 · `AC.Tail.all_bands`

```text
#print axioms AC.Tail.all_bands
'AC.Tail.all_bands' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7 落在第 0 段。对 y=5 的集合 {7,31,257}，倒数和精确为 9983/55769，直接套用无条件引理 8。

[`AC.Small.checked_tail`](A303656lean/AlmostExample.lean#L24)

```text
AC.Small.checked_tail : AC.Tail.shell (Real.log 5) 7 = 0 ∧
  1 / 7 ≤ 38400 * AC.Tail.gap (Real.log 5) 0 ∧ ∑ p ∈ {7, 31, 257}, 1 / ↑p = 9983 / 55769 ∧ 9983 / 55769 ≤ 38400
#print axioms AC.Small.checked_tail
'AC.Small.checked_tail' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.cut17`。

## F8 · `AC.Tail.primeTail`

```text
#print axioms AC.Tail.primeTail
'AC.Tail.primeTail' depends on axioms: [propext, Classical.choice, Quot.sound]
```

p=7 落在第 0 段。对 y=5 的集合 {7,31,257}，倒数和精确为 9983/55769，直接套用无条件引理 8。

共用前文实例 `AC.Small.checked_tail`。

共用前文实例 `AC.Small.cut17`。

## F8 · `AC.Tail.A2_unconditional`

```text
#print axioms AC.Tail.A2_unconditional
'AC.Tail.A2_unconditional' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 的类 50 的 Haar 质量为 1/120，输出质量为 7/1800。类与支撑交集的 Haar 质量为正，此交集里的极限零点测度为 0。还检查该模数全部局部值为正。

共用前文实例 `AC.Small.support120`。

共用前文实例 `AC.Small.weak_instance`。

共用前文实例 `AC.Small.checked_tail`。

## F8 · `AC.Tail.POS_iff_LP_unconditional`

```text
#print axioms AC.Tail.POS_iff_LP_unconditional
'AC.Tail.POS_iff_LP_unconditional' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 的类 50 的 Haar 质量为 1/120，输出质量为 7/1800。类与支撑交集的 Haar 质量为正，此交集里的极限零点测度为 0。还检查该模数全部局部值为正。

共用前文实例 `AC.Small.support120`。

共用前文实例 `AC.Small.weak_instance`。

共用前文实例 `AC.Small.checked_tail`。

## F8 · `AC.Tail.support_equiv`

```text
#print axioms AC.Tail.support_equiv
'AC.Tail.support_equiv' depends on axioms: [propext, Classical.choice, Quot.sound]
```

模 120 的类 50 的 Haar 质量为 1/120，输出质量为 7/1800。类与支撑交集的 Haar 质量为正，此交集里的极限零点测度为 0。还检查该模数全部局部值为正。

共用前文实例 `AC.Small.support120`。

共用前文实例 `AC.Small.weak_instance`。

共用前文实例 `AC.Small.checked_tail`。

## F8 · `AC.density_zero_of_uniform`

```text
#print axioms AC.density_zero_of_uniform
'AC.density_zero_of_uniform' depends on axioms: [propext, Classical.choice, Quot.sound]
```

相关和 x=m=1 的原界和 x^(3/4) 界、模 120 的局部值、真实窗口及非空稀疏集。

[`AC.Small.almost_inputs`](A303656lean/AlmostExample.lean#L52)

```text
AC.Small.almost_inputs : 1 ^ (-(1 / 96)) * |AC.Corr.E 1 1| ≤ 16 * AC.Corr.branches 1 1 ∧
  |AC.Corr.E 1 1| ≤ 16 * 1 ^ (3 / 4) ∧
    (∀ (c : AC.Parity) (z : AC.Targets),
        AC.oldCharge (AC.ambient (AC.initial 7 ∪ AC.afterCut 7 AC.Small.both)) c z (AC.initial 7)
            (AC.afterCut 7 AC.Small.both) AC.schedC (78 / 100) ≤
          798137 / 1000000) ∧
      AC.tailBill (AC.afterCut 7 AC.Small.both) < 44 / 1000 ∧
        (∀ (c : AC.Parity) (z : AC.Targets), AC.Avoids c AC.Small.both z) ∧
          (∀ (a : ZMod 120), 0 < AC.Local.f 120 ↑a.val) ∧
            (∀ n ∈ Finset.Icc 2 32, 0 < AC.Limit.W n) ∧ AC.Limit.initialRate 32 = 0
#print axioms AC.Small.almost_inputs
'AC.Small.almost_inputs' depends on axioms: [propext, Classical.choice, Quot.sound]
```

共用前文实例 `AC.Small.support120`。

共用前文实例 `AC.Small.mixed2`。

共用前文实例 `AC.Small.sparse_window`。

## F8 · `AC.density_zero_of_LP`

```text
#print axioms AC.density_zero_of_LP
'AC.density_zero_of_LP' depends on axioms: [propext, Classical.choice, Quot.sound]
```

相关和 x=m=1 的原界和 x^(3/4) 界、模 120 的局部值、真实窗口及非空稀疏集。

共用前文实例 `AC.Small.almost_inputs`。

共用前文实例 `AC.Small.support120`。

共用前文实例 `AC.Small.mixed2`。

共用前文实例 `AC.Small.sparse_window`。

## F8 · `AC.density_zero_of_NoCover`

```text
#print axioms AC.density_zero_of_NoCover
'AC.density_zero_of_NoCover' depends on axioms: [propext, Classical.choice, Quot.sound]
```

两个素数的有限面板对全部参数满足 Avoids。独立验证 2 到 32 每个整数都有所需表示。

共用前文实例 `AC.Small.almost_inputs`。

共用前文实例 `AC.Small.panelQ`。

共用前文实例 `AC.Small.rate32`。

## F8 · `AC.density_zero`

```text
#print axioms AC.density_zero
'AC.density_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
```

用两素数面板检查旧项与尾项，模 120 检查 LP 的有限截面，X=64 检查真实平移，X=16 检查零例外窗口。有限例子不验证三个全称输入。

共用前文实例 `AC.Small.almost_inputs`。

共用前文实例 `AC.Small.restricted_tail`。

共用前文实例 `AC.Small.avg64`。

共用前文实例 `AC.Small.sparse_window`。

## F4 · fibrekit 逐项核对

执行 `python3 -I -B code/compare.py --check`。程序调用 `lake env lean code/FibreEval.lean`，再逐行与 `analysis/wave4/tools/fibrekit.py` L111–255 独立计算的结果比较，缺行、多行、次序或数值不符均报错。

Lean 通过 HasOrder 搜索正指数。其最小性等价式见 AC.hasOrder_iff，四组实际 orderOf 另有内核证明。表中逐点运行的 fibreOn、fibreSize、largest、sliceCard 正是正式定义的可执行部分。权重以精确整数分子、分母核对后另查 fibrekit.weight 的浮点结果。#eval 仅用于对照，不参与任何定理证明。

Inert 在 [2, 3, 5, 7, 15, 19, 27, 31, 37, 43] 上全部一致。四个惰性素数的全部 400 个 (p,c,z) 点集、各自的基数与 11816 个 (p,c,z,ℓ,a₀,b₀) 切片均一致。ℓ 遍历全部支撑，逐项核对 m、n、s、t 和 N。

|p|c|h, g|H|支撑|top|零目标点数|最大点数|w|核对点集数|核对切片数|
|---|---|---|---|---|---|---|---|---|---|---|
|7|00|3, 3|3|[3]|3|0|2|2/9|7|7|
|7|01|3, 3|3|[3]|3|3|3|1/3|7|7|
|7|10|3, 3|3|[3]|3|3|3|1/3|7|7|
|7|11|3, 3|3|[3]|3|0|2|2/9|7|7|
|19|00|9, 9|9|[3]|3|0|5|5/81|19|19|
|19|01|9, 9|9|[3]|3|0|5|5/81|19|19|
|19|10|9, 9|9|[3]|3|9|9|1/9|19|19|
|19|11|9, 9|9|[3]|3|9|9|1/9|19|19|
|31|00|15, 3|15|[3, 5]|5|0|3|1/15|31|434|
|31|01|15, 3|15|[3, 5]|5|0|3|1/15|31|434|
|31|10|15, 3|15|[3, 5]|5|3|3|1/15|31|434|
|31|11|15, 3|15|[3, 5]|5|3|3|1/15|31|434|
|43|00|21, 21|21|[3, 7]|7|0|11|11/441|43|2494|
|43|01|21, 21|21|[3, 7]|7|21|21|1/21|43|2494|
|43|10|21, 21|21|[3, 7]|7|21|21|1/21|43|2494|
|43|11|21, 21|21|[3, 7]|7|0|11|11/441|43|2494|

按 z 从 0 到 p−1 排列的纤维基数如下。

- 7 / 00　[0, 1, 1, 2, 1, 2, 2]
- 7 / 01　[3, 1, 1, 1, 1, 1, 1]
- 7 / 10　[3, 1, 1, 1, 1, 1, 1]
- 7 / 11　[0, 2, 2, 1, 2, 1, 1]
- 19 / 00　[0, 4, 5, 5, 4, 4, 4, 4, 5, 4, 5, 4, 5, 5, 5, 5, 4, 4, 5]
- 19 / 01　[0, 4, 5, 5, 4, 4, 4, 4, 5, 4, 5, 4, 5, 5, 5, 5, 4, 4, 5]
- 19 / 10　[9, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4]
- 19 / 11　[9, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4]
- 31 / 00　[0, 1, 3, 2, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 2, 2, 0, 1, 0, 3, 1, 2, 1, 1, 1, 1, 2, 1, 0, 2, 2]
- 31 / 01　[0, 1, 3, 2, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 2, 2, 0, 1, 0, 3, 1, 2, 1, 1, 1, 1, 2, 1, 0, 2, 2]
- 31 / 10　[3, 1, 0, 1, 2, 1, 1, 2, 1, 1, 0, 2, 1, 1, 1, 1, 3, 2, 3, 0, 2, 1, 2, 2, 2, 1, 1, 2, 3, 1, 1]
- 31 / 11　[3, 1, 0, 1, 2, 1, 1, 2, 1, 1, 0, 2, 1, 1, 1, 1, 3, 2, 3, 0, 2, 1, 2, 2, 2, 1, 1, 2, 3, 1, 1]
- 43 / 00　[0, 10, 11, 11, 10, 11, 10, 11, 11, 10, 10, 10, 11, 10, 10, 10, 10, 10, 11, 11, 11, 10, 11, 10, 10, 10, 11, 11, 11, 11, 11, 10, 11, 11, 11, 10, 10, 11, 10, 11, 10, 10, 11]
- 43 / 01　[21, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10]
- 43 / 10　[21, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10]
- 43 / 11　[0, 11, 10, 10, 11, 10, 11, 10, 10, 11, 11, 11, 10, 11, 11, 11, 11, 11, 10, 10, 10, 11, 10, 11, 11, 11, 10, 10, 10, 10, 10, 11, 10, 10, 10, 11, 11, 10, 11, 10, 11, 11, 10]

实际点集示例为 p=7、c=01、z=0 的 [(0, 1), (1, 0), (2, 2)]。p=31 在 ℓ=5 的第二条轴长度为 1。p=43 在 ℓ=7 时低位环面为 3 × 3。

## F7 · 与 ACP model.py 的精确对照

在项目目录运行 `python3 -I -B code/compare_model.py --check`。`code/ModelEval.lean` 直接对 Local.number、Local.term、Small.tab120 和 Small.num120 执行 #eval。参考实现为 `analysis/acp_wave2_2026_11_16/source/acp_packet/src/model.py`。本节是额外的定义核对，不进入 Lean 证明。

|p|k|模数|逐项匹配的解数|无解余数个数|逐项匹配的幂项|
|---|---|---|---|---|---|
|2|0|1|1|0|112|
|2|1|2|2|0|112|
|2|2|4|4|1|112|
|2|3|8|8|3|112|
|2|4|16|16|7|112|
|2|5|32|32|15|112|
|2|6|64|64|31|112|
|3|0|1|1|0|112|
|3|1|3|3|0|112|
|3|2|9|9|2|112|
|3|3|27|27|6|112|
|3|4|81|81|20|112|
|5|1|5|5|0|112|
|5|2|25|25|0|112|
|7|1|7|7|0|112|
|7|2|49|49|6|112|
|19|1|19|19|0|112|

全部 353 个解数及零判定、1904 个幂项匹配。每个素数幂对底数 3、5 各检验指数 0 至 55，模 1 采用唯一剩余类。

模 120 的 4×2 个指数对和全部 120 个目标共有 960 个乘积项。逐项比较 tab120 / 15 和参考实现的解数乘积除以 120。全部 960 个乘积项、120 个 F 值一致。最小值 7/15，取等余数 [50, 70, 80, 100]，均值 1，二阶矩 107/96。

## G1 · PS02 的范围与有限倒数和

运行 `python3 -I -B code/ps_sample.py --check`。对 p≤10⁷ 且 p≠5，由 p−1 的分解求阶 t，复验 5ᵗ≡1 和每个素数 ℓ∣t 下 5^(t/ℓ)≢1。p≤1000 时另用逐次乘法比对。规定 P⁺(1)=1，π(x) 计入 5，L₅ 不计 5。共检查 664578 个阶。表中 y 从修正下端向上取整，另列 x=y 的边界。除 x=7、y=5 的 Lean 实例外，这些都是 Python 数值核对。

|x|y|u|π(x)|L₅(x,y)|L₅ / psMain|
|---:|---:|---:|---:|---:|---:|
|7|4|1.403677|4|3|0.55153842|
|7|5|1.209062|4|3|0.54773372|
|7|7|1.000000|4|3|0.51986039|
|100|15|1.700548|25|21|0.60465336|
|100|100|1.000000|25|24|0.66542129|
|10000|93|2.032022|1229|655|0.37369566|
|10000|10000|1.000000|1229|1228|0.69258319|
|1000000|413|2.293622|78498|25138|0.24644017|
|1000000|1000000|1.000000|78498|78497|0.69313835|
|10000000|808|2.407640|664579|167827|0.20240823|
|10000000|10000000|1.000000|664579|664578|0.69314614|

这些点均有 u/2≤2，直接使用初值与 ρ(v)=1−log v（1≤v≤2）。试取 A=2，表中每一行均满足不等式。这不确定论文隐常数。下表固定上端 10⁷。

|y|满足 p>y 且阶为 y-smooth 的素数个数|倒数和|
|---:|---:|---:|
|5|309|0.6582204486|
|7|684|0.6339124314|
|10|684|0.6339124314|
|50|15445|0.6017194083|
|100|34670|0.5942244729|
|500|131819|0.5564815832|
|1000|186051|0.5334625242|
|10000|370254|0.4284100448|
|100000|506946|0.2928608926|
|1000000|545080|0.1468586370|

用 A=2、x₀=7 代入 AC.Tail.witnessB。由于向上取整不减小数值，B≥1+exp(10)+1536+3+3648 exp(28)，右端约为 5.27595e+15。只计算这个下界，避免在机器浮点数上直接构造双重指数。表中各项均小于 1，从而小于 B。这个代入没有确定原定理的 A 或起点。

y=5 时实际分界为 X₀≈458.17849、√X₀≈21.40510。另按同一截断核验 Lean 实例。7 落在第一段，829 和 1171 落在远端。

计数为整数，实函数和倒数和为双精度近似。这些样本不能验证无穷尾部、任意实参数的一致估计或任何数值证书。

## G2 · 原始 W、闭窗口与局部均值

在项目目录运行 `python3 -I -B code/window_sample.py --check`。用带符号有序整数对直接枚举圆盘，按指数对累加贡献，保留相同平移的重数。与 `code/WindowEval.lean` 的 #eval 核对 m=0…64 的 r₂、n=0…32 的 (domain.card, totalR) 和九组矩形数据。所有闭窗口都含 X+1 项而除以 X。

|X|内矩形|外层点数|分母范围|W 窗口均值|W² 窗口均值|
|---:|---:|---:|---:|---:|---:|
|2|0×0|9|1–2|3.75000000|11.62500000|
|64|2×1|18|12–17|3.16169236|10.88266403|
|125|3×1|21|15–22|3.14497171|10.74428482|
|256|3×1|21|22–24|3.14805730|10.82545222|
|1024|4×2|27|34–35|3.14227121|11.09675984|
|4096|6×3|36|47–53|3.14284326|10.98640479|
|16384|7×4|42|61–69|3.14106839|11.09074565|
|65536|8×5|48|76–87|3.14149605|11.12101833|
|262144|9×6|54|96–107|3.14160476|11.13212748|

对每个 q 检查全部剩余类。圆盘的数值误差取九个窗口、每个窗口所有内矩形平移 s 及两个端点 2X−s、X−s−1 的最大值。末列为 X=262144 时 maxₐ |q·empirical(progression W q a)−πF_q(a)|，F_q 用仓库的 ACP model.py 求取。

|q|检查的圆盘余数项|最大绝对偏差|偏差 / 显式误差上界的最大值|一阶矩差|
|---:|---:|---:|---:|---:|
|1|312|152.205306|0.033342|0.000012|
|3|936|92.217107|0.022369|0.124345|
|5|1560|158.342969|0.014869|0.093147|
|8|2496|119.677633|0.006716|0.082670|
|9|2808|180.072369|0.005814|0.244103|
|12|3744|92.802825|0.003323|0.235226|
|25|7800|138.511632|0.001399|0.225862|
|35|10920|117.871253|0.000918|0.137581|
|120|37440|99.046226|0.000136|0.674193|

计数与 W 的平均用整数或分数核算，含 π、根号的比较和表格展示用浮点数。有限数据不能推出极限，模数始终先固定。

## G3 · Chamizo 四段、等号与主项

运行 `python3 -I -B code/chamizo_sample.py --check`。带符号有序格点直接枚举至 9216，计入 t=0。对 1≤m≤1024，逐个比对 |2^(k+1)−3|σ(m₀)/m、带符号除数和除以 m、κ₂ 乘奇除数倒数和这三种有理数，主项另乘 8。取 ε=1/96、试验 A=64。x 取 1 到 8192 的 2 的幂以及 3、7、11、12、31、127、511。分界用整数幂精确比较，R 表示当前分支右端（不含 A）。

|分段|样本数|最大 m^(−ε)·\|E\|/R|对应 (x,m)|S(x,m)|
|---|---:|---:|---:|---:|
|m^(117/64)≤x|489|12.00000000|(1,1)|20|
|m^(89/64)≤x<m^(117/64)|1309|9.32271616|(64,17)|360|
|m≤x<m^(89/64)|4023|9.44444094|(8,5)|120|
|x<m|15683|14.59200663|(1,4)|36|

在 m≤x 的样本中，|E|/x^(3/4) 最大为 12.00000000，位于 (1,1)。对每个 4≤X≤256 和所有 2≤t<s≤X/2 的实际幂和（保留指数重数），另验 15851 组前缀差和端点范围。X=8、s=4、t=2 对应 S(12,2)−S(3,2)=52−20=32。全部计数及有理主项精确，分数次幂和比值的展示用双精度。这些样本不决定文献常数，也不证明统一估计。

## G5 · 逐层核对筛法与弱计数界

运行 `python3 -I -B code/sieve_sample.py --check`。先用有理数直接展开每个平方权。记 S={j<N | hj+1 是大于 z 的素数}，G 为保留水平的倒数和。逐项检查 |S|G²≤∑ⱼ(∑ᵣ row(r,hj+1))²≤NG+z⁴。

|h|z|N|比 z 大的素数个数|G|平方和|NG+z⁴|
|---:|---:|---:|---:|---:|---:|---:|
|4|6|13|5|23/15|4072/225|19739/15|
|9|12|140|32|783/385|983691/4235|231228/11|
|5|20|1000|162|1612459/646646|1824199853598047/940839860961|52537909500/323323|

对所有 2≤ℓ^k≤√x 的素数幂 h=ℓ^k，逐条扫描 1+h, 1+2h, …。下表列出 π(x;h,1) h log x/x 最大的模数，Lean 上界为 264。

|x|模数个数|达到最大值的 h|对应计数|最大比值|
|---:|---:|---:|---:|---:|
|17|3|2|6|1.99991530|
|49|5|2|14|2.22389731|
|1000|17|2|167|2.30719026|
|10000|35|2|1228|2.26205960|
|1000000|193|32|4912|2.17157721|

独立分解 p−1，求 5 的阶并核对所有极大真因子。共检查 78497 个阶。小阶指 t≤⌊x^(1/4)⌋。M 是入选各阶 log t 之和乘以 log x/(x log y)，当 y≤√x 时上界为 3168。R=L₅(x,y) log²x/(x log y) 的统一上界为 12800。

|x|y|截断|小阶|大阶|M|R|
|---:|---:|---:|---:|---:|---:|---:|
|17|2|2|2|2|1.16661726|2.72485983|
|17|3|2|2|3|1.00786365|2.14899392|
|17|4|2|2|3|0.79871305|1.70303739|
|17|5|2|2|4|直接估计|1.76029988|
|17|17|2|2|4|直接估计|0.99995765|
|49|2|2|2|2|0.55597433|1.78379116|
|49|3|2|2|6|0.97766478|2.25089384|
|49|5|2|2|8|0.89462273|1.92059260|
|49|7|2|2|10|1.00020582|1.90619770|
|49|49|2|2|12|直接估计|1.11194866|
|1000|2|5|3|5|0.21414041|0.55072959|
|1000|3|5|4|19|0.47744778|0.99898110|
|1000|5|5|6|31|0.53675701|1.09698675|
|1000|31|5|6|101|0.96500838|1.48682205|
|1000|1000|5|6|161|直接估计|1.15359513|
|10000|2|10|4|5|0.03315723|0.11014592|
|10000|3|10|8|28|0.12219954|0.27797735|
|10000|5|10|11|63|0.19153144|0.39003973|
|10000|100|10|11|656|0.88803206|1.22865941|
|10000|10000|10|11|1217|直接估计|1.13102980|
|1000000|2|31|6|8|0.00135392|0.00385511|
|1000000|3|31|17|59|0.00612444|0.01320392|
|1000000|5|31|29|184|0.01336720|0.02526034|
|1000000|1000|31|46|35400|0.80669819|0.97940917|
|1000000|1000000|31|46|78451|直接估计|1.08447613|

计数和分解均使用整数。表中的对数用双精度近似。另见 G1 对 p≤10⁷ 的倒数和表，十组和均小于 1，也就小于 3·12800=38400。无穷范围的证明独立于本脚本。
