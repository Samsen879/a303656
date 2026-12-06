# H91

## 1. 研究范围

这条路线从九位移的实际窗口膨胀问题出发，窗口计数包含所有可到达目标的边界源。长度 33–90 的统一系数是 $35/13$，长度 91 的唯一潜在失败类型是 $(B_{\rm in},U)=(16,43)$。该类型可化为同时要求 16 个指定两平方正项和 47 个负项的精确 gate。后续在冻结 Pell-250 子族上研究各缺失正项，尤其 $+25$ 的 Gaussian norm 恢复、精确赋值、有限面板和实际数域条件。 [#180] [#184] [#189] [#213] [#3164] [#3350] [#3538]

## 2. 时间线与计数

按冻结账本最终 `route` 和 `created_at`（UTC）统计，共 **561** 条。首条为 [#184]（2026-11-29T08:19:43Z），末条为 [#3549]（2026-12-03T14:44:51Z）。GitHub 快照状态均为 open draft。

| 字段 | 分布 |
|---|---|
| `status` | `SUPPORTING` 554，`SPINE_CANDIDATE` 4，`SUPERSEDED` 3 |
| `claim_type` | `PROVED` 447，`FINITE` 99，`CONDITIONAL` 15 |
| `polarity` | `NEGATIVE` 335，`POSITIVE` 194，`NEUTRAL` 32 |

## 3. 最强结果

下列核验等级来自冻结账本。逐字引文取自固定 head，核验范围见 [REPLAY.md](REPLAY.md)。

- **[#184] · `PROVED`**。对整数起点 $x\ge34$ 和 $33\le H\le90$，实际目标数 $U\ge\lceil35B_{\rm in}/13\rceil$。[#180] 给出 $H=73$ 达界实例。$H=91$ 若失败，必须有 16 inner sources、43 targets、三个 half-target holes $41,44,45$，且 $28224\mid t$。周期 mask 的有限枚举证明统一刻画，账本 `SELF_CHECK`。 [源文][q184]

  > U\ge\lceil35 B_{\rm in}/13\rceil.

- **[#189] · `CONDITIONAL`**。CRT 使 47 个负形式在同一个 progression 上各有一个 valuation-one 惰性素数。使用 Dickson linear prime-tuple conjecture，使 16 个 admissible deflated forms 同时取 split primes，从而无限次实现 $(16,43)$。账本 `SELF_CHECK`。 [源文][q189]

  > This conditional completion is not an unconditional existence proof

- **[#2349] · `PROVED`**。对实际 $B=S/g$ 的每个正因子 $m$，在原 lattice / Dickson ring 中给出 three-trace 与 canonical two-trace ideals 的精确整数收缩 $C_m H_m\mathbb Z$、$C_m K_m\mathbb Z$，且 $H_m\mid K_m\mid H_m^2$。四系数的目标为 $C_m$，在全 $B$ 处是 10000，$H_B$ 仍 `UNKNOWN`。账本 `SELF_CHECK`。 [源文][q2349]

  > The literal full B target is exactly 10000.

- **[#2605] · `PROVED`**。对 $d=a^2-250b^2>0$ 的本原参数对，把可变有理 offset 的存在性归约到与 offset 无关的整数 $V$ 的两平方性。在原 $j=100,\ n=35100037+Lt$ progression 上，$v_{11}(V)=1$ 恒成立，排除此支。使用 Minkowski ideal-class bound，账本 `SELF_CHECK`。 [源文][q2605]

  > The obstruction is $v_{11}(V)=1$ throughout the progression.

- **[#3109] · `FINITE`**。原冻结面板在闭窗 $[-10^{15},10^{15}]$ 上的 literal parity passes 为 **1,761,211,992,153,748**。103 活动行、92 两两互素 blocks、221 个 depth-two lifts，经 quotient CRT、odd shells 后只余 11 个相关 singleton 地址，其中 3 个为奇。账本 `INDEPENDENT_REPLAY`，复验指向 [#3115]。 [源文][q3109]

  > **1,761,211,992,153,748**

- **[#3164] · `PROVED`**。在原冻结轨道上 $Z$ 偶且 $11\nmid W=100Z^4+36Z^2+5$。设 $A=50Z^2+9$，$W$ 能写成两整数平方当且仅当存在 $R>0,\ R\equiv2\bmod8$ 及整数 $D$，使 $D^2=11R^2+4AR-16$、$(11R+2A)^2\le10000W$。反向可用 Gaussian gcd 恢复见证。账本 `SELF_CHECK`。 [源文][q3164]

  > Neither the existence of R on the frozen orbit nor a tenth witness is claimed.

- **[#3350] · `PROVED`**。原锁定 clock $u\ge0$ 上，两枚素数 5399、10531 的精确否决并集密度为 $151544875253/101041169099400$。固定有限 inert panel 全覆盖当且仅当每个 tame address 至少有一条固定奇深度行。账本 `SELF_CHECK`。 [源文][q3350]

  > Hence the panel covers the entire clock iff every address has a forced odd row.

- **[#3505] · `PROVED`**。对原 Pell-250 的已知 half-source $t+13$，coefficientwise induction 认证所有原指标上从 $2t+26$ 到 $2t+54$ 的两条标签 $(1,2),(3,0)$，分别对应 $3+25$ 与 $27+1$。账本 `SELF_CHECK`。 [源文][q3505]

  > The exact labels are `(c,d)=(1,2)` and `(3,0)`.

- **[#3538] · `PROVED`**。对每个固定原 $u\ge0$，$r^2-11s^2=V_u$ 的有理解、原 $N+25$ 的两平方表示与指定四整数带符号系统等价。固定分母为 $2775955681173477377734296349$，固定二次因子范数为 $69398892029336934443357408725$。使用 Minkowski ideal-class bound，账本 `SELF_CHECK`。 [源文][q3538]

  > 这是**逐个原 \(u\) 的等价**

- **[#3549] · `PROVED`**。对原锁定 $V$，全局数域范数条件等价于每枚奇赋值惰性素数上方的所有局部次数为偶。$p=1907$ 在 $u\equiv7\bmod1817371$ 恒为奇深度一，排除整条指定 progression，并保留在 $H=\mathbb Q(\sqrt{-11})$ 的奇次扩张中。$u=1128359$ 为同素数深度二对照。使用 Hasse–Minkowski 与局部范数定理，账本 `SELF_CHECK`。 [源文][q3549]

  > reducing only modulo \(p\) would lose the depth.

## 4. 负结果与障碍

- 近失例 $t=1682346754368$ 有 16 个指定正项和 43 个偶目标，全 hull 还含 8 个合法奇源，实际窗口计数为 $(19,74)$。只封住三个偶洞不足以触发 H91 gate。[#189]
- 单变量有理多项式两平方恒等式在原 quartic 上只覆盖 16 个指定偏移中的 6 个。原 $+25$ 的保护面板则有最小全通过指数 $19118646$，而锁定 clock 上只有 retained orders $\{1,3,5,9,15,25,29\}$ 的有限面板总有逃脱类。模板障碍、局部通过和实际整数见证各有自己的量词。[#1222] [#1541] [#3515]
- 原 anchored square 的 denominator 排除已达全冻结族 $b\le10^{49}$，且逐高度排除 $b\le n^{43/200}$。另一支的 genus-three 曲线 $C_{11}$ 处处局部可解而无有理点；同一份报告中 $C_1$ 恰有四个带符号 anchors。二者分别限制指定 chart 和指定曲线。[#1989] [#3404]

## 5. 前沿

按 spec 取 `superseded_by` 为空的 `SPINE_CANDIDATE` 或 `SUPPORTING`，且 `claim_type` 属于 `PROVED`、`CONDITIONAL`、`FINITE`，共 **558** 条。最新三项如下。

| PR | 仍成立的范围 |
|---|---|
| [#3525] | 在固定 $c=85/86$ 的原 quartic field 中，模 23 单个局部 place 排除整条指数锁定下的 cubic root。 |
| [#3538] | 冻结原 $+25$ 的逐指标实二次有理范数、原两平方与四整数系统的等价。 |
| [#3549] | 精确局部次数门和 $p=1907$ 在指定原 progression 上的排除。 |

账本四项 spine candidates 为 [#2349] [#2605] [#3164] [#3350]。固定窗口的无条件统一界、Pell-250 九正加 47 负、Dickson 条件下的完整 gate 属于三个不同范围。 [#184] [#213] [#189]

## 6. 与核心障碍的关系

- **LP 与 joint-nonregular 素数计数** — none。这里的惰性素数和 density 用于给定 frozen clock 的 cofactor 及有限面板。[#3109] [#3350] [#3549]
- **covering problem (N) 与 Proposition H** — 对 H91 自身的 finite-panel covering 有 exact forced-depth criterion。对全局 (N) 或 Proposition H 的 fractional coverings，直接结论为 none。[#3350] [#3515]
- **pointwise every-$n$** — 对有限九位移的实际整数窗口和 Pell 上的特定源、边或 $+25$ 候选给出逐点结果。H91 的无条件 $(16,43)$ 实现和原猜想的每整数可表示性仍开放。[#184] [#189] [#3505] [#3538] [#3549]

## 7. 路线状态

**ACTIVE**。完整 gate 有精确判据与条件性实现，冻结整数支继续有新的等价判据和排除。无条件 gate 与原 $+25$ 存在性尚未由这些结果解决。 [#184] [#189] [#3538] [#3549]

## 8. 处置建议

- **spine**：候选 [#2349] [#2605] [#3164] [#3350]，保留各自关于原参数、依赖和有限面板的范围。
- **保留记录**：原窗口、Dickson 归约及近失例、实际计数及核验、最新 norm 与 local-degree 条目。 [#180] [#184] [#189] [#3109] [#3115] [#3505] [#3538] [#3549]
- **归档候选**：依账本 supersession 保留历史链 [#522] → [#524] 和 [#1981] → [#1985] → [#1989]，以链末覆盖相应结论。

**Ledger disagreements** — 未发现需调整的分类。

[#180]: https://github.com/Samsen879/a303656/blob/10a2c30b9e95a679204c98a2e922b6690e558522/analysis/r8_actual_nine_shift_window/README.md
[#184]: https://github.com/Samsen879/a303656/blob/16fede18a64cf24b70648555b2ab71d2f2929e51/analysis/r8_short_window_90_and_gate_91/README.md
[#189]: https://github.com/Samsen879/a303656/blob/c09169e1401a8aded33403dc857175c9d7a0c657/analysis/r9_h91_negative_crt/README.md
[#213]: https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/README.md
[#522]: https://github.com/Samsen879/a303656/blob/8983822362dca127772290c488bb860759f587d5/analysis/h91-doubles-integral-trace-denominator/README.md
[#524]: https://github.com/Samsen879/a303656/blob/7007851290bd150b835c1f80cbefe5eb94df0440/analysis/h91-global-common-trace-integrality-veto/README.md
[#1222]: https://github.com/Samsen879/a303656/blob/80a96c75facaeddae0682ed963fd9da7d65c96b3/analysis/pell250-common-quartic-capacity/README.md
[#1541]: https://github.com/Samsen879/a303656/blob/6d242bbfb1b6dbf8a8f7d2b43c0130728c952787/analysis/h91-complete-protected-panel-457-crt/README.md
[#1981]: https://github.com/Samsen879/a303656/blob/a94ccbec67d73490110c2546029a27f6016febf1/analysis/analysis/h91_anchor_pell_orbit_integer_crossings_wave209/theorem.md
[#1985]: https://github.com/Samsen879/a303656/blob/b288d384b1d82e279a2ae1b20c078a266111a84a/analysis/analysis/h91-effective-anchored-pell-cutoff/README.md
[#1989]: https://github.com/Samsen879/a303656/blob/2e7f93fad20969dc85a2a169f03ddba7ab3b3a8f/analysis/analysis/h91-growing-anchored-denominator/README.md
[#2349]: https://github.com/Samsen879/a303656/blob/e0e5c24c3a2103f5664ce9d66754c6b117b4c60b/analysis/r5-p5-native-two-trace-thickening/README.md
[#2605]: https://github.com/Samsen879/a303656/blob/9424aa427fd11efaf9a12e03e1082d667c40597c/analysis/h91-complete-marked-progression-moving-offset/PROOF.md
[#3109]: https://github.com/Samsen879/a303656/blob/f1d83c0889a83cd81a60580e54d9700f7fc2b960/analysis/h91_frozen_literal_parity_1e15/PROOF.md
[#3115]: https://github.com/Samsen879/a303656/blob/fb7416cf3c908ef407e4048e4053c7d3a6055eb2/analysis/wave422_h91_1e15_native_audit/PROOF.md
[#3164]: https://github.com/Samsen879/a303656/blob/37f1eef3cb7d4a50e40096ea33fadbf121f9b2a6/analysis/h91-bounded-oriented-relative-norm/PROOF.md
[#3350]: https://github.com/Samsen879/a303656/blob/3f58ad0bc5b88163a4cce666756dba7e56a90d5a/analysis/h91-locked-clock-exact-two-prime-and-panel-coverage/PROOF.md
[#3404]: https://github.com/Samsen879/a303656/blob/d2e6cbcc065e87d9a236dadbdc4c579fb8144fa9/analysis/r7-03-genus-three-hasse-obstruction/README.md
[#3505]: https://github.com/Samsen879/a303656/blob/53435ccbf51a27bf3d52172116360eef6fc27aec/analysis/native-h91-pell-phase-transfer-induction/README.md
[#3515]: https://github.com/Samsen879/a303656/blob/6a314efb9597f34b2332f40e667547c4e2b3c55d/analysis/h91-frozen-retained-order-cover-obstruction/PROOF.md
[#3525]: https://github.com/Samsen879/a303656/blob/09410177ae7de6bc524651c915b43eff41d02e67/analysis/r9-03-h91-fixed-c-local23-exclusion/README.md
[#3538]: https://github.com/Samsen879/a303656/blob/55e3e3cc500edd7ac2386ce7993df203b491d323/analysis/r10-03-native-h91-four-integer-norm/PROOF.md
[#3549]: https://github.com/Samsen879/a303656/blob/f2538b26053cbdeecc53d18a5ce00294af55d7f7/analysis/h91-native-local-degree-odd-transfer/PROOF.md
[q184]: https://github.com/Samsen879/a303656/blob/16fede18a64cf24b70648555b2ab71d2f2929e51/analysis/r8_short_window_90_and_gate_91/README.md#L8
[q189]: https://github.com/Samsen879/a303656/blob/c09169e1401a8aded33403dc857175c9d7a0c657/analysis/r9_h91_negative_crt/README.md#L19
[q2349]: https://github.com/Samsen879/a303656/blob/e0e5c24c3a2103f5664ce9d66754c6b117b4c60b/analysis/r5-p5-native-two-trace-thickening/README.md#L5
[q2605]: https://github.com/Samsen879/a303656/blob/9424aa427fd11efaf9a12e03e1082d667c40597c/analysis/h91-complete-marked-progression-moving-offset/PROOF.md#L5
[q3109]: https://github.com/Samsen879/a303656/blob/f1d83c0889a83cd81a60580e54d9700f7fc2b960/analysis/h91_frozen_literal_parity_1e15/PROOF.md#L13
[q3164]: https://github.com/Samsen879/a303656/blob/37f1eef3cb7d4a50e40096ea33fadbf121f9b2a6/analysis/h91-bounded-oriented-relative-norm/PROOF.md#L3
[q3350]: https://github.com/Samsen879/a303656/blob/3f58ad0bc5b88163a4cce666756dba7e56a90d5a/analysis/h91-locked-clock-exact-two-prime-and-panel-coverage/PROOF.md#L11
[q3505]: https://github.com/Samsen879/a303656/blob/53435ccbf51a27bf3d52172116360eef6fc27aec/analysis/native-h91-pell-phase-transfer-induction/README.md#L33
[q3538]: https://github.com/Samsen879/a303656/blob/55e3e3cc500edd7ac2386ce7993df203b491d323/analysis/r10-03-native-h91-four-integer-norm/PROOF.md#L198
[q3549]: https://github.com/Samsen879/a303656/blob/f2538b26053cbdeecc53d18a5ce00294af55d7f7/analysis/h91-native-local-degree-odd-transfer/PROOF.md#L26
