# NATIVE_MISC · 固定标签、原生相位与 ordinary height

## 1. 路线

这条路线在原始底数 3、5 的标签层工作，固定素数对或指数相位，研究 residual 的 inert-prime valuation 与可表示性。[PR #58][p58] [PR #109][p109]

对共享 order 的局部约束，forest 可以用 edge message 精确拼接，固定中心的 odd-depth 条件也能构造任意大的删除极小不相容 star。[PR #70][p70] [PR #74][p74]

`D=1` 工作把 ordinary height 与 2-adic、3-adic heads 放进同一筛选，并对具体 stock 做 exact phase-address join。[PR #2093][p2093] [PR #2120][p2120] [PR #2147][p2147]

普通 witness 和 marked-floor 工作各有独立边界。前者得到 witness count 的最大阶，后者给出指定二项式尾界方法的项数门槛。[PR #2710][p2710] [PR #3478][p3478]

## 2. 时间线与计数

共 **294** 个 PR。首号 [PR #58][p58]（`2026-11-27T14:27:32Z`），末号 [PR #3478][p3478]（`2026-12-03T10:11:40Z`）。时间按 ledger 的 UTC `created_at`。

| Ledger 字段 | 枚举与计数 |
| --- | --- |
| `status` | `SUPPORTING` 294 |
| `claim_type` | `CONDITIONAL` 12，`FINITE` 66，`PROVED` 216 |
| `polarity` | `NEGATIVE` 128，`NEUTRAL` 10，`POSITIVE` 156 |
| `verification` | `INDEPENDENT_REPLAY` 1，`NONE` 1，`SELF_CHECK` 292 |

表中未列出的枚举计数为 0。[冻结 ledger][ledger]

## 3. 代表性结果

- **PROVED · `SELF_CHECK`**。固定一对 primes 的短混合相位图给出平均 obstruction weight 上界 `Oε(R^(35/16+ε))`。逐点版本只针对 `λp ≤ R^(7/48)` 的短关系 primes。原文 `\frac1X\sum_n W_n\ll_\epsilon R^{35/16+\epsilon}.` [PR #58][p58]
- **PROVED · `SELF_CHECK`**。中心固定粗 lift digit，叶端保持 valuation 1，中心允许指定奇 valuation，可构造任意大小的删除极小不相容 star。四行的 control 枚举了 1,001 个 diagonal assignments。原文 `This gives deletion-minimal inconsistent stars of arbitrary size` [PR #74][p74]
- **FINITE · `SELF_CHECK`**。固定 570 行相位的四个实际 targets 同享 7,410 个 exact inert-prime valuations，真正最小 rank 分别为 `7, 14, 19, ∞`。原 target 的 unrestricted minimum 仍在 `7, 14, 19` 中。原文 `The four-outcome comparison holds on the exact #109 phase.` [PR #116][p116]
- **PROVED · `SELF_CHECK`**。在 full mixed-cofactor weight 下，以 subgroup additive energy 获得带对数因子的 global marked packing 指数 `13/23` 和 tail 指数 `10/13`。新的有效 onset 仍空缺。原文 `with the **full mixed-cofactor weight**.` [PR #2101][p2101]
- **FINITE · `INDEPENDENT_REPLAY`（ledger 指向 #2140）**。对 27-piece refined stock 中固定的 14 个 opposite-boundary minus parts，join 遍历 52 个 reciprocal phase classes 与 276 个 CRT targets，未出现第七行。#2140 的固定来源记载了同域复现。原文 `The join tested 276 CRT targets and found zero matches` [PR #2120][p2120] [PR #2140][p2140]
- **FINITE · `SELF_CHECK`**。把 `18445783` 拆成 `613·30091`，对 218,752 个指定 true minus bodies 与完整 plus29 words 做 phase join、ordinary height 与必要 residue 筛选，排除第七行。原文 `gives 218,752 new true minus bodies, and the entire new family is excluded against complete plus29.` [PR #2147][p2147]
- **PROVED · `SELF_CHECK`**。对整数 `1 ≤ L ≤ U`，若 `U−L ≥ 7L/8`，由 `3^c+5^d` 形成的非负 residual 并集恰含 `0,…,U−2`，常数 `7/8` sharp。该结论给固定 block 的 common-modulus 压缩，逐 target 的可表示性另待证明。原文 `The coverage constant is sharp in general.` [PR #2209][p2209]
- **PROVED · `SELF_CHECK`**。按 `0≤u≤v`、`c,d≥0` 计 literal quadruples，`log(max(1,a(N)))·log log N/log N` 的 limsup 为 `log 2`。以 `28` 加前 `r` 个 `1 mod 4` primes 的乘积构造下界，两种 shift-28 labels 共贡献 `2^r`。原文 `The two distinct ordered labels` [PR #2710][p2710]
- **PROVED · `SELF_CHECK`**。六个 marks 可做两变量同余 transfer。在给定普通高度与 slope band `T/2 ≤ s² ≤ 2T` 下，signed factors 的绝对值均超过 `10^100`，故固定因子 `45086` 不可用。原文 `10^100 at the literal exponents. In particular p=45086 is excluded` [PR #3322][p3322]
- **PROVED · `SELF_CHECK`**。在原 marked-floor 常数下，逐项保留的 consecutive binomial prefix 首次把 raw tail 压到一个单位以下、也首次低于任一 CRT period，需 `14498595864249038` 项。该方法的界限与 mod-103 原生 floor digits 的判定各有自己的范围。原文 `J=floor(A/(2U))=14498595864249038,` [PR #3478][p3478]

## 4. 否定结果与障碍

- 每条 edge 各自可行仍可能全局不相容。实际 valuation-one panel 可实现任意有限 simple graph，显式 separator tuple 列举无统一宽度界。固定中心的 odd-depth star 也无统一删除极小大小界。[PR #70][p70] [PR #73][p73] [PR #74][p74]
- 固定相位的有限 valuation tables 可以漏掉 rank 差异。另有两个 literal targets 保持指定的有限 signatures，却各有私有 odd-inert 障碍。原生 `k=0` 仍待定。[PR #116][p116] [PR #1499][p1499]
- `D=1` 的物理 phase address 可隔开 single-piece moves；同时改变两块可跨过 frozen-coordinate boundary，但已查的十个 anchors 的 crossings 均未击中两条 large rows 的任一 base residue。exchange-release 与 split-plus29 两个有限域各保留自己的结论。[PR #2117][p2117] [PR #2133][p2133] [PR #2140][p2140] [PR #2147][p2147]
- 在固定纵向族中，每个非零 shift 都超出精确 cap `n≤2H`。最新 marked-floor audit 还以 parity 读数排除了指定 support transfer，原生 quotient digits 保持未决。[PR #3331][p3331] [PR #3478][p3478]

## 5. Frontier

按创建顺序，末段先是 `5^m+2` 的 witness partition 与 maximal-order theorem，随后是具体因子、vertical height 和 consecutive tail 的三条边界。`D=1` 分支以原 stock 的 separate replay 和指定 split-plus29 exclusion 作为可引用的有限终点。[PR #2702][p2702] [PR #2710][p2710] [PR #3322][p3322] [PR #3331][p3331] [PR #3478][p3478] [PR #2120][p2120] [PR #2147][p2147]

Ledger frontier 共 **294** 项。下列编号仅用于复核集合成员，逐项证据核对限于本页链接的 PR。[冻结 ledger][ledger]

```text
#58 #63 #64 #66 #68 #70 #73 #74 #80 #85 #90 #92 #100 #109 #116 #118
#123 #125 #127 #129 #130 #135 #137 #138 #139 #143 #144 #145 #146 #148 #149 #151
#152 #153 #154 #155 #156 #157 #161 #162 #167 #169 #171 #172 #180 #182 #183 #186
#190 #192 #194 #201 #221 #228 #230 #250 #252 #255 #258 #260 #263 #266 #268 #271
#331 #354 #356 #361 #364 #368 #371 #378 #383 #388 #392 #398 #404 #411 #416 #421
#460 #473 #478 #494 #503 #513 #518 #520 #523 #527 #530 #538 #543 #546 #550 #554
#558 #560 #571 #576 #580 #583 #588 #592 #594 #597 #600 #603 #606 #609 #614 #618
#622 #626 #630 #633 #637 #641 #643 #646 #650 #654 #657 #662 #664 #667 #670 #675
#677 #679 #681 #682 #684 #688 #692 #781 #783 #788 #793 #796 #798 #804 #809 #811
#816 #818 #821 #824 #827 #837 #842 #847 #852 #857 #862 #863 #865 #868 #871 #873
#877 #883 #886 #888 #897 #900 #902 #904 #905 #907 #912 #914 #915 #917 #918 #920
#921 #923 #924 #926 #927 #929 #931 #932 #935 #936 #939 #940 #942 #943 #945 #946
#948 #950 #952 #955 #956 #958 #961 #964 #965 #968 #975 #977 #978 #981 #983 #985
#988 #989 #991 #992 #995 #999 #1007 #1011 #1013 #1016 #1020 #1024 #1026 #1028 #1032 #1046
#1055 #1066 #1160 #1204 #1207 #1214 #1220 #1230 #1234 #1235 #1240 #1241 #1242 #1245 #1287 #1291
#1294 #1295 #1298 #1300 #1303 #1311 #1317 #1320 #1326 #1333 #1346 #1350 #1353 #1357 #1362 #1365
#1369 #1373 #1377 #1380 #1384 #1386 #1390 #1420 #1451 #1456 #1470 #1473 #1478 #1480 #1487 #1497
#1499 #1502 #1743 #2005 #2093 #2101 #2103 #2107 #2112 #2117 #2120 #2127 #2133 #2140 #2147 #2205
#2209 #2702 #2710 #3322 #3331 #3478
```

## 6. 与核心障碍的关系

- **LP / joint-nonregular primes**。固定相位的 odd-inert controls 与局部相关性有用。对全局 LP 或 joint-nonregular prime 总数的结论为 **none**。[PR #63][p63] [PR #116][p116]
- **(N) / Proposition H**。固定 target 的 CRT cover 和 residual 压缩提供有限算例。对全局 (N) 或 Proposition H 的直接推进为 **none**。[PR #2205][p2205] [PR #2209][p2209]
- **Pointwise every-n**。指定族上的 witness partition、最大阶和固定 stock 的失败机制提供局部证据。全体整数的覆盖或反例为 **none**。[PR #2702][p2702] [PR #2710][p2710] [PR #2147][p2147]

## 7. 路线状态

**`ACTIVE`**。仍有明确的分支问题，包括 unrestricted `D=1` seventh、原 marked-floor digits，以及固定相位的实际最小 rank。最新的排除均有具体作用域。[PR #2140][p2140] [PR #3478][p3478] [PR #116][p116]

## 8. 建议处置

- **Spine**。当前 ledger 全为 `SUPPORTING`，建议本组暂不升格。
- **保留**。保留固定对的平均界、局部 compatibility barriers、两份 `D=1` 互补有限证书、精确 CRT/height 工具以及 maximal-order theorem 和最新 marked-floor 边界。[PR #58][p58] [PR #74][p74] [PR #116][p116] [PR #2120][p2120] [PR #2140][p2140] [PR #2147][p2147] [PR #2209][p2209] [PR #2710][p2710] [PR #3478][p3478]
- **归档候选**。把原 570-row probe 与较早固定 charts 放入可追溯的控制记录，保留 domain 与依赖关系。[PR #109][p109] [PR #2093][p2093]

## Ledger disagreements

#2120 的 `notes` 说未识别另一 PR，但 `verification_refs` 已指向 #2140。#2140 的只读文档明确报告按原域复现了 52 classes、276 targets 和零命中。本摘要沿用 `INDEPENDENT_REPLAY`，并将它归给文档记录的历史 replay。[PR #2120][p2120] [PR #2140][p2140]

[ledger]: https://github.com/Samsen879/a303656/blob/0d2986aa7aeba37d9f40a87f31aae860998838cc/analysis/consolidation/K03c/ledger.jsonl
[p58]: https://github.com/Samsen879/a303656/blob/12048ee05ad6e7fba48ff0a0d55f0cf62e6cb1b4/analysis/mixed_phase_lattice_fixed_pair.md#L9
[p63]: https://github.com/Samsen879/a303656/blob/fe66e45caedb48effa1714b9cd1f335a801331a6/analysis/balanced_long_step_local_obstruction_moments.md#L3
[p70]: https://github.com/Samsen879/a303656/blob/9ed27aabd22fd82427e81fa6188030b88b138d43/analysis/exact_shared_order_forest_joins.md#L3
[p73]: https://github.com/Samsen879/a303656/blob/f67aba719445d9dc6c3f3e5d0ea1bb73e0a4b4a7/analysis/native_shared_order_graph_realization.md#L3
[p74]: https://github.com/Samsen879/a303656/blob/bc5dd3b8f8c4d2eed656cd393fa21abdb020bc0a/analysis/pinned_odd_valuation_or_star.md#L3
[p109]: https://github.com/Samsen879/a303656/blob/3c828ef9fca34d86927ce33e5f3f5c1c2e818a0e/analysis/native_phase_570_norm_certificates.md#L21
[p116]: https://github.com/Samsen879/a303656/blob/2a735b0b60fe646d38804b2f39325062526729fc/analysis/finite_phase_four_outcomes.md#L3
[p1499]: https://github.com/Samsen879/a303656/blob/e2f74688a024cd854a9a3ba03504a81f5fac4dd1/analysis/a303656-native-finite-panel-composite-private-counterexample/README.md#L3
[p2093]: https://github.com/Samsen879/a303656/blob/e2db172d9be1223409ba1083d768673cbd05ff68/analysis/d1-two-axis-exact-phase-elimination-and-replay/README.md#L3
[p2101]: https://github.com/Samsen879/a303656/blob/ca5e60b76f10632500aa6cf89e9c8b69fc53f198/analysis/two-base-subgroup-energy-improved-marked-tail-exponent/README.md#L13
[p2117]: https://github.com/Samsen879/a303656/blob/b010a18152dde1a42a6ba851ad88b8e1813fd81e/analysis/native-d1-additive-phase-component/README.md#L41
[p2120]: https://github.com/Samsen879/a303656/blob/a4ac76e8bccdf226b78c83d22e106c501456e6ea/analysis/native-d1-exact-phase-address-join/README.md#L1
[p2133]: https://github.com/Samsen879/a303656/blob/8e0c99e8b5bcf62d0c922a5d9c7a8a83c647755a/analysis/native-d1-frozen-two-coordinate-crossings/README.md#L1
[p2140]: https://github.com/Samsen879/a303656/blob/2206accb921cc9d2c5837d41067647b67ab94ecf/analysis/native-D1-exchange-release-plus29-UNSAT/README.md#L13
[p2147]: https://github.com/Samsen879/a303656/blob/a9da63bf5a176246198c1b692eca5ed5989df4e9/analysis/native-D1-split-18445783-plus29-exclusion/README.md#L1
[p2205]: https://github.com/Samsen879/a303656/blob/4de6d9c9185ea9e430239ba88076cf6a8b1c5303/analysis/minimal-native-crt-cover-for-finite-targets/README.md#L1
[p2209]: https://github.com/Samsen879/a303656/blob/867c53b731ff3c110354d216f9549853fa4c4684/analysis/native-sharp-residual-interval-common-modulus/README.md#L3
[p2702]: https://github.com/Samsen879/a303656/blob/a89c0e6c51d8a1f5b9368934bcd26edfbaf7ce18/analysis/ordinary-5m-plus-2-witness-partition/PROOF.md#L3
[p2710]: https://github.com/Samsen879/a303656/blob/1f7965b81a53d467d4b0ba72e9b7024e4fd08fed/analysis/ordinary-witness-maximal-order/PROOF.md#L17
[p3322]: https://github.com/Samsen879/a303656/blob/d2ba113de94a93e47612f6c76a67b1ae489bb4d2/analysis/wave468-historical-774-marked-factor-audit/A303656_Wave468.txt#L31
[p3331]: https://github.com/Samsen879/a303656/blob/0277a767175d64f580d264c9d89fb90c4bd3d74d/analysis/wave470-historical-765-height-and-crt/A303656_Wave470.txt#L80
[p3478]: https://github.com/Samsen879/a303656/blob/d6535b1d8dd8e2f2537b350384e8d67a7e288fb1/analysis/index-marked-factored-floor-threshold/AUDIT.md#L29
