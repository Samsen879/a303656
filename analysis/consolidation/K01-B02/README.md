# K01-B02 · Ledger pass 1

逐条阅读并分类冻结批次 B02 的 132 个 PR，按 seed 的顺序分 8 段保存到 [rows.jsonl](rows.jsonl)，保留全部 seed fields。冻结种子为 `consolidation-seed` / `0edeb6280e93a646435948b27e6ac60c786fc49a`，任务分支起点为 `consolidation/integration` 的 `23f358508c808029a8ae1f2e13c37e2a02c99447`。9 个 PR 的部分引文需要由冻结 head 校验，所需 refs 见 [REPLAY.md](REPLAY.md)。`verification` 记录来源所附或明确引用的审查与 replay。本轮执行了 ledger validator 和交付文件检查。

## 数量

| 字段 | 分类及行数 |
| --- | --- |
| `status` | `SPINE_CANDIDATE` 3，`SUPPORTING` 59，`SUPERSEDED` 1，`DUPLICATE` 0，`DRIFT` 0，`ABANDONED` 0，`INFRA` 69 |
| `claim_type` | `PROVED` 51，`CONDITIONAL` 3，`FINITE` 9，`OBSERVATIONAL` 0，`HEURISTIC` 0，`UNKNOWN` 0，`NONE` 69 |
| `polarity` | `POSITIVE` 16，`NEGATIVE` 46，`NEUTRAL` 70 |

## SPINE_CANDIDATE

- #17 给出 admitted C=1 simultaneous certificate 至少需要七个 original nonregular primes 的必要界，#20 对这一界作了另一条证明与 replay，后续极值分析以七根为起点。
- #24 给出七根极值情形的 pure-3 frontier 与 disjoint regular basins，后续 B7、B31 分析使用这一 normal form。
- #50 汇集 ACP reduction、pure-model 147-fibre bound 及 fractional covering barrier，由 Wave 3 和 #3737 核对。一般 R(146) 继续依赖 C21 (H1)/(H2)。

## K03 替换线索

- #7 明确将同批 #9 的 inverse theorem 整合为一套 normal-Git package，并择入已复算的对抗样例。账本已双向登记。
- #2813 may supersede #2809。#787 的 index 回读称后者的 conditional clipping route 有后续改进，K03 需核对门槛适用范围及旧论证复用。
- #3426 may supersede #3421。#3431 将 #3426 描述为 121 个固定 chart 的完成版组合，覆盖范围可能包含 #3421 的两个 chart。K03 需核对全族论证是否仍使用 #3421 的逐 chart 构造。

## Route proposals

无 `OTHER`，无 `route_proposal`。早期 C=1 的 Phase I 条件结构及其 order-279 关闭均归入 `EARLY_PHASES`。#3322、#3331、#3478 的 literal marked-label／height 结果归入 `NATIVE_MISC`。#42 的 Phase I–K2 资产汇编归入 `META`。

## 边界判断和已知问题

- #3 的 regular-lift no-go 限于有限 local-mask 类，前两个 anchors 就足以取得该结论。来源记录三个 packaging 问题，涉及停止的脚本硬编码输出路径、compact ZIP 有意省略 README 所提的 `raw_gzip/`、runner 缺少 NumPy 时失败过晚。审计记录第一个问题并修正后两个交付边界。
- #5 的来源只提供可核对的内部 payload，外层 ZIP 不可用。#6 修正旧版 T2 在 `K_2=2`、`2∤U` 时遗漏的常量障碍。
- #8 对 arbitrary finite residual predicates 的 elimination tree 给出完整证明。对能留在 admitted row grammar 的较强结论，选择 `CONDITIONAL`，条件为 hereditary exact shell decomposability。67/20771 反例中 mass budget 为 1、实际 union density 为 66/67。
- #9 的正文索引附带可重组的完整证明包，因 #7 明确整合而判为 `SUPERSEDED`。#12 的 arithmetic realization 固定单个 lower fibre。#13 证明较广的 provenance-cylinder closure，并给出 row-only closure 的反例。
- #14 的 no-go 要求 free coordinate。#15 证明 survivor dichotomy，强版本 actual synchronization H1/H2 仍开放。#16 的 Kraft inequality 需要 ancestor proviso，分别 matching 或 fractional feasibility 不能给出 integral paired allocation。
- #17、#19、#20 的七根下界保留各自作用。#19 有不同的 guard-release 证明，原 direct-Hall 命题存在 actual boundary singleton 反例。账本在 #17 的 `verification_refs` 中登记 #20 的重证与独立实现。#20 披露其使用同一会话及执行环境。
- #18 的主项为 P4 的 subclass no-go。包含 two-adic boundary 的实例反驳无边界限定的 pooled-lower no-go。P5 的 actual seed 尚未实例化。#21 的 H 统一两个充分机制，例子仍可由旧计划完成。#22、#27 的 global-state 障碍只处理相应的 pooled/frozen 条件，保留先前 whole-cover no-go 的归属。#23 的 provenance 约束与 #26 的 charging 仍容许终端七义务。
- #28、#30、#34、#35 具有完整的结构结论，各自的 actual B7/B31 存在或空集问题仍开放。#29、#31、#36、#37 的主项归 `FINITE`，分别对应有界链证据、48 个 orders 的部分关闭、r43 因子证书和四顶点清单。#29 的七条完整链、#31/#36 的 903 与 1806、#37 的全部 serial states 仍开放。
- #32 的全奇 31-basin 必要性有证明，任意 branching 的反向构造要求给定七个 actual nonregular terminals，因此整行选 `CONDITIONAL`。#33 的来源阅读有缺口，variable-base 反例适用 base 2882381。#34–#37 均报告 Phase E ZIP 不可用或原 factor manifests 未认证，结论按报告所述独立重建和可验证范围记录。
- #38 证明已有七根证书内部的 B7 原始来源唯一。strict SQD 和外部实际替换根仍开放，有限模型的 nonregular endpoints 为形式对象。#39 的 auxiliary-source audit 未完成，variable-base 反例只约束指定 invariants。#40 的两个报告共享证明与代码，引用的外部有限搜索未重跑，八个 terminal indices 仍开放。
- #41 的 N=8/N=9 模板依赖指定端点及 common state，实际三根 ledger 是失败控制。#44 的 exact factorization 关闭冻结 I7/N=9 子结构，保留 #41 的其他结构。#42 只汇编已有 assets，ML-K2 仍开放。#43 的归类依据 norm-5 法的固定范数障碍，其他 move families 超出该定理。
- #57 主分类采用 PR 所附有限边界 replay，记为 `MEDIUM`。所报 29-prime 下界缺完整 proof archive，附带 checker 只覆盖指定边界与后续控制。
- #2369 虽称 index，正文给出固定 D13 库的 236 个 joint keys 的完整唯一性检查。#3003 的 one-split 推导保持 #3000 的 variation bound，归入审查。#3308 的 Pareto envelope 是冻结的已有界比较。#3322、#3331 则各有新的 scoped height obstruction。
- #3376、#3379、#3391、#3431、#3481 的新控制检查原结论及其 scope。#3382 另给出 original window 的 missing-deletion 反例，判 `FINITE`。#3384、#3387 有 all-depth lifting 证明，判 `PROVED`。
- #3408 是 121 个冻结表上的 signed transport。#3411 约束固定 horizontal map，#3416 恢复两个指定平面的高位，#3421 在两个指定 charts 实现原始坐标的全根配对。#3466 只关闭一个 depth-14 root class，#3482 给出固定 chart family 的新 involution。
- #3470 的 (\mathbb Q_{11}) norm 控制与 global function-field obstruction 分层。#3473 的密度属于原 Pell 指标集合，#3476 的 sharpness 只适用于两个指定 disks 和两项 local tests，#3478 的瓶颈只适用于连续 binomial prefix 的 raw tail enclosure。
- #3486、#3490、#3493 分别处理固定 pair 的双端点 projection、stationary label aggregate、以及固定 target 与独立高位的条件化。#3503 的 sharpness 属于 nonnegative real arrays。#3506 只排除指定 payment。#3511、#3514 保留待付的 signed errors。这些结果不足以登记新的 effective onset。
- #3527–#3718 范围内归为 `INFRA` 的汇总 PR 以该 PR 的 provenance、replay 和 scope 为主，数学归属保留在 source PR。#3680 明示本地无 Lean，冷编译引用来源记录。#3737 是外部 referee report，一般 R(146) 和 #212 的数值依赖按其原范围记录。

## TASK CARD

=== TASK CARD ===
Task: K01-B02
Result (one sentence): 已按 PR 顺序完成 B02 的 pass 1 ledger。
Exact scope (which PRs or files, how many): 冻结 batch B02 中全部 132 个 PR，范围以 `batches.json` 的 B02 集合为准。
Validator result (errors / warnings): 0 / 0。
Mismatches / failures / UNKNOWN items: seed fields 无 mismatch，缺行 0，UNKNOWN 0。需要从冻结 head 核验的 9 个 PR 及各项 scope 限制已记录。
How to verify (one command): ``bash -e -o pipefail <(sed -n '/^```bash$/,/^```$/ { /^```/d; p; }' analysis/consolidation/K01-B02/REPLAY.md)``
Out-of-scope leads (at most 3 lines): K03 的两个跨批替换候选见上文。
=== END CARD ===
