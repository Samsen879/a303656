# POINTWISE

## 1. 路线

目标是每个整数 $n>1$ 都有 $n=a^2+b^2+3^c+5^d$，四个变量均可取零。Active menu 包含所有 $3^c+5^d\le n$ 的有序指数对，相同 shift 的不同 labels 要保留。早期工作检验 norm descent 与 rational recursion 的覆盖能力，并构造多标签的实际 Gaussian witnesses。后期工作给出有限 census、参数族证书及以 Q4 和 inert prime valuations 为依据的全菜单失败证书限制。[#43](https://github.com/Samsen879/a303656/blob/70871e3d35332c1e401d015bd2e07d6b5c7c93fc/analysis/gaussian_hurwitz_descent_phase_m/README.md) [#45](https://github.com/Samsen879/a303656/blob/cae74bb74b3fe4d9af6ba3415e50492b78812b5b/analysis/finite_recursion_no_go/README.md) [#94](https://github.com/Samsen879/a303656/blob/e220dd7bcfb6afd0c0c9a27eeb9884dda655823d/analysis/four_distinct_quadratic_labels.md) [#165](https://github.com/Samsen879/a303656/blob/a0a21bc1e24da78e2effbaafdb093299bca9b691/analysis/strict_two_axis_21b/README.md) [#3491](https://github.com/Samsen879/a303656/blob/bb9e5da3498a5ed970661d0c88dd3c8cf520549b/analysis/pointwise-shared-residual-certificate-dag/README.md) [#3496](https://github.com/Samsen879/a303656/blob/0dd876b080e980a7a934cb82a9870466ef4623d5/analysis/pointwise-parametric-ap-certificates/README.md) [#3498](https://github.com/Samsen879/a303656/blob/311f6fcdcf416d8edf29d5152803c36f87655b8e/analysis/pointwise-growing-exponent-induction/README.md) [#3520](https://github.com/Samsen879/a303656/blob/1ad1ef666fdc9ca95c5292d2df13c31e57bb25b8/analysis/r9-05-fixed-cardinality-periodicity/README.md) [#3521](https://github.com/Samsen879/a303656/blob/dbeb81e0db7b95ffcb73456d846873ef8ff1dc1b/analysis/r9-05-uniform-two-inert-primes/README.md)

## 2. 时间线与计数

首条 [#43](https://github.com/Samsen879/a303656/blob/70871e3d35332c1e401d015bd2e07d6b5c7c93fc/analysis/gaussian_hurwitz_descent_phase_m/README.md)（2026-09-14T12:48:24Z），末条 [#3521](https://github.com/Samsen879/a303656/blob/dbeb81e0db7b95ffcb73456d846873ef8ff1dc1b/analysis/r9-05-uniform-two-inert-primes/README.md)（2026-12-03T11:31:37Z）。时间为冻结 ledger 的 `created_at`（UTC），按 `route` 精确分组。

| 总数 | status | claim_type | polarity |
| ---: | --- | --- | --- |
| 67 | SPINE_CANDIDATE 1 · SUPPORTING 66 | CONDITIONAL 1 · FINITE 10 · PROVED 56 | NEGATIVE 16 · NEUTRAL 1 · POSITIVE 50 |

## 3. 代表性最强结果

1. **#45 · PROVED · SELF_CHECK**。Q* 从有限 seeds 出发，使用有限的 witness-continuous 正定二元有理二次状态、固定 affine 指数变化（整数 multiplier 至少 2）和一致有界的 rational charts，达到的原状态整数集为密度零，$r$ 为 multipliers 的不同素因子数。Q-dagger 对严格递增的 exponent-dependent carries 有另一个较弱界。[#45](https://github.com/Samsen879/a303656/blob/cae74bb74b3fe4d9af6ba3415e50492b78812b5b/analysis/finite_recursion_no_go/README.md)

   > O(sqrt(X) (1+log X)^6 + (1+log X)^(r+2)) = o(X)

   [#45](https://github.com/Samsen879/a303656/blob/cae74bb74b3fe4d9af6ba3415e50492b78812b5b/analysis/finite_recursion_no_go/README.md#L20)

2. **#46 · FINITE · SELF_CHECK**。指定的 representation-selection transfer 首次失败于 $m=7{,}963{,}079$，此时 $5m+3=39{,}815{,}398$。两 target 各有表示，失败的是所需 exponent-support 交集。两个有限实现覆盖到首次失败处。[#46](https://github.com/Samsen879/a303656/blob/4ce9b341c105d36dc17688030fb3d941cf06c448/analysis/thread4_l53_falsification/README.md)

   > (D(m)+1) intersect D(5m+3) = empty

   [#46](https://github.com/Samsen879/a303656/blob/4ce9b341c105d36dc17688030fb3d941cf06c448/analysis/thread4_l53_falsification/README.md#L16)

3. **#165 · FINITE · SELF_CHECK**。$3\le n\le21{,}000{,}000{,}000$ 的 census 有 2,483 个 P1-free targets，均有严格 two-axis partner。原文 G1 是 raw capture，gcd cap 894，F cap 7858。$n=2$ 用零 residual。[#165](https://github.com/Samsen879/a303656/blob/a0a21bc1e24da78e2effbaafdb093299bca9b691/analysis/strict_two_axis_21b/README.md)

   > The exact hole counts are **2387 + 13 + 83 = 2483**

   [#165](https://github.com/Samsen879/a303656/blob/a0a21bc1e24da78e2effbaafdb093299bca9b691/analysis/strict_two_axis_21b/README.md#L7)

4. **#175 · FINITE · SELF_CHECK**。输入沿用 #165 冻结的 2,483 个 holes。借同一个 target 的正 residuals、两轴皆改变且 $1<h<\min(r,R)$，strict norm-gcd G1 和 F 的逐目标 minima 相同，共同 sharp cap 7858。与 raw capture 差 19 个 targets。[#165](https://github.com/Samsen879/a303656/blob/a0a21bc1e24da78e2effbaafdb093299bca9b691/analysis/strict_two_axis_21b/README.md) [#175](https://github.com/Samsen879/a303656/blob/9bd5b3395b8f3925335edeffd0a3e92128ef55c4/analysis/r8_norm_gcd_shadow_21b/README.md)

   > every target, with sharp common cap 7858.

   [#175](https://github.com/Samsen879/a303656/blob/9bd5b3395b8f3925335edeffd0a3e92128ef55c4/analysis/r8_norm_gcd_shadow_21b/README.md#L5)

5. **#2202 · PROVED · SELF_CHECK**。对有限 residual height 给最小 detecting modulus 的精确判据。即使只固定一个 exponent pair，compactness 控制也不能把有限 height 的 detector 升到任意 height。[#2202](https://github.com/Samsen879/a303656/blob/6422709f17236b888139246c907a69bb5395bff9/analysis/local-height-optimal-two-square-modulus/README.md)

   > exact least modulus for a given residual height bound

   [#2202](https://github.com/Samsen879/a303656/blob/6422709f17236b888139246c907a69bb5395bff9/analysis/local-height-optimal-two-square-modulus/README.md#L1)

6. **#3496 · PROVED · SELF_CHECK**。任意固定有限 exponent menu 在任一原算术级数中漏掉一个无限子级数。允许随参数增长的 menu 给两支 $19+9\mathbb N$ 内的无限 witness families，该整条级数仍 OPEN。[#3496](https://github.com/Samsen879/a303656/blob/0dd876b080e980a7a934cb82a9870466ef4623d5/analysis/pointwise-parametric-ap-certificates/README.md)

   > Any fixed finite menu misses an infinite subprogression

   [#3496](https://github.com/Samsen879/a303656/blob/0dd876b080e980a7a934cb82a9870466ef4623d5/analysis/pointwise-parametric-ap-certificates/README.md#L72)

7. **#3498 · PROVED · SELF_CHECK**。针对独立指定目标 recurrence，以 coefficientwise phase invariants 给每个 index 的原表示，两个活跃指数交替增长。checker 的有限输入为 seed 和多项式恒等式；交换 phase 的对照在实际奇目标失败。[#3498](https://github.com/Samsen879/a303656/blob/311f6fcdcf416d8edf29d5152803c36f87655b8e/analysis/pointwise-growing-exponent-induction/README.md)

   > The checker certifies every index of an independently specified integer

   [#3498](https://github.com/Samsen879/a303656/blob/311f6fcdcf416d8edf29d5152803c36f87655b8e/analysis/pointwise-growing-exponent-induction/README.md#L3)

8. **#3520 · PROVED · SELF_CHECK**。固定 $K$，凡每个 active label 都被 Q4 或至多 $K$ 个 inert primes 的 palette 阻断的整数，构成 effectively eventually periodic 的集合。Primes 可随整数变动，conductor transport 用精确周期。证书同一整数约束并保留 zero residual 与双 shift-28 labels。[#3520](https://github.com/Samsen879/a303656/blob/1ad1ef666fdc9ca95c5292d2df13c31e57bb25b8/analysis/r9-05-fixed-cardinality-periodicity/README.md)

   > are effectively eventually periodic.

   [#3520](https://github.com/Samsen879/a303656/blob/1ad1ef666fdc9ca95c5292d2df13c31e57bb25b8/analysis/r9-05-fixed-cardinality-periodicity/README.md#L5)

9. **#3521 · PROVED · SELF_CHECK**。每个原 $n>1$ 对任一至多两个 inert primes 的 palette，都有一个 active exponent pair 同时避开 Q4 和这些 primes。证明按 $n=3126$ 分割，CRT 段用 864 个 classes，有限段 $2\le n\le3125$ 用 3,124 个 exact representations。第三个 inert prime 仍可能杀掉 surviving row。[#3521](https://github.com/Samsen879/a303656/blob/dbeb81e0db7b95ffcb73456d846873ef8ff1dc1b/analysis/r9-05-uniform-two-inert-primes/README.md)

   > least one original active exponent pair has neither a Q4 failure

   [#3521](https://github.com/Samsen879/a303656/blob/dbeb81e0db7b95ffcb73456d846873ef8ff1dc1b/analysis/r9-05-uniform-two-inert-primes/README.md#L4)

## 4. 负结果与当前缺口

- **BARRIER（固定算法架构）**。合法 bilateral norm-five operators 有 target-free components 及必须非单调的路径。#45 的有限 rational recursion 和 #3496 的固定有限菜单也各有自身障碍。[#43](https://github.com/Samsen879/a303656/blob/70871e3d35332c1e401d015bd2e07d6b5c7c93fc/analysis/gaussian_hurwitz_descent_phase_m/README.md) [#45](https://github.com/Samsen879/a303656/blob/cae74bb74b3fe4d9af6ba3415e50492b78812b5b/analysis/finite_recursion_no_go/README.md) [#3496](https://github.com/Samsen879/a303656/blob/0dd876b080e980a7a934cb82a9870466ef4623d5/analysis/pointwise-parametric-ap-certificates/README.md)
- **BARRIER（全覆盖策略）**。固定 sub-square-root stripped-cofactor screen 只认证密度零 targets。实际标签复用限制 disjoint full-progression covering，并迫使 overlap depth 增长。[#65](https://github.com/Samsen879/a303656/blob/0c8e0308930e05b598d22dfc691f71357b63e96f/analysis/cofactor_screen_power_transition.md) [#81](https://github.com/Samsen879/a303656/blob/d9148ee3037a4cd651a5619e30df58d4d7d8875a/analysis/square_factor_progression_depth.md)
- **OPEN（无界 palette）**。$K=2$ 的 all-height exclusion 已覆盖任意两 primes，$K>2$ 的普适排除及随 $n$ 增长的 failure primes 仍 OPEN。#3520 的 fixed-$K$ periodicity 保留这一缺口。[#3520](https://github.com/Samsen879/a303656/blob/1ad1ef666fdc9ca95c5292d2df13c31e57bb25b8/analysis/r9-05-fixed-cardinality-periodicity/README.md) [#3521](https://github.com/Samsen879/a303656/blob/dbeb81e0db7b95ffcb73456d846873ef8ff1dc1b/analysis/r9-05-uniform-two-inert-primes/README.md)
- **OPEN（原命题）**。截至冻结材料，every-n 尚无证明，也无原整数反例的认证。有限范围、指定 recurrence、方法反例和 local palette 控制各自有明确的量词。[#46](https://github.com/Samsen879/a303656/blob/4ce9b341c105d36dc17688030fb3d941cf06c448/analysis/thread4_l53_falsification/README.md) [#165](https://github.com/Samsen879/a303656/blob/a0a21bc1e24da78e2effbaafdb093299bca9b691/analysis/strict_two_axis_21b/README.md) [#3498](https://github.com/Samsen879/a303656/blob/311f6fcdcf416d8edf29d5152803c36f87655b8e/analysis/pointwise-growing-exponent-induction/README.md) [#3521](https://github.com/Samsen879/a303656/blob/dbeb81e0db7b95ffcb73456d846873ef8ff1dc1b/analysis/r9-05-uniform-two-inert-primes/README.md) [#3733](https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md)

## 5. Frontier

按 spec 从冻结 ledger 计算，有 **67** 条（SPINE_CANDIDATE 1、SUPPORTING 66；PROVED 56、FINITE 10、CONDITIONAL 1）。唯一 SPINE_CANDIDATE #45 是 scoped negative result。完整编号可由 [REPLAY](REPLAY.md) 打印。[#45](https://github.com/Samsen879/a303656/blob/cae74bb74b3fe4d9af6ba3415e50492b78812b5b/analysis/finite_recursion_no_go/README.md)

- #3491 可按 residual-indexed DAG 展开逐整数证书，用精确 valuation-preserving periods 保存原始 label bindings。#3496 与 #3498 提供参数化 family 和 checker 的后续成果。[#3491](https://github.com/Samsen879/a303656/blob/bb9e5da3498a5ed970661d0c88dd3c8cf520549b/analysis/pointwise-shared-residual-certificate-dag/README.md) [#3496](https://github.com/Samsen879/a303656/blob/0dd876b080e980a7a934cb82a9870466ef4623d5/analysis/pointwise-parametric-ap-certificates/README.md) [#3498](https://github.com/Samsen879/a303656/blob/311f6fcdcf416d8edf29d5152803c36f87655b8e/analysis/pointwise-growing-exponent-induction/README.md)
- #3520 与 #3521 为最新定界。前者给 fixed-cardinality 的周期化，后者在所有 heights 排除 $K\le2$，覆盖到小端 \(n=2\)。[#3520](https://github.com/Samsen879/a303656/blob/1ad1ef666fdc9ca95c5292d2df13c31e57bb25b8/analysis/r9-05-fixed-cardinality-periodicity/README.md) [#3521](https://github.com/Samsen879/a303656/blob/dbeb81e0db7b95ffcb73456d846873ef8ff1dc1b/analysis/r9-05-uniform-two-inert-primes/README.md)

## 6. 与核心障碍的关系

- **LP 与 joint-nonregular count**。直接结论为 none。Pointwise 证书带固定原整数及其物理 active labels，和 A2/C21 所用的 model positivity 量词不同。[#3496](https://github.com/Samsen879/a303656/blob/0dd876b080e980a7a934cb82a9870466ef4623d5/analysis/pointwise-parametric-ap-certificates/README.md) [#3520](https://github.com/Samsen879/a303656/blob/1ad1ef666fdc9ca95c5292d2df13c31e57bb25b8/analysis/r9-05-fixed-cardinality-periodicity/README.md) [#3734](https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-extraction-receipt.md)
- **(N) 与 Proposition H**。直接结论为 none。真正 fixed-lift cover 若对所有 ordinary exponent pairs 有 valuation-one 障碍，会给整数 CRT 反例类；这个全域前提仍 OPEN。[#3732](https://github.com/Samsen879/a303656/blob/4641caa8b62bd9abf8da5a14e8c7c31fcf3c8520/analysis/wave3/R4/card.md) [#3733](https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md)
- **Every-n**。这是路线直接目标。#165/#175 给有限 coverage 和严格条件的 caps，#3498 给所有 indices 的指定 targets，#3521 给所有 $n$ 的 two-prime exclusion，原 every-n 仍 OPEN。[#165](https://github.com/Samsen879/a303656/blob/a0a21bc1e24da78e2effbaafdb093299bca9b691/analysis/strict_two_axis_21b/README.md) [#175](https://github.com/Samsen879/a303656/blob/9bd5b3395b8f3925335edeffd0a3e92128ef55c4/analysis/r8_norm_gcd_shadow_21b/README.md) [#3498](https://github.com/Samsen879/a303656/blob/311f6fcdcf416d8edf29d5152803c36f87655b8e/analysis/pointwise-growing-exponent-induction/README.md) [#3521](https://github.com/Samsen879/a303656/blob/dbeb81e0db7b95ffcb73456d846873ef8ff1dc1b/analysis/r9-05-uniform-two-inert-primes/README.md) [#3733](https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md)

## 7. 路线状态

**ACTIVE**。最新 ledger 仍给出可复用的证书结构和 all-height 障碍排除。#45 剪枝针对指定架构，原命题保持 UNRESOLVED。[#45](https://github.com/Samsen879/a303656/blob/cae74bb74b3fe4d9af6ba3415e50492b78812b5b/analysis/finite_recursion_no_go/README.md) [#3491](https://github.com/Samsen879/a303656/blob/bb9e5da3498a5ed970661d0c88dd3c8cf520549b/analysis/pointwise-shared-residual-certificate-dag/README.md) [#3520](https://github.com/Samsen879/a303656/blob/1ad1ef666fdc9ca95c5292d2df13c31e57bb25b8/analysis/r9-05-fixed-cardinality-periodicity/README.md) [#3521](https://github.com/Samsen879/a303656/blob/dbeb81e0db7b95ffcb73456d846873ef8ff1dc1b/analysis/r9-05-uniform-two-inert-primes/README.md) [#3733](https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md)

## 8. 建议处置

- **Spine**。#45 放在已排除架构中。#3520–#3521 按 fixed-support scope 保留为直接失败证书的候选模块。[#45](https://github.com/Samsen879/a303656/blob/cae74bb74b3fe4d9af6ba3415e50492b78812b5b/analysis/finite_recursion_no_go/README.md) [#3520](https://github.com/Samsen879/a303656/blob/1ad1ef666fdc9ca95c5292d2df13c31e57bb25b8/analysis/r9-05-fixed-cardinality-periodicity/README.md) [#3521](https://github.com/Samsen879/a303656/blob/dbeb81e0db7b95ffcb73456d846873ef8ff1dc1b/analysis/r9-05-uniform-two-inert-primes/README.md)
- **记录**。保留 #165/#175 的有限 comparison、#3491 的 composition soundness 及 #3496/#3498 有边界的参数证书。[#165](https://github.com/Samsen879/a303656/blob/a0a21bc1e24da78e2effbaafdb093299bca9b691/analysis/strict_two_axis_21b/README.md) [#175](https://github.com/Samsen879/a303656/blob/9bd5b3395b8f3925335edeffd0a3e92128ef55c4/analysis/r8_norm_gcd_shadow_21b/README.md) [#3491](https://github.com/Samsen879/a303656/blob/bb9e5da3498a5ed970661d0c88dd3c8cf520549b/analysis/pointwise-shared-residual-certificate-dag/README.md) [#3496](https://github.com/Samsen879/a303656/blob/0dd876b080e980a7a934cb82a9870466ef4623d5/analysis/pointwise-parametric-ap-certificates/README.md) [#3498](https://github.com/Samsen879/a303656/blob/311f6fcdcf416d8edf29d5152803c36f87655b8e/analysis/pointwise-growing-exponent-induction/README.md)
- **归档候选**。将 #46 所否定的 transfer 放入方法档案，保留首次失败的 scan，最终由 G2/G3 决定。[#46](https://github.com/Samsen879/a303656/blob/4ce9b341c105d36dc17688030fb3d941cf06c448/analysis/thread4_l53_falsification/README.md)
