# TRANSFER_DENSITY

## 1. 路线

这条路线把共用一对指数的 CRT/Haar 模型转到原问题的整数例外比例。早期链用 squarefree terminal zero mass 和增长 Gaussian correlation 控制真实整数窗口，随后以相位选择和加权 physical profile 改善 asymptotic limsup。Effective 分支固定每条半线的参数，显式支付高阶 tail、相关项与两个 physical endpoints，并用 $\lfloor2X\rfloor-\lfloor X\rfloor$ 作分母。Ordinary witness moments 分支另用原始 labels 的相关来给 support 下界。[#166](https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/README.md) [#197](https://github.com/Samsen879/a303656/blob/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md) [#208](https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md) [#212](https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md) [#238](https://github.com/Samsen879/a303656/blob/2fb236f820e5e9cea70e4fa71f9f661f1abf6f4a/analysis/r12_joint_phase_228ppm/README.md) [#2091](https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/README.md) [#2219](https://github.com/Samsen879/a303656/blob/829974319f71a3ece53c681ed93c103d74a78942/analysis/actual-window-s68-bandwise-signed-clipping/README.md) [#2752](https://github.com/Samsen879/a303656/blob/58f46317fc04c9bb8d73e7a9086c0b9e0000d6ac/analysis/ordinary-moment-leading-constant-interval/PROOF.md)

## 2. 时间线与计数

首条 [#49](https://github.com/Samsen879/a303656/blob/59ac2911af5c8d0c1e0b2a1ad570fa96c2b63d82/analysis/triage_wave_2026_11_14/README.md)（2026-11-15T13:33:45Z），末条 [#3725](https://github.com/Samsen879/a303656/blob/9d78cf8cc177790d847ec9266b3ff837cdcc1cef/analysis/wave3/X5/README.md)（2026-12-04T16:49:29Z）。时间为冻结 ledger 的 `created_at`（UTC），按 `route` 精确分组。

| 总数 | status | claim_type | polarity |
| ---: | --- | --- | --- |
| 402 | SPINE_CANDIDATE 38 · SUPERSEDED 8 · SUPPORTING 356 | CONDITIONAL 8 · FINITE 35 · PROVED 359 | NEGATIVE 58 · NEUTRAL 14 · POSITIVE 330 |

## 3. 代表性最强结果

以下 verification 沿用 ledger 字段。另列历史审查裁决及其覆盖面。

1. **#49 · CONDITIONAL · SELF_CHECK**。若同时满足 $3^{p-1}\equiv5^{p-1}\equiv1\bmod p^2$ 的 $p\equiv3\bmod4$ 至多 22 个，C22、A2 与 V 的早期合成给例外密度零。有限零至少需 23 个相应素数，计数假设仍 OPEN。[#49](https://github.com/Samsen879/a303656/blob/59ac2911af5c8d0c1e0b2a1ad570fa96c2b63d82/analysis/triage_wave_2026_11_14/README.md)

   > `#{n <= X : R(n) = 0} = o(X)`.

   [#49](https://github.com/Samsen879/a303656/blob/59ac2911af5c8d0c1e0b2a1ad570fa96c2b63d82/analysis/triage_wave_2026_11_14/README.md#L72)

2. **#212 · PROVED · REFEREED**。每个固定 mod-216 cell 及整个真实 $(X,2X]$ 的例外比例 limsup 均至多 $664964/10^9$。#166 的 squarefree terminal bound 覆盖 36 个固定相位，原文写严格小于 $665/10^6$。R1 记录了两项书面修补并接受 transfer，#3737 也接受 reduction 和数值输入的依赖关系。[#166](https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/README.md) [#212](https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md) [#3730](https://github.com/Samsen879/a303656/blob/fa27c5442f05935568fc614fd261ce3909920646/analysis/wave3/R1/card.md) [#3737](https://github.com/Samsen879/a303656/blob/7170b250758533c927ee6398175cf64c4c626361/analysis/claude_referee_2026_12_05/README.md)

   > strictly below 665 per million

   [#212](https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md#L3)

3. **#2060 · PROVED · SELF_CHECK**。保留两轴 shared exponent clocks 的联合 mod-43/127 refund，在固定 physical scorer 的全部 winners 上得到整体真实窗口 limsup 严格低于 224.201493278458 ppm。此项是 asymptotic bound。[#2060](https://github.com/Samsen879/a303656/blob/33075aeebf44e6392d59cb35d9ada86ae17f3936/analysis/shared-43-127-actual-window-224201493278458/README.md)

   > 224.201493278458 ppm

   [#2060](https://github.com/Samsen879/a303656/blob/33075aeebf44e6392d59cb35d9ada86ae17f3936/analysis/shared-43-127-actual-window-224201493278458/README.md#L7)

4. **#2091 · PROVED · SELF_CHECK · W3a benchmark**。在合法 reference modulus 中加入昂贵 marked primes 并支付其 Euler、valuation 和端点成本。对每个实数 $X\ge2^{2^{117}}$，真实整数例外比例严格低于 224.202311948323 ppm。Transferable exponent 为 $32/51$。冻结 ledger 的 G1-owner 裁决记 W3a **ACCEPT WITH CORRECTIONS**，选为 reviewed reference。此裁决和 `verification=SELF_CHECK` 同时保留。[#2091](https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/README.md)

   > Both physical endpoints and the actual integer denominator are in the gate.

   [#2091](https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/README.md#L55)

5. **#2219 · PROVED · SELF_CHECK · Wave 262 audit**。对 $s=68,69$ 各用一套固定参数，在每个实数 $X\ge2^{2^s}$ 的整窗上分别给严格帽 224.202340770387、224.202035273588 ppm。两个 onset 都早于 #2091，$s=69$ 的帽更紧，$s=68$ 的帽更宽。原文记 Wave 262 检查了 clipping、单调性、数字包络和实际分母。固定 head 用向外取整的整数四次根替代早期过粗嵌套根，$s=67$ 仅作 diagnostic。[#2091](https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/README.md) [#2219](https://github.com/Samsen879/a303656/blob/829974319f71a3ece53c681ed93c103d74a78942/analysis/actual-window-s68-bandwise-signed-clipping/README.md)

   > the separate optimized fixed parameter choice gives **224.202035273588 ppm**.

   [#2219](https://github.com/Samsen879/a303656/blob/829974319f71a3ece53c681ed93c103d74a78942/analysis/actual-window-s68-bandwise-signed-clipping/README.md#L3)

6. **#2401 · PROVED · INDEPENDENT_REPLAY**。沿用原 physical history，signed clipping 与 Fourier endpoint 支付给出 $X\ge2^{2^{64}}$ 时 <224.202331699700 ppm、$X\ge2^{2^{65}}$ 时 <224.202112441697 ppm 的 enhanced caps。原文记录独立解包后的 27 项检查。[#2401](https://github.com/Samsen879/a303656/blob/68329d6782048a6c3bcc5ae673f1425a5381cce5/analysis/r6_webq1_tighter_s64_s65_whole_window/README.md)

   > all 27 final checks passed in an isolated extraction.

   [#2401](https://github.com/Samsen879/a303656/blob/68329d6782048a6c3bcc5ae673f1425a5381cce5/analysis/r6_webq1_tighter_s64_s65_whole_window/README.md#L13)

7. **#2752 · PROVED · SELF_CHECK**。对 ordinary 原始 labels 的收敛 collision series 定向夹住 second-moment leading constant，给两种整数窗口的 support liminf 均严格大于 83.646977%。[#2752](https://github.com/Samsen879/a303656/blob/58f46317fc04c9bb8d73e7a9086c0b9e0000d6ac/analysis/ordinary-moment-leading-constant-interval/PROOF.md)

   > 0.83646977<\frac{\pi^2}{64\mathfrak C}<0.88925549

   [#2752](https://github.com/Samsen879/a303656/blob/58f46317fc04c9bb8d73e7a9086c0b9e0000d6ac/analysis/ordinary-moment-leading-constant-interval/PROOF.md#L9)

8. **#3457 · PROVED · SELF_CHECK · point B**。对所有实数 $X\ge 2^{35260336405426684262264}$，帽严格小于 $224201500981391/10^{18}$，即 224.201500981391 ppm。原文记 B 重建覆盖系数与 bands，继承了 #3286 head、#2214 加权 AP、#2219 signed tails 及 Wave 292 mixed tail。后来的 C 数值采用 sealed vector，B 的 cold replay 未重建 C。[#3457](https://github.com/Samsen879/a303656/blob/337cbdaaecc50d16d571f14977f977f8d46f3803/analysis/r8-06-complete-window-seven-thirtieths/README.md) [#2214](https://github.com/Samsen879/a303656/blob/538f323a0cb45a67421905ebdae3b4b61383e5e6/analysis/actual-weighted-raw-m1-effective-s70/README.md) [#2219](https://github.com/Samsen879/a303656/blob/829974319f71a3ece53c681ed93c103d74a78942/analysis/actual-window-s68-bandwise-signed-clipping/README.md)

   > the A303656 exception fraction on (X,2X] is strictly smaller than 224201500981391/10^18

   [#3457](https://github.com/Samsen879/a303656/blob/337cbdaaecc50d16d571f14977f977f8d46f3803/analysis/r8-06-complete-window-seven-thirtieths/README.md#L3)

9. **#3540 · PROVED · SELF_CHECK · A-sharp**。共同 Parseval 预算与 mod-8 条件算子把 A-sharp 推到所有实数 $X\ge2^{71682264748427796}$，严格帽为 224.253923505229 ppm。原文记 cold replay 27 阶段通过，完整的 695,533,608 地址穷举和外部解析定理原证明在该检查范围之外。与 B 同时保留 onset/cap tradeoff。[#3523](https://github.com/Samsen879/a303656/blob/f95b4c80d87dbfcd6bf4465fce33d6fda55d812f/analysis/r9-06-complete-window-a-sharp/README.md) [#3540](https://github.com/Samsen879/a303656/blob/9a78e5f3399be5d05f06c37ad9ba36d08a96295c/analysis/r10-06-shared-conductor-early-window/AUDIT.zh.md) [#3457](https://github.com/Samsen879/a303656/blob/337cbdaaecc50d16d571f14977f977f8d46f3803/analysis/r8-06-complete-window-seven-thirtieths/README.md)

   > 全部 695,533,608 个 physical 地址的穷举、可选 NumPy 物理样本和外部解析定理的原证明不在这次冷验范围。

   [#3540](https://github.com/Samsen879/a303656/blob/9a78e5f3399be5d05f06c37ad9ba36d08a96295c/analysis/r10-06-shared-conductor-early-window/AUDIT.zh.md#L14)

10. **#3734 · CONDITIONAL（数学陈述，跨路线 META/INFRA，ledger claim_type=NONE，verification=SELF_CHECK）**。至多 146 个 $p>3$、$p\equiv3\bmod4$ 的 joint-nonregular primes 可推出原整数例外的自然密度为零。稿件组装 typed R(146)、A2 和 V，并用 dyadic halving；人类审阅待定。[#3734](https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-extraction-receipt.md) [#3731](https://github.com/Samsen879/a303656/blob/d7100501ad1a6bce88999055966fcb2d01354c4d/analysis/wave3/R3/card.md) [#3733](https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md)

    > If $\#\W\le146$, the natural density of $\E$ is zero.

    [#3734](https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-Wave3.tex#L119)

## 4. 负结果与当前缺口

- **GAP（指定的 onset 账本）**。#2219 的 $s=67$ diagnostic 超出它的预算，#2263 的分离残项估计仍短缺 368,843,436 ticks。另一条 joint-order 路线 #2342 已给 $s=66,67$ 的整窗数值，#2401 再给独立回放的 $s=64,65$。失败范围限于各自选定的账本。[#2219](https://github.com/Samsen879/a303656/blob/829974319f71a3ece53c681ed93c103d74a78942/analysis/actual-window-s68-bandwise-signed-clipping/README.md) [#2263](https://github.com/Samsen879/a303656/blob/877bf95d3baf00530a8e5a387a6f40c2c3582335/analysis/whole-window-s67-disjoint-residual-ceiling/README.md) [#2342](https://github.com/Samsen879/a303656/blob/44805280456228a4caa32824da7bd8452514b7ab/analysis/r5-p1-s66-whole-window-joint-order/README.md) [#2401](https://github.com/Samsen879/a303656/blob/68329d6782048a6c3bcc5ae673f1425a5381cce5/analysis/r6_webq1_tighter_s64_s65_whole_window/README.md)
- **BARRIER（指定 moment 方法）**。原 ordinary raw fourth moment 在两个窗口被 all-equal numerical-shift diagonal 拉到对数发散，第三矩仍有匹配阶。#3506 所列 mean/shifted-moment 包络在给定 $X$ 范围及所有允许的 profile moduli 下无法认证 #367 的两档帽。[#2805](https://github.com/Samsen879/a303656/blob/98b7f098c3633b2495cda0ef1e2f619ee7a96c34/analysis/ordinary-full-third-moment-bound/PROOF.md) [#2807](https://github.com/Samsen879/a303656/blob/4771effde64ae49a03a3bcbb9d678ddffb816d3a/analysis/ordinary-fourth-moment-diagonal/PROOF.md) [#3506](https://github.com/Samsen879/a303656/blob/d86ff28c8a6f0e28d0e947bf9ebcb57947f55fdb/analysis/index-367-explicit-shift-budget-obstruction/PROOF.md)
- **UNKNOWN（回放范围）**。#3723 的 C3 fallback 核对四份 Theorem A 证书。三个 CP-SAT controls 仍是 UNKNOWN，分别为 alpha-line $N=3465$、base-2 $N=630,6930$。#3725 回放 #166、#238、#1529 与 #2056 的数值到 224.201827084073 ppm，解析前提依赖各源 PR。[#3723](https://github.com/Samsen879/a303656/blob/ac33b20b8eec2ab8220ac62a9302a57cb6abe32a/analysis/wave3/X2/README.md) [#3725](https://github.com/Samsen879/a303656/blob/9d78cf8cc177790d847ec9266b3ff837cdcc1cef/analysis/wave3/X5/README.md)
- **OPEN**。无条件密度一、Haar 正零质量的 reverse transfer、全历史 onset/cap Pareto 包络与逐整数结论仍未建立于所引范围。[#3733](https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md) [#3737](https://github.com/Samsen879/a303656/blob/7170b250758533c927ee6398175cf64c4c626361/analysis/claude_referee_2026_12_05/README.md) [#3298](https://github.com/Samsen879/a303656/blob/09475d827cd9ff056136e9a402255f65171618cf/analysis/wave464-joint-head-all-eligible-57-72/A303656_Wave464_joint_head_block.txt)

## 5. Frontier

按 spec 从冻结 ledger 计算，有 **392** 条（SPINE_CANDIDATE 36、SUPPORTING 356；PROVED 351、FINITE 33、CONDITIONAL 8）。#2056 和 #2059 的 status 仍是 SPINE_CANDIDATE，`superseded_by` 非空，故落在该集合之外。完整编号可由 [REPLAY](REPLAY.md) 打印。[#2056](https://github.com/Samsen879/a303656/blob/adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc/analysis/analysis/pro_all43_strict_asymptotic/README.md) [#2059](https://github.com/Samsen879/a303656/blob/60f7891f82f381e59958a003c8b7a4dad67c67da/analysis/profiled-mod43-global-224201585006408/README.md) [#2060](https://github.com/Samsen879/a303656/blob/33075aeebf44e6392d59cb35d9ada86ae17f3936/analysis/shared-43-127-actual-window-224201493278458/README.md)

- Effective 的近期代表为 #3540 的 A-sharp、#3457 的 B、#3298 的索引半线组（$s=57$ 帽 224.250321214874 ppm，$s=66$ 帽 224.202009937457 ppm）和 #2487 的更早更宽 physical cap（$2^{2^{50}}$ 起 <224.602960745765 ppm）。这些是不同参数的可引用点。[#3540](https://github.com/Samsen879/a303656/blob/9a78e5f3399be5d05f06c37ad9ba36d08a96295c/analysis/r10-06-shared-conductor-early-window/AUDIT.zh.md) [#3457](https://github.com/Samsen879/a303656/blob/337cbdaaecc50d16d571f14977f977f8d46f3803/analysis/r8-06-complete-window-seven-thirtieths/README.md) [#3298](https://github.com/Samsen879/a303656/blob/09475d827cd9ff056136e9a402255f65171618cf/analysis/wave464-joint-head-all-eligible-57-72/A303656_Wave464_joint_head_block.txt) [#2487](https://github.com/Samsen879/a303656/blob/714e8cba2162736845f222e4658fcf2a62877618/analysis/whole-window-deep-power-onset-1/README.md)
- Moment 分支近期有按 parity 加权的 #2819；按数值 shift 合并后，#3511 和 #3514 隔离并控制 partial-entry covariance。最新 #3723、#3725 是有限检查与数值复现。[#2819](https://github.com/Samsen879/a303656/blob/b9d3f2ff6ff1bbea86fab379147f846687819e19/analysis/eight-phase-directed-moment/PROOF.md) [#3511](https://github.com/Samsen879/a303656/blob/2fad1afc0a294fbc3ce2f3cf50491135ea57089a/analysis/index-367-centered-distinct-shift-boundary/PROOF.md) [#3514](https://github.com/Samsen879/a303656/blob/28c08e3f205f4d3463abebb2504760dd98ecbc81/analysis/index-367-closed-partial-entry-price/PROOF.md) [#3723](https://github.com/Samsen879/a303656/blob/ac33b20b8eec2ab8220ac62a9302a57cb6abe32a/analysis/wave3/X2/README.md) [#3725](https://github.com/Samsen879/a303656/blob/9d78cf8cc177790d847ec9266b3ff837cdcc1cef/analysis/wave3/X5/README.md)

## 6. 与核心障碍的关系

- **LP 与 joint-nonregular count**。A2 给 POS iff LP，V 给从零质量到实际例外比例的单向上界。≤146 的全局计数仍 OPEN；#49 的 ≤22 是较早的独立陈述。[#49](https://github.com/Samsen879/a303656/blob/59ac2911af5c8d0c1e0b2a1ad570fa96c2b63d82/analysis/triage_wave_2026_11_14/README.md) [#3730](https://github.com/Samsen879/a303656/blob/fa27c5442f05935568fc614fd261ce3909920646/analysis/wave3/R1/card.md) [#3729](https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/card.md) [#3733](https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md) [#3734](https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-extraction-receipt.md)
- **(N) 与 Proposition H**。Transfer 接受局部输入，(N) 的一 prime 一 target covering 和 H 的 fractional barrier 留在 LOCAL_POSITIVITY。[#50](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md) [#3733](https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md)
- **Every-n**。有效整窗帽仍允许例外。#212 的 fixed-cell limsup 和 #3734 的 conditional density 也保留原有量词。[#212](https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md) [#2219](https://github.com/Samsen879/a303656/blob/829974319f71a3ece53c681ed93c103d74a78942/analysis/actual-window-s68-bandwise-signed-clipping/README.md) [#3734](https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-extraction-receipt.md)

## 7. 路线状态

**ACTIVE**。冻结记录仍有多项可引用的 transfer 与窗口成果，近期工作包括 A-sharp 和有限回放。Wave 3 triage 的行动状态为 STOP。[#3540](https://github.com/Samsen879/a303656/blob/9a78e5f3399be5d05f06c37ad9ba36d08a96295c/analysis/r10-06-shared-conductor-early-window/AUDIT.zh.md) [#3725](https://github.com/Samsen879/a303656/blob/9d78cf8cc177790d847ec9266b3ff837cdcc1cef/analysis/wave3/X5/README.md) [#3733](https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md)

## 8. 建议处置

- **Spine**。保留 #197 → #208 → #212 和来自 #166 的数值输入，附 R1 修补。将 #2091 列为 W3a reviewed benchmark，#2219 列为另行审计的早 onset/tight-cap reference。#3734 单列 conditional theorem。[#166](https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/README.md) [#197](https://github.com/Samsen879/a303656/blob/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md) [#208](https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md) [#212](https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md) [#3730](https://github.com/Samsen879/a303656/blob/fa27c5442f05935568fc614fd261ce3909920646/analysis/wave3/R1/card.md) [#2091](https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/README.md) [#2219](https://github.com/Samsen879/a303656/blob/829974319f71a3ece53c681ed93c103d74a78942/analysis/actual-window-s68-bandwise-signed-clipping/README.md) [#3734](https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-extraction-receipt.md)
- **记录**。保留 B/A-sharp 与其他 onset/cap tradeoffs、ordinary moment 线和 bounded replay 的范围。[#2401](https://github.com/Samsen879/a303656/blob/68329d6782048a6c3bcc5ae673f1425a5381cce5/analysis/r6_webq1_tighter_s64_s65_whole_window/README.md) [#2487](https://github.com/Samsen879/a303656/blob/714e8cba2162736845f222e4658fcf2a62877618/analysis/whole-window-deep-power-onset-1/README.md) [#2752](https://github.com/Samsen879/a303656/blob/58f46317fc04c9bb8d73e7a9086c0b9e0000d6ac/analysis/ordinary-moment-leading-constant-interval/PROOF.md) [#3298](https://github.com/Samsen879/a303656/blob/09475d827cd9ff056136e9a402255f65171618cf/analysis/wave464-joint-head-all-eligible-57-72/A303656_Wave464_joint_head_block.txt) [#3457](https://github.com/Samsen879/a303656/blob/337cbdaaecc50d16d571f14977f977f8d46f3803/analysis/r8-06-complete-window-seven-thirtieths/README.md) [#3540](https://github.com/Samsen879/a303656/blob/9a78e5f3399be5d05f06c37ad9ba36d08a96295c/analysis/r10-06-shared-conductor-early-window/AUDIT.zh.md) [#3723](https://github.com/Samsen879/a303656/blob/ac33b20b8eec2ab8220ac62a9302a57cb6abe32a/analysis/wave3/X2/README.md) [#3725](https://github.com/Samsen879/a303656/blob/9d78cf8cc177790d847ec9266b3ff837cdcc1cef/analysis/wave3/X5/README.md)
- **归档候选**。#2336 的数值窗由 #2342 取代，仍可保留 #2336 的 selector 谱系。最终由 G2/G3 决定。[#2336](https://github.com/Samsen879/a303656/blob/ab50c1b3cf5e90887d6a2f60f02d5d9183a65725/analysis/r5-s67-actual-whole-window-complete/README.md) [#2342](https://github.com/Samsen879/a303656/blob/44805280456228a4caa32824da7bd8452514b7ab/analysis/r5-p1-s66-whole-window-joint-order/README.md)
