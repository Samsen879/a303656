# K01-B36 · PR ledger 第一轮

按冻结种子 `0edeb6280e93a646435948b27e6ac60c786fc49a` 单独审核 B36 的 111 条 PR，保留种子字段和批内顺序。逐条读取 PR description、主文档和 claim markers。需要确认正文结论、适用范围或复验命令时，从对应的冻结 `head_sha` 补读。分支从开始时的 integration head `5a52ac854da5bc5c3b6f9a26ae62d31a64cde3ce` 建立。

## 计数

| 字段 | 值 | 条数 |
| --- | --- | ---: |
| status | SPINE_CANDIDATE | 7 |
| status | SUPPORTING | 104 |
| status | SUPERSEDED / DUPLICATE / DRIFT / ABANDONED / INFRA | 各 0 |
| claim_type | PROVED | 95 |
| claim_type | CONDITIONAL | 3 |
| claim_type | FINITE | 13 |
| claim_type | OBSERVATIONAL / HEURISTIC / UNKNOWN / NONE | 各 0 |
| polarity | POSITIVE | 84 |
| polarity | NEGATIVE | 25 |
| polarity | NEUTRAL | 2 |

`SELF_CHECK` 87 条，`NONE` 24 条。`verify_cmd` 记录历史 PR 写明的复验命令。`PROVED` 表示该 PR 为所登记的范围给出了论证。若 PR 只复验有限输入，证据和 notes 保留这个范围。此次重放的是 ledger validator、文件哈希和提交路径。

## SPINE_CANDIDATE

- #1664 给出实际加权条件首矩的完整 profinite (L^2) 极限，以及固定模数之外的尾界和严格正遗漏能量。
- #1684 支付偶指数 local profile 的全部无权碰撞预算，将几乎处处的零极限缩减为有限灭绝问题。
- #1765 统一控制任意惯性导子支撑和深度的固定谱能量，提供 #1771 使用的尾界。
- #1771 把真实移动首矩的逐频平方和收敛扩大到任意固定对数幂，支撑从固定谱到移动投影的转移。
- #1819 给出原生标签对中固定正比例子族的自然阶真实低 (K) 下界，供 #1823 使用。
- #1838 给出固定 open cell 内对原 (pi/2) pair upper multiplier 的严格定性改进，解析证明仍待独立复核。
- #1897 证明约定带宽内的精确 restriction norm，将 Selberg 主阶障碍推广到任意 square-sum majorant。

## 疑似跨批替代和 route_proposal

跨批替代线索 0 条。B36 文档中明确的递进关系有 #1771 对 #1769、#1841 对 #1838、#1999 对 #1993。原论证或原适用范围仍有用途，保留在 ledger 的依赖或 notes 中。

`route_proposal` 0 条。数学内容归入 `ALGEBRAIC`（23）、`BOOLEAN_SIEVE`（45）、`LOCAL_POSITIVITY`（12）、`RANK7`（12）和 `TRANSFER_DENSITY`（19）。

## 难分类项和已见问题

- #1644、#1665、#1679、#1696、#1727、#1851、#1901、#1912 等给出受限 Fano 候选的实际见证或排除，记 `POSITIVE`。#1683、#1701、#1861、#1879 的主结论限制特定构造方法，记 `NEGATIVE`。#1692 单列真实双范数和七行局部 CRT。该 CRT 类的最小代表缺少全局整除证书。
- #1702 给出精确有限前缀判定器，#1715 给出已有支持语义下的算法基准，两条记 `NEUTRAL`。#1712 还给出了原生 7/43 反例，确立不受约束的两位修复可能删除活地址，记 `NEGATIVE`。
- #1716 的三平方见证只改善字面 (C) 的已有表示。#1714 和 #1728 分别否定从三平方方向推出联合四次根、用有限模存在性区分十八个整数分支。#1725、#1731、#1742 给出不同的精确缩减，字面 (C/T) 仍待判定。
- #1753 采用 PR 顶部的审计修正。简化的 Rédei image test 额外要求 (Cequiv1mod8)。一般版本保留二进 genus character。反例 ((29,4,13)) 和修正已入 `defects`，字面半元仍缺失。
- #1757、#1759、#1876、#1894、#1897、#1904、#1969、#1973、#1977、#2010、#2023、#2080 的主结论是限定投影、筛权、频带、松弛、方向或菜单的障碍，记 `NEGATIVE`。各自的量词保留在相应行。#1796 只限制差值平方表示法。#1924 的反例是矩数据的有限分布，未声称能由原生移位实现。
- #1771、#1793、#1800、#1803、#1807、#1810、#1819、#1832 的有限复验范围与解析论证分开记录。#1823 明示以 #1819 的自然阶下界为条件。#1869 的 centered factor 依赖 physical projection transfer，raw factor 单独给出，故后二者的主结论记 `CONDITIONAL`。
- #1838、#1841、#1929、#1945、#1950、#1960、#1962、#1966、#1979 由正文的实际主张确定范围。部分 PR 将结论标为 candidate 或等待独立审核。保留正文已论证的限定结论，降低相应置信度；有限 fixtures 不确认解析常数。#1841 没有给出显式 (X_0)。
- #1853 的主阶扣减使用较低 cutoff。#1856 在原 cutoff 取得低阶扣减。#1881 和 #1884 的 genuine false/false 计数已成立，原权重下仍分别有 companion-size 和三 companion 的未决质量。#1865 是可用于上界的负协方差分量，记 `POSITIVE`；其余项可能抵消。
- #1932 和 #1935 的小面板给出负 projected covariance。#1938 的 all-inert 符号反转限制将小面板符号外推的做法，记 `NEGATIVE`。#1941 和 #1945 缩小投影及 root 分支预算，真 residual 的符号仍未判定。
- #1980–#2023 的 packet 结果逐项按 PR 的 conductor 范围、principal 或非 principal 分量以及 unit gates 登记。#1990 的原生反例纠正了未缩放坐标的 (Mmid k_0) 限制，已入 `defects`。#2021 的可证主张是 principal term；完整单边 remainder 仍缺。
- #2027、#2030 的 literal controls 和 component locks 有精确复验记录，扩大后的完整搜索只有 worker 计数和源文件，root 未全量复跑。#2036 的五行见证以真实坐标、模数读数和严格高度区间计入，和投影搜索 tally 分开。
- #2071 的十四类精确覆盖是主结论。扩展构造另外依赖 order hypothesis。#2072 的一轴 blocker 只针对指定 progression，#2076 的恢复需要两轴；#2080 的真实零下界只约束每个 visible address 内最多三个矩形类。

## 校验记录

冻结 validator 在 `--strict` 下通过 111 条，0 errors、0 warnings。#1838、#1869、#1872 各有两处正文引文超出 digest，引文按相应冻结 head 核验。`SHA256SUMS` 覆盖其余三件产物。命令见 `REPLAY.md`。

=== TASK CARD ===
Task: K01-B36
Result (one sentence): 完成 B36 第一轮的 111 条独立分类与逐行证据登记。
Exact scope (which PRs or files, how many): 冻结 B36 的全部 111 条 PR；只新增 README.md、rows.jsonl、REPLAY.md、SHA256SUMS。
Validator result (errors / warnings): 0 / 0
Mismatches / failures / UNKNOWN items: 台账缺行、字段差异、引文失败、UNKNOWN 行均为 0。审计修正、待复核解析范围及局部结论见上。
How to verify (one command): 在按 REPLAY.md 取得三个引文 commit 后，从仓库根目录运行 `S=analysis/consolidation/_seed B=analysis/consolidation/K01-B36; python3 "$S/tools/validate_ledger.py" --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" --batches "$S/seed/batches.json" --batch B36 --repo . --strict "$B/rows.jsonl" && (cd "$B" && sha256sum -c SHA256SUMS)`。
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
