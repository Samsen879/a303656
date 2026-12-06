# D13 路线摘要

## 1. 路线

D13 以 $z=3-2i$ 的原方向研究 $n=25+U^2$ 的成对 Gaussian 表示。早期工作在指定整数因子族中，用 CRT 对齐已有五条 marked rows，并检验能否增加第六条。随后在原 #1912 条件下，middle-plus 构造给出两个实际 $U$，各通过七条 marked rows 的精确检查。固定 $U$ 后，后续工作用 signed stock、素因子下界及 Gaussian descent 分析原始分支，后段又把短格行在两个原生 donor 间传递以排除新的 trace 区间。[#1672](https://github.com/Samsen879/a303656/blob/0ae2b7aa20f16a5553d89419b1a349e1357c0800/analysis/analysis/native-d13-flexible-left-sixth-row-boundary/README.md#L1) [#1912](https://github.com/Samsen879/a303656/blob/f324e758c198af5167200ffcc394164373fe034c/analysis/analysis/xi-71-block-exact-product-join/README.md#L31) [#2339](https://github.com/Samsen879/a303656/blob/541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24/analysis/r5-p6-original-d13-seven-two-middle-witnesses/README.md#L5) [#3230](https://github.com/Samsen879/a303656/blob/ed8eef6311fb0dd96d3756247f3ff97250f2c59c/analysis/d13-fixed-u-mixed-qp3-j9-composition/A303656_Wave450.txt#L5) [#3570](https://github.com/Samsen879/a303656/blob/10735c66c4be74b6ab104a4b3ae01f8bc9554864/analysis/d13-zero-gaussian-descent/README.md#L12) [#3716](https://github.com/Samsen879/a303656/blob/4f2451c1af5eb14d3dcaf900640230e5d074a302/analysis/d13-reciprocal-donor-transport/PROOF.md#L106)

## 2. 时间线与计数

按 `created_at`（UTC）排序，共 **387** 条。首条时间为 `2026-11-30T23:54:59Z`，末条为 `2026-12-04T15:14:05Z`。[#1672](https://github.com/Samsen879/a303656/blob/0ae2b7aa20f16a5553d89419b1a349e1357c0800/analysis/analysis/native-d13-flexible-left-sixth-row-boundary/README.md#L1) [#3716](https://github.com/Samsen879/a303656/blob/4f2451c1af5eb14d3dcaf900640230e5d074a302/analysis/d13-reciprocal-donor-transport/PROOF.md#L106)

| 字段 | 冻结 ledger 计数 |
| --- | --- |
| `status` | `SPINE_CANDIDATE` 5 · `SUPPORTING` 376 · `SUPERSEDED` 6 |
| `claim_type` | `PROVED` 103 · `CONDITIONAL` 32 · `FINITE` 252 |
| `polarity` | `POSITIVE` 342 · `NEGATIVE` 30 · `NEUTRAL` 15 |

## 3. 最强结果

下列验证级别沿用冻结 ledger。引文取自对应冻结 head。

- **`FINITE` · `INDEPENDENT_REPLAY`。** 在原 #1912 middle-plus 条件下构造两个正整数，低 32 位为 `1694572635` 与 `337744603`。每个见证保留两个表示、两个 heads、原 ordinary height，并通过 49 个 valuation cells 和 42 个 inert tests。独立报告复跑两份原见证；#2416 另记录修正其新搜索的 projected tally。引文 `all 49 exact valuation cells, and all 42 inert tests.`。[#2339](https://github.com/Samsen879/a303656/blob/541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24/analysis/r5-p6-original-d13-seven-two-middle-witnesses/README.md#L5) [#2416](https://github.com/Samsen879/a303656/blob/3d872c8ccc26a27eaa9ca9331e3cea6928c8318a/analysis/r6_d13_fixed_minus_rigidity_37_piece/README.md#L48) [#2427](https://github.com/Samsen879/a303656/blob/78ba867c630aaf195350048cc93fc48190aba863/analysis/d13-adaptive-exact-off-center-order-union/README.md#L14)
- **`FINITE` · `INDEPENDENT_REPLAY`。** 原 fixed-$U$ 的 $j=9$ low-$s$ 范围内，最后的 $(17,17)$ 与 $(1,1)$ 被排除，74 个 signed keys 全部封口。两组共 14,572 个 stock tests，$(1,1)$ 的模 239 门留下 52 个 unit classes。独立审计复查精确 stock 与 terminal 记录。引文 `74-key low-s signed scope of the fixed-U j=9 ledger.`。[#3153](https://github.com/Samsen879/a303656/blob/9a05d4e98b4994b7d2ff48e85abf04fabc7c8c43/analysis/d13_j9_final_two_signed_keys/README.md#L6) [#3156](https://github.com/Samsen879/a303656/blob/f322c99910898fdacf286f45d6f5dee57e2db255/analysis/wave432-d13-independent-terminal-ledger/AUDIT.md#L5)
- **`CONDITIONAL` · `SELF_CHECK`。** 对 tag `1694572635`，若见证进入原 positive-trace、negative-lower-root、high-$t$ mixed qp3 的 $j=9$ chart，使用原 exact-quotient 转换、signed tags、真实 stock 的 $\gcd(e,C)=1$ 及残余素因子下界 `296728550909`，则该 chart 无候选。证书核对 33 个 packets，组合 pure-stock 排除、74 个 low-$s$ keys 及 high-$s$ 的 12 个 sectors / 5,000 条 signed lanes。引文 `The pinned original exact integer chart has no candidate subject to its`。[#3230](https://github.com/Samsen879/a303656/blob/ed8eef6311fb0dd96d3756247f3ff97250f2c59c/analysis/d13-fixed-u-mixed-qp3-j9-composition/A303656_Wave450.txt#L5) [#3153](https://github.com/Samsen879/a303656/blob/9a05d4e98b4994b7d2ff48e85abf04fabc7c8c43/analysis/d13_j9_final_two_signed_keys/README.md#L6) [#3209](https://github.com/Samsen879/a303656/blob/9f12072d2b28dea0e8f67b0a7529bdfee2fa3d63/analysis/d13-high-s-one-prime-coverage/HIGH-S-COVERAGE.md#L4)
- **`FINITE` · `SELF_CHECK`。** 对真实 reduced owner-33 stock，三个精确乘积覆盖模 16,416 的 48,732,943 个合格地址，把素因子下界推到 `800000008705`。原 state-191 stock allocation 的较小因子上界为 `793274254744`，所以该 allocation 无所述因子对。引文 `800000008705. This integer claim needs no inherited lower floor.`。[#3285](https://github.com/Samsen879/a303656/blob/d92dd047874722ffc07c0d06e0152343e672473d/analysis/d13-complete-reduced-owner33-prime-floor/PROOF.md#L14)
- **`PROVED` · `SELF_CHECK`。** 固定原 146,417 位接收者 `1694572635` 及各自 stock/height/square 条件，在两条真 zero-phase slots 中，每条对其定义的正整数 norm $Y$ 至多给一组精确原轴。确定性 lift 给出充要检查，局部 oriented 排除用模 169，完整 zero-phase 问题仍开放。引文 `至多一组原整数轴。`。[#3570](https://github.com/Samsen879/a303656/blob/10735c66c4be74b6ab104a4b3ae01f8bc9554864/analysis/d13-zero-gaussian-descent/README.md#L12)

## 4. 负结果与障碍

- CRT 联接在所列三种 minus 分组与 76,364 个 plus 分配内，对两种指定第六行标签的浅层共同命中均为零。结论只覆盖这批分配，其精度加强也限于同一族。[#1672](https://github.com/Samsen879/a303656/blob/0ae2b7aa20f16a5553d89419b1a349e1357c0800/analysis/analysis/native-d13-flexible-left-sixth-row-boundary/README.md#L1)
- 原 $j=9$ chart 封口依赖 entry。独立的 literal-entry 审计重建两个原生 exact-square anchors，表明原 signs 与两条整数平方式不足以推出 high-$t$ 和 $H\mid d$。[#3230](https://github.com/Samsen879/a303656/blob/ed8eef6311fb0dd96d3756247f3ff97250f2c59c/analysis/d13-fixed-u-mixed-qp3-j9-composition/A303656_Wave450.txt#L5) [#3236](https://github.com/Samsen879/a303656/blob/fad8d9ae2b86c030055841e1abd0b5cdedb43775/analysis/d13-literal-chart-entry-audit/A303656_Wave451.txt#L97)
- 预算限制使 $j=10$ 的 sign-17 报告只新增 clips `[960,2336)`。该 PR 的 `[2336,16001)` 未覆盖，clip 2399 未检查，whole gcd 留空。这是当时那份 receipt 的边界。[#2865](https://github.com/Samsen879/a303656/blob/405eed9b9a6f1abdf8fb83efdae2128cdf5baa6e/analysis/d13-j10-sign17-prefix-2336-original-clips/README.md#L47)

## 5. Frontier

按冻结规则共有 **381** 条合格项。按 `created_at` 列最新四条，完整筛选命令见 [REPLAY.md](REPLAY.md)。

- 对固定接收者 `337744603`，用 phase-1307 F 与 phase-21323 G donor 保留 full stock depth，排除从 offset 136 起的新不相交区间。raw row images 的 determinant 障碍另有 33,890 位界。[#3716](https://github.com/Samsen879/a303656/blob/4f2451c1af5eb14d3dcaf900640230e5d074a302/analysis/d13-reciprocal-donor-transport/PROOF.md#L106)
- phase-1307 的短行对给 reduced-seed 族加权格门与 109 的 stock-depth veto。[#3710](https://github.com/Samsen879/a303656/blob/0802b1c499687b558290f8934c795e63dcb5a824/analysis/d13-intrinsic-donor-trace-family/PROOF.md#L9)
- 对指定 phase-1431 donor，两条完整 F-to-G trace bands 经 Euclidean lifts 排除，允许任意原 stock 变动。[#3706](https://github.com/Samsen879/a303656/blob/222a5f1cf08908bb05d7ef0f1088b6c9cc0cbed8/analysis/d13-paired-short-coefficient-trace-bands/PROOF.md#L3)
- 用 110,583 位 full-stock residue 与 height projection 生成 quartic，限制正 ratio 并排除所列 opposite-label same-trace fibre。[#3702](https://github.com/Samsen879/a303656/blob/5bef0d573cb7bcd48008a4fa94a4a43bbd087242/analysis/d13-whole-stock-trace-fibre-generator/PROOF.md#L3)

## 6. 核心障碍

- LP / joint-nonregular primes · none。
- (N) / Proposition H · none。
- Pointwise every-$n$ · 两个真实 $n$ 的见证与固定 $U$ 的排除提供原整数层的局部信息。原 every-$n$ 的统一量词仍缺。[#2339](https://github.com/Samsen879/a303656/blob/541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24/analysis/r5-p6-original-d13-seven-two-middle-witnesses/README.md#L5) [#3236](https://github.com/Samsen879/a303656/blob/fad8d9ae2b86c030055841e1abd0b5cdedb43775/analysis/d13-literal-chart-entry-audit/A303656_Wave451.txt#L97) [#3716](https://github.com/Samsen879/a303656/blob/4f2451c1af5eb14d3dcaf900640230e5d074a302/analysis/d13-reciprocal-donor-transport/PROOF.md#L106)

## 7. 路线状态

**ACTIVE。** 精确见证与指定子 chart 已有可重放证书。chart entry 仍是单独障碍，最新 donor 结果继续扩大已排除的局部范围。[#2339](https://github.com/Samsen879/a303656/blob/541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24/analysis/r5-p6-original-d13-seven-two-middle-witnesses/README.md#L5) [#3230](https://github.com/Samsen879/a303656/blob/ed8eef6311fb0dd96d3756247f3ff97250f2c59c/analysis/d13-fixed-u-mixed-qp3-j9-composition/A303656_Wave450.txt#L5) [#3236](https://github.com/Samsen879/a303656/blob/fad8d9ae2b86c030055841e1abd0b5cdedb43775/analysis/d13-literal-chart-entry-audit/A303656_Wave451.txt#L97) [#3716](https://github.com/Samsen879/a303656/blob/4f2451c1af5eb14d3dcaf900640230e5d074a302/analysis/d13-reciprocal-donor-transport/PROOF.md#L106)

## 8. 建议处置

- **Spine 候选** · 保存实际七行见证、$j=9$ 条件组合、owner-33 完整 stock floor 和 zero-phase descent。将 low-$s$ 证书及报道的独立审计与组合一同审阅。[#2339](https://github.com/Samsen879/a303656/blob/541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24/analysis/r5-p6-original-d13-seven-two-middle-witnesses/README.md#L5) [#3153](https://github.com/Samsen879/a303656/blob/9a05d4e98b4994b7d2ff48e85abf04fabc7c8c43/analysis/d13_j9_final_two_signed_keys/README.md#L6) [#3230](https://github.com/Samsen879/a303656/blob/ed8eef6311fb0dd96d3756247f3ff97250f2c59c/analysis/d13-fixed-u-mixed-qp3-j9-composition/A303656_Wave450.txt#L5) [#3285](https://github.com/Samsen879/a303656/blob/d92dd047874722ffc07c0d06e0152343e672473d/analysis/d13-complete-reduced-owner33-prime-floor/PROOF.md#L14) [#3570](https://github.com/Samsen879/a303656/blob/10735c66c4be74b6ab104a4b3ae01f8bc9554864/analysis/d13-zero-gaussian-descent/README.md#L12)
- **保留记录** · chart-entry 反控、最新 donor bands 及 sign-17 的部分覆盖。[#3236](https://github.com/Samsen879/a303656/blob/fad8d9ae2b86c030055841e1abd0b5cdedb43775/analysis/d13-literal-chart-entry-audit/A303656_Wave451.txt#L97) [#3706](https://github.com/Samsen879/a303656/blob/222a5f1cf08908bb05d7ef0f1088b6c9cc0cbed8/analysis/d13-paired-short-coefficient-trace-bands/PROOF.md#L3) [#3710](https://github.com/Samsen879/a303656/blob/0802b1c499687b558290f8934c795e63dcb5a824/analysis/d13-intrinsic-donor-trace-family/PROOF.md#L9) [#3716](https://github.com/Samsen879/a303656/blob/4f2451c1af5eb14d3dcaf900640230e5d074a302/analysis/d13-reciprocal-donor-transport/PROOF.md#L106) [#2865](https://github.com/Samsen879/a303656/blob/405eed9b9a6f1abdf8fb83efdae2128cdf5baa6e/analysis/d13-j10-sign17-prefix-2336-original-clips/README.md#L47)
- **Archive 候选** · ledger 的 6 条 superseded 记录，保留与其替代项的历史链。[#3255](https://github.com/Samsen879/a303656/blob/57cfae75ce57912ddb99343a3e1a46cbcd4e1e68/analysis/d13-state191-shared-plus-nonreuse/README.md#L9) [#3264](https://github.com/Samsen879/a303656/blob/79290a5987372cfa74041049a1bcee78c450e005/analysis/d13-state191-j1-kernel-closure/PROOF.md#L9) [#3268](https://github.com/Samsen879/a303656/blob/b1e617419007d5427e439ce26f2f9e12d1d5a2e1/analysis/d13-state191-midpoint-all-common-s/PROOF.md#L8) [#3271](https://github.com/Samsen879/a303656/blob/9d636f6cb4248f90b090461451742b1bf804739e/analysis/d13-state191-weighted-midpoint-gap2/PROOF.md#L18) [#3275](https://github.com/Samsen879/a303656/blob/cf824b72be2e8d5c86863e00eeebc5f4426d8267/analysis/d13-state191-large-cofactor-gap-family/PROOF.md#L7) [#3280](https://github.com/Samsen879/a303656/blob/4b5d0b517b60361fa4b80fb0c826cb9486f1d8c3/analysis/d13-state191-s1-grouped-CRT-stock/PROOF.md#L5) [#3285](https://github.com/Samsen879/a303656/blob/d92dd047874722ffc07c0d06e0152343e672473d/analysis/d13-complete-reduced-owner33-prime-floor/PROOF.md#L14)

## Ledger disagreements

沿用 ledger 的分类。#3230 引用的 #3209 是更早的 revision，ledger 记录其 coverage receipt blob 与冻结 head 一致。#3236 的两处 prose commit 字符串据 ledger 只有 39 位 hex。摘要的链接取自冻结 ledger 的完整 `head_sha`，本任务逐字检查所引文本，未复跑这些历史证书或重查 receipt 等同性。[#3230](https://github.com/Samsen879/a303656/blob/ed8eef6311fb0dd96d3756247f3ff97250f2c59c/analysis/d13-fixed-u-mixed-qp3-j9-composition/A303656_Wave450.txt#L5) [#3209](https://github.com/Samsen879/a303656/blob/9f12072d2b28dea0e8f67b0a7529bdfee2fa3d63/analysis/d13-high-s-one-prime-coverage/HIGH-S-COVERAGE.md#L4) [#3236](https://github.com/Samsen879/a303656/blob/fad8d9ae2b86c030055841e1abd0b5cdedb43775/analysis/d13-literal-chart-entry-audit/A303656_Wave451.txt#L97)
