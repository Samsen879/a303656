# CLASS8_Q4 路线摘要

## 1. 路线

冻结 ledger 将两个相关但量词各异的工作放在这条路线。Class 8 用原 `(c,d)` labels、shifts $3^c+5^d$ 与冻结正 phase score，在两个整数 cuts 中比较 $8\bmod60$ 的实际 support 和 weighted / unweighted Cauchy–Schwarz quotients。逐步加强的 signed prefix 与 marked collision fibre 界降低了两个 cuts 同时达到证书条件的阈值。Q4 则保留模 216 的 gap-24 Gaussian norm pair、两个物理 endpoints 和每个实起点，控制若干 signed conductor pieces，并定位未付的 high-$q$/high-conductor remainder。[#2885](https://github.com/Samsen879/a303656/blob/d6e3bd2c6de7cfe1dd281085f32576d045dcea3d/analysis/class8-exact-bit-onset-1402086/PROOF.md#L206) [#2976](https://github.com/Samsen879/a303656/blob/4fa2e2498a6950b401cd64a0b82f40b8e56b983c/analysis/class8-terminal-mark-joint-signed-4096/PROOF.md#L264) [#2981](https://github.com/Samsen879/a303656/blob/b382c96b921f955832888b1ab9630adcca05c14e/analysis/class8-positive-double-fibre-4096/PROOF.md#L259) [#2409](https://github.com/Samsen879/a303656/blob/c5fe212975cd75c11614f63a8005af7763f063fc/analysis/r6_webq4_physical_low_conductor_double_high/README.md#L3) [#2652](https://github.com/Samsen879/a303656/blob/94164f55fc43bdd71e0aa98fba5c7d0a78ae23b8/analysis/q4-native-high-mask-stripe/HIGH-MASK.md#L64)

## 2. 时间线与计数

按 `created_at`（UTC）排序，共 **99** 条。首条时间为 `2026-12-01T19:51:44Z`，末条为 `2026-12-02T19:21:43Z`。[#2409](https://github.com/Samsen879/a303656/blob/c5fe212975cd75c11614f63a8005af7763f063fc/analysis/r6_webq4_physical_low_conductor_double_high/README.md#L3) [#2981](https://github.com/Samsen879/a303656/blob/b382c96b921f955832888b1ab9630adcca05c14e/analysis/class8-positive-double-fibre-4096/PROOF.md#L259)

| 字段 | 冻结 ledger 计数 |
| --- | --- |
| `status` | `SPINE_CANDIDATE` 2 · `SUPPORTING` 96 · `SUPERSEDED` 1 |
| `claim_type` | `PROVED` 88 · `CONDITIONAL` 4 · `FINITE` 7 |
| `polarity` | `POSITIVE` 86 · `NEGATIVE` 11 · `NEUTRAL` 2 |

## 3. 最强结果

下列验证级别沿用冻结 ledger。引文取自对应冻结 head。

- **`PROVED` · `INDEPENDENT_REPLAY`。** 在两个原 cuts $(0,\lfloor X\rfloor]$ 与 $(\lfloor X\rfloor,\lfloor2X\rfloor]$ 上，保留原 labels、冻结 score、重复 shift 28 的不同 phase tags。用同一个 marked collision fibre 的 source/target capacities 支付 positive near harmonic tail，从每个实 $X\ge2^{4096}$ 起，两个 cuts 各自的 class-8 support 严格超过 **86.89629375%**，且实际有限 weighted quotient 严格超过实际 unweighted quotient。$B=4096$ 的 direct budget margin 下端是 `0.000002502641108658`。#2985 记录独立的全链冷复跑。引文 `over 86.89629375% support`。[#2981](https://github.com/Samsen879/a303656/blob/b382c96b921f955832888b1ab9630adcca05c14e/analysis/class8-positive-double-fibre-4096/PROOF.md#L259) [#2985](https://github.com/Samsen879/a303656/blob/0ef67563dd1eb90e93ac0a0aee4d6c9cec4e3733/analysis/wave387-class8-positive-double-fibre-audit/INDEX.txt#L5)
- **`PROVED` · `INDEPENDENT_REPLAY`。** 同样的原 cuts 和 weights 下，以 terminal marks 联接及共用 signed normalization，实际 quotient 比较从 $X\ge2^{4096}$ 起成立。直接 support 与严格比较同时成立的旧阈值为 $2^{6144}$，其 class-8 floor 超过 **87.04178480%**。#2983 记录独立复验。引文 `support exceeding **87.04178480%**`。[#2976](https://github.com/Samsen879/a303656/blob/4fa2e2498a6950b401cd64a0b82f40b8e56b983c/analysis/class8-terminal-mark-joint-signed-4096/PROOF.md#L264) [#2983](https://github.com/Samsen879/a303656/blob/7952ee4521344be2b8f20c3f6a6b0edc42688e0a/analysis/wave386-class8-terminal-mark-audit/INDEX.txt#L19)
- **`PROVED` · `SELF_CHECK`。** 两个原 cuts、旧 fixed split 及其原 weights 下，逐整数 bit-length 算出 1,402,085 未过、1,402,086 首过。每个实 $X\ge2^{1402086}$，两 cut 的 class-8 support 都超过 **86.8%**，实际 weighted quotient 也严格较大。首过处的 support 下端为 `0.868000000439946046`，阈值只针对该固定 ledger 和 split。引文 `This is the first half-line`。[#2885](https://github.com/Samsen879/a303656/blob/d6e3bd2c6de7cfe1dd281085f32576d045dcea3d/analysis/class8-exact-bit-onset-1402086/PROOF.md#L206)
- **`PROVED` · `SELF_CHECK`。** Q4 在原 mod-216 两相位、固定 gap 24 和真实 endpoints 下给出 shared-prime conductor interface。档内 divisor-moment 核对将 low-conductor $q$-block 的 $\ell^1$ 界从 $B(\log X)^{19}$ 改到 $B(\log X)^{18}$。同时定位真实 double-high variation 障碍。引文 `sharpens the low-conductor bound from B(log X)^19 to B(log X)^18`。[#2409](https://github.com/Samsen879/a303656/blob/c5fe212975cd75c11614f63a8005af7763f063fc/analysis/r6_webq4_physical_low_conductor_double_high/README.md#L3)
- **`PROVED` · `SELF_CHECK`。** Q4 原 signed high-mask 族给出绝对预算多出的指数 $27/80$。在明确的较窄 signed stripe，CRT 与 squarefree-private two-shift 界另给 $O_\epsilon(X^{-9/320+\epsilon})$ 的相对节省。引文 `This only rules out a strategy that replaces the signed tail by an absolute coefficient budget`。[#2652](https://github.com/Samsen879/a303656/blob/94164f55fc43bdd71e0aa98fba5c7d0a78ae23b8/analysis/q4-native-high-mask-stripe/HIGH-MASK.md#L64)

## 4. 负结果与障碍

- Class 8 的单侧 marked-fibre capacity 在 $B=4096$ 仍欠 direct support，双侧联接才取得正 margin。旧 per-phase 单余项也有 native 反控，后续修正保留 parity-coupled widths。[#2927](https://github.com/Samsen879/a303656/blob/ac9e5ca4edab075dba711b151858ebb687bda690/analysis/class8-parity-row-width-onset-182299/README.md#L1) [#2981](https://github.com/Samsen879/a303656/blob/b382c96b921f955832888b1ab9630adcca05c14e/analysis/class8-positive-double-fibre-4096/PROOF.md#L259)
- Q4 的 total variation / absolute coefficient budget 遭遇真实 high-$q$ 与 high-conductor 障碍。已付的 smooth/intermediate bands 有各自范围，跨 $q$ 的 signed cancellation 仍缺。[#2409](https://github.com/Samsen879/a303656/blob/c5fe212975cd75c11614f63a8005af7763f063fc/analysis/r6_webq4_physical_low_conductor_double_high/README.md#L3) [#2423](https://github.com/Samsen879/a303656/blob/4230fa302674d774816f3a0f7d2ad047c2fda462/analysis/q4-native-pointwise-sharp-intermediate-band/README.md#L5) [#2430](https://github.com/Samsen879/a303656/blob/9527dedc8145ec36298878aa70c53e868ff3ee45/analysis/native-q4-smooth-band-full-modulus-completion/README.md#L5) [#2652](https://github.com/Samsen879/a303656/blob/94164f55fc43bdd71e0aa98fba5c7d0a78ae23b8/analysis/q4-native-high-mask-stripe/HIGH-MASK.md#L64)
- Q4 的有限 $p$-adic trace 结果依赖 origin spectrum 和两类 primitive double-collision excisions 才能作 Frobenius 解释。infinity correction 仍待求值。[#2708](https://github.com/Samsen879/a303656/blob/a46ae173b08dc8735ff425c3ffcbba2779fc8abb/analysis/q4-finite-excised-trace-coefficients/README.md#L3)

## 5. Frontier

按冻结规则共有 **98** 条合格项。按 `created_at` 列最新四条，完整筛选命令见 [REPLAY.md](REPLAY.md)。

- 两个原 cuts 的 $2^{4096}$ joint certificate 与 **86.89629375%** floor。[#2981](https://github.com/Samsen879/a303656/blob/b382c96b921f955832888b1ab9630adcca05c14e/analysis/class8-positive-double-fibre-4096/PROOF.md#L259)
- signed 比较已从 $2^{4096}$ 开始，旧 joint floor **87.04178480%** 从 $2^{6144}$ 开始。[#2976](https://github.com/Samsen879/a303656/blob/4fa2e2498a6950b401cd64a0b82f40b8e56b983c/analysis/class8-terminal-mark-joint-signed-4096/PROOF.md#L264)
- typed near/far charges 把 **87.15493516%** 的统一 joint floor 推到 $2^{8192}$。每个 cut 在其自身 $8192\le B\le16383$ 的 early block 内有 **87.63765077%** floor。[#2972](https://github.com/Samsen879/a303656/blob/2bf5d805c45d6b1613f7f7298ffa2747bcea1299/analysis/class8-earlier-block-8192/PROOF.md#L222)
- separate signed fibre axes 先在 $2^{16384}$ 取得两 cuts 的严格比较与 **87.15493516%** floor。[#2967](https://github.com/Samsen879/a303656/blob/1a2d2433952577eb08a02be0fea971c5c6022020/analysis/class8-balanced-signed-prefix-16384/PROOF.md#L231)

## 6. 核心障碍

- LP / joint-nonregular primes · none。
- (N) / Proposition H · none。
- Pointwise every-$n$ · Class 8 给固定 class 与两个 cuts 的 support proportion。Q4 研究原 gap-24 两相位的逐起点 signed remainder，尚缺完整 signed cross-$q$ 控制和临界 Boolean 界。两者都只覆盖各自的整数层问题。[#2409](https://github.com/Samsen879/a303656/blob/c5fe212975cd75c11614f63a8005af7763f063fc/analysis/r6_webq4_physical_low_conductor_double_high/README.md#L3) [#2652](https://github.com/Samsen879/a303656/blob/94164f55fc43bdd71e0aa98fba5c7d0a78ae23b8/analysis/q4-native-high-mask-stripe/HIGH-MASK.md#L64) [#2981](https://github.com/Samsen879/a303656/blob/b382c96b921f955832888b1ab9630adcca05c14e/analysis/class8-positive-double-fibre-4096/PROOF.md#L259) [#2985](https://github.com/Samsen879/a303656/blob/0ef67563dd1eb90e93ac0a0aee4d6c9cec4e3733/analysis/wave387-class8-positive-double-fibre-audit/INDEX.txt#L5)

## 7. 路线状态

**ACTIVE。** Class 8 的两 cut joint threshold 已降到 $2^{4096}$，较晚阈值保留更强的 support floor。Q4 的指定 conductor pieces 已有界，double-high signed remainder 仍开放。[#2409](https://github.com/Samsen879/a303656/blob/c5fe212975cd75c11614f63a8005af7763f063fc/analysis/r6_webq4_physical_low_conductor_double_high/README.md#L3) [#2652](https://github.com/Samsen879/a303656/blob/94164f55fc43bdd71e0aa98fba5c7d0a78ae23b8/analysis/q4-native-high-mask-stripe/HIGH-MASK.md#L64) [#2976](https://github.com/Samsen879/a303656/blob/4fa2e2498a6950b401cd64a0b82f40b8e56b983c/analysis/class8-terminal-mark-joint-signed-4096/PROOF.md#L264) [#2981](https://github.com/Samsen879/a303656/blob/b382c96b921f955832888b1ab9630adcca05c14e/analysis/class8-positive-double-fibre-4096/PROOF.md#L259)

## 8. 建议处置

- **Spine 候选** · 优先审阅 class-8 最早 joint threshold 的证书及其 signed predecessor 和独立审计。Q4 的原生 conductor interface 与 double-high 障碍可作为 GAP24 证明接口保留。[#2981](https://github.com/Samsen879/a303656/blob/b382c96b921f955832888b1ab9630adcca05c14e/analysis/class8-positive-double-fibre-4096/PROOF.md#L259) [#2976](https://github.com/Samsen879/a303656/blob/4fa2e2498a6950b401cd64a0b82f40b8e56b983c/analysis/class8-terminal-mark-joint-signed-4096/PROOF.md#L264) [#2985](https://github.com/Samsen879/a303656/blob/0ef67563dd1eb90e93ac0a0aee4d6c9cec4e3733/analysis/wave387-class8-positive-double-fibre-audit/INDEX.txt#L5) [#2409](https://github.com/Samsen879/a303656/blob/c5fe212975cd75c11614f63a8005af7763f063fc/analysis/r6_webq4_physical_low_conductor_double_high/README.md#L3)
- **保留记录** · 保留旧 fixed-split onset、各较强 support floors、Q4 的局部频带和 high-mask 证明。[#2885](https://github.com/Samsen879/a303656/blob/d6e3bd2c6de7cfe1dd281085f32576d045dcea3d/analysis/class8-exact-bit-onset-1402086/PROOF.md#L206) [#2967](https://github.com/Samsen879/a303656/blob/1a2d2433952577eb08a02be0fea971c5c6022020/analysis/class8-balanced-signed-prefix-16384/PROOF.md#L231) [#2972](https://github.com/Samsen879/a303656/blob/2bf5d805c45d6b1613f7f7298ffa2747bcea1299/analysis/class8-earlier-block-8192/PROOF.md#L222) [#2423](https://github.com/Samsen879/a303656/blob/4230fa302674d774816f3a0f7d2ad047c2fda462/analysis/q4-native-pointwise-sharp-intermediate-band/README.md#L5) [#2430](https://github.com/Samsen879/a303656/blob/9527dedc8145ec36298878aa70c53e868ff3ee45/analysis/native-q4-smooth-band-full-modulus-completion/README.md#L5) [#2652](https://github.com/Samsen879/a303656/blob/94164f55fc43bdd71e0aa98fba5c7d0a78ae23b8/analysis/q4-native-high-mask-stripe/HIGH-MASK.md#L64)
- **Archive 候选** · #2472 的已替代版本，链接到保留的 #2475。[#2472](https://github.com/Samsen879/a303656/blob/ddf68e5b9bb6ab4c47325ad73d6ac65d0612da73/analysis/q4-shared-58-character-exact/README.md#L11) [#2475](https://github.com/Samsen879/a303656/blob/69d20bd1d3dd6cfe2c053bd054485ed487a83507/analysis/q4-rational-shared-period-exact/README.md#L3)

## Ledger disagreements

沿用 ledger 的分类。#2652 的 digest 主文件属于较早的 boundary-pair 工作，high-tail 证据取自同一冻结 head 的 `HIGH-MASK.md`。#2654 的 ledger 记录 checker 预期的 sibling 目录在该 head 缺失，仍以文字结果为限。#2430 将 turning radius 改为 $X^{-13/6000}$，原 $O(HX^{-1/200})$ 目标仍未达到。[#2652](https://github.com/Samsen879/a303656/blob/94164f55fc43bdd71e0aa98fba5c7d0a78ae23b8/analysis/q4-native-high-mask-stripe/HIGH-MASK.md#L64) [#2654](https://github.com/Samsen879/a303656/blob/f5b4337fee0ac3e49276ed529e7d67ed62021b7a/analysis/q4-wider-signed-high-stripe/WIDER-STRIPE.md#L5) [#2430](https://github.com/Samsen879/a303656/blob/9527dedc8145ec36298878aa70c53e868ff3ee45/analysis/native-q4-smooth-band-full-modulus-completion/README.md#L5)
