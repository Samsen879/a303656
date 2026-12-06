# LOCAL_POSITIVITY

## 1. 路线

这条路线研究共同指数模型的有限 profile $f_q(A)$ 是否对所有 $q,A$ 严格正，以及在什么条件下可得到 Haar-a.e. positivity。有限 CRT panels 从选定的 primes、target histories 和共享坐标出发，构造同一对避免指数。Native even-exponent 分支把局部极限的零归结到有限 extinction。ACP 分支在固定 parity 中每个 inert prime 选一个 target，检查相应 fibres 能否盖满共同指数商。[#50](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md) [#170](https://github.com/Samsen879/a303656/blob/dc9dd0b04b067d8e86200fc37b8f511d4e6462dd/analysis/r7_unbounded_local_wing/README.md) [#1674](https://github.com/Samsen879/a303656/blob/d424a6f1c64204019ff4058943373ab21f732656/analysis/analysis/native-even-profile-extinction-criterion/README.md) [#1684](https://github.com/Samsen879/a303656/blob/0e4be2b37fc484d6853b79b950c81901f709e3b6/analysis/analysis/native-even-complete-collision-summability/README.md) [#3729](https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/card.md) [#3732](https://github.com/Samsen879/a303656/blob/4641caa8b62bd9abf8da5a14e8c7c31fcf3c8520/analysis/wave3/R4/card.md)

## 2. 时间线与计数

首条 [#50](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md)（2026-11-16T04:53:08Z），末条 [#3735](https://github.com/Samsen879/a303656/blob/eb24e40d765d1a0129b92f494878d22613a6d346/analysis/wave3/N2a/card.zh.md)（2026-12-05T00:26:41Z）。时间为冻结 ledger 的 `created_at`（UTC），按 `route` 精确分组。

| 总数 | status | claim_type | polarity |
| ---: | --- | --- | --- |
| 93 | SPINE_CANDIDATE 4 · SUPERSEDED 1 · SUPPORTING 88 | CONDITIONAL 9 · FINITE 30 · PROVED 54 | NEGATIVE 8 · NEUTRAL 7 · POSITIVE 78 |

## 3. 代表性最强结果

1. **#50 · PROVED · REFEREED**。Theorem A 的 prime half-period 门槛为 $H_p\ge16384$。Pure R(146) 对每个固定 parity 证明任取至多 146 个 inert primes、每 prime 一个 target，仍漏掉正 Haar 质量。Genuine R(146) 用 H1/H2 与 typed restoration，结论是一个有限零要求至少 147 个不同的 joint-nonregular inert primes 且其平方整除 $q$。#3731 接受相应范围并记录 9,204 行预算和 5,709 个 catalogue 素因子。#3737 独立复现 pure 预算和 catalogue，并保留 genuine 分支对 H1/H2 的依赖。[#50](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md) [#3731](https://github.com/Samsen879/a303656/blob/d7100501ad1a6bce88999055966fcb2d01354c4d/analysis/wave3/R3/card.md) [#3737](https://github.com/Samsen879/a303656/blob/7170b250758533c927ee6398175cf64c4c626361/analysis/claude_referee_2026_12_05/README.md)

   > Every covering uses at least 147 fibres.

   [#50](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md#L42)

2. **#1674 · PROVED · NONE**。在 native even-exponent profile，固定 zero-bit 序列后只有 simultaneous Wieferich 步可触发有限 extinction。路径极限的 positivity 由有限步存活和 first-digit collision variance 可求和表征，深位误差为 $4/(p^2-1)$。[#1674](https://github.com/Samsen879/a303656/blob/d424a6f1c64204019ff4058943373ab21f732656/analysis/analysis/native-even-profile-extinction-criterion/README.md)

   > 有限步灭绝只能发生在同时对底数 \(3,5\) 为 Wieferich 的素数上

   [#1674](https://github.com/Samsen879/a303656/blob/d424a6f1c64204019ff4058943373ab21f732656/analysis/analysis/native-even-profile-extinction-criterion/README.md#L1)

3. **#1684 · PROVED · NONE**。对每个固定 zero-bit 序列，共同指数 even-profile 的完整期望碰撞尾有 $\ll(\log(2Y))^{-2/5}$，a.e. 零极限化为真正 native CRT 有限 extinction 问题。[#1684](https://github.com/Samsen879/a303656/blob/0e4be2b37fc484d6853b79b950c81901f709e3b6/analysis/analysis/native-even-complete-collision-summability/README.md)

   > 因此 \(V_\infty=0\) 几乎处处等价于某个有限步已经灭绝。

   [#1684](https://github.com/Samsen879/a303656/blob/0e4be2b37fc484d6853b79b950c81901f709e3b6/analysis/analysis/native-even-complete-collision-summability/README.md#L5)

4. **#1694 · PROVED · SELF_CHECK**。对 native even-exponent 两 slices，允许任意 ordinary gates 的有限面板，只要活跃 simultaneous Wieferich gates 至多 151 条，存活质量严格正。192 项 capacity catalogue 与 shared-ancestor compression 给出这个必要门槛。152 条及以上能否 extinction 仍 OPEN。[#1694](https://github.com/Samsen879/a303656/blob/78c71d3165aeb4541abe9ff929a88aa732919f1a/analysis/analysis/native-ancestor-extinction-threshold-152/README.md)

   > 只要同时 Wieferich 活门至多 **151 条**，整个有限面板就有严格正的存活质量。

   [#1694](https://github.com/Samsen879/a303656/blob/78c71d3165aeb4541abe9ff929a88aa732919f1a/analysis/analysis/native-ancestor-extinction-threshold-152/README.md#L1)

5. **#2099 · PROVED · SELF_CHECK**。在 good primes 加初始特殊 clocks 的限制域中，以 private digits 控制 Euler martingale，得到 a.s. positivity 及定量 lower tail。joint-flat 续篇另有有限步条件和 reciprocal-sum 假设。[#2099](https://github.com/Samsen879/a303656/blob/70b1d51f80dca8c89c935b417a24659fd38ce94e/analysis/native-good-prime-euler-profile-quantitative-positive-lower-tail/README.md) [#2102](https://github.com/Samsen879/a303656/blob/e8cb736212cd5f7c8bd78ac7678041407a06c402/analysis/joint-flat-euler-extinction-gate/README.md)

   > The Euler martingale restricted to good primes is almost surely positive, with a quantitative lower-tail bound.

   [#2099](https://github.com/Samsen879/a303656/blob/70b1d51f80dca8c89c935b417a24659fd38ce94e/analysis/native-good-prime-euler-profile-quantitative-positive-lower-tail/README.md#L3)

6. **#3720 · FINITE · INDEPENDENT_REPLAY**。指定 58 个固定 target torus instances 中，30 个 covers、28 个 exact exclusions，16 个 native two-dimensional controls 全部为 exclusion。允许 $p=2$ 的 controls 属 all-primes filter，odd-only 变体仍另列。[#3720](https://github.com/Samsen879/a303656/blob/0fe8040a8a56b8b5bbd995a981aa40ebc1c9d6cf/analysis/wave3/X4/README.md)

   > 16 个二维 negative control 均无 covering。

   [#3720](https://github.com/Samsen879/a303656/blob/0fe8040a8a56b8b5bbd995a981aa40ebc1c9d6cf/analysis/wave3/X4/README.md#L3)

7. **#3726 · PROVED · REFEREED**。在 $\mathbf F_p^\times$ 中对 order $M$ 的同一 coset 和非零 target，ordered sums 数至多 $(M+1)/2$，证明还适用于 odd composite $M>1$ 且 $M\mid p-1$。该局部 bound 有已发表归属，#3728 接受给定证明及 true product-coset bijection 下的 transport。[#3726](https://github.com/Samsen879/a303656/blob/75a9f606000b77cfa6592e15880e9d2fdc8e21af/analysis/wave3/N1a/REPORT.md) [#3728](https://github.com/Samsen879/a303656/blob/2e06e5c57bebe50bf911c9de83e01bdb0294f0bb/analysis/wave3/REF-N1a/card.md)

   > proved, sharp in general, and already known.

   [#3726](https://github.com/Samsen879/a303656/blob/75a9f606000b77cfa6592e15880e9d2fdc8e21af/analysis/wave3/N1a/REPORT.md#L3)

8. **#3727 · PROVED · SELF_CHECK**。odd prime order、同 coset、非零 target 条件下，$I$ 为目标缩放后落在 subgroup 的指示，$2N+2I\le M+1$。当 index $e\ge4$ 还有 $5N\le2M+4-4I$。#3728 的 N1a 审稿范围未覆盖此 Wronskian 论证。[#3727](https://github.com/Samsen879/a303656/blob/019498643646eb6b444a358b44be344a050aafc4/analysis/wave3/L1/REPORT.md) [#3728](https://github.com/Samsen879/a303656/blob/2e06e5c57bebe50bf911c9de83e01bdb0294f0bb/analysis/wave3/REF-N1a/card.md)

   > 2N+2I\le M+1,\qquad e\ge4\ \Longrightarrow\ 5N\le2M+4-4I

   [#3727](https://github.com/Samsen879/a303656/blob/019498643646eb6b444a358b44be344a050aafc4/analysis/wave3/L1/REPORT.md#L5)

9. **#3735 · PROVED · SELF_CHECK · lane candidate**。在完整 native 指数商上，$t=M$ 且存在 lower survivor 时，若 top primes 盖满，traces 只能统一为 V 或 H，每条真实行至多一个模 $m$ 的满类，$m\ge3$。独立复核待定。固定 panel replay 为 123 行，覆盖范围仍限于这些例子。[#3735](https://github.com/Samsen879/a303656/blob/eb24e40d765d1a0129b92f494878d22613a6d346/analysis/wave3/N2a/card.zh.md)

   > 则 top primes 要实现覆盖，只可能全为 V 型或全为 H 型。

   [#3735](https://github.com/Samsen879/a303656/blob/eb24e40d765d1a0129b92f494878d22613a6d346/analysis/wave3/N2a/card.zh.md#L3)

## 4. 负结果与当前缺口

- **BARRIER（Proposition H）**。对任意 measure，$\sum_p\max_z\mu(F_p(z))\ge\sum_p 1/p$。inert $7\le p\le473899$ 已令右侧至少为 1，容许 fractional covering。全局 (N) 仍需处理 one-target-per-prime 的 integral compatibility。[#50](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md) [#3734](https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-extraction-receipt.md)
- **BARRIER（实际共享坐标）**。全 panel 的最坏单轴原子乘积衰减。native history 可以有任意薄的非空 survivor fibres，故固定 density floor 失败。两位 repair 若允许改写被读取的 protected digits 也会失败，原文给 7/43 对照。[#1267](https://github.com/Samsen879/a303656/blob/fc911746c1c9dac866131654361faabae4b2557a/analysis/r12_haar_full_panel_separator_limits/README.md) [#1272](https://github.com/Samsen879/a303656/blob/ced97b8a624ad4515180ac8abf19b62ffe55e0d7/analysis/r12_haar_scale_gate_and_density_obstruction/README.md) [#1712](https://github.com/Samsen879/a303656/blob/80423dd6cbe7ff5f9b19c9088669d1539266d853/analysis/analysis/native-two-digit-projection-safe-repair/README.md)
- **GAP（P1 converse）**。#50 README 的单 class iff 超出已接受范围。P1 正向及同一组 targets 盖住同一 $\alpha$ parity 的两个 classes 的充分条件有审查支持。真实单 class 逆向仍 UNJUSTIFIED，缺 sibling/lift compatibility。[#50](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md) [#3729](https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/card.md) [#3732](https://github.com/Samsen879/a303656/blob/4641caa8b62bd9abf8da5a14e8c7c31fcf3c8520/analysis/wave3/R4/card.md)
- **OPEN（global ACP）**。(N)、Y-finite、Y-infinite 未裁决。N2a 的任意 lower-family escape、$t>M$ 与全局推广仍为 GAP，N2a 未纳入 W 稿的推导。[#50](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md) [#3733](https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md) [#3734](https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-extraction-receipt.md) [#3735](https://github.com/Samsen879/a303656/blob/eb24e40d765d1a0129b92f494878d22613a6d346/analysis/wave3/N2a/card.zh.md)

## 5. Frontier

按 spec 从冻结 ledger 计算，有 **92** 条（SPINE_CANDIDATE 4、SUPPORTING 88；PROVED 54、FINITE 29、CONDITIONAL 9）。四条 SPINE_CANDIDATE 为 #50、#1674、#1684、#1694。完整编号可由 [REPLAY](REPLAY.md) 打印。[#50](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md) [#1674](https://github.com/Samsen879/a303656/blob/d424a6f1c64204019ff4058943373ab21f732656/analysis/analysis/native-even-profile-extinction-criterion/README.md) [#1684](https://github.com/Samsen879/a303656/blob/0e4be2b37fc484d6853b79b950c81901f709e3b6/analysis/analysis/native-even-complete-collision-summability/README.md) [#1694](https://github.com/Samsen879/a303656/blob/78c71d3165aeb4541abe9ff929a88aa732919f1a/analysis/analysis/native-ancestor-extinction-threshold-152/README.md)

- #3719 的 579,174 distinct admissible fields 与 #3724 的 45 个小 prime subgroup orders 是有限证书域。#3720 给实际 torus controls，#3726 与 #3727 给局部界，#3735 把 $t=M$ 的部分结构分类留作 candidate。[#3719](https://github.com/Samsen879/a303656/blob/2ac64dc2b1b939b3da19805a8491ef6cc2cba0d5/analysis/wave3/X3/README.md) [#3720](https://github.com/Samsen879/a303656/blob/0fe8040a8a56b8b5bbd995a981aa40ebc1c9d6cf/analysis/wave3/X4/README.md) [#3724](https://github.com/Samsen879/a303656/blob/76809c6124ce76df5aeb2e4321203299b9267979/analysis/wave3/X3b/README.md) [#3726](https://github.com/Samsen879/a303656/blob/75a9f606000b77cfa6592e15880e9d2fdc8e21af/analysis/wave3/N1a/REPORT.md) [#3727](https://github.com/Samsen879/a303656/blob/019498643646eb6b444a358b44be344a050aafc4/analysis/wave3/L1/REPORT.md) [#3735](https://github.com/Samsen879/a303656/blob/eb24e40d765d1a0129b92f494878d22613a6d346/analysis/wave3/N2a/card.zh.md)
- Native finite-extinction 门槛为至多 151 个活跃 special gates；#1697 的 882-row restoration 另需可恢复或可 peel 的 order 条件。#1738 的 prime-square 检验控制指定 joint order。[#1694](https://github.com/Samsen879/a303656/blob/78c71d3165aeb4541abe9ff929a88aa732919f1a/analysis/analysis/native-ancestor-extinction-threshold-152/README.md) [#1697](https://github.com/Samsen879/a303656/blob/cb74bb89863fb2a747bc9c12cd61e233d815b80e/analysis/analysis/native-ancestor-root-fiber-direct-restoration/README.md) [#1738](https://github.com/Samsen879/a303656/blob/74ded12321c0b923c9b0084efa112db42d17d8ac/analysis/analysis/native-mobius-joint-order-atoms/README.md)

## 6. 与核心障碍的关系

- **LP 与 joint-nonregular count**。A2 给 POS iff LP。#3731 的 genuine 147 门槛与 #3734 的 ≤146 全局假设同属 C21/typed R(146) 链，prime count 仍 OPEN。#1694 的 152 active rows 门槛在 two-slice native even-exponent 模型中。[#1684](https://github.com/Samsen879/a303656/blob/0e4be2b37fc484d6853b79b950c81901f709e3b6/analysis/analysis/native-even-complete-collision-summability/README.md) [#1694](https://github.com/Samsen879/a303656/blob/78c71d3165aeb4541abe9ff929a88aa732919f1a/analysis/analysis/native-ancestor-extinction-threshold-152/README.md) [#3729](https://github.com/Samsen879/a303656/blob/4812922ceaaca845b59d21f87cdb61acac6e1da2/analysis/wave3/R2/card.md) [#3731](https://github.com/Samsen879/a303656/blob/d7100501ad1a6bce88999055966fcb2d01354c4d/analysis/wave3/R3/card.md) [#3734](https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-extraction-receipt.md)
- **(N) 与 Proposition H**。接受 (N) ⇒ LP；(N) 的 global cover 与 P1 逆向各有未解范围。H 给 measure-only 方法的结构障碍。[#50](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md) [#3732](https://github.com/Samsen879/a303656/blob/4641caa8b62bd9abf8da5a14e8c7c31fcf3c8520/analysis/wave3/R4/card.md) [#3733](https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md)
- **Every-n**。局部 positivity 自身对原问题逐整数结论为 none。#3732 的整数 CRT 推论另需选定真实 joint-nonregular primes 的固定 lifts 对所有原指数对产生 valuation-one cover；该全域前提仍 OPEN。[#3732](https://github.com/Samsen879/a303656/blob/4641caa8b62bd9abf8da5a14e8c7c31fcf3c8520/analysis/wave3/R4/card.md) [#3733](https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md) [#3734](https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-extraction-receipt.md)

## 7. 路线状态

**ACTIVE**。冻结记录保有 reviewed local inputs、可重放的有限 controls 和一条 N2a candidate，global ACP 仍 UNDECIDED，Wave 3 行动状态为 STOP。[#3720](https://github.com/Samsen879/a303656/blob/0fe8040a8a56b8b5bbd995a981aa40ebc1c9d6cf/analysis/wave3/X4/README.md) [#3726](https://github.com/Samsen879/a303656/blob/75a9f606000b77cfa6592e15880e9d2fdc8e21af/analysis/wave3/N1a/REPORT.md) [#3733](https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md) [#3735](https://github.com/Samsen879/a303656/blob/eb24e40d765d1a0129b92f494878d22613a6d346/analysis/wave3/N2a/card.zh.md)

## 8. 建议处置

- **Spine**。#50 只引用 R3/R4 审查认可的范围。配 #3731、#3732、#3737，保留 pure/genuine R(146) 的各自前提、Proposition H 和有效的 P1 方向。[#50](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md) [#3731](https://github.com/Samsen879/a303656/blob/d7100501ad1a6bce88999055966fcb2d01354c4d/analysis/wave3/R3/card.md) [#3732](https://github.com/Samsen879/a303656/blob/4641caa8b62bd9abf8da5a14e8c7c31fcf3c8520/analysis/wave3/R4/card.md) [#3737](https://github.com/Samsen879/a303656/blob/7170b250758533c927ee6398175cf64c4c626361/analysis/claude_referee_2026_12_05/README.md)
- **记录**。#1674–#1694 的 native 链、local SC 与 finite controls 各按范围保存。#3735 单列未晋级的 candidate。[#1674](https://github.com/Samsen879/a303656/blob/d424a6f1c64204019ff4058943373ab21f732656/analysis/analysis/native-even-profile-extinction-criterion/README.md) [#1684](https://github.com/Samsen879/a303656/blob/0e4be2b37fc484d6853b79b950c81901f709e3b6/analysis/analysis/native-even-complete-collision-summability/README.md) [#1694](https://github.com/Samsen879/a303656/blob/78c71d3165aeb4541abe9ff929a88aa732919f1a/analysis/analysis/native-ancestor-extinction-threshold-152/README.md) [#3720](https://github.com/Samsen879/a303656/blob/0fe8040a8a56b8b5bbd995a981aa40ebc1c9d6cf/analysis/wave3/X4/README.md) [#3726](https://github.com/Samsen879/a303656/blob/75a9f606000b77cfa6592e15880e9d2fdc8e21af/analysis/wave3/N1a/REPORT.md) [#3727](https://github.com/Samsen879/a303656/blob/019498643646eb6b444a358b44be344a050aafc4/analysis/wave3/L1/REPORT.md) [#3735](https://github.com/Samsen879/a303656/blob/eb24e40d765d1a0129b92f494878d22613a6d346/analysis/wave3/N2a/card.zh.md)
- **归档候选**。#158 的有限前置筛账在 ledger 指向 #166，保留历史索引并由 G2/G3 决定。[#158](https://github.com/Samsen879/a303656/blob/65654dac4bea8b100bb501c8ddb1e069fba9f6a7/analysis/r6_sf20482.md) [#166](https://github.com/Samsen879/a303656/blob/e758a42be8f61cc3ee5091f3ee6e2b04a195aefe/analysis/squarefree_zero_665/README.md)
