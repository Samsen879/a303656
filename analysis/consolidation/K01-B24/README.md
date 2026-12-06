# K01-B24 · Ledger pass 1

按冻结标签 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`）的 B24 清单逐条分类，共 120 个 PR。每条记录对照冻结 digest 和对应 `head_sha` 的主文档。原 PR 的 checker 和复验范围作为证据记入 ledger。本批复跑的是 ledger validator 和引文校验。#1299 有一条引文需读取冻结 Git 对象，取回方式见 [REPLAY.md](REPLAY.md)。

| 字段 | 分类与数量 |
| --- | --- |
| `status` | `SUPPORTING` 116、`SPINE_CANDIDATE` 3、`SUPERSEDED` 1 |
| `claim_type` | `PROVED` 98、`FINITE` 14、`CONDITIONAL` 6、`OBSERVATIONAL` 2 |
| `polarity` | `NEGATIVE` 73、`POSITIVE` 45、`NEUTRAL` 2 |
| `route` | `RANK7` 116、`PADIC_LIFTS` 2、`ALGEBRAIC` 1、`TRANSFER_DENSITY` 1 |

其余枚举值均为 0。1178 的 `INDEPENDENT_REPLAY` 来自 #1460 对冻结 ECPP 证书的复验及独立 PARI 校验。其余 119 条的 `SELF_CHECK` 指同一 PR 提供的 checker，即使原文把其中一次重跑称作 independent replay。

## SPINE_CANDIDATE

- #925 的 `C²` 同余判据和坐标恢复是 #930、#982、#994 的共同输入。
- #1121 将首个整数反射回路的长度等同于指定理想类的阶，是 #1123 和 #1126 的阶与导子分析的基础。
- #1550 将字面 `C` 的范数问题等价归约到 27 次域，是 #1552、#1557 和 #1561 的共同输入。

## 替代关系与 route_proposal

- #1542 明确用 norm product tree 替代 #1540 的展开加权乘积，恢复相同的饱和支撑与取向，并复核原来的五个字面种子。
- #1450 may supersede #1343 — 供 K03 核对共同的 Gaussian 坐标恢复部分。#1450 的原文明确称其接受有理分母并去掉 #1343 的整数块同余要求。
- `route_proposal` 共 0 条。

## 边界判断与原文问题

| PR | 判断依据 |
| --- | --- |
| #247 | 两个圆条带有穷且已完整核验。其余角度及整体范数判定仍开放。 |
| #345 | 文档证明固定 index-76 平面的 121 个球在指定精度内全部失效。index-1 只作 transfer control。 |
| #529 | `PROVED` 对应一般阶过滤和指定指数族的障碍。字面九种 seed 的检验属于有限部分。 |
| #699 | 椭圆模型与 Kummer 条件属于 `ALGEBRAIC`。秩至少为 2 是合格点的必要条件，文中实证下界为 1。 |
| #761 | 主结果是 `TRANSFER_DENSITY` 的 inverse-difference collision 能量下界。二次 twist 的平均消去未控制原来的零 twist。 |
| #910 | `CONDITIONAL` 取原文对 exact unsaturated gcd 的明确条件。字面 gcd 未求得，单位余量可有假阴性。 |
| #990 | 同时给出一般 CRT 归约与完整的 12 点子轨道排除。单位图表对偶赋值惯性因子也有限制。 |
| #1015 | 大小和重数界无条件成立。短残余搜索仍需要独立找出并认证一个素因子。 |
| #1027、#1031 | 主结论是深度 90 表示与指定因子事件不能同时发生。有限表用于证明该条件结论。 |
| #1053 | 主要提速数据归 `OBSERVATIONAL`。PR body 与 README 表的两组计时不同。两者均报 41,393 个精确判定和 0 个命中。 |
| #1063 | 主结果是匹配样本的运行表现。两根的全层数字只计候选，完整精确平方判定未做。 |
| #1138 | 九步范围由有限边界证书验收，并继续依赖 #1136 的逐素数支撑引理。 |
| #1165 | 采用已证明的 quadratic lift 和 correction content 障碍。相对 quartic character 的 extension 判定仍开放。 |
| #1296、#1299 | #1296 同一 PR 内用 819-bit 界替代早期 416-bit 界。#1299 扩大有限范围，保留对 #1296 的归约依赖。 |
| #1306 | 标量余类计数有穷。全深度 orientation 结论明确要求提供 `C` 的 Gaussian 坐标和相容的局部标量解。 |
| #1457 | 小参数反控具备完整的 Brauer 障碍。字面试验在 `M` 的两支取值不同，暂未阻断字面曲线。 |
| #1492 | 开头的 “any odd exponent” 比构造论证宽。证明给出对应理想类阶的某个奇指数，ledger 以该存在性表述为准。 |
| #1508 | 精确 resultant 否决半径 101871。一般域判据仍保留 scalar anchor 条件。 |
| #1533 | 显式 CRT 开族无条件成立。任意有限面板的一般化要求锚值在指定处均为局部范数。 |
| #1540、#1542 | 两种算法的取向与饱和支撑一致。负证书仍需要 split support 完备，五个字面种子的空支撑不足以定论。 |
| #1557 | 单素数分母的存在性以全局域点存在为前提。`q=17` 的复验只覆盖局部格与对照。 |

其它局部范围、方法限制与原文的开放事项逐行见 `notes`。没有缺行，也没有以 `UNKNOWN` 为 `claim_type` 的行。原 rank-7 字面 `C` 的普通两平方状态在本批仍标记为开放。以上为对原文结论的分类。

=== TASK CARD ===
Task: K01-B24 · B24 ledger pass 1
Result (one sentence): 已分类冻结 B24 的 120 个 PR，并保留原文引文、适用范围与验收记录。
Exact scope (which PRs or files, how many): 冻结清单 B24 的 120 个 PR，按编号排序，完整范围见 rows.jsonl。提交范围为本目录的 4 个新文件。
Validator result (errors / warnings): 0 / 0。
Mismatches / failures / UNKNOWN items: 无缺行。#1053 的两处计时口径不同，#1492 的摘要指数陈述按证明范围收窄。原 rank-7 的字面 C 仍无定论。
How to verify (one command): `python3 -B analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B24 --repo . --strict analysis/consolidation/K01-B24/rows.jsonl`。新 checkout 先按 REPLAY.md 取回 #1299 的冻结对象。
Out-of-scope leads (at most 3 lines): #1450 may supersede #1343 的坐标恢复部分，待 K03 核对。
=== END CARD ===
