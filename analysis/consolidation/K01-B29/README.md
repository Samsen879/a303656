# K01-B29 台账第一轮

按冻结种子 `0edeb6280e93a646435948b27e6ac60c786fc49a` 的 B29 顺序记录了全部 79 个 PR。任务分支基于 `consolidation/integration` 的 `664e20228a2380a40df3bd47b4452e0848481521`。逐条核对 digest，并将拉取的 79 个 PR head 与冻结的 `head_sha` 比较。台账记录 161 条逐字证据。历史 checker 的命令仅作为来源记录，复验执行的是冻结台账校验器和文件校验和。

## 计数

| 字段 | 值及计数 |
| --- | --- |
| `status` | `SUPPORTING` 77，`SPINE_CANDIDATE` 2，`SUPERSEDED` 0，`DUPLICATE` 0，`DRIFT` 0，`ABANDONED` 0，`INFRA` 0 |
| `claim_type` | `PROVED` 77，`CONDITIONAL` 1，`FINITE` 1，`OBSERVATIONAL` 0，`HEURISTIC` 0，`UNKNOWN` 0，`NONE` 0 |
| `polarity` | `POSITIVE` 56，`NEGATIVE` 23，`NEUTRAL` 0 |
| `route` | `BOOLEAN_SIEVE` 70，`LOCAL_POSITIVITY` 6，`TRANSFER_DENSITY` 1，`ALGEBRAIC` 1，`CLASS8_Q4` 1 |

## SPINE_CANDIDATE

- #1422 在同一 native box 上将有真素数的一侧保留到 prime + P3，是本批已证的最强 relaxed count，moving-conductor 的误差预算还支撑 #1427、#1432 和 #1435。
- #2063 用修正后的 square-root cutoff 给出对 moving shifts 一致的实际 two-norm 下界，#2065 的 factorial moments 以此为输入。

## 跨批替代线索

本批证据没有给出值得报告的跨批替代。批内 #1117、#1292、#1422、#1435 分别扩大 #1114、#1289、#1405、#1432 的适用范围或改进界限，并沿用被引用结果的分解、权重或余项预算。

## route_proposal

0 条。#1084、#1085、#1087、#1088、#1095、#1096 的主对象是 shared-exponent Haar profile，归入 `LOCAL_POSITIVITY`。#1156 以全标签 Gaussian-to-Boolean 下尾转移为主，归入 `TRANSFER_DENSITY`。#1549 的主对象是 Fano endpoint，归入 `ALGEBRAIC`。#2552 的硬频扣项属于 Q4，归入 `CLASS8_Q4`。

## 容易误判的记录

- #894、#899、#1003 在同一类 signed prime-pair 问题中作用不同。Type I 消去和 companion projection 缩减待估项。#899 的有限复验反驳逐纤维丢弃 full primitive conductor，仍容许不同模数相消。#899 的主分类为 `FINITE`，解析恒等式说明反例的适用范围。
- #1071 的 sharp aggregate error 限制通过全局总误差改进来解决下尾，主结论为 `NEGATIVE`。#1077 证明的是各 residue slice 的归约条件，#1078 证明实际正比例下界。后两项都没有给出 density one。
- #1080、#1100、#1103 分别反驳 unconditional centering、任意固定模数 centering 和指定的单独增长 3-adic centering。#1097 的真 cross-block 零余项、#1104 的可计算增长支撑、#1107 与 #1109 的区域消去都缩小待估范围。
- #1084 的正性属于 hybrid profile。#1085 的 posterior 反控是更强 tail bound 的附带结果。#1087、#1088、#1095、#1096 分别缩小 refinement 风险、prefix escape 和 mixed-conductor entry 的问题。#1088 的 all-full-prefix 变体另需可提升底数假设。完整 profile 的正性和实际整数 residual 仍开放。
- #1112 的不同高度窗反例发生在长 lcm 中挑出的 divisor block。#1114 与 #1117 对 true Boolean operator 的确切截断和二阶误差是后续独立进展，完整 low-prime residual 仍开放。
- #1120 的 fixed-residue 条件均值系数与 omitted-prime 方差下界有不同作用。#1125 已通过 valuation matching 支付指定混合项，粗中心化的负主项属于附带反控。#1128 清掉大 cofactor gcd，剩余符合兼容条件的低 gcd affine correlation。#1130 反驳不分权重的 lane 合并，#1133、#1137 反驳以 fixed-depth sieve 或单个 scalar 替代真实布尔相关。
- #1145、#1147 是固定 cofactor 或 product-class fibre 的 Fourier 障碍，#1150、#1153 证明实际符号可配对消去。#1155 给出这种 power-thin 配对的覆盖上限。完整双远带符号和仍开放。
- #1156 的转移不等式及 sharp trim exponent 已证，Gaussian 下尾输入仍开放。#1288 的短高度 exact bridge 附带零密度覆盖障碍。#1289 的 exact defect 与 #1292 的 factorial-moment bound 支持有限面板转移，仍要控制有限计数偏低的目标。
- #1297 的增长下界只针对稀疏目标。#1309 反驳两个固定 label family 的统一正倍数自然尺度下界，#1314 给出 moving CRT cell 中的均值压缩。两者都没有推出正密度的实际零事件。
- #1315 的 `L²` martingale 主对象是条件均值。#1323 控制 true count 和 near-root panel 的差，#1329 将主阶问题进一步化为一个真实均方余项。实际 count 的 `L²` 收敛仍未决。
- #1378、#1381、#1388 是原 residual 的删减、配对或逐行符号结果。#1393 精确隔离联合素性条件。#1398 虽题为 audit，仍给出实际双素数计数上界及正的参考首项，保留 `PROVED`。局部参考的正性没有给出实际联合素数下界。
- #1402、#1405、#1422 的 P8、P5、P3 是逐步收紧的实际 relaxed counts。#1408、#1417、#1427 限制的是指定筛证书。#1413 的 high-mark 改进与 #1417 的 low-mark 障碍适用区间不同。#1432、#1435 已支付指定 P2 角区，所需的 signed tail 仍未证。
- #1549 证明任意有限 inert panel 的 scaling，并复验一条实际 norm 与 332,398 个 inert-prime gates。其余六条全局 norm 仍未定。
- #1657 证明实际 weighted count 与固定筛幸存权重分离。#1662、#1755、#2087 提供应保留的主阶方差项，其中 #2087 明确反驳以平方均值为 full-fiber pair 主项。#1668 的正比例结论逐个针对预先固定的 late-prime CRT cell。
- #1814 反驳保留构造所得 lattice-line 质量的低重数截断，实际低重数 norm-pair 可能落在构造外。#1917 的联合正支撑依赖 #1819，新的固定矩与 truncation bound 有独立证明。
- #1920 和 #1954 的 PR body 用了 candidate，head 均有给出完整论证的正文，按 `PROVED`、`MEDIUM` 记录，独立解析复核仍待完成。#2013 的 soft mass cap 已证，实际 Boolean pair 下界还需要未证的一阶矩输入，因此记为 `CONDITIONAL`。
- #2063 纠正原筛截断，fixed-modulus 下界成立。#2065 在固定 live address 中证明高阶矩与正比例命中。#2084 控制 polylogarithmic moving modulus 中的 correlated label fiber，正比例结论需要保留固定比例的标签。
- #2105、#2262、#2279 的主结果分别支付 inert-square tail、fused endpoint slope 和非平凡 full resonances。反控或仍有主阶的分量已记入各行 `notes`。#2262、#2279 的相关解析估计仍待独立复核。#2552 证明指定 Q4 扣项的界，保留 `(x,M)=1`，未过滤的主项仍开放。

## 复验

从仓库根目录执行 `REPLAY.md` 中的命令。严格校验器返回 79 行、0 errors、0 warnings。

```text
=== TASK CARD ===
Task: K01-B29
Result (one sentence): 完成 B29 全部 PR 的第一轮台账判定，记录 2 条 SPINE_CANDIDATE。
Exact scope (which PRs or files, how many): 冻结 B29 的 79 个 PR，分析目录 analysis/consolidation/K01-B29/ 内的 4 个文件。
Validator result (errors / warnings): 0 / 0
Mismatches / failures / UNKNOWN items: 0 个缺行、0 个冻结 head 不一致、0 个 UNKNOWN。#2013 有 1 个未证一阶矩前提。独立解析复核待定的条目见正文。
How to verify (one command): python3 analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B29 --repo . --strict analysis/consolidation/K01-B29/rows.jsonl
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
```
