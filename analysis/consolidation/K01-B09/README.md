# K01-B09 · Ledger pass 1

在冻结种子 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`）上，按 PR 编号对 B09 的 59 个 PR 逐条登记。每行保留全部 seed 字段，并记录主张、适用范围、证据、验证来源和可见的依赖关系。PR 中的 replay 命令仅作为历史证据收录。Ledger validator 使用 `--strict`，结果为 0 errors、0 warnings。

## 计数

| 字段 | 计数 |
| --- | --- |
| `status` | `SPINE_CANDIDATE` 3，`SUPPORTING` 53，`SUPERSEDED` 2，`INFRA` 1，`DUPLICATE` 0，`DRIFT` 0，`ABANDONED` 0 |
| `claim_type` | `PROVED` 56，`CONDITIONAL` 1，`FINITE` 1，`NONE` 1，`OBSERVATIONAL` 0，`HEURISTIC` 0，`UNKNOWN` 0 |
| `polarity` | `POSITIVE` 38，`NEGATIVE` 18，`NEUTRAL` 3 |
| `verification` | `SELF_CHECK` 57，`INDEPENDENT_REPLAY` 2，`REFEREED` 0，`NONE` 0 |

`PROVED` 记录 PR 中给出的解析推导及其精确适用域。批内能够定位到另一条 replay PR 的两例是 #2056（#3725）与 #2193（#2206，核算部分）。其余 `SELF_CHECK` 记录 PR 内附的 checker，包括有独立历史审计但缺少独立 PR 编号的情形。

## SPINE_CANDIDATE

- **#2060** 以共享指数时钟计算 43/127 联合 Jensen refund，给出 B09 内最强的 whole-window 渐近上界 `<224.201493278458 ppm`，并为后续 effective gate 提供 head 输入。
- **#2214** 建立 congruence-weighted shifted Gaussian correlation 和保留自适应权重的 raw-square 估计，给出 `s=70` 的严格有效界，并为 #2219 提供解析输入。
- **#2219** 在 #2214 的输入上用 signed clipping 和 bandwise pooling 将有审计支持的 whole-window onset 前移到 `s=68`。同一 PR 还给出 `s=69` 时更紧的 cap。

## K03 跨批替换线索

- #2057 may supersede #1629 — #2057 明示有效 whole-window 的起点和第一项 cap 均有改善。K03 可据 #1629 的完整适用域与依赖确认。
- 批内明确替换链为 #2056 → #2059 → #2060。后两项分别从冻结 #1529 score 计算一次 refund。#1529 仍提供 score 和 transfer 输入。

## Route proposal

无。所有 59 行都使用已有 route。`TRANSFER_DENSITY` 40 行，`BOOLEAN_SIEVE` 13 行，`H91` 2 行，`ALGEBRAIC`、`GAP24`、`RANK7`、`TOOLING` 各 1 行。

## 难归类条目、修正和未决范围

| PR | 判定与范围 |
| --- | --- |
| #2031 | H91 的 kernel 下界有 Matveev 和 regulator 推导，独立解析审计仍待完成，取 `PROVED/MEDIUM`。第十个 frozen witness 和其他 varying-kernel 构造仍开放。 |
| #2052、#2053 | #2052 对固定可用 cell 的真实标签数给出下尾结论，尚无数值 onset 或 residual ppm。#2053 控制预算受限的 valuation-one CRT 覆盖，取 `NEGATIVE` 与 `BOOLEAN_SIEVE`。真实两平方见证、对抗性低素数组及 rank-7 C 仍开放。 |
| #2055 | Scalar energy 与 parent-cap 的障碍有明确定义的输入范围。Slice 71 的 localized energy 小于 `8.1628317134e-5` 仍是严格改进的充分条件。 |
| #2057、#2064、#2066 | #2057 的解析 transfer 在后继证明中继续被使用。#2064 与 #2066 分别改进 head 与 tail。其失败的 `s=169`、`s=168` 测试只涉及各自固定的保守预算。 |
| #2061 | 共享时钟和 exact rounding 的结果适用于一般构造。原生实例只验证局部 refund tick，因此取 `NEUTRAL`。 |
| #2062、#2069 | #2062 排除 H91 的 shared kernel，单符号及第十个 witness 仍开放。#2069 证明带指定 squarefree、off-branch 条件的 H-minus Kummer 最小支撑 degree 16，并给出有限 mod-16 分类，故主张取 `ALGEBRAIC/PROVED`。H-plus 与 literal C/T 仍开放。 |
| #2073、#2077、#2081、#2085、#2091、#2094 | 各 PR 的 effective onset 和 strict cap 成对记入。部分较晚起点提供更紧的 cap。#2077 的反例仅针对从 inverse moment 推出逐点下支撑的推理。 |
| #2097 | Exact fractional selection theorem 取 `PROVED`。整数选素数的未选残差至多 `20.3 x^(-2/3)` 是另列的 `s=107` 条件，原 PR 尚未建立。 |
| #2106、#2109 | 两项给出 subgroup-energy 解析推导及通过的 exact gate，独立解析审计待完成，均取 `PROVED/MEDIUM`。#2094 在其较晚起点保有更紧的 cap。 |
| #2113、#2115、#2121、#2126、#2128 | #2113 的固定 `s=98` 参数未过 gate。#2115 的障碍限于 moderate-divisor 证书。#2121 尚缺实际 active-hinge 上的 uniform localized 负差估计。#2126 和 #2128 只支付显式的 disjoint conductor families，剩余 prime-power 和 multi-top-prime discrepancy 仍开放。 |
| #2132、#2142、#2144 | #2132 的 main term 属于 signed CRT，physical-minus-CRT 尚待控制。#2142 的 countercontrols 约束特定短窗口的 uniform covariance。#2144 的已发表输入支持 `0.51`，另列 `0.52` 的论证使用 Pascadi preprint。 |
| #2138、#2177、#2181、#2186、#2193、#2204 | 较早 onset 与严格 cap 各自保留。#2186 去掉了 `s=75` 的 raw-only 障碍，#2193 的固定 allocation 仍超出 `45,446,299` ticks，#2204 以不同的 108-band signed budget 通过纯 `s=75` gate。 |
| #2139、#2145、#2148、#2153、#2163 | #2139 给出已证的 weighted inequality，但指定 allocation 还需要 uniform refund lower bound。#2145、#2148、#2153、#2163 分别限制 outer layer、mixed omitted depth、global missing-set contrast 和扩大后的物理 refund family。#2148 的 zero infimum 仅适用于指定 `{2,3,5}` 层，#2163 的 low-order middle residues 仍开放。 |
| #2160、#2164、#2166、#2169、#2190 | 分别记录可控的 reciprocal rectangle、signed CRT triangle limiting mass、growing split-prime screen 的失效、一个 Buchstab sector 和 exact inert support 的分离矩形渐近式。#2164 的 `41.521396%` 是固定 cell 上的 signed CRT limiting mass 覆盖率，边界与全域物理余量仍开放。 |
| #2161 | 周期 `151,200` 的穷举只覆盖指定三素数支撑，主张取 `RANK7/FINITE`，排除的是一条构造分支。第四素数与完整 literal C 仍开放。 |
| #2206 | 可移植 checker、合理性约束和多 band 优化都在给定算术输入下运作。主交付是工具，取 `TOOLING/INFRA`。 |
| #2213 | Gap-24 的实际共同两平方下界只覆盖指定 native phases 和窗口长度。Sharp covariance constant 仍开放。 |
| #2219 | 初版 transcript 的 nested square-root enclosure 内层精度不足。冻结 PR 使用向外取整的整数 fourth-root enclosure，另有更高精度的嵌套核算复现三个 payment totals。测试的 `s=67` allocation 仍未过 gate。 |
| #2221、#2252、#2253 | #2221 仅去掉 low reduced-denominator slice。#2252 的 large nonresonant truncation 与 #2253 的 support reduction 都附有解析推导和 exact controls，独立解析审计待完成，取 `MEDIUM`。小 cofactor、resonant aggregate 及全量 signed correlation 仍开放。 |
| #2233、#2238、#2246、#2255、#2263 | #2233 主张是带 `49,076,240` ticks 条件的 `s=67` gate，取 `CONDITIONAL`。#2238 的 cofactor 下界相对于饱和的 envelope。#2246 支付指定 17-free roots 的全深度 tower。#2255 采用向外修正的 `(4,4)` root cap `424,274,816` ticks。#2263 合并后的上界为 `417,919,676` ticks，距充分 allowance 还有 `368,843,436` ticks。 |

```text
=== TASK CARD ===
Task: K01-B09，B09 ledger pass 1
Result (one sentence): 完成冻结种子中全部 59 个 PR 的分类，确认 3 个 SPINE_CANDIDATE 和 2 项明确替换。
Exact scope (which PRs or files, how many): B09 共 59 个 PR，逐行见 rows.jsonl。交付 analysis/consolidation/K01-B09/ 下 4 个文件。
Validator result (errors / warnings): 0 errors / 0 warnings（--strict）。
Mismatches / failures / UNKNOWN items: 缺行 0，seed 字段不一致 0，UNKNOWN 行 0。未决数学输入、失败的固定参数 gate 与修正见上表。
How to verify (one command): python3 analysis/consolidation/_seed/tools/validate_ledger.py --seed analysis/consolidation/_seed/seed/ledger_seed.jsonl.xz --digests analysis/consolidation/_seed/seed/digests.jsonl.xz --batches analysis/consolidation/_seed/seed/batches.json --batch B09 --repo . --strict analysis/consolidation/K01-B09/rows.jsonl
Out-of-scope leads (at most 3 lines): #2057 may supersede #1629，供 K03 核对。
=== END CARD ===
```
