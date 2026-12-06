# K01-B08 第一轮分类

以冻结 commit `0edeb6280e93a646435948b27e6ac60c786fc49a` 为基准，按 `batches.json` 的 B08 顺序交付 59 条 ledger rows。用各条 digest 和需要补读的固定 PR head 判读 claim、证据及依赖。59 个获取到的 PR heads 均与 seed 的 `head_sha` 一致。所有 seed fields 保持原样。Validator 输出如下。

```json
{"claim_type": {"FINITE": 5, "PROVED": 54}, "errors": 0, "rows": 59, "status": {"SPINE_CANDIDATE": 1, "SUPERSEDED": 1, "SUPPORTING": 57}, "warnings": 0}
```

## 分类计数

| 字段 | 值 | 条数 |
| --- | --- | ---: |
| status | SPINE_CANDIDATE | 1 |
| status | SUPPORTING | 57 |
| status | SUPERSEDED | 1 |
| status | DUPLICATE、DRIFT、ABANDONED、INFRA | 各 0 |
| claim_type | PROVED | 54 |
| claim_type | FINITE | 5 |
| claim_type | CONDITIONAL、OBSERVATIONAL、HEURISTIC、UNKNOWN、NONE | 各 0 |
| polarity | POSITIVE | 46 |
| polarity | NEGATIVE | 13 |
| polarity | NEUTRAL | 0 |

按正文判定的 routes 为 `TRANSFER_DENSITY` 22、`H91` 16、`BOOLEAN_SIEVE` 14、`ALGEBRAIC` 5、`RANK7` 1、`NATIVE_MISC` 1。Seed 预分组均为 `TRANSFER_DENSITY`。`OTHER` 共 0 条，route proposals 共 0 条。

## Spine candidate

- **#1629** 经 #787 Wave 131 独立核对，在本批同组 whole-window 和逐 mod-216 slice caps 下给出最小的已支持 stopping threshold `X ≥ 2^(2^328)`。它复用实际窗 transfer、period bounds、signed test 和 omitted-energy decomposition。

## Supersession

批内认定 #1560 替代 #1554 的两格 effective certificate。#1560 在同两格给出更紧的 cap，并将覆盖范围扩到全 216 格及全窗。后续 #1589、#1592、#1616、#1625 的结果各自仍留下可复用输入，分别按 ledger 中的依赖关系保留。

供 K03 复查的跨批线索如下。

- #1592 may supersede #1534 的旧 mixed-moment period charge。#1592 明称替换该项，同时沿用双端点 lattice estimate。
- #1987 may supersede #1984 的原 septic deformation exclusion。#1987 声明覆盖扩大的参数族，旧件的其他内容需由 K03 核对。

## 边界判定与已记录问题

- **#1554、#1559、#1569、#1570** 有具体校正。分别为 Chamizo 打印卷积的二倍归一化冲突、Gaussian gcd identity 的 unit orientation、须在 generic roots 上取商以保留 Gaussian algebra、fixed-slice 的 finer modulus 须确定 event gate。#1569 的 normalization/kernel 双向 reduction 记作 `PROVED`。字面 (C) 仍为 `UNKNOWN`，所需 module generator 和两平方坐标均未取得。
- **#1558、#1564、#1566、#1598、#1600、#1604** 分别处理 single-modulus hard scale、稀疏 proxy、固定 interaction-order barrier、自适应完整 CRT barrier、within-bit tail 和实际 Gaussian cross moment。其上界或障碍适用各自的 certificate 或 proxy。完整 omitted-coordinate 与实际 proxy low-tail 比较仍缺。
- **#1574** 的 protected control 只有文中列出的 local residue checks。该特定 (r) 的 Gaussian support 尚未单独核验。**#1575、#1579、#1583** 的 ppm 是 relative squared-error certificate floors。#1583 的更紧双素数结果保留了 #1579 的 pair-cover 结果，且 40-fiber 下界有特定的旧模数适用域。
- **#1587、#1589、#1592、#1596** 分开记录立方根乘子、固定阈值的更紧包络和放宽包络的更低阈值。#1596 的 `0.9333` 与 `0.938` 采用不同 baseline，且该 PR 的独立 proof audit 尚未完成。
- **#1613、#1616、#1619、#1621** 区分粗 high-region contrast、已记入完整 reference 的能量、global-moment sharp limit 与可实际扣除的 modulus-outside savings。#1616 提醒再次扣除 mod-5 contrast 会 double-count。#1619 的主 polarity 取 sharp barrier 的 `NEGATIVE`。#1621 的正扣量未跨过已报 rounding 门槛。
- **#1649、#1660、#1745、#1774、#1778、#1782、#1783、#1787、#1845、#1849、#1860、#1864、#1891、#1909** 的主体是实际 label sieving、Boolean moments 或其精确 proxy，归入 `BOOLEAN_SIEVE`。#1745 的通用 exact algorithm 与 single-gate inequality 记 `PROVED`，300 个窗口是 finite controls。#1783 的高 dyadic mode 消失限制了可扣除项，记 `NEGATIVE`。#1845 的单标记 ceiling 按正文中的解析推导记 `PROVED`、`MEDIUM`，独立核对仍在排队。#1864 以正向 transfer 为主，另记录 squarefree-only obstruction。各项的剩余 signed covariance 或全局 zero-rate 适用范围见 rows。
- **#1799、#1854、#1862** 的核心交付是有限 prime/character panels，记 `FINITE`。各个 cutoff 和 family-specific 首次失配分开记录。#1854 的旧 1456-column 族在 563357 失配后由一个合法列修复，扩大后的 4928-column 计算在 PR 中有 root replay，独立 direct-(W) 核对仍在排队。#1862 未搜索 610000 以上的首个失配。
- **#1847、#1877、#1885** 分别给出 whole-kernel height、全相位分离和 dyadic depth 恢复，记 `PROVED`。#1877 关于大 split prime 支撑的第二项需相应 (W) 为两平方。H91 各条均未报告第十个 protected positive。
- **#1895、#1939、#1992、#1998、#2001、#2006、#2014、#2022** 隔离 determinant proof 的各个区段、Pell trace replay 及新计算覆盖的 scope。#2006、#2014 的核心是有限 slope-cell certificates，记 `FINITE`。#2014 在较低 cutoff 留下的两处未决切片用更高 cutoff 关闭。#2022 提出更强的统一 quadratic cutoff，正文给出解析论证，独立审核待完成，取 `MEDIUM`、`SUPPORTING`。
- **#1987、#1991、#1994、#1997、#2000** 主体是 septic/Kummer 支撑，归入 `ALGEBRAIC`。分别记录 deformation exclusion、norm test、full sextic word、three-character test 和 repeated-(q) 修正。#2000 的单个 (q) test 覆盖任意 multiplicity，而完整 three-bit equivalence 仍要求 (q) 之外的 reduction 为 squarefree。全局 (T) 和 (C) 仍为 `UNKNOWN`。
- **#2005** 给出 native lattice packet 的候选 signed saving，采用 `NATIVE_MISC`、`MEDIUM`。有限 replay 核对 determinant 与曲线重构。几何与解析估计仍待独立审核。

在 `verification` 中，只有可定位到另一 PR 的 replay 才记 `INDEPENDENT_REPLAY`。只在本件说明有 root 或独立重放时，保留本件 checker 的 `SELF_CHECK`，并在相关 `notes` 记录限制。分析候选稿及有限 checker 的覆盖范围以各 row 为准。

## TASK CARD

```text
=== TASK CARD ===
Task: K01-B08 — ledger pass 1
Result (one sentence): 按冻结 seed 顺序完成 B08 全部 59 条分类，其中 #1629 为唯一 SPINE_CANDIDATE。
Exact scope (which PRs or files, how many): _seed/seed/batches.json 的 B08 59 个 PR，四件交付均位于 analysis/consolidation/K01-B08/。
Validator result (errors / warnings): 0 errors / 0 warnings
Mismatches / failures / UNKNOWN items: 0 seed/head mismatches，0 missing rows，0 UNKNOWN ledger rows。原研究仍有 literal C、Kummer T/C、H91 第十个见证和 Boolean signed remainder 等未决项，详见上文。
How to verify (one command): PYTHONDONTWRITEBYTECODE=1 python3 analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B08 --repo . --strict analysis/consolidation/K01-B08/rows.jsonl
Out-of-scope leads (at most 3 lines): K03 复查 #1592 对 #1534 的部分替换与 #1987 对 #1984 的覆盖。
=== END CARD ===
```
