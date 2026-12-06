# OTHER · 独立的 algebraic、query 与 synthetic 专题

## 1. 路线

这条路线最大的专题是 `p`-adic polynomial restriction，在指定 degree、radii 和 precision 下求 Smith spectrum 与 noiseless、fixed 和 adaptive query optima。[PR #1379][p1379] [PR #1389][p1389] [PR #1391][p1391] [PR #1397][p1397] [PR #1404][p1404]

其余专题涉及 exact divisor-join compression、Kloosterman mod-two finite-cover model 与有限 Frobenius data 的信息损失。[PR #2227][p2227] [PR #2686][p2686] [PR #2695][p2695]

另两条 synthetic 线分别研究 modular radix carries 和 moving ternary selectors；后者从 incidence moments 进到 correlated masks 和 directional Smith data。[PR #2726][p2726] [PR #2730][p2730] [PR #2722][p2722] [PR #2734][p2734] [PR #2740][p2740] [PR #2745][p2745]

## 2. 时间线与计数

共 **18** 个 PR。首号 [PR #1379][p1379]（`2026-11-30T18:35:36Z`），末号 [PR #2745][p2745]（`2026-12-02T08:40:45Z`）。时间按 ledger 的 UTC `created_at`。

| Ledger 字段 | 枚举与计数 |
| --- | --- |
| `status` | `SUPPORTING` 18 |
| `claim_type` | `FINITE` 1，`PROVED` 17 |
| `polarity` | `NEGATIVE` 6，`NEUTRAL` 11，`POSITIVE` 1 |
| `verification` | `SELF_CHECK` 18 |

表中未列出的枚举计数为 0。[冻结 ledger][ledger]

5 个 ledger `route_proposal` 的行数分别为 `p-adic evaluation and query complexity` 9，`Synthetic ternary selector and incidence bounds` 4，`Finite sheaf and modular trace interfaces` 2，`Synthetic modular radix carries` 2，`Exact divisor-join rank certificates` 1。

## 3. 代表性结果

- **PROVED · `SELF_CHECK`**。对奇 prime `p≥3`、total degree `≤2p` 及任意正整数 radii，restriction spectrum 是 axis、square、pair 和其余 monomial blocks 的并。原文 `The full spectrum is the union of these multisets.` [PR #1389][p1389]
- **PROVED · `SELF_CHECK`**。在 degree `≤2p` 的正 radii product disk 上，模 `p^k` 取 `τ(γ)<k` 的 literal nodes，得到以 precision 嵌套、连 adaptive queries 也无法改善的 noiseless 设计。在 `p=3` 的混合 control 中，`k=14` 用 28 个节点中的 23 个。原文 `The design is nested in \(k\) and is optimal even against adaptive point queries.` [PR #1391][p1391]
- **FINITE · `SELF_CHECK`**。对 #1394 的 `p=3` field code，纠正任一错误回答的 deterministic adaptive minimax 为 9；完整的 decision-tree search 排除 depth 8，clean transcripts 用 6 次。原文 `It rules out depth eight **even when queries may repeat**.` [PR #1401][p1401]
- **PROVED · `SELF_CHECK`**。在 degree `2p`、radii `(1,p−1)`、precision `p^(p−1)` 的固定 mixed-radius family，`e≥2` 且 prime `p≥2e+1` 时最多 `e` 个坏回答的最优 worst-case adaptive cost 为 `p(e+1)+e`。zero transcript 为 `p(e+1)`，fixed design 为 `p(2e+1)`。原文 `\boxed{p(e+1)+e}` [PR #1404][p1404]
- **PROVED · `SELF_CHECK`**。在所定义的 divisor-head join 中，共享 rank certificate 要保留 quotient 信息。`k=9` control 包含 256 个 head signatures，nonunit control 使 residue-only rule 失败。原文 `rejects a residue-only quotient rule.` [PR #2227][p2227]
- **PROVED · `SELF_CHECK`**。奇 characteristic、unit `L` 及 `ψ(1)−1` 为 unit 的有限 characteristic-two coefficient algebra 下，Kloosterman compact direct image 有 degree-one、rank-two finite-cover model，与 base change 和 coefficient change 相容。原文 `Rf_!\mathcal L_\psi(x+L/x)\simeq h_*\mathcal L_\psi(2z)[-1].` [PR #2686][p2686]
- **PROVED · `SELF_CHECK`**。指定 rank-32 pure self-dual controls 的七个初始 traces 完全相同，operator 模 `2^39`、traces 模 `2^82` 也相同，但 signed characteristic-zero evaluation 可分别为 `0`、`a^4/q^2`。原文 `For either prescribed sign the control values are \(0\) and \(a^4/q^2\).` [PR #2695][p2695]
- **PROVED · `SELF_CHECK`**。整数 `c≥2`、monic `P∈Z[X]`、`d≥1` 且 `P(c)>0` 时，最小 top-digit alphabet 宽度为 `ceil(P(c)/c^(d−1))`，选择该宽度的 carry rule 终止。原文 `The minimal top-digit width is \(\lceil P(c)/c^{d-1}\rceil\)` [PR #2730][p2730]
- **PROVED · `SELF_CHECK`**。在指定 synthetic ternary scales、midpoint expansion 和 Fourier 系数门槛下，对 recentered modes 的 inverse occupancy 取 second moment 可以处理增长的 multiplicities。集中 fibre 给 positive completion majorant 的 sharpness control。原文 `This bound retains the exact inverse occupancy at each recentered mode before averaging.` [PR #2734][p2734]
- **PROVED · `SELF_CHECK`**。在 toy ternary model 的 literal slab 与 order-`q` selector direction 下，4 个 Smith profiles 给出精确 directional norm；同 ordinary profile 的 rank-two matrices 可给不同 budget。原文 `It gives an arithmetic test using four small Smith profiles.` [PR #2745][p2745]

## 4. 否定结果与障碍

- Nonunit dividend 可破坏 residue-only quotient share；有限 trace 与 modular-depth agreement 可丢失 signed characteristic-zero information。两个障碍各自属于其明确构造的模型。[PR #2227][p2227] [PR #2695][p2695]
- Moving grids 有 collapsing chirp；相关 masks 的 coupled control 可破坏仅用 ambient `L²` 的 positive-completion estimate；即使 ordinary Smith profiles 相同，换 slab 与 selector direction 的相对位置也能改变 budget。[PR #2722][p2722] [PR #2740][p2740] [PR #2745][p2745]
- 指定 quartic cyclotomic radix 的 forced-divisor carry 可在 radix 2 循环。正 monic 情形的 tuned width 和终止 theorem 保留另一种可行规则。[PR #2726][p2726] [PR #2730][p2730]

## 5. Frontier

按专题保留终点。Polynomial 线有 unequal radii 的 full Smith law、nested noiseless grids、ternary minimax 和适用不同参数的 one-error、multiple-error optima。Equal-radius spill、ternary fixed designs 和 parametric fixed designs 留作它们的分范围对照。[PR #1383][p1383] [PR #1389][p1389] [PR #1391][p1391] [PR #1394][p1394] [PR #1397][p1397] [PR #1399][p1399] [PR #1401][p1401] [PR #1404][p1404]

其余分支的末端是 quotient-aware rank certificate、finite-cover / finite-information 对照、general radix width，以及 moving-grid → correlated mask → directional Smith 这条链。[PR #2227][p2227] [PR #2686][p2686] [PR #2695][p2695] [PR #2730][p2730] [PR #2722][p2722] [PR #2740][p2740] [PR #2745][p2745]

Ledger frontier 共 **18** 项。下列编号仅用于复核集合成员，逐项证据核对限于本页链接的 PR。[冻结 ledger][ledger]

```text
#1379 #1383 #1389 #1391 #1394 #1397 #1399 #1401 #1404 #2227 #2686 #2695 #2722 #2726 #2730 #2734
#2740 #2745
```

## 6. 与核心障碍的关系

- **LP / joint-nonregular primes**。直接联系 **none**。这里的 valuation、Smith data 和 finite trace controls 均按各自定义的模型解释。[PR #1389][p1389] [PR #2695][p2695] [PR #2745][p2745]
- **(N) / Proposition H**。直接联系 **none**。Directional incidence 与 finite-information 障碍的证据范围是所定义的 synthetic 或 standalone tasks。[PR #2695][p2695] [PR #2740][p2740] [PR #2745][p2745]
- **Pointwise every-n**。直接联系 **none**。Query optima 的对象是 restricted polynomial function，divisor-join 的 native `D=1` 应用仍待检查。[PR #1391][p1391] [PR #1404][p1404] [PR #2227][p2227]

## 7. 路线状态

**`UNCLEAR`**。5 个 `route_proposal` 对应分开的定理、有限检验和反例。最新的 correlated-mask / Smith 链仍只给 synthetic 指标，未形成共同的 native 目标。[PR #1404][p1404] [PR #2686][p2686] [PR #2730][p2730] [PR #2745][p2745]

## 8. 建议处置

- **Spine**。当前 ledger 全为 `SUPPORTING`，建议本组暂不升格。
- **保留**。按专题保存 exact optima、finite-cover theorem、nonunit/trace 反例、carry width 和 directional arithmetic，并保留参数与适用域。[PR #1389][p1389] [PR #1401][p1401] [PR #1404][p1404] [PR #2227][p2227] [PR #2686][p2686] [PR #2695][p2695] [PR #2730][p2730] [PR #2745][p2745]
- **归档候选**。把早期 scope 较小的 degree/radii cases 及 fixed-design controls 放入各专题历史，供检索和复核。[PR #1379][p1379] [PR #1383][p1383] [PR #1394][p1394] [PR #1397][p1397]

## Ledger disagreements

此次引用的行未发现需另列的分类分歧。

[ledger]: https://github.com/Samsen879/a303656/blob/0d2986aa7aeba37d9f40a87f31aae860998838cc/analysis/consolidation/K03c/ledger.jsonl
[p1379]: https://github.com/Samsen879/a303656/blob/c6d2c564f14d58ae19b109a04fb15f93bb6a1550/analysis/mixed-taylor-exact-query-count/README.md#L3
[p1383]: https://github.com/Samsen879/a303656/blob/c78ac1e64f6d591bf868a400e374f4ff7e4ea326/analysis/mixed-taylor-first-spill/README.md#L3
[p1389]: https://github.com/Samsen879/a303656/blob/8fd5c5a6c2430825fec7b4030aa6e7c0b1c13dd1/analysis/mixed-taylor-two-denominator-layer/README.md#L9
[p1391]: https://github.com/Samsen879/a303656/blob/33e0d2bc2cc35357dfa8f37461deea93e9f42118/analysis/mixed-taylor-optimal-literal-grid/README.md#L7
[p1394]: https://github.com/Samsen879/a303656/blob/03804da3bf5159c2c4b9219570bb1ee2f5778e4c/analysis/mixed-taylor-exact-error-robustness/README.md#L3
[p1397]: https://github.com/Samsen879/a303656/blob/e806edd5d54202cef3f9ac94820931367f387ebb/analysis/mixed-taylor-parametric-error-design/README.md#L3
[p1399]: https://github.com/Samsen879/a303656/blob/26de8ef410edab869f8543d1f50763d56fabfea9/analysis/mixed-taylor-adaptive-single-error/README.md#L7
[p1401]: https://github.com/Samsen879/a303656/blob/260eb41e2bbe2b7db1af14d35d1f504f41ddc642/analysis/mixed-taylor-p3-adaptive-minimax/README.md#L29
[p1404]: https://github.com/Samsen879/a303656/blob/07ca03932c40585275947874b715fd36d48b95e3/analysis/mixed-taylor-adaptive-multiple-errors/README.md#L5
[p2227]: https://github.com/Samsen879/a303656/blob/988af538a68bff5c46fb308cc74f4db44a0d1b94/analysis/exact-rank-runs-across-divisor-head-signatures/README.md#L81
[p2686]: https://github.com/Samsen879/a303656/blob/b63c11b74162fe37b9b44a03c37765593b0cbf60/analysis/kloosterman-mod2-canonical-finite-cover/PROOF.md#L5
[p2695]: https://github.com/Samsen879/a303656/blob/0a0549338c2c7e15fdb1d097a7a49e1f123e4855/analysis/finite-modular-trace-signed-information-obstruction/PROOF.md#L17
[p2722]: https://github.com/Samsen879/a303656/blob/f1bcbc8b2eb523f72c39a3423edbf657a8a8b925/analysis/ternary-hard-selector-moving-grid/README.md#L3
[p2726]: https://github.com/Samsen879/a303656/blob/9b7e040bb0a2e7819c7cb2cbe64c4f9fe9a04463/analysis/synthetic-cyclotomic-radix-carries/README.md#L3
[p2730]: https://github.com/Samsen879/a303656/blob/1553e371132fed0f0ec54d1e15bd6cd617234abc/analysis/general-minimum-width-synthetic-carries/README.md#L3
[p2734]: https://github.com/Samsen879/a303656/blob/66994da0c93c30e53ff65535cc7d185bbdd45473/analysis/ternary-selector-incidence-second-moment/INCIDENCE-MOMENT.md#L60
[p2740]: https://github.com/Samsen879/a303656/blob/30122b03707d824ee9a41b8926d348b17ac45a21/analysis/ternary-correlated-mask-directional-norm/CORRELATED-MASK.md#L8
[p2745]: https://github.com/Samsen879/a303656/blob/6b360cb72da5a04a5e4e06d840d291421eae957c/analysis/ternary-smith-directional-certificate/SMITH-BUDGET.md#L3
