# K01-B05 第一轮 PR 分类

按 B05 的 seed 顺序整理了 33 条 PR。起始工作树和远端 `consolidation/integration` 都核对到 commit `0edeb6280e93a646435948b27e6ac60c786fc49a`。`rows.jsonl` 保留全部 seed 字段，收录 74 条原文引文，其中 8 条用 7 个 PR 的固定 `head_sha` 核对。`verification` 记录 PR 自带或引用的既有复验。本批实际运行的是 ledger validator 和文件校验。

## 计数

| 字段 | 枚举值与数量 |
| --- | --- |
| `status` | `SUPPORTING` 30，`SPINE_CANDIDATE` 3，`SUPERSEDED` 0，`DUPLICATE` 0，`DRIFT` 0，`ABANDONED` 0，`INFRA` 0 |
| `claim_type` | `PROVED` 23，`CONDITIONAL` 8，`FINITE` 2，`OBSERVATIONAL` 0，`HEURISTIC` 0，`UNKNOWN` 0，`NONE` 0 |
| `polarity` | `POSITIVE` 28，`NEGATIVE` 5，`NEUTRAL` 0 |
| `route` | `LOCAL_POSITIVITY` 18，`TRANSFER_DENSITY` 6，`H91` 4，`PELL_JR` 3，`BOOLEAN_SIEVE` 2 |
| `verification` | `SELF_CHECK` 32，`NONE` 1，`INDEPENDENT_REPLAY` 0，`REFEREED` 0 |

B05 的 `seed_route` 均为 `LOCAL_POSITIVITY`。其中 15 条按正文改用其他 `route`，分布见上表。`route_proposal` 共 0 条。所有 PR 都有可识别的主论断，原文保留的开放问题列在 `notes` 或 `defects`。

## SPINE_CANDIDATE

- #1674 给出偶指数 Haar 模型的正性判据，并把有限灭绝限制在 simultaneous Wieferich 行上，为 B05 的有限灭绝证书提供前置约束。
- #1694 在任意普通门和目标地址下给出 B05 的最强无附加读阶条件阈值，有限灭绝至少需要 152 条活跃 simultaneous Wieferich 行。祖先压缩沿用 #1691 的方法。
- #2560 给出 B05 同一起点下最小的 L20 Safe 和 Physical 整窗上界，且 weighted-hexagon 联合阶容量定理被 #2749 用于另一个 predictor 估计。

## 跨批候选替代

0 条。#2550 使用 #2545 的冻结整窗证书，#2560 使用 #2556 和 #2558 的冻结 replay 输入，#2949 细化 #2942 的 order-one/p 分支。B05 原文中可见的这些关系是依赖或局部改进。

## 边界判定

- #158 的 `FINITE` 覆盖到 20482 及所有 36 个相位。20483 仍有三个未解决情形，概率估计对应必要事件。PR body 记有 root replay，未给出独立复验 PR。
- #898 的负向结论针对小共同周期分解。它还给出 norm veto 所需的饱和因子条件，字面 norm 是否成立仍待判定。
- #1091 的真实 posterior 导子分解有证明。改善 fractional-moment 指数需另有 collision 和完整双 Wieferich 历史输入，真实整数 Boolean covariance 仍开放。
- #1198 证明两个 Haar 零事件判据。引用的整数 ppm 界限适用另一项结果，所选 seed 的几乎处处正性在本 PR 仍开放。
- #1203 与 #1215 在同一 Pell-250 +10 子进程上分别提供一般必要条件和截至 100,000,000 的完整检查。#1215 的两个实现随同一 PR 提交，记为 `SELF_CHECK`。
- #1282 的有限剥除等价无附加假设。零极限 corollary 另有累计损失条件，并使用未给 PR 编号的前序估计。
- #1406 的正控仅证局部 (5)-adic 可行，排除了若干字面方向。#1409 用 #1400 的等价在 (k=42) 排除了字面整数表示，(k=81412) 则是局部提升正控。
- #1674 的有限灭绝必要条件和首位 collision 判据都有证明。该 PR 中真正的全局 collision 控制仍待解决。#1688 主论断是一般 ancestry-core 支持判定，(10^7) 素数扫描是单独的有限结论。
- #1691 的十行阈值被 #1694 数值加强，祖先压缩被后者继续使用。两条都保留。#1697 的 882 条预算需通过结构检查，#1700 则需满足修复后的依赖图条件。
- #1709 的 bucket elimination 有一般等价证明，其有限 witness 是 CRT 类，资源上限与空支持有不同返回值。#1720 的复杂度界原式用于未固定相位，人工 seed 核对的是结构。
- #1723 的两整套单块假设不能在原定理里任意混用。#1726 显式支付混合预算，#1729 加入深平衡阶范围，#1733 通过素数高度条件放宽较小块限制。四条均记 `CONDITIONAL`。
- #1736 支付的无高度上限范围仍需真实短关系，故记 `CONDITIONAL`，相同阶的反例是抽象模型。#1738 的主结论是精确的 joint-order 检验，附带的无高度上限预算仍受联合阶和深度限制。
- #1739 的 ratio sieve 适用完整陪集，回到实际窗需再施加整数标签和重数条件。#787 的后续 receipt 核查一组额外赋值控制，没有给出整个筛法的复验。
- #1947 的 `NEGATIVE` 结论是有限面板信息和每对上界不足以决定符号。两个相反符号来自合成 Boolean arrays。有限 witness 已有 checker，领先 sieve bound 与极限构造的独立 proof review 仍待完成，真实整数符号未定。
- #2051 的递增素数构造处理有限面板，profinite 可行性不一定给出字面整数。#2949 的严格深度 gcd 保留原 anchor，原生 (83,331) 只检验 phase presence，无法检验匹配后的深度。
- #2331 的 small-order 数值付款有 checker。完整 (s=67) window 仍依赖冻结 transfer 且待独立 proof review，因此整窗结论记 `CONDITIONAL`，并在 `defects` 标明。Wave 275 复验的是 #2321 的前序付款。
- #2550 与 #2560 在同一 onset 上改善整窗上界。前者保留实际阶的共同重排方法，后者另证 weighted-hexagon 容量。两者保留各自贡献，PR 内附的 root replay 记 `SELF_CHECK`。
- #2746 支付五个 predictors、高阶尾和 residual 的合计项。#2749 支付其余 retained predictor 的绝对 pairing。#2755 只排除了把这两个上包代入 #2646 的整窗改进方案，更强的 signed estimate 仍开放。

```text
=== TASK CARD ===
Task: K01-B05
Result (one sentence): 完成 B05 第一轮分类，提交 33 条 ledger rows，其中 3 条 SPINE_CANDIDATE。
Exact scope (which PRs or files, how many): seed 的 B05 全部 33 个 PR，74 条原文引文，任务目录内 4 个文件。
Validator result (errors / warnings): 0 / 0。
Mismatches / failures / UNKNOWN items: 15 条 route 与 seed_route 不同，0 条缺行，0 条 UNKNOWN，0 条 route_proposal。#2331 的整窗结论仍以冻结 transfer 为条件，独立 proof review 待完成。
How to verify (one command): bash -c "$(sed -n '/^```bash$/,/^```$/{/^```/d;p;}' analysis/consolidation/K01-B05/REPLAY.md)"
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
```
