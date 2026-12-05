# K01-B23 · Gap-24 ledger pass 1

按冻结清单的 PR 顺序逐条归档 B23，共 69 条，覆盖 #3366 至 #3717 之间清单列出的全部 PR。69 个 PR head 均与 seed 一致，保留全部 seed 字段。69 条均归入 GAP24，共有 203 条逐字引用。

| 字段 | 计数 |
| --- | --- |
| status | SPINE_CANDIDATE 3，SUPPORTING 66，其余 0 |
| claim_type | PROVED 67，CONDITIONAL 1，FINITE 1，OBSERVATIONAL 0，HEURISTIC 0，UNKNOWN 0，NONE 0 |
| polarity | POSITIVE 53，NEGATIVE 16，NEUTRAL 0 |
| verification | SELF_CHECK 69。历史 PR 均给出 checker 入口；本批核对 ledger 引文与静态文件校验和。 |

## SPINE_CANDIDATE

- #3366 给出原两相位各自的长区间 uniform Boolean 下界和原窗口宽度下的 favorable-start 结果。后续 mixed-start 论证使用其 phasewise weighted counts。
- #3381 给出 least primitive origin 的汇总 barrier。达到临界 mixed scale 的贡献须落在 macroscopic origin 区域，后续 quotient packing 使用这一范围。
- #3398 在每个充分大的原临界窗口、两个原相位上构造权重严格为负的真实 Boolean witnesses，排除对原 signed Brun weight 的逐点非负性假设。

## K03 跨批替代线索

- #3366 may supersede #3355 — favorable-start 间距界可优先比较；#3366 仍使用 #3355 的 completion、Brun weight 和 short counts。
- #3398 may supersede #2341 — 可比较原 Brun weight 的负值见证及 cutoff 量词；#2341 的 convolution-power minorant 有独立范围。
- #3517 may supersede #3455 — 可比对 continuous open band 的最终 bound；#3539 分别引用 #3455 的 all-cusp mean 与 #3517 的逐字下降。

## Route proposals

0 个。全部结果处理 Gap-24 本身或其原几何、端点、频谱接口。

## 边界判定

- #3370 的反例发生在保留 phasewise 输入的 selected pool，主张是 marginal inputs 无法推出 simultaneous starts。#3373 和 #3377 在 unselected pool 构造真实但 subcritical 的正贡献，分别覆盖反射族和 separated-pivot 族。
- #3386–#3427 区分单 strip、分离 offset、consecutive offset 和固定 determinant fibre。#3420 的 reciprocal energy 为正向局部结果，#3427 的反控阻止将它逐项转用到原 unweighted triangle。
- #3432、#3435、#3439 的证明分别覆盖 near-lag parity、短 anchor gap 和 cross-midpoint incidence。#3442、#3443、#3450 保留实际符号，已付频段各有明确边界。
- #3448 对所有合格 split primes 给出 symbolic spectrum，五个素数的 matrix replay 是 finite control。#3455 随包给出限定范围的解析证明及 finite replays，因此记为 PROVED。高支撑 continuous residue 和 real discrete band 仍缺。
- #3463 的正向结论依赖 lag-center average，固定中心反例限于指定 pencil family。#3487 衡量正 pair weight 的 reflection 上限。#3492 和 #3495 分别记录两组 pair 的 mean compensation 及其横向不稳定性。#3497–#3502 的 endpoint coefficient 判据各有给定 branch 或 unreflected family。
- #3510 是 FINITE，完整穷举两个固定 norm 的原表示，fixture 的 beta = 1/12 超出该线的 asymptotic range。#3513 的 PROVED 结论针对固定 square classes 或固定 finite menu，并给出共同乘数的显式 cutoff。
- #3539–#3567 中 large-tail、polylog cutoff、selected prefix 和 seven-positive sector 使用不同投影。#3546 继续依赖 #3539 的 same-projection subtraction。#3555 的 fixed-b 窄带与 full low pool 有不同量词。
- #3571–#3607 的低支撑结果覆盖各自明列的 word selection。#3579 的配对预算替换对应 singleton constant branch 的线项。#3582 的几何正性和 discrete net 有不同适用范围。#3586、#3590 的主结果是 grouped geometric sign obstruction，#3594 的主结果是新范围的 net bound。#3603 的固定比例按 word cardinality 计量。#3607 的 fixed-13 反控适用于 absolute comparison expression，fixed-13 signed little-oh 仍缺。
- #3610–#3641 的 row cuts 针对几何源。#3619 明确接管 #3614 在包含范围内的 six-slot payment，#3614 仍保留具体构造和单独的短切片估计。#3632 的临界指数属于上界预算。#3636 的高频反控属于 endpoint majorant。#3638、#3641 的结论分别落在给定坐标 wedge 和 near-diagonal wedge。
- #3643–#3650 的 aperture 限制针对分别计费的 chart budget。#3653–#3677 区分相对同族 absolute Gram bound、选定 principal modes 的绝对界和整个 fixed angular block 的 start RMS。#3677 的 bad-start 界按测度与连续区间长度表述。
- #3681 记为 CONDITIONAL，pointwise 和 packing 结论需要同一 positive envelope 的 normalized L² bound。Native packet 另证 persistence loss 的 sharpness。#3683 在指定 shell 上补上独立的 positive mean/RMS。#3687 的 pointwise saving 覆盖所列 large-squareful tails。
- #3707 的估计覆盖指定整除频段。#3713 证明单行两 radial branches 的聚合障碍。#3717 把它推进到同一实起点的 growing row mask，joint-unit unrestricted aggregate 仍缺。

## 证据问题

按 B23 PR、所链接的冻结文件及其声明的 SHA-256 去重，对同批来源的 96 条静态 pin 做了字节校验，90 条相符，6 条不符。下表列出全部不符项，对应 5 条 ledger 记为 MEDIUM，并在 defects 中记录。数学分类依据冻结文本给出的证明范围。

| 声明 SHA-256 的 PR 及行 | 所链接证明 | 声明 SHA-256 | 冻结 head 的实际 SHA-256 |
| --- | --- | --- | --- |
| #3386 PROOF.md 82 | #3381 | 49f1ffa1b3d6e10e42bad1120e3156bc6d9e388f3b35cd8d1b367a90361e910d | e0dfe45fc1211972805cb24965ec2471396a282fd76ef515a991f95fac3b8264 |
| #3386 PROOF.md 83，#3390 PROOF.md 83，#3396 PROOF.md 77，#3414 PROOF.md 78 | #3366 | 9dcef312cd1d38f45789d889dba249ad27c2815713a4f4c9687f0196840d28c2 | c3004f8dbccd1a1d42cb25f0f8fb1e2f414e370863a29d5634a6fea5f8bf90ca |
| #3427 PROOF.md 90 | #3420 | 62b1d5ca10c5781805119960692e6a9b61fd6ac9692a234782bedc5cd6eacd97 | a4e98a312c90d0d85e49235f4f5b5ea81c96a1850d9e9dec6bbcc47f5caaca72 |

#3366 的证明另记录 #3355 finite fixture 的 exponent comment 更正，以及相应的精确参数检查。

=== TASK CARD ===
Task: K01-B23 ledger pass 1
Result (one sentence): B23 的 69 个 PR 已完成证据分类并通过冻结 validator。
Exact scope (which PRs or files, how many): 冻结清单 B23 的 69 个 PR，四件产物位于 analysis/consolidation/K01-B23/。
Validator result (errors / warnings): 0 errors / 0 warnings。
Mismatches / failures / UNKNOWN items: 0 条缺失，0 条 UNKNOWN，0 个 PR head 与 seed 不符，6 条同批来源 SHA-256 不符，涉及 #3386、#3390、#3396、#3414、#3427。
How to verify (one command): sed -n '/^~~~bash$/,/^~~~$/{ /^~~~/d; p; }' analysis/consolidation/K01-B23/REPLAY.md | bash
Out-of-scope leads (at most 3 lines): K03 线索见上方跨批替代段。
=== END CARD ===
