# K01-B14 第一轮 ledger

按 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`）的 B14 清单逐条审核 101 个 PR。每个 PR 保留一条记录，按 PR 编号升序排列，seed 字段原样保留。逐一核对了冻结 `head_sha`，并将 239 处引文与该版本的原文比对。冻结 validator 严格模式结果为 101 行、0 errors、0 warnings。

## 统计

| 字段 | 计数 |
| --- | --- |
| `status` | `SUPPORTING` 98，`SPINE_CANDIDATE` 3 |
| `claim_type` | `PROVED` 87，`FINITE` 10，`CONDITIONAL` 4 |
| `polarity` | `NEGATIVE` 53，`POSITIVE` 48 |
| `route` | `H91` 65，`PELL_JR` 27，`NATIVE_MISC` 5，`RANK7` 4 |
| `confidence` | `HIGH` 81，`MEDIUM` 20 |
| `verification` | `SELF_CHECK` 101 |

表中未列出的枚举值计数为 0。这里的 `SELF_CHECK` 表示历史 PR 提供 checker 或可复验代码。PR 内部的独立实现、对照或署名复验按 schema 保留在这个级别。此次任务执行的是 ledger 与引文验收。

## SPINE_CANDIDATE

- #1192 将固定 Pell +10 有理公式的障碍扩展到任意稀疏耦合指数集，有效归约表明每个固定公式只能覆盖有限多个目标。证明使用 #938 的一参数 power-map 障碍，后者继续作为 `SUPPORTING`。
- #1252 在替代受保护曲线上给出七个指定正项、全部 47 条负门，以及其余九项的固定有理公式障碍。全负门子进程来自 #1249，坐标依据包括 #213 和 #1231。
- #1400 给出覆盖所有 joint squareclasses 的整数 square-direction lattice 等价条件和坐标回收，为后续高度界及局部 determinant 分析提供共同输入。

## 供 K03 核对的跨批候选

- #1525 may supersede #1524 — #1525 自述用 weighted Matveev 界把固定矩形加强为逐点曲线。比较限于两者重叠的 `h=17` 范围。#1524 的其余结论需要另行核对。

同批内的 #1231 → #1236 → #1238 → #1244 → #1247 → #1249 以及 #1374 → #1376 → #1382 保留可见的继承关系。#1374 另行全局排除了 #1371 已部分排除的 `D=14` 类，#1371 的两个原生素数对照仍有各自的证据记录。#1456 保留 #1451 的基线复验并增加三个盒，#1451 给出的统一 `5^8` 深度结论仍有独立范围。

## Route proposals

无。固定原生比例的范数盒与中心数位任务归入 `NATIVE_MISC`。直接处理 literal C 的实二次或互反下降归入 `RANK7`。围绕 H91 指定偏移、负门和 +25 的分析归入 `H91`，其余 Pell +10、原文字面余因子和独立 Pell 计数归入 `PELL_JR`。

## 分类边界与难判项

| PR | 判断依据 |
| --- | --- |
| #895 | 同时证明精度判据与通用估计的限制。`NEGATIVE` 反映正文主结论，30 位的精确判据适用于已知因子。 |
| #903 | 主成果是两个明确定义的有限 Gaussian comparison 族的穷尽。对有理旋转的结构说明居次。 |
| #927、#1160、#1420 | Pell 分别用于原生数位提取、固定幂格点排除和 cubic 原生比例有限盒。#1160 的标量排除是完整结论，扩大到 mixed-denominator 模型依赖外部归约。 |
| #963、#1290 | 主结论分别依赖实际 Gaussian norm、已给定平方内容和取向根，故为 `CONDITIONAL`。 |
| #1217 | 完成 47 条负门后，冻结全文的 follow-up 给出该子进程无法实现 H91 的结论。指定正偏移 `T+26` 仍为 UNKNOWN。 |
| #1229 | 两条曲线都给出 +2 整数坐标，原指派的 `e=73` 素数在两曲线上均失败。主成果归为 `POSITIVE` 的构造。 |
| #1310、#1343 | #1310 的实质结论是独立仿射 Pell 族的精确计数。#1343 的主对象是 literal C，互反 Pell blocks 是下降工具。 |
| #1387、#1416 | `FINITE` 分别对应 500,000 以内的可用素数集和 12,000 以内的 inert panel。对全体素数的覆盖与整数表示均超出这些结论。 |
| #1418、#1421 | 两者有有限反控，也各自给出通用的精确因子处理论证。#1418 的主要结果是否定独立性乘积，#1421 给出 mixed-depth 稀疏计算方法。 |
| #1456 | 冻结正文两处给出不同覆盖窗口。两盒 3,473 组是基线，正文表格另外验收三个迁移盒，总共五盒。 |
| #1459 | 条件密度是对明确 Frobenius 条件的精确计数，归为 `PROVED`。实际数值素数只见证基类非空。混合签名的根不同，给出原轨道测试的局限。 |
| #1479 | 无条件结果是截断 incidence 界。所有素数的转移另需可求和性和新首命中余项估计。保留 `SUPPORTING`。 |
| #1636、#1648 | #1636 的 genus-one 界在足够晚的高度生效。#1648 的第二 Pell 界作用于较小翻转块，实际 norm-13 控制仍留下其他取向。 |

## 主要未决边界

- 字面 Pell 余因子的 Gaussian norm、冻结 `k=6721` 的 +10 商，以及 rank-7 literal C 仍缺最终判定。已记录的精确因子、局部条件和有限搜索界各有自身适用范围。
- H91 替代曲线的全负门已完成，七个指定正项有坐标。原九正曲线与替代曲线的新增保护正项仍待证。有限 displacement、prime panel、joint-class、square-direction 和高度排除不能覆盖它们各自的剩余范围。
- 有限 local panel 的密度、素数侧的 Frobenius 密度和整数索引侧的全素数密度是不同量。#1479–#1493 的全范围尾部缺口包括没有近邻配对的 native singleton。
- 本批没有以 UNKNOWN 或 GAP 作为主成果的记录。各项数学结论的未决条件、局部范围和对照限制逐条记在 `rows.jsonl` 的 `notes`。

=== TASK CARD ===
Task: K01-B14
Result (one sentence): 完成 B14 全部 101 条 pass-1 ledger，冻结 validator 严格检查为 0 errors / 0 warnings。
Exact scope (which PRs or files, how many): 冻结 batches.json 的 B14 全部 101 个 PR。任务目录内 4 个文件。
Validator result (errors / warnings): 0 / 0。
Mismatches / failures / UNKNOWN items: 缺行 0。UNKNOWN 主结论 0。若干历史目标及方法边界见上文与逐条 notes。
How to verify (one command): `python3 -B analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B14 --repo . --strict analysis/consolidation/K01-B14/rows.jsonl`（先按 REPLAY.md 准备引文对象）。
Out-of-scope leads (at most 3 lines): K03 可核对 #1525 与 #1524 在 h=17 的重叠范围。
=== END CARD ===
