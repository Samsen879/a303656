# K01-B25 第一轮 ledger

按 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`）中 `batches.json` 的 B25 顺序，逐条读取冻结的 PR body 和主文档摘录。#2212、#2275 另按各自的 `head_sha` 查读补充原文。账本覆盖清单全部 119 个 PR（首条 #1581，末条 #2381），共 119 行、237 条逐字引文，保留所有 seed 字段。开始时的 integration head 为 `4cf9c0d1f5de22db54b35ce777209f427132d617`，提交前已快进至 `b88dccaa52ab4bda60c5c1a30e58e6697d186b91`，两处的 `_seed` 与冻结标签具有相同的 Git tree。

## 分类计数

| 字段 | 分类与行数 |
| --- | --- |
| `status` | `SUPPORTING` 112，`SUPERSEDED` 4，`SPINE_CANDIDATE` 3，`DUPLICATE` 0，`DRIFT` 0，`ABANDONED` 0，`INFRA` 0 |
| `claim_type` | `PROVED` 86，`FINITE` 32，`CONDITIONAL` 1，`OBSERVATIONAL` 0，`HEURISTIC` 0，`UNKNOWN` 0，`NONE` 0 |
| `polarity` | `POSITIVE` 55，`NEGATIVE` 63，`NEUTRAL` 1 |
| `route` | `RANK7` 106，`ALGEBRAIC` 5，`N_SERIES` 5，`BOOLEAN_SIEVE` 1，`NATIVE_MISC` 1，`TRANSFER_DENSITY` 1 |
| `verification` | `SELF_CHECK` 118，`INDEPENDENT_REPLAY` 1 |

## SPINE_CANDIDATE

- #1588 证明任意给定的有限 fixed trace panel 在同一许可同余类中无法区分无限多对相反 Gaussian norm 状态的半素数，给出该方法的结构性界限。
- #1760 给出 38 行 ECPP 证书和末端 Pocklington 检验，为多条后续路线提供同一个 832-bit 伴随素数。#1850 明确报告复验了该证书。
- #1903 认证 426-bit 虚二次 donor，并给出 odd definite norm 等价及指数一排除。后续 even norm、cubic lattice 和 oriented ideal 结果直接使用此 donor。

## 替代记录和 route_proposal

跨批替代线索为 0 条。#2208 明确保留 #2120、#2133、#2140 的局部菜单排除范围。

本批四组替代为 #1626 → #1624（固定商候选）、#1888 → #1886（同一搜索条带扩张）、#2058 → #2003（D=1 存在纪录）、#2266 → #2258（同一冻结 progression 的完整排除）。`route_proposal` 为 0 条。

## 分类边界与源文限制

- #1581、#1585、#1772、#1829、#1831 和 #2373 的主结果依赖完整的指定规模计算，归为 `FINITE`。#1831 的下界针对 prime power。#2377 和 #2381 分别给出特定薄同余类的排除和固定 address panel 的覆盖下界，后者属于 `PROVED`。
- #1594、#1599、#1617、#1634 和 #1638 给出全精度或全深度的局部定理，归为 `PROVED`。#1642 的 Picard 检验和字面 (C) 的两平方状态仍开放。#2050 的分母深度结论以指定 ordinate、平方类和奇部分母条件为前提，归为 `CONDITIONAL`。
- #1609 的固定斜率族由 #1612 完成，但原 PR 另有独立的实系数锥排除。#1624 原候选的非平方首项由 #1626 修复，#1628 又排除修复后的同一候选。#1626 的 17 个系数等式和 split-prime 分母限制仍可复用。
- #1743 的结果是 native phase label 的同根判定，归为 `NATIVE_MISC`。#2067 的主结论为单个 live Boolean subband 的 zero floor，另有覆盖 refined addresses 的结构结果。定量衰减仍需要 covariance 估计。
- #1812 的两个对照分别满足不同的字面假设。#1817 的 Wave 173 引用证实的是另一个 matched-size control 的邻数素性。#1820 主结果是 243 个状态中的最小代表，`polarity` 为 `NEUTRAL`。#1825 的中点关系仍由 #1829 使用。
- #1848、#1878、#1892、#1898、#1907 和 #2343 证明的是给定见证时的判定或提取规则。原文所需的字面见证仍缺。#1918 有可复用的 ideal 归约和有限的 71 案排除。#1921、#1925、#1928 在冻结原文中仍待独立审计。
- #1983、#1995、#2003、#2058、#2208 的对象为 D=1 的 Fano witnesses，归入 `ALGEBRAIC`。#1995 的四行最大值限于两个固定家族。#2003 的 checker 覆盖见证和对照，完整六 shelf 搜索仅有报告。#2208 的主结论是显式存在证明，并附 valuation matrix 的乘法独立性论证。#2058 的十个恰有六行的整数仍是独立样本。
- #2079、#2083、#2086、#2089 区分 actual local Picard difference、trace、ambient square class 和 global difference。#2089 把有限处检验缩到未知的惰性因子。#2100、#2104 的 ambient scalar lift 仍缺 actual mixed Mordell–Weil preimage。
- #2114 的原文同时有必要 sector bounds 和充分 sector lists。#2118 改进配对恒等式并排除三个通过初筛的 sector，另给出先前对照的 dyadic veto。#2123 的通过只涉及 clustered roots，#2124 才给出 exceptional slope 的 full-support veto。#2130 的非零支持仍有合数余块。
- #2141、#2146、#2149、#2151、#2196 按实际 N3 对象归为 `N_SERIES`。#2141 保留固定坐标和 primitive normalization 的限制，并区分两个 donor；早期 Taylor 论证的范围需以本 PR 明示范围为准。#2151 的均衡 opposite-side 高指数区仍开放。#2212 使用 (39929C) 的有符号范数，已按补充原文录入更大的精确上界，归为 `RANK7`。
- #2226、#2231 对有限生成族中的任意指数给出全部 signed square relations 的障碍，故主结论为 `PROVED`。#2250 的支持归约仍由 #2266 使用。#2272 给出局部可解的等价条件，指定 twist 的全局有理点仍待判定。#2275 主文档只摘要列出结果，完整 Gaussian ideal 条件和 denominator law 取自冻结 report。
- #2280、#2292、#2322、#2326、#2328 的字符条件区分 (C) 的支持和辅助块。#2326 所认证的新素因子属于辅助块 (W)；#2328 的矩阵尚待余块 (R) 的认证 odd support。
- #2350 按 P1 的 exceptional-count 证书和有效起点归为 `TRANSFER_DENSITY`。其精确下界针对固定支付规则，实际 exception count 与 covariance 仍未定。

严格 validator 返回 0 errors、0 warnings，全部 119 条均有语义分类。局部条件和字面 (C)、global (T) 的未决状态逐条见 `notes` 或 `defects`。

```text
=== TASK CARD ===
Task: K01-B25
Result (one sentence): 完成冻结清单 B25 全部 119 个 PR 的第一轮 ledger 分类。
Exact scope (which PRs or files, how many): consolidation-seed 0edeb6280e93a646435948b27e6ac60c786fc49a 中 batches.json 的 B25 全集，119 个 PR，首条 #1581，末条 #2381；任务目录 4 个文件。
Validator result (errors / warnings): 0 / 0，--strict。
Mismatches / failures / UNKNOWN items: 缺失、额外及 UNKNOWN claim_type 各 0；四项源文缺陷与开放条件见 README 和 ledger。
How to verify (one command): S=analysis/consolidation/_seed; python3 -B "$S/tools/validate_ledger.py" --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" --batches "$S/seed/batches.json" --batch B25 --repo . --strict analysis/consolidation/K01-B25/rows.jsonl
Out-of-scope leads (at most 3 lines): 0 条。
=== END CARD ===
```
