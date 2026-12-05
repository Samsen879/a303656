# K01-B15 · Ledger pass 1

按 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`）的 B15 清单，按 PR 编号逐条审核 #1758 至 #3714 的 101 个指定 PR，保留全部 seed fields。分类以主文档的结论、量词和证明范围为准。40 条 ledger row 的引文需要从冻结的 PR head 复查，其余 61 条可由 seed digest 验证。严格 validator 结果为 0 errors、0 warnings。

## 计数

| 字段 | 计数 |
| --- | --- |
| `status` | `SUPPORTING` 95，`SPINE_CANDIDATE` 3，`SUPERSEDED` 1，`INFRA` 2 |
| `claim_type` | `PROVED` 91，`CONDITIONAL` 5，`FINITE` 3，`NONE` 2 |
| `polarity` | `NEGATIVE` 84，`POSITIVE` 14，`NEUTRAL` 3 |
| `route` | `PELL_JR` 53，`H91` 39，`RANK7` 7，`META` 2 |

`OBSERVATIONAL`、`HEURISTIC`、`UNKNOWN`、`DUPLICATE`、`DRIFT` 和 `ABANDONED` 均为 0。原 PR 对实际 witness 或未覆盖分支的开放问题见下文及各条的 `notes`。每条 `SELF_CHECK` 记录该 PR 随附的 checker 或 replay；本批复验的是 ledger、引文和交付文件。

## SPINE_CANDIDATE

- #3536 证明所有实际等差进程上的 fresh LR34，给出逐模的 JR4 等价 JR3 归约，并被后续同步结果直接使用。
- #3563 用同步 residue refinement 和已证的低指数 slices 完整分类原 split labels。大于 32 的标签恰为 34、52、754，结论覆盖无界指数。
- #3569 给出实际模数的 cofinal tower 及精确 full return order，给固定 witness panels 的适用范围划出边界，并为后续 first-band、second-band 判据提供共同输入。

## Supersession 与 route proposals

批内 #1985 明确涵盖 #1981 的同一个 `172/181` anchor，以新的全轨道证明替代有限高度窗口。#1859 只加强 #1855 的负单位分支，#3608 补足 #3605 的 maximal-integral lift，后续 finite-panel basis 继续使用前序 compiler 和 witness，因此这些前项保留 `SUPPORTING`。

供 K03 核实的跨批候选只有一条。

- #1985 may supersede #1975。范围限于 #1985 明确比较的 named anchored slopes；是否覆盖 #1975 的全部 spacing 结论仍待核实。

`route_proposal` 共 0 条。对涉及 Pell 的 H91、Rank-7 以及纯历史 audit，分别按主要结论落入 `H91`、`RANK7` 与 `META`。

## 分类边界与遗留问题

- #1758、#1785、#1858、#1868、#2268 分别限制 residual order、假设的 CRT kernel classes、split-prime 界或 tail 的指定区间。保留各自的精确量词。#1858 的 1,175 位 review-copy mask 存在转录问题，发布的 1,232 位 mask 经精确读回复验一致。#2294 的 16/25 只对应文中指定的固定 Frobenius classes。
- #1770、#1775、#1779、#1813、#1824、#1833、#1839、#1926、#2215、#2218、#2285、#2345、#3157、#3168 与 #3228 的 obstruction 涉及特定图表、系数范围、统一公式、因子传递或方向区间。离轨真见证保持离轨身份。#2285 有随附证明，按新数学结果分类。#2345 记录独立推导对线性项的更正。任意坐标构造及第十个受保护 H91 正项仍开放。
- #1805、#1855、#1859、#1863、#1867、#1870、#1874 的 literal `C` 与 `T` 仍未决定。#1863 的实际 midpoint、#1867 的 narrow order four、#1870 的 literal opposite edge 及 #1874 的 ordinary principality 尚待求定。对已证的 reduction、equivalence 和有限 exclusion 分别赋型。
- #1923 的普通整数计数与压缩 Pell 零解证书使用不同输入形式。#1948 的单点 bound 依赖实际因子；#1981 的结果是有限窗口证书，#1985 的全轨道证明限于所列 reduced denominator。#2032 依赖 #2031 的 all-kernel lower bound。#2034 的分母整除定理本身已证，反复出现的 kernel 公式分类还用到 #2032。
- #2229 的任意深度有限 panel 可再细化至 1523 veto，整体同时避开所有 inert primes 仍开放。#2602 的 isolated rational (w_1)、#2630 的 covering modulus 和两个全块、#2655/#2660 的其余 order domains，以及 #2925/#2931 的其余 cofactors 均未解决。#3221 的精确 menu size 是局部归一化结论。
- #3274 的 digest 缺主文档，冻结 head 有历史审计正文、checker 和 receipt。#3437 是对已有结果的 transport audit，第二 Pell-29 progression 的 isolated (+13) 仍开放，#367 的 weighted 结论使用自身的证明。#3505 为已发表的 edge 增加 coefficientwise proof；#3507 的 native norm readout 取决于 #1286 的原 witness。#3512、#3516 提升特定 readout 的精度和深度。
- #3536、#3541、#3543、#3544、#3552 至 #3554 分别区分逐模归约、单移位、部分联合与指定 full returns。#3553 给出四十 gates 外的一个族，原 39-prime uniform guarantee 的范围依旧由 #3552 给出。
- #3557 至 #3563 分别记录 reflection、定性 finiteness、低指数精确结论和无高度上限的分类。#3564 至 #3566 的 Hall 及 prime-factor 保证继续沿用已发表的 witness rows。#3569 的 cofinal construction 从偶数 (Bge8) 开始，文中的 witness 下界使用偶数 (Bge10)。
- #3572 的 local gate 已通过文中证明，给定 first-power prime 的 depth-one 构造另有前提。#3575 与 #3577 的联合存在性要求同一 band 中有合格的实际素数，并满足各自选取条件。#3581 与 #3585 的互素或 shared-digit rules 同样以给定素数为输入。#3588 的无条件结论只保证 fresh odd support；inert depth one 同时依赖 Artin supply 和独立的 Wieferich-type density 假设。
- #3593、#3596、#3609、#3613、#3616、#3620、#3634 使用不同 parity、有限 panel 或选定 witness 机制。#3600 的归一化 norm tests 无法额外提供首个 shift-6 inert witness，#3605/#3608 依次证明 field orientation 和 maximal-integral lift。#3624/#3630 的 veto 涵盖已付清 2-part 的指定 unpaid quotients；其余 quotient 或未饱和相位仍开放。
- #3640 的 strong gcd 需要保留分支 marks。#3644 的 7127 是加 27 后的必要下界，#3648、#3651、#3655 的真实 adverse controls 分别限制指定素数、素数对或给定方向组合。#3658 和 #3660 的失败结论对应指定有限菜单。
- #3665、#3682、#3686、#3689、#3693、#3696、#3703 逐次扩充有限菜单，记录的是各版精确 basis。#3671 关闭指定的 order-33 候选，#3676 的 Kummer 结论固定 primary conductors，未判定 exterior smoothness。#3708、#3711、#3714 给出两个剩余 arms 的指定 mark/phase 判据及排除，两个完整 arms 和任意 return orders 仍开放。

```text
=== TASK CARD ===
Task: K01-B15
Result (one sentence): 已完成 B15 的 101 条 pass-1 ledger row，标出 3 条 SPINE_CANDIDATE。
Exact scope (which PRs or files, how many): 冻结 B15 清单中的 101 个 PR（#1758 至 #3714，按清单选取），4 个任务文件。
Validator result (errors / warnings): 0 / 0
Mismatches / failures / UNKNOWN items: 缺行 0，UNKNOWN 类型 0。#1858 的来稿 mask 转录问题及各 route 的未决结论见上文。
How to verify (one command): bash <(sed -n '/^```bash$/,/^```$/{/^```/d;p;}' analysis/consolidation/K01-B15/REPLAY.md)
Out-of-scope leads (at most 3 lines): #1985 may supersede #1975（named anchor 的 spacing 部分，交 K03 核实）。
=== END CARD ===
```
