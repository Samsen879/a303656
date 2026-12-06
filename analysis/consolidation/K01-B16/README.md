# K01-B16 · H91 第一轮分类

按冻结清单顺序审核 B16 的全部 131 条 PR。种子标签 `consolidation-seed` 指向 `0edeb6280e93a646435948b27e6ac60c786fc49a`。本任务从 `consolidation/integration` 的 `f92cf7e4c3a4e99f99fad928894d0b100d6fab1e` 开始，该提交的 `_seed` 与标签内容一致。每条记录保留 seed fields。主要结论和引用依据来自冻结 digest，部分复验命令及适用范围补查了对应冻结 head。Validator 以 `--strict` 运行，结果为 0 错误、0 警告。

| 字段 | 值 | 条数 |
| --- | --- | ---: |
| status | SUPPORTING | 127 |
| status | SPINE_CANDIDATE | 3 |
| status | SUPERSEDED | 1 |
| status | DUPLICATE / DRIFT / ABANDONED / INFRA | 各 0 |
| claim_type | PROVED | 112 |
| claim_type | FINITE | 17 |
| claim_type | CONDITIONAL | 2 |
| claim_type | OBSERVATIONAL / HEURISTIC / UNKNOWN / NONE | 各 0 |
| polarity | NEGATIVE | 97 |
| polarity | POSITIVE | 26 |
| polarity | NEUTRAL | 8 |

全部 131 条 `route` 均为 `H91`。没有 `route_proposal`。验证等级为 129 条 `SELF_CHECK`、2 条 `INDEPENDENT_REPLAY`。后者是 #1441 对 #1436 的 48 项赋值与禁位复验，以及 #1551 对 #1541 全部 30 个保护素数计数的复验。

## SPINE_CANDIDATE

- #524 完成共同 trace 模型的全局整数排除。它独立覆盖翻倍分支和另一分支，取代 #522 单独的翻倍分支结论。
- #547 以 Siegel 定理排除八正项轨道由任意固定有限次数覆盖，且存在无穷多字面有理提升时新增偏移的路线。
- #1830 将固定覆盖障碍落实到九正项冻结轨道的直接 `W` 范数问题。它把无穷多命中的固定覆盖归约为 power cover，再使用 #1828 的全斜率障碍。

## 给 K03 的跨批线索

- #1828 may supersede #1824 — 就偶斜率缺口和整条 affine-power 路线而言。#1828 记录了对 #1824 的依赖，K03 可复核旧论证是否仍为新结果所需。
- #1951 may supersede #1948 — 就受限 inert mass 能否产生分母矛盾的结论而言。旧下界本身可能仍成立。

## 分类边界与问题

- #189 以 Dickson conjecture 为明确条件，同时给出无条件的 47 项负门。#195 证明六个正项与全部负门共存，主要结果是无限部分构造。两篇都留下完整 16/43 gate 的无条件实现在未决状态。
- #242 的两项结构障碍与同篇的有限局部门见证分开判断。#278 排除 #242 中仅通过两道小门的实际候选，并证明第三门的逐位提升密度；#315 处理的是另一实际指数上的偏移 8。
- #300、#313、#317、#320、#330、#339、#343、#347 分别限定 quotient、rank、sieve 和最终点集的范围。#343 使用已有 rank 和 back-lift 输入，#347 复用 #343 的 rank 并移除旧 subgroup 限制。保留这些依赖，固定恢复曲线的分类未延伸到整数 Pell 轨道。
- #502、#506 给出可恢复坐标的确切判据，所述实际候选仍未决。#516、#519 只获得有理候选。#524 覆盖 #522 的整个结论且给出独立证明，故在同批记录双向替代链接。
- #1431、#1434 与 #1463、#1466、#1471、#1477 区分有限素数面板的局部密度、固定整数窗口的矩和不同窗口的精确计数。#1434 的密度分子、分母各有 639 位，超出 schema 的 `key_numbers.value` 长度上限，记录原文的有理数 SHA-256。#1471 的排除数为 119394004187，适用范围为该固定窗口和面板。
- #1433 的主结论是以原生整数见证存在为条件的高度界。#1437、#1441 以冻结 Gram 方程解的有效不平衡界为主，另记条件性的最小高度推论。#1453 的条件密度是在指定素数族内取比例，结果使用 Chebotarev 定理和有限群计数。该 PR 未给出混合签名的具体素数。
- #1503 的对照需要更正 Gaussian divisor orientation。#1563 更正重构恒等式。#1568 撤回独立高度盒并证明耦合条件下的修正版。#1809 的复验更正两条地址投影读数，最小四边证书的结论保持成立。这些问题均写入 `defects`。
- #1528、#1531 的有限性没有有效起点，#1535 允许单个孤立例外。#1538 完全排除原固定余类。#1546 延伸 #1544 的有限前缀，#1551、#1555 则给出更广的局部测试障碍。各自结论使用的量词不同。
- #1618 处理固定代数关系下的具体平方测试，#547 与 #1830 处理范数恒等式。#1930 构造允许恒等式的二次覆盖，同时排除其 12 个整数锚定变体在冻结轨道上的提升，两类结论并存。
- #1663、#1667 的例子缺少两项范数的完整支持检查，#1663 的同一例子也可由更强的实数界排除。#1693、#1704、#1708、#1713、#1724、#1730、#1734 限于 residual、shadow quartic、同一局部 lift 或匹配中心。#1737、#1741、#1744 的整数平方排除则限于给定的 off-center 区间。
- #1806 的全相位结论来自排尽有限支持集。#1809 的最小性受固定字符方程和二元冲突限制。#1816、#1818 的 slot 密度及最优性限于两道指定素数测试和规定的 affine maps。
- #1836、#1843、#1846、#1873、#1880、#1889、#1893、#1899、#1902、#1905、#1908、#1911、#1915、#1919、#1930、#1934、#1943 的文档记载独立证明审计待做，置信度记为 `MEDIUM`。#1919 的一般计数双射附有证明且有限对照通过，主张类型按报告的证明记录。
- #1940、#1943 是固定锚点的提升间隙。#1951、#1955 分别处理受限及放宽后的惯性素幂质量；后者仍留下 split-prime 的全局方向选择。

=== TASK CARD ===
Task: K01-B16
Result (one sentence): 已逐条完成 B16 的 131 条 H91 第一轮 ledger 分类。
Exact scope (which PRs or files, how many): 冻结批次 B16 清单的 131 条 PR；本目录四个文件。
Validator result (errors / warnings): 0 / 0（--strict）。
Mismatches / failures / UNKNOWN items: 缺行 0；UNKNOWN 分类 0；4 条原文修正或撤回记录见 defects。完整整数 gate 和冻结第十个正项仍未决。
How to verify (one command): python3 -B analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B16 --repo . --strict analysis/consolidation/K01-B16/rows.jsonl
Out-of-scope leads (at most 3 lines): K03 可核对 #1828/#1824 与 #1951/#1948 的局部替代范围。
=== END CARD ===
