# LEAN · Lean 4 形式化与有限证书

## 1. 路线

这条路线从 original `D=1` 的固定 incidence kernel 开始，逐步把 literal 整数、七个 remainders 和 Gaussian witness 接入 Lean 4；`D=13` 与 H91 的工作把符号 reduction 和固定数据检查精确分开。[PR #2239][p2239] [PR #2254][p2254] [PR #2265][p2265] [PR #2271][p2271] [PR #2397][p2397] [PR #2632][p2632]

Pell 分支给出严格 split labels 的穷尽分类、同一 refined progression 的 odd-inert exclusions，以及 full-matrix return order。[PR #3599][p3599] [PR #3622][p3622] [PR #3678][p3678]

后期把这些结论接入逐目标的 original finite menu，并另行验证 native matrix digits 与 Lemma L4 的两个有限域界。[PR #3631][p3631] [PR #3715][p3715] [PR #3722][p3722]

## 2. 时间线与计数

共 **194** 个 PR。首号 [PR #2239][p2239]（`2026-12-01T14:38:24Z`），末号 [PR #3722][p3722]（`2026-12-04T16:41:33Z`）。时间按 ledger 的 UTC `created_at`。

| Ledger 字段 | 枚举与计数 |
| --- | --- |
| `status` | `SPINE_CANDIDATE` 3，`SUPPORTING` 191 |
| `claim_type` | `CONDITIONAL` 40，`FINITE` 36，`PROVED` 118 |
| `polarity` | `NEGATIVE` 7，`NEUTRAL` 74，`POSITIVE` 113 |
| `verification` | `SELF_CHECK` 194 |

表中未列出的枚举计数为 0。[冻结 ledger][ledger]

## 3. 代表性结果

- **PROVED · `SELF_CHECK`**。对指定 original `D=1` target，Lean bundle 证明两个 Gaussian representations、ordinary height、两个 physical heads、49 个 exact marked valuations 和 42 个 inert-panel nondivisibilities。原文 `all 49 exact marked valuations, and all 42 inert-panel nondivisibilities` [PR #2265][p2265]
- **PROVED · `SELF_CHECK`**。在规定的 original `D=13` orientation 与 unit 条件下，Gaussian trace 的 `13^k` 同余等价于参数的 `13^(k+1)` 同余。Lean 检查符号恒等式与 lift，published anchor 是分开的 Python control。原文 `13^k\mid U-U_0\quad\Longleftrightarrow\quad13^{k+1}\mid s-s_0.` [PR #2271][p2271]
- **FINITE · `SELF_CHECK`**。在两个 fixed original `D=13` stock diagrams 的每一个，rectangle / diagonal 证书排除 511,257,320 个候选地址，各确认一个实际七行点。Lean kernel lemmas 和外部 stock arithmetic 各有独立证据。原文 `511257320 candidate exponent addresses in each` [PR #2397][p2397]
- **PROVED · `SELF_CHECK`**。在 H91 moving-offset 问题，对任意整数 `a,b` 且 `d=a²−250b²≠0`，所列 rational-offset equation 有解当且仅当 `V` 是两个整数平方之和。原文 `The statement includes the original d>0 case.` [PR #2632][p2632]
- **PROVED · `SELF_CHECK` · `SPINE_CANDIDATE`**。原有 `s=3^a+5^b` 且 `s>32` 时，`r²=15(s−4)(s−32)` 只在 `(a,b)=(2,2),(3,2),(6,2)` 成立，shifts 为 `34,52,754`，根为 `±30,±120,±2850`。原文 `The strict s>32 premise is explicit in all three.` [PR #3599][p3599]
- **PROVED · `SELF_CHECK` · `SPINE_CANDIDATE`**。给定 positive stride 与两列 full-return data，同一次 refinement 使 `34,52,754` 的正 residuals 带 exact odd inert depths；mod-30 archived origin `347536890`、stride `89256597474000` 保留 `2,6,10` 的旧 witnesses。原文 `the residuals for shifts 34, 52 and 754 are positive and admit no two integer squares.` [PR #3622][p3622]
- **PROVED · `SELF_CHECK`**。对每个自然数 `n` 给出等价于原始可表示性的 terminating Boolean check；六种 archived exclusions 的 pruning 只作用于固定 mod-30 progression，且保留两个 shift-28 labels。原文 `proves its equivalence, at each n, with the original representation.` [PR #3631][p3631]
- **PROVED · `SELF_CHECK` · `SPINE_CANDIDATE`**。对于 original Pell modulus `y_m`、`m≥2`，full matrix returns 恰发生在 `2m` 的倍数。固定应用核对 exact order `23782` 与 native index `529409247004`。原文 `modulo y_m occur exactly at multiples of 2m.` [PR #3678][p3678]
- **PROVED · `SELF_CHECK`**。当底数 `p` 为奇数且 matrix readout 的首位与 `p` 互素，得到 exact lift depths；quadratic quotient 另需 unit derivative 与初值整除条件。native prime `59` 的两个相位 `j=8+58t`、`20+58t` 上，Lean 给 shift-6 quotient isometry；ordinary trace 的首位为零。原文 `of the same return has first digit zero.` [PR #3715][p3715]
- **PROVED · `SELF_CHECK`**。`M` 为 odd prime、`M∣p−1` 时，对 `z≠0` 的两个 `μ_M` cosets 的有序解数至多 `M−1`；不同 cosets 时至多 `(M−1)/2`。同陪集 sharper bound 与 `z=0` 各在此包的范围之外。原文 `N(z) ≤ (M − 1) / 2` [PR #3722][p3722]

## 4. 否定结果与障碍

- Exact odd inert valuations 可排除 H91 rational norm；native `223/727` 的两个固定 rows 分别把 joint count 推到独立模型的 7 倍与 0，后者的两项 marginals 仍为正。[PR #2627][p2627] [PR #2701][p2701]
- `D=13` 的 backward refinement 保存 successor-block sets。相同 observable words 可以对应不同 successor blocks，故只用 trace 的合并规则会丢失指定结构。[PR #3413][p3413]
- Pinned exact-order CRT 的 `j≡3 mod 53` 阻断 shift-6 zero；更高 order `12428929637022` 在给定 cyclic chart 中又有独立 exterior 阻碍。两个结果各有其锁定条件。[PR #3688][p3688] [PR #3697][p3697]

## 5. Frontier

Pell 分支的三项 spine candidates 是严格 split classification、统一 odd-inert refinement 和 fundamental return order。固定 six shifts 的复核与按 numerical shift 分享证书进一步接入保留 exact labels 的 menu；prime-59 isometry 和 `L4` nonzero-target bounds 是末端 Lean 结果。[PR #3599][p3599] [PR #3622][p3622] [PR #3626][p3626] [PR #3631][p3631] [PR #3639][p3639] [PR #3678][p3678] [PR #3715][p3715] [PR #3722][p3722]

Ledger frontier 共 **194** 项。下列编号仅用于复核集合成员，逐项证据核对限于本页链接的 PR。[冻结 ledger][ledger]

```text
#2239 #2243 #2247 #2254 #2260 #2265 #2271 #2286 #2290 #2300 #2310 #2319 #2330 #2338 #2362 #2363
#2364 #2376 #2389 #2395 #2397 #2404 #2412 #2619 #2627 #2632 #2640 #2645 #2656 #2670 #2675 #2684
#2692 #2701 #2706 #2718 #2727 #2736 #2744 #2750 #2758 #2762 #2769 #2774 #2777 #2782 #2786 #2789
#2791 #2793 #2796 #2798 #2801 #2803 #2806 #2810 #2812 #2814 #2816 #2820 #2821 #2824 #2826 #2828
#2830 #2832 #2835 #2837 #2840 #2842 #2844 #2845 #2848 #2851 #2853 #2855 #2857 #2859 #2862 #2864
#2867 #2868 #2871 #2874 #2879 #2883 #2888 #2893 #2902 #2908 #2915 #2921 #2926 #2930 #2935 #2945
#2950 #2960 #2964 #2969 #2975 #2979 #2982 #2987 #2993 #2997 #3002 #3005 #3009 #3012 #3019 #3040
#3045 #3051 #3055 #3060 #3064 #3067 #3077 #3083 #3090 #3096 #3104 #3108 #3116 #3125 #3130 #3135
#3139 #3143 #3147 #3152 #3159 #3160 #3165 #3235 #3299 #3304 #3309 #3316 #3320 #3324 #3327 #3336
#3340 #3347 #3353 #3356 #3360 #3364 #3374 #3380 #3388 #3393 #3400 #3406 #3413 #3418 #3424 #3428
#3433 #3440 #3529 #3532 #3534 #3547 #3568 #3573 #3574 #3580 #3584 #3589 #3591 #3599 #3604 #3612
#3617 #3622 #3626 #3631 #3635 #3639 #3646 #3654 #3663 #3666 #3673 #3678 #3688 #3697 #3705 #3709
#3715 #3722
```

## 6. 与核心障碍的关系

- **LP / joint-nonregular primes**。形式化了若干本地 obstruction 和精确 lifting 规则。全局 LP 和 joint-nonregular prime 总数的结论为 **none**。[PR #2627][p2627] [PR #3622][p3622] [PR #3715][p3715]
- **(N) / Proposition H**。#3722 是 Lemma L4 的两条 nonzero-target 单 prime 输入。全局 covering 与 Proposition H 的直接推进为 **none**。[PR #3722][p3722]
- **Pointwise every-n**。#3631 证明逐个 `n` 的判定等价，#3639 在同值 shift 之间分享证书时保留 exact labels 与 coverage obligations；全体 `n` 可表示或存在反例的定论为 **none**。[PR #3631][p3631] [PR #3639][p3639]

## 7. 路线状态

**`ACTIVE`**。最后阶段仍产生原生相位 isometry 和 finite-field L4 kernel proof；菜单全覆盖与更广的 Pell trace / lock 仍有明确未完成的范围。[PR #3631][p3631] [PR #3697][p3697] [PR #3715][p3715] [PR #3722][p3722]

## 8. 建议处置

- **Spine**。建议采用 ledger 的 3 个 candidates 并连带保留各自所有 ledger `depends_on_prs`。#3599 的 strict scope、#3622 的 full-return premise、#3678 的 `m≥2` guard 应随正文进入整合。[PR #3599][p3599] [PR #3622][p3622] [PR #3678][p3678]
- **保留**。保存原单例证书、固定图排除、H91 rational criterion、original finite menu、共享 labels、prime-59 lifting 和 L4 单 prime 化证明。[PR #2265][p2265] [PR #2397][p2397] [PR #2632][p2632] [PR #3631][p3631] [PR #3639][p3639] [PR #3715][p3715] [PR #3722][p3722]
- **归档候选**。初始 incidence-only certificate 和固定 clock controls 保留为独立 replay 与 scope 记录，连同到后续 bundle 的链接。[PR #2239][p2239] [PR #2254][p2254] [PR #2701][p2701]

## Ledger disagreements

此次引用的行未发现需另列的分类分歧。`SELF_CHECK` 是原 ledger 中记录的验证层级，Lean kernel 和外部 fixture 的边界见上文。

冻结全账本验证器对三项 `SPINE_CANDIDATE` 给出 9 条 `SUPPORTING` dependency warnings。依赖编号由 ledger 读取。

- [PR #3599][p3599] 的 4 条为 `#3580`、`#3584`、`#3589`、`#3591`。[冻结 ledger][ledger]
- [PR #3622][p3622] 的 3 条为 `#3534`、`#3612`、`#3617`。[冻结 ledger][ledger]
- [PR #3678][p3678] 的 2 条为 `#3663`、`#3673`。[冻结 ledger][ledger]

[ledger]: https://github.com/Samsen879/a303656/blob/0d2986aa7aeba37d9f40a87f31aae860998838cc/analysis/consolidation/K03c/ledger.jsonl
[p2239]: https://github.com/Samsen879/a303656/blob/3730ec6858dbe8e7bb4e76ee00f41c6e0f3be616/analysis/analysis/native-d1-incidence-lean/README.md#L3
[p2254]: https://github.com/Samsen879/a303656/blob/b903914f5120be4b8b58143d221d12e69020d4ed/analysis/native-d1-literal-u-independence-lean/README.md#L3
[p2265]: https://github.com/Samsen879/a303656/blob/7b67c78d4a3b08cf8b1a46478410799dce9fa880/analysis/native-d1-original-certificate-bundle-lean/README.md#L3
[p2271]: https://github.com/Samsen879/a303656/blob/df79d5ce84903e20077ee32fe9f92de9cb771e84/analysis/o6-d13-symbolic-orientation-trace-lean/README.md#L9
[p2397]: https://github.com/Samsen879/a303656/blob/a402a63e528215cc661bcb6024770b53d1e20ca1/analysis/r6_d13_lean_composable_fixed_stock_ledger/README.md#L2
[p2627]: https://github.com/Samsen879/a303656/blob/f3fd00fff029b3b4785a31c2983141f63e13ba79/analysis/h91-lean-odd-valuation/README.md#L14
[p2632]: https://github.com/Samsen879/a303656/blob/a62d2ad5409f85180563ae8677077f6be5bfae42/analysis/h91-lean-two-integer-squares-iff/README.md#L16
[p2701]: https://github.com/Samsen879/a303656/blob/7c0023ee399db964af5106297381b18f9c378042/analysis/lean-native223727-dependent-clock-counts/README.md#L24
[p3413]: https://github.com/Samsen879/a303656/blob/2255b34c62186b92145d687510a11e4da1e12268/analysis/d13-backward-ledger-observation-refinement/README.md#L16
[p3599]: https://github.com/Samsen879/a303656/blob/f11183a12389ff8662b000f7310f55f533f279a4/analysis/lean-complete-split-label-classification/README.md#L12
[p3622]: https://github.com/Samsen879/a303656/blob/c8d3c85d4701985c003dc958411d345ad4f88966/analysis/lean-odd-inert-norm-exclusion/README.md#L13
[p3626]: https://github.com/Samsen879/a303656/blob/a81f762c03197af4e56dceff4648d7b0377cb65e/analysis/lean-literal-six-finite-split-list/README.md#L7
[p3631]: https://github.com/Samsen879/a303656/blob/e982c73fd2b6795592c032ac56d265cb161f2b14/analysis/lean-exact-original-finite-menu/README.md#L7
[p3639]: https://github.com/Samsen879/a303656/blob/6ba333ece229b74ad8fa835a24c40c83b92e9fba/analysis/lean-shared-shift-rejection-rehydration/README.md#L9
[p3678]: https://github.com/Samsen879/a303656/blob/7e56ff680539c5a088e8c1aba18a5912c332e295/analysis/lean-exact-native-pell-fundamental-order/README.md#L5
[p3688]: https://github.com/Samsen879/a303656/blob/4894f9fba20b8e35045a73f4725ecc2c964410bd/analysis/lean-exact-pell-lcm-3676-phase/README.md#L35
[p3697]: https://github.com/Samsen879/a303656/blob/d9b17eaaa0f6c77a181e0525943d491a60a071be/analysis/lean-factorization-free-locked-orbit-3682/README.md#L39
[p3715]: https://github.com/Samsen879/a303656/blob/a19ddc114776ecc8becceb574085e23f4b06fa2f/analysis/lean-pell-matrix-first-nonvanishing-digit/README.md#L46
[p3722]: https://github.com/Samsen879/a303656/blob/91708a29f7d3e3b53ec41498aa796ce13b238758/analysis/wave3/X6/README.md#L11
