# K01-B07 · Ledger pass 1

B07 的 59 个 PR 各有一条 `rows.jsonl` 记录，按 PR 编号递增。Seed 字段来自 `0edeb6280e93a646435948b27e6ac60c786fc49a`。147 条 evidence 取自冻结 digest 或该 PR 的 seed head。分类依据是 PR 自述结果、证明范围与已记录的 verification。

| 字段 | 值 | 行数 |
|---|---|---:|
| status | `SUPPORTING` | 53 |
| status | `SUPERSEDED` | 2 |
| status | `SPINE_CANDIDATE` | 4 |
| status | `DUPLICATE`、`DRIFT`、`ABANDONED`、`INFRA` | 各 0 |
| claim_type | `PROVED` | 40 |
| claim_type | `FINITE` | 18 |
| claim_type | `CONDITIONAL` | 1 |
| claim_type | `OBSERVATIONAL`、`HEURISTIC`、`UNKNOWN`、`NONE` | 各 0 |
| polarity | `POSITIVE` | 42 |
| polarity | `NEGATIVE` | 14 |
| polarity | `NEUTRAL` | 3 |

实际 route 分布为 `TRANSFER_DENSITY` 34、`BOOLEAN_SIEVE` 15、`PELL_JR` 4、`ALGEBRAIC` 3、`H91` 2、`RANK7` 1。全批没有 `OTHER` 或 `route_proposal`。58 条为 `SELF_CHECK`。#1529 的算术输出由外部 PR #3725 复验，归为 `INDEPENDENT_REPLAY`。原 PR 内的 Root replay 和 bundled audit 记在对应行的 `notes`。

## SPINE_CANDIDATE

- #1484 证明 379 行可安全前移并给出后续七行评分沿用的 `K_7`。原先 271 行的前移论证与早期汇总基线仍是输入。
- #1491 给出保留共享指数的相关两行 capacity bound。#1529 继续使用其方差界与 pinned driver。
- #1529 覆盖全部 695,533,608 个物理切片地址，汇总成为 #1534 的有限窗基线。#3725 逐位复验了总体和逐切片上界。
- #1548 给出 #1534 所需的显式实际 Gaussian raw second-moment error。随附的 Wave 115 proof audit 补全 dyadic identity、pre-trace regularity 和 divisor bookkeeping。

## 替代关系

同批确定的替代有两组。#1174 比较表逐项列出 #1172 的 grouped caps，逐 seed 的新 proof 和 replay 取代该汇总。#1529 明确以全物理地址重新汇总，取代 #1520 的双 cohort 汇总。#1529 复用冻结选择器和 CRT 计数结构，两套旧 cohort 数值只作比较。#1180 继续载入 #1174 的 pinned code，#1475 继续依赖 #1474 的 adjacent-hit kernel。两组只在扣量或表示法层面有替换。

供 K03 核对的跨批候选

- #806 may supersede #797：prime-power panel 取代 squarefree panel 的 projection，需核实旧 PR 的其余用途。
- #1524 may supersede #1519：统一 height box 覆盖 固定 `h=5` 前驱的部分范围，需核实各自的 multiplier cutoff。
- #2056 may supersede #1529：#3725 记录了较低的总体上界，需核实 #1592 到 #2056 是否仍依赖 #1529 的投影论证或输入。

## 边界与难分类项

- #568、#625、#628、#634 的主结论分别限制在选定的同根或 split block。#568 先固定附加素数集再取大窗极限。后三条的 power saving 有固定 core size 和显式指数范围。完整 high-lcm remainder 仍开放。
- #669 归 `ALGEBRAIC/FINITE`，因为结论是原 +9 Gram matrix certificate 的有限 field census。#707、#745 和 #1265 归 `PELL_JR/PROVED`，因为主结果是在指定 Pell 进程或矩阵范围的解析限制。#745 的深度有限，所排除的 frozen exponent 范围由解析论证覆盖。#878 的有限 congruence certificate 经 Gaussian donor argument 给出整条子进程上的命题，余下 cofactor 的 norm 问题仍开放。
- #687 同时给出 masked recovery budget 和未经条件化的 Cauchy–Schwarz 方法下限，按后者记为 `NEGATIVE`。其联合 signed remainder 仍未估定。#747、#767 和 #780 分别支付部分 off-diagonal block、降低指定筛的常数和归约到中段 signed discrepancy，均为局部工具。
- #802 的反例直接否定 #799 的特定 dispersion hypothesis。#806 的较大 panel 支付固定 conductor 后，orthogonal signed residual 仍开放。#980 与 #1044 分别剩四读素数同地址项和 separated signed energy，所记 `PROVED` 指各自的展开和局部界。
- #1142 有 131 个 repetition 的完整 recurrence certificate，因此为 `FINITE/NEGATIVE`。原始 literal `C` 问题依旧 `UNKNOWN`，固定 reflection word 的两条 endpoint sum 是本行的主张范围。
- #1166、#1168 的数值是正阈值 terminal Haar lower tail。#1168 保留早期 shifted Cantelli argument。#1170 是两点包络证明，#1172 是应用该包络的有限全表 replay。#1177 是 joint convex gate 的数学证明，严格数值增益来自一个 seed。#1180 和 #1185 各有新的凸扣量或条件 pooling 论证及完整 selector replay。
- #1193 按精确 tree compression 的障碍记为 `NEGATIVE`，同时保留其独立的 prime-tail estimate。#1196 证明 uniform L² convergence。#1228 的 entry equivalence 已证明，真实 Haar 路径反复进入门限的命题仍开放。#1270 的 `FINITE` 范围是固定 starter fiber 与 43 行目标时的完整原生 463 前缀历史。
- #1302 的四阶障碍限于原 Maynard weight。#1345 的负号针对指定 positive region 扣除后的 ensemble cross term，完整 covariance 仍待估定。#1385 只提取指定 sector 的完整小惰性平方，rough kernel 的 signed main term 仍开放。
- #1412 和 #1415 归 `ALGEBRAIC/FINITE`。#1412 保守保留两个未判候选，所需 squarefree lower bound 已由其余证书满足。#1415 只覆盖五个有符号偏移。一般 unequal norm 和 nonorthogonal 分支仍开放。
- #1440、#1448、#1455、#1465 的稀疏内核或 Hall、adjacent-hit 论证是各行的 `PROVED` 主张，严格数值增益来自各自的有限控例。#1440 另报 #1435 的三因子余量未闭合。#1455 的六标记反例限于 one-to-one Hall pairing。#1447、#1454 和 #1464 的主结果是有限全切片重投影。#1454 和 #1464 正文的早期记录与后附的完整 Root replay 回执时间不同，采用同一 head 的后附回执。
- #1474 披露了两处 instrumentation assertion 修复，含 longest-edge 控例的计数为 88,862 和 7,911,736。#1475 记载最长边活点数由早期笔误 80 改为 84，并保留相同扣量。其 3,196 次 external prefix query 和 60,561,277 次原序整数更新均为工作量计数。
- #1482 的 signed local certificate 只用在一个 progression。其全局 overlay 只走三条地址的 `D=0` 分支。#1484 的 2971 反控验证了保持原因子的前移条件边界。#1488 验证了实际 minimum live count 1095。#1491 的 joint bounds 保留共享指数关系，成为全地址评分的基础。
- #1496 和 #1501 的主结果是 exact capacity compression，因而记为 `NEUTRAL`。#1501 另外验证了一个 native winner 的局部方差改善。#1506 的精确得分只针对一个物理地址，其第二控例显示相同 `(phase,k)` 可以有不同的精确 marginal。#1512 的停止规则是证明，#1513 与 #1520 将其应用于有限 cohort 计数。
- #1510 的 固定 `h>1` 的 增长界为 ineffective，#1524 证明的是 bounded parameter box 内任意 frozen index 的排除。通过 `e=73` 或七项 scalar gate 仅确认相应的局部条件。第十个受保护表示仍开放。
- #1529 的计数、汇总及最终比较使用整数。原 replay 的 score envelope 使用逐运算向外舍入的 binary64，附 108 个有理数控例。Ledger 照录原报道值。#1534 明确依赖实际 raw-moment error，归为 `CONDITIONAL`。#1548 提供该显式误差，两条 PR 的范围都止于数值 representation cutoff 之前。

```text
=== TASK CARD ===
Task: K01-B07 · ledger pass 1。
Result (one sentence): 完成 B07 全部 59 行分类和 147 条引文，标出 4 个 SPINE_CANDIDATE 和 2 个 SUPERSEDED。
Exact scope (which PRs or files, how many): seed 0edeb6280e93a646435948b27e6ac60c786fc49a 的 B07，59 个 PR（#568 至 #1548，精确清单在 rows.jsonl），任务目录 4 个文件。
Validator result (errors / warnings): 0 / 0，--strict。
Mismatches / failures / UNKNOWN items: 无 seed 或引文不匹配，缺行 0，UNKNOWN 0；#1534 为 CONDITIONAL。#1474、#1475 记录了已修正的 instrumentation 或计数。
How to verify (one command): PYTHONDONTWRITEBYTECODE=1 python3 analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B07 --repo . --strict analysis/consolidation/K01-B07/rows.jsonl
Out-of-scope leads (at most 3 lines): K03 核对 #806/#797、#1524/#1519 和 #2056/#1529 的跨批替代关系。
=== END CARD ===
```
