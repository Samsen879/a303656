# N_SERIES

## 1. 研究范围

冻结账本的 N_SERIES 结果集中在 N1、N3、N4 和 N6。N1 对原定 $s=75$ 投影预算量化外层素数与 native clock 可提供的 refund。N3 针对固定 literal $C$ 的 signed norm bridge，把障碍压到局部条件、指定 split support 和指数范围。N4 分析真实整数窗口的 signed long-product contribution，N6 则在同一原始相位上寻找或排除若干 exact rows 同时成立的整数见证。 [#2156] [#2173] [#2141] [#2146] [#2154] [#2184] [#2201]

## 2. 时间线与计数

按冻结账本最终 `route` 和 `created_at`（UTC）统计，共 **40** 条。首条为 [#2141]（2026-12-01T11:40:32Z），末条为 [#2228]（2026-12-01T14:23:23Z）。GitHub 快照状态均为 open draft。

| 字段 | 分布 |
|---|---|
| `status` | `SUPPORTING` 39，`SUPERSEDED` 1 |
| `claim_type` | `PROVED` 24，`FINITE` 16 |
| `polarity` | `POSITIVE` 21，`NEGATIVE` 19 |

## 3. 最强结果

下列核验等级来自冻结账本。逐字引文取自固定 head，核验范围见 [REPLAY.md](REPLAY.md)。

- **[#2141] · `PROVED`**。固定第一坐标、upper-$\sqrt K$ 家族和本原整数 normalization 下，复核 206-bit residual optimum 及报告所指 sector 的 252-bit denominator floor。raw-$r$ donor 对右端 $CW^2$ 有 3-adic veto，换作 $nW^2$ 有非零局部点。账本 `SELF_CHECK`。 [源文][q2141]

  > the **252-bit denominator floor in the stated sector**

- **[#2154] · `PROVED`**。在所给 native cell、determinant gcd 为 1 的固定 rectangle $(430/1000,431/1000]\times(572/1000,573/1000]$ 上，每个乘积超过 $X^{1.002}$，真实有符号主项为正、阶 $Y/(W\log X)$。证明采用已发表的 Bettin–Chandee 与 Selberg–Delange 输入，账本 `SELF_CHECK`。 [源文][q2154]

  > The signed contribution is positive and of main order \(Y/(W\log X)\)

- **[#2158] · `FINITE`**。对 literal N3 bridge 的 balanced opposite assignment，六个 split-prime pair 全部可由有限同余 covers 排除，公共指数周期 7560 覆盖任意指数。周期 5040 的备选检验有 persistent class。账本 `INDEPENDENT_REPLAY`，复验 [#2185]。 [源文][q2158]

  > one common period, **7560**, suffices for all six pairs.

- **[#2172] · `FINITE`**。两种剩余 all-four allocations 各有一个精确 persistent class 阻止周期 241,920 的 closure。每个已记录 parent 有两个有效 children。账本 `INDEPENDENT_REPLAY`，复验 [#2192] 更正两处打印的平方根。 [源文][q2172]

  > Period 241,920 does not close the literal all-four support.

- **[#2173] · `PROVED`**。对原 $s=75$ allocation，按 native collision clock 条件化把 shell ceiling 降为 $4.091\times10^{-16}$。纳入该报告新增的两个 middle sectors 及 physical endpoint errors 后，扩大后 projection family 的 refund 仍低于 $4.650\times10^{-16}$，未达到所测预算。账本 `SELF_CHECK`。 [源文][q2173]

  > The enlarged family’s physical refund is below **\(4.650\times10^{-16}\)**

- **[#2183] · `PROVED`**。对 literal bridge 的 mixed all-four assignments，Gaussian $S$-unit 方程给出对未知 donors 统一的指数上界。37 或 41 独占一侧时小于 $10^{64}$，全部 mixed assignments 的最大 cutoff 为 $10^{78}$。使用 Győry 的显式界，账本 `SELF_CHECK`。 [源文][q2183]

  > The largest cutoff over all mixed assignments is \(10^{78}\).

- **[#2184] · `FINITE`**。对 14 个 pinned minus endpoints 与完整 plus29 的指定 projected join，638 个投影候选经过 full-key 检查后无匹配，单一 endpoint 最多 74 个投影候选。范围限定于给定 endpoints 与 reciprocal chamber。账本 `SELF_CHECK`。 [源文][q2184]

  > Zero matched a full target key.

- **[#2198] · `PROVED`**。对原窗口和 native cell，保留两个 physical endpoints 的配对估计，在 compact exhaustion 下把已发表输入覆盖的 limiting signed CRT mass 提高到 $\frac{5\sqrt2}{4}+\frac5{17}-\frac{\sqrt{483}}{17}$，并支付一个新 near-balanced box。账本 `SELF_CHECK`。 [源文][q2198]

  > These are limiting shares reached by fixed compact exhaustion.

- **[#2201] · `FINITE`**。通过同一 recovered phase 的掩模，在 ordinary height 得到 tag 2076473627 的原整数，满足 exact rows 29、53、956353、5301533、全部 42 个 inert comparisons 和原两条 Gaussian identities。账本 `SELF_CHECK`。 [源文][q2201]

  > with all 42 inert checks.

- **[#2228] · `PROVED`**。在原 sharp boxes、指定 native cell 和 $X/\log^C X\le Y\le X$ 内，有真正惰性素数支撑、满足两项精确 centering 的构造权重，使所提 diagonal dispersion 的一致 $X^{-\delta}$ 省幅对任意固定 $\delta>0$ 失败。障碍还通过 paired endpoint difference。账本 `SELF_CHECK`。 [源文][q2228]

  > The signed correlation of the actual inert Möbius coefficients remains open.

## 4. 负结果与障碍

- **N1** 的外壳 $Z<p\le4Z/3$ 即使允许按实际 retained cells 适配和加入 physical endpoint charge，refund 仍小于 $4.62\times10^{-16}$，低于所需的 $4.704\times10^{-16}$。原 $s=75$ onset 对剩余 sectors 的要求仍开放。 [#2156] [#2173]
- **N3** 的三个剩余 large-split-prime triples 在共同周期 120,960 被排除；all-four 的旧两条 fibres 在周期倍增后消失，但另有两条 certified persistent classes。指数界 $10^{78}$ 尚未穷举，literal 832-bit $C$ 仍 `UNKNOWN`。其质因子上的 odd-order 限制提供未取得 proper divisor 的有限记录。 [#2162] [#2168] [#2172] [#2192] [#2183] [#2196]
- **N4** 即使检查全局 squarefreeness，增长的初段 split-prime screen 也可遗漏原有符号主项。全 prime-ratio 的 exact-two 层与放开额外 split primes 的 screened aggregate 可有不同主项。针对 centering 权重类的 diagonal obstruction 只约束该估计方法。 [#2166] [#2182] [#2228]
- **N6** 在 112,504 个指定非 3 minus bodies、805,306,368 个 plus29 words 与全部合法 3-power allocations 的已审 domain 内没有 ordinary-height 七行见证。四行见证有独立价值且保留已经记录的六行前沿。 [#2140] [#2184] [#2201]

## 5. 前沿

按 spec 取 `superseded_by` 为空的 `SPINE_CANDIDATE` 或 `SUPPORTING`，且 `claim_type` 属于 `PROVED`、`CONDITIONAL`、`FINITE`，共 **39** 条。最新四项如下。

| PR | 仍成立的范围 |
|---|---|
| [#2201] | 指定相位的真实四 exact rows 见证。已记录的六行前沿保持。 |
| [#2203] | 实际 balanced box 上，对原 inert Möbius divisor sums 的绝对乘积界为 $O_{C,W}(Y(1+\log\log X)^2/\log X)$。 |
| [#2223] | 原 balanced box 的部分 primitive Fourier slices 在原短区间条件下有 $O_W(X^{1999/2000})$ 的 endpoint 贡献界。 |
| [#2228] | 真实 remainder 上固定 centering 假设下的 uniform diagonal dispersion 路径受阻，原系数的 signed correlation 仍开放。 |

此前两条前沿分别是 N1 的投影预算缺口，以及 N3 all-four support 的有限但未穷举的大指数区间。 [#2173] [#2172] [#2183]

## 6. 与核心障碍的关系

- **LP 与 joint-nonregular 素数计数** — N1 的结论约束一个定量投影 allocation，N4 给出特定 physical cell 的 signed estimates。对 LP 本身或全局 joint-nonregular 素数计数的直接结论为 none。 [#2173] [#2154] [#2228]
- **covering problem (N) 与 Proposition H** — none。N3 谈的是固定 signed bridge 的 exponent covers。N4 的 covered mass 是指定 signed CRT 主项的份额。 [#2158] [#2172] [#2198]
- **pointwise every-$n$** — N6 有真实整数上的局部行见证和指定搜索域的排除，literal $C$ 仍未决。对每个整数可表示性的直接结论为 none。 [#2172] [#2196] [#2140] [#2201]

## 7. 路线状态

**ACTIVE**。N1 的 refund 缺口、N3 literal $C$、N4 原 signed correlation 及 N6 unrestricted seventh 均保持开放，已有各自范围内的定量界、排除或见证。 [#2173] [#2196] [#2228] [#2184] [#2201]

## 8. 处置建议

- **spine**：本路线账本无 `SPINE_CANDIDATE`。可维持当前分类，供 G2 按主链需要决定。
- **保留记录**：N1 的范围明确的 budget barriers，N3 的可复验 covers、persistent classes 与根更正，N4 的实窗口界和方法障碍，N6 的 finite exclusions 和真实相位对照。 [#2173] [#2158] [#2185] [#2172] [#2192] [#2183] [#2198] [#2203] [#2223] [#2228] [#2140] [#2184] [#2199] [#2201]
- **归档候选**：保留已被合并证书覆盖的单 pair 历史结果 [#2152]，正文沿用 [#2158]。

**Ledger disagreements** — 未发现需调整的分类。[#2172] 的两个打印根与 [#2192] 重建的 CRT 根不一致，冻结账本已记录此缺陷。这里引用更正后的 persistence 及 child counts。

[#2140]: https://github.com/Samsen879/a303656/blob/2206accb921cc9d2c5837d41067647b67ab94ecf/analysis/native-D1-exchange-release-plus29-UNSAT/README.md
[#2141]: https://github.com/Samsen879/a303656/blob/7b4e1ef121336f77d80df49ac13d7d16820cd2a2/analysis/literal-C-fixed-coordinate-206bit-bridge/README.md
[#2146]: https://github.com/Samsen879/a303656/blob/4e0d14170211fbc656dd6f50ca0c126197ab51fa/analysis/literal-C-primitive-fixed-k-local-criterion/README.md
[#2152]: https://github.com/Samsen879/a303656/blob/5dcbe1347de89978d0640ee153e15e03683c7d9c/analysis/n3-periodic-opposite-41-67362697/README.md
[#2154]: https://github.com/Samsen879/a303656/blob/ccdbe348e08c305994f29cc6fd317d9211797405/analysis/n4-signed-long-product-asymptotic/README.md
[#2156]: https://github.com/Samsen879/a303656/blob/8b0e4df42c2d32f31e342842e734e2e1b60c8ec7/analysis/n1-s75-outer-shell-projection-ceiling/README.md
[#2158]: https://github.com/Samsen879/a303656/blob/076f8b201992910ffa1c3770bac71027b09fbcbe/analysis/n3-all-six-opposite-split-support-covers/README.md
[#2162]: https://github.com/Samsen879/a303656/blob/14e4bfb524dd3d4adcbcfc128ab9618fdee1a059/analysis/n3-three-supports-large-split-prime/README.md
[#2166]: https://github.com/Samsen879/a303656/blob/191cf00ca5c897277903da171958252c39b6e4f0/analysis/n4-growing-split-screen-switch-obstruction/README.md
[#2168]: https://github.com/Samsen879/a303656/blob/7e36425d201e395cd25c44a71b968bc8d394bb01/analysis/n3-all-four-period-doubling-fibres/README.md
[#2172]: https://github.com/Samsen879/a303656/blob/5ca9c9e235be76075601e7c90ab0a37c1ac08e88/analysis/n3-all-four-doubled-period-persistence/README.md
[#2173]: https://github.com/Samsen879/a303656/blob/2f732c8c3af8bee10669599954a763a04a1de59d/analysis/n1-s75-native-clock-conditioned-projections/README.md
[#2182]: https://github.com/Samsen879/a303656/blob/82453c6b1cd8c00a1e834f613961b5f0c8a9f006/analysis/n4-all-ratio-split-product-aggregate/README.md
[#2183]: https://github.com/Samsen879/a303656/blob/f0dd23c1304665dcc1cd6e5d74b568da1b9e9f23/analysis/n3-uniform-mixed-exponent-cutoff/README.md
[#2184]: https://github.com/Samsen879/a303656/blob/4a884950814be1cae5c20447abe4315d86ffe2ac/analysis/n6-height-weighted-endpoint-projected-join/README.md
[#2185]: https://github.com/Samsen879/a303656/blob/19ecea6ed4889adaa445ea0673fd0c3b9ccd9f6b/analysis/n3-proof-carrying-signed-ratio-verifier/README.md
[#2192]: https://github.com/Samsen879/a303656/blob/ef90910216f57b350fb769790ae75b6f9b338ce9/analysis/n3-rank-four-persistence-certificate-tool/README.md
[#2196]: https://github.com/Samsen879/a303656/blob/6f2b0bcb5d76a9d46783bf290676a75465fdf928/analysis/n3-direct-c-odd-order-gcd-discriminant/README.md
[#2198]: https://github.com/Samsen879/a303656/blob/c929ef66be74747bba07e7b456a174d500913d5f/analysis/n4-paired-physical-endpoints-covered-signed-mass/README.md
[#2199]: https://github.com/Samsen879/a303656/blob/1d41e7f368f8c89857a347e3951a98a2827f061b/analysis/n6-three-row-both-large-with-29/README.md
[#2201]: https://github.com/Samsen879/a303656/blob/df35e29628570e94a6aaabcd9071ec25171e548d/analysis/n6-four-row-joint-29-53-both-large/README.md
[#2203]: https://github.com/Samsen879/a303656/blob/db03bf71d1bb8e0c2653ed02ab9d2dd34f33c527/analysis/n4-least-inert-prime-pairing-balanced-box/README.md
[#2223]: https://github.com/Samsen879/a303656/blob/d6ad3f4788167146696c600479f844d7b8fcdf21/analysis/n4-primitive-dual-rational-center-slices/README.md
[#2228]: https://github.com/Samsen879/a303656/blob/ba708aa74502ec295738f38a4b681c4231cdd80d/analysis/n4-native-primitive-diagonal-dispersion-obstruction/README.md
[q2141]: https://github.com/Samsen879/a303656/blob/7b4e1ef121336f77d80df49ac13d7d16820cd2a2/analysis/literal-C-fixed-coordinate-206bit-bridge/README.md#L1
[q2154]: https://github.com/Samsen879/a303656/blob/ccdbe348e08c305994f29cc6fd317d9211797405/analysis/n4-signed-long-product-asymptotic/README.md#L1
[q2158]: https://github.com/Samsen879/a303656/blob/076f8b201992910ffa1c3770bac71027b09fbcbe/analysis/n3-all-six-opposite-split-support-covers/README.md#L1
[q2172]: https://github.com/Samsen879/a303656/blob/5ca9c9e235be76075601e7c90ab0a37c1ac08e88/analysis/n3-all-four-doubled-period-persistence/README.md#L1
[q2173]: https://github.com/Samsen879/a303656/blob/2f732c8c3af8bee10669599954a763a04a1de59d/analysis/n1-s75-native-clock-conditioned-projections/README.md#L59
[q2183]: https://github.com/Samsen879/a303656/blob/f0dd23c1304665dcc1cd6e5d74b568da1b9e9f23/analysis/n3-uniform-mixed-exponent-cutoff/README.md#L1
[q2184]: https://github.com/Samsen879/a303656/blob/4a884950814be1cae5c20447abe4315d86ffe2ac/analysis/n6-height-weighted-endpoint-projected-join/README.md#L1
[q2198]: https://github.com/Samsen879/a303656/blob/c929ef66be74747bba07e7b456a174d500913d5f/analysis/n4-paired-physical-endpoints-covered-signed-mass/README.md#L3
[q2201]: https://github.com/Samsen879/a303656/blob/df35e29628570e94a6aaabcd9071ec25171e548d/analysis/n6-four-row-joint-29-53-both-large/README.md#L1
[q2228]: https://github.com/Samsen879/a303656/blob/ba708aa74502ec295738f38a4b681c4231cdd80d/analysis/n4-native-primitive-diagonal-dispersion-obstruction/README.md#L3
