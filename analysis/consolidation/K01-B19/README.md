# K01-B19 · 第一轮 ledger

按冻结清单的 PR 顺序阅读 B19 的 126 份 digest。对摘要里量词、作用域或结果不清楚的条目，查阅该 PR 的冻结 head 文件。每条记录保留 seed 字段，并附至少一处逐字引文。所有条目归入 `D13`。冻结 seed 为 `0edeb6280e93a646435948b27e6ac60c786fc49a`，任务分支起点为 `consolidation/integration` 的 `5fc506820ebaef13a272f23b92ad4aecf6681f9c`。

| 字段 | 精确计数 |
|---|---|
| `status` | `SPINE_CANDIDATE` 1，`SUPPORTING` 125，其余 0 |
| `claim_type` | `FINITE` 100，`PROVED` 26，其余 0 |
| `polarity` | `POSITIVE` 116，`NEGATIVE` 4，`NEUTRAL` 6 |
| `verification` | `SELF_CHECK` 125，`INDEPENDENT_REPLAY` 1 |
| `confidence` | `HIGH` 123，`MEDIUM` 3 |

严格校验覆盖 126 条，0 errors、0 warnings。分类中的数学复验等级取自 PR 证据。此次执行的是 ledger 校验和交付文件的 SHA-256 校验。复验所需的冻结 PR heads 与命令见 [REPLAY.md](REPLAY.md)。

## Polarity 复核

按冻结 §3.3 逐条复核 126 个 PR。99 条由 `NEGATIVE` 改为 `POSITIVE`，2 条由 `NEUTRAL` 改为 `POSITIVE`。原生候选的严格排除及有方向的范围收缩均计为 `POSITIVE`。

- **原生候选排除**。#2638 的单位 stock gcd 闭合 `(13073,32)`，#2838 把单位 gcd 覆盖的前缀推进到 `[0,8472)`，完整 window 的 gcd 仍为 null。#2633 的 outside-stride 必要门缩小了地址域，17 个实际 pairs 仍待整除检验。#2764 和 #2785 分别新增两个和一个完整非空 window 的排除。
- **方法限制与反例**。#2248 限制互补成对 transfer 同时实现 Q 行的能力，#2313 反驳从 available-support cap 到 actual-numerator cap 的外推，#2456 证明 rational-center 方法漏掉一段物理区间，#2532 给出通过局部平方及支撑门的非除数族。这 4 条均为 `NEGATIVE`。
- **计数与复验**。#2437、#2455、#2719、#2723、#2753 和 #2808 的主结果是计数、运算等价或样本比较，记为 `NEUTRAL`。例如 #2808 对 22 个样本比较四种程序输出，#2811 则以完整原生 window 的单位 stock gcd 给出排除。

## SPINE_CANDIDATE

- **#2339** 提供原 #1912 合同下两个不同的七行原生整数，核对了两条原始 Gaussian norm identities、两个 heads、普通高度、49 个精确赋值和 42 个 inert 条件。#2416 和 #2427 又复核了两组整数，后续多项固定轴和 carry 工作使用它们作为基准。

## K03 跨批替代线索

本批证据中未发现可列为 `#A may supersede #B` 的跨批替代。#2764 使用 #2757 的冻结输入，#2781 与 #2766、#2771 合并证据后完成 j=11。它们在本批文本里体现为依赖或互补覆盖。

## Route proposals

0 条。每份材料的主结果均落在 `D13`，包括限定在该路线的计算计划、局部配额和 replay。

## 分类边界、证据缺陷与待定范围

- **#1672、#2216、#2224、#2232、#2237、#2251、#2257、#2259、#2264** 的排除分别依赖指定 stock、交换窗口或标记组合。#2251 与 #2257 互补，合起来覆盖该 stock 的全部 six-of-seven。#2259 与 #2264 处理不同内部切分。
- **#2242、#2248、#2269、#2278** 区分真实整数与 rational controls。#2242 的三个五行整数是主结果，另有五个 trace-neighborhood 排除。#2248 的第三个 trace pair 有 rational control。#2269 的七行 rational control 缺整数因子实现，85 条修复按标签计数。#2278 的平方精度结论限于四条 determinant strips，立方精度才覆盖所述分母上界内的普通高度全区间。
- **#2282、#2357** 均允许任意 minus divisor。#2282 给出端点 plus family 的主定理，归为 `PROVED`。#2357 的新增交付为 59 个实际 plus words 的有界证书，归为 `FINITE`。六个仍允许六行的 mask 只通过必要局部门。
- **#2293、#2297、#2309、#2313、#2318** 分开记录 native prime stock、联合大行与单行、available-support cap 与 actual-numerator cap。#2313 反驳更强的外推，两个点均在 #2309 的 available cap 域外。#2318 只有一支固定 literal readings，其余两支检验必要的 base addresses。
- **#2325、#2329、#2334、#2347、#2374、#2380、#2383、#2388** 的可共存行集合、plus 轴和固定条件不同。#2347 与 #2374 是不同 plus 轴的六行整数，各缺一条不同的行。#2380 对固定 minus 轴的 row 73 veto 覆盖任意 plus divisor，六行唯一性另限于 33-piece inventory。
- **#2351、#2367、#2408、#2419、#2428** 的主结论是精确局部规则或相位定理。记录为 `PROVED`。局部可行性、形式 carry 与真实因子可用性须分别检查。
- **#2391、#2437、#2455** 以有限 census 或计数为主。#2391 的固定轴 census 同时排除了两条大行。#2455 的 moving-minus classes 在高度与 prime-square 门之前计数。
- **#2416** 的原提交说明 producer 的变量遮蔽影响 projected tally。修正代码区分 `inv13` 与 literal `t=S/d`，并有更正后的计数和 terminal replay。缺陷已写入该行。
- **#2427、#2432、#2440、#2444、#2446、#2452** 的 interval、signed branches 和计数单元各有明确范围。#2440 的 limb 投影只是必要条件，#2444 用 exact limb 的 gcd 恢复 allocation 并沿用前者的投影。#2452 的 aggregate gcd 还需要四个严格大小比较。
- **#2453、#2456、#2459、#2463** 分别给出 rational-center gap、该方法遗漏区、遗漏区的 tangent-lattice 排除及扩大的同中心排除。#2463 沿用 #2459 的方法。更宽的任意中心窗口只有 occupancy bounds。
- **#2457、#2460、#2462、#2469、#2473、#2474、#2477** 区分了整数 witness、inert failure 与 height failure。#2477 的三个 all-inert Q-only 控制与同一 72-case 域内的 triple exclusion 均有证据。主分类采用已穷尽的 triple exclusion，置信度给 `MEDIUM`，因为同一 PR 也呈现可复用方法和正控。
- **#2489、#2493、#2496、#2499、#2501、#2503、#2506、#2511** 分别记录 fixed-U 的端点证书、反射中段、局部斜率或 occupancy bound。#2489 的额外 depth-restricted 界是次要结果。#2511 加强 #2506 的 cap 并依赖其 determinant 证明。
- **#2513、#2517、#2518、#2521、#2524、#2527、#2532、#2537** 的 strip、bridge、annulus、深浅相位和符号不可互换。#2524 与 #2521 互补。#2527 覆盖的是指定 signed bridge 的深相位。#2532 的新正控在 exact global divisibility 处失败，#2537 仍然只排除单独一段。
- **#2544、#2547、#2554、#2559、#2564、#2572、#2577、#2585、#2594、#2596、#2608、#2612** 区分 whole-block、proper split、192-bit complement、原生 divisor 与 projected address。#2594 的 byte-pinned 插值前件对应 #2596，PR 编号次序与该证明依赖次序不同。#2594 与 #2596 均未宣称闭合 j=47。#2612 单独提供 j=47 证书。
- **#2621、#2628、#2633、#2635、#2638、#2642、#2647、#2651、#2657、#2661、#2665、#2669、#2674、#2677、#2681、#2685** 区分真实 ledger 的地址数与测试的 modular superset 数。#2633 的 outside-stride 投影保留 17 对，后续渐次闭合。#2685 的零余额限于 frozen signed low-qp2 ledger。
- **#2691、#2700、#2705、#2711、#2719、#2723、#2731、#2742、#2747、#2751、#2753、#2764、#2781** 区分 qp3 子族、分相位闭合、计数与样本。#2719 仅给必要地址计数，#2723 给 subset product 恒等式，#2753 只对三个短 prefix 做 terminal 检验。#2764 给出全相位精确 rank，并以 stock gcd 排除两个非空 window，故归为 `POSITIVE`、`MEDIUM`。
- **#2785、#2795、#2799、#2804、#2808、#2811、#2815** 区分整个 j=10 的 rank、完整 window 的 stock gcd 和有界 benchmark。#2785 给出 rank 与作业规划，并以单位 stock gcd 排除完整非空 `(1326817,17)` window，故归为 `POSITIVE`、`MEDIUM`。#2808 的四个程序中两个 six 路径是衍生实现。后续两条完整 s=17 证明都对边界做独立 direct-packed 检查。
- **#2818、#2823、#2827、#2831、#2838** 的累计 prefix 是部分覆盖。#2823 的冷复核是 receipt refold。#2827 记录两项初始预测超过收纳时限，串行恢复后只通过一项。#2838 的已覆盖区间为 `[0,8472)`，完整 window 的 gcd 为 null，缺 `[8472,16001)`。
- `UNKNOWN` 行为 0。历史 PR 里留待研究的域已记录为作用域边界，不将未闭的更大问题当成已给出证书的主张。

=== TASK CARD ===
Task: K01-B19
Result (one sentence): 完成 B19 的 126 条第一轮 ledger，含 1 条 SPINE_CANDIDATE。
Exact scope (which PRs or files, how many): 冻结 batches.json 中 B19 全部 126 个 PR，#1672 至 #2838 间的指定子集，任务目录新增 4 个文件。
Validator result (errors / warnings): 0 errors / 0 warnings，严格校验。
Mismatches / failures / UNKNOWN items: 缺失 0，UNKNOWN 0。#2416 记录了已修正的 projected tally 缺陷。未发现 schema 与 validator 的分歧。
How to verify (one command): bash -e <(sed -n '/^```sh$/,/^```$/p' analysis/consolidation/K01-B19/REPLAY.md | sed '1d;$d')
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
