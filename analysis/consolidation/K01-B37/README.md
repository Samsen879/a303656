# K01-B37 · Ledger pass 1

按照冻结种子 `0edeb6280e93a646435948b27e6ac60c786fc49a` 的 B37 顺序，逐条核对 107 个 PR 的主张、适用范围、依赖和引文。分支基于开始时的 integration head `5a52ac854da5bc5c3b6f9a26ae62d31a64cde3ce`。每行保留全部 seed 字段。两条记录的引文需要读取冻结 PR head，见 [REPLAY.md](REPLAY.md)。

## 计数

| 字段 | 枚举及条数 |
| --- | --- |
| `status` | `SPINE_CANDIDATE` 6，`SUPPORTING` 89，`SUPERSEDED` 1，`DUPLICATE` 0，`DRIFT` 0，`ABANDONED` 0，`INFRA` 11 |
| `claim_type` | `PROVED` 80，`CONDITIONAL` 2，`FINITE` 14，`OBSERVATIONAL` 0，`HEURISTIC` 0，`UNKNOWN` 0，`NONE` 11 |
| `polarity` | `POSITIVE` 80，`NEGATIVE` 16，`NEUTRAL` 11 |

`#2098`、`#3452` 和 `#3521` 的排除缩小了各自主张范围内的候选空间，归为 `POSITIVE`。`#2341`、`#2385` 和 `#3451` 分别给出 minorant、rowwise suppression 和单连通 interval 方法的限制，归为 `NEGATIVE`。纯 replay 和 index 归为 `NEUTRAL`。

## SPINE_CANDIDATE

- #2341 给出 critical gap-24 的逐窗口反例，封住 true Brun convolution-power pointwise minorant。
- #2646 在原始分母和完整 modulus 下认证较早 all-real onset 的两种严格 exception cap。
- #2752 给出 ordinary second moment leading constant 的严格区间和相应 Cauchy–Schwarz support 下界。
- #2773 补齐 even half-gap 的两个 canonical parity chart，使 mod-3 pair kernel 与已有 odd cases 覆盖所有原始偶数 gap。
- #2805 给出两个原始整数窗口上完整 labelled third moment 的匹配量级，并保留原始标签、重合 shift 和 mod-9 条件。
- #3395 给出完整 reduced-conductor Gaussian endpoint transport，支撑保留所有 Fourier block 和原始标签的 raw mixed transfer。

## 替代关系

批内 #2765 的宽范围 mod-3 结果覆盖 #2763 的短 gap 命题，台账中已双向记录。#2140 复验 #2120 的 52 个 address class 和 276 个 target，同时认证一个不相交的新域。#2671 复用 #2663 的七道 gate，#2809 复用 #2780 的 first profile。

跨批线索供 K03 核对。

- #3395 may supersede #2625（仅指 raw mixed endpoint 的 conductor-cut 环节。clipped signed budget 仍需核对）。

## Route proposals

无。所有行均可归入冻结 taxonomy。

## 边界判定与未决范围

- #2096 的有限相容性依赖 nonflatness。4791 个素数的检查与 one-point transfer 各有适用范围，完整 martingale positivity 仍缺条件。#2099 证明的是 good-prime profile 的 positivity。
- #2101 改进 mixed-cofactor marked tail，保留旧框架，也仍缺有效 onset。#2108 的首要结论是固定幂 cutoff 的 false-positive contribution 达到主阶，随 cutoff 接近平方根才缩小。#2116 主记 unweighted signed saving，同时记录 adaptive binary weight 反例。
- #2103 的主结果是冻结 opposite-boundary stock 的有限排除，dyadic quotient 可复用。#2112 和 #2133 的主结果是 physical phase law，分别另有 double-split 排除和两块跨界的有限检查。#2117 的 invariant 排除的是两端点之间的 single-piece path。
- #2140 同时复验旧结果并给出新域的有限排除。完整 72-variable 系统仍未判定，超出普通高度的控制点不扩张有限排除范围。
- #2150 的严格正 infimum 部分支持 omitted-conductor refund，数值仍达不到 s=75 gate。#2205 有针对具体残差表的最小 modulus 证明，因此记为有限数学结果。#2265 的主产物是固定 witness 的 Lean proof。
- #2316 的 odd edge cancellation 和 oldspace reduction 已给出，even newspace 与共同 discrepancy 仍待控制。#2323 给出 almost-every-start 的解析推导并附有限控制，原稿仍待第二次完整解析复验。#2332 和 #2337 主记有 omission 或 centering 预算的 common-start theorem，同时保留有限 switching 和两相宽带反例。
- #2344 的 s=65 数值蕴含依赖完整 omitted tail 至多 `1806/10^18`。#2352 主记固定 profile 无法靠 recentering 支付 off-`Q` charge，有限 prefix score 的优化另记。#2353–#2379 的各项 signed estimate 仅支付各自区域。
- #2398 区分全部有限 origin rectangle 与 eventual stationary support。#2405 的 mod-5 排除仅覆盖原始指定 H91 charts，辅助 genus-2 rank 仍未核实。#2407 证明 auxiliary polynomial family 的方法障碍，literal C 仍为 `UNKNOWN`。
- #2663、#2671 的频率以 exponent rectangles 为分母，序列密度仍未决。#2710 只给最大 witness count 的稀疏子序列量级。#2752 的 support bound 和 #2809 的 sharp allocation 各有独立适用范围，后者继续增益依赖额外 lower third input。
- #2794 给出明确的 rank 分解和部分 bounds，general rank-two aggregation 仍开。pair-product 反例作为次结果。#2807 的首要障碍是 raw fourth moment 发散，off-diagonal budget 仍可供 clipping 使用。
- #2847 的 pair error constant 是有效但保守的上界。#2856 尚未支付尾部，#2860 完成的是固定 class 8 的两个物理 cuts。
- #3426 超出既有复验，新增 121 个固定 chart 的有限 transport。#3444 证明两组必要 floor congruences，实际选中 residues 和两个 third norms 仍未决。#3451 证明单连通 interval 的精度下限。#3452 仅排除 valuation-one 的固定点，valuation-two 点只通过局部检查。
- #3449 主产物为原始单整数 checker，八个接受示例中没有原始 counterexample certificate。#3496 主记任意冻结菜单的 CRT 障碍，另有两族显式成功和可复验的 AP checker。#3498 的 polynomial induction 覆盖固定 recurrence，#3521 的 all-height 排除只覆盖至多两个 inert primes 加 Q4 的潜在反例。
- #3459 主记 conditional Haar projection 的 lcm 修正，朴素 subtraction 反例为次结果。#3464 的原始有限 schedule counterexample 揭示了非单调 carry。两个结果均未给出 physical finite-onset cap。

=== TASK CARD ===
Task: K01-B37
Result (one sentence): B37 的 107 个 PR 均完成 ledger pass 1。
Exact scope (which PRs or files, how many): 冻结 B37 的全部 107 个 PR，交付 README.md、rows.jsonl、REPLAY.md 和 SHA256SUMS。
Validator result (errors / warnings): 0 / 0。
Mismatches / failures / UNKNOWN items: 缺行 0，`claim_type=UNKNOWN` 0，原 PR 中的未决子问题见上文。
How to verify (one command): `bash -e -c 'git fetch --no-tags origin +refs/pull/3496/head:refs/pr/3496 +refs/pull/3498/head:refs/pr/3498 && python3 -B analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B37 --repo . --strict analysis/consolidation/K01-B37/rows.jsonl && cd analysis/consolidation/K01-B37 && sha256sum -c SHA256SUMS'`
Out-of-scope leads (at most 3 lines): K03 可核对 #3395 是否仅替代 #2625 的 raw mixed endpoint 环节。
=== END CARD ===
