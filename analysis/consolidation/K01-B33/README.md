# K01-B33 第一遍台账

按冻结种子 `0edeb6280e93a646435948b27e6ac60c786fc49a` 的 B33 清单逐条分类。111 个 PR 各有一行，按 PR 编号排列，保留全部 seed fields。223 条引文取自冻结 digest 的编号原文或 PR body。摘要不足时按冻结的 `head_sha` 补读原文。严格 validator 得到 0 errors、0 warnings。历史 PR 的脚本仅作为证据记录，本任务复验的是台账。

## 精确计数

| 字段 | 值 | 行数 |
| --- | --- | ---: |
| status | SUPPORTING | 111 |
| claim_type | PROVED | 94 |
| claim_type | FINITE | 13 |
| claim_type | CONDITIONAL | 4 |
| polarity | POSITIVE | 70 |
| polarity | NEGATIVE | 35 |
| polarity | NEUTRAL | 6 |
| confidence | HIGH | 52 |
| confidence | MEDIUM | 59 |

其余 status 和 claim_type 的计数均为 0。数学路线计数为 NATIVE_MISC 65、BOOLEAN_SIEVE 19、TRANSFER_DENSITY 10、ALGEBRAIC 9、POINTWISE 6、PADIC_LIFTS 2。verification 为 SELF_CHECK 110、INDEPENDENT_REPLAY 1，后者是 #768 对 #765 固定因子三范数构造的独立复验。

## SPINE_CANDIDATE

0 条。#356 完成了固定 68 行的有限面板，#500 给出选定 split profile 的低尾界，#633 改善了 local certificate 的 reserve 下界。相应的实际高度、总体例外密度和更广范围的 reserve 结论仍有缺口，所以保留为 SUPPORTING。

## 供 K03 复核的跨批 replacement 线索

- #631 may supersede #599。#631 重新处理固定块的平衡范围和 1+1 边界，并给出全正指数 simplex 的界。需核对 #599 的量词和独立结论，暂未写入 supersession 字段。

#356 明确复用 #354 的 4,785 个认证状态。#633 在改进 reserve 下界时复用 #630 的幸存进程。#781 修正前一版消元式，但仍采用原来的因子恒等式和整数坐标构造。这些关系保留在相应的依赖或说明字段中。

## route_proposal

0 条。#391、#448 的主结果是 divided jet 与非单位 pivot 的 lift，归入 PADIC_LIFTS。#721、#725、#739–#742 和 #746、#751、#754、#758 的主结果是代数曲面、整化或有理覆盖，归入 ALGEBRAIC。Gaussian profile、协方差和实际窗口误差的工作归入 TRANSFER_DENSITY。原 Selberg 权下的 Boolean 二阶项和支撑分解归入 BOOLEAN_SIEVE。

## 边界判断与未决项

- #342、#344、#351、#396、#400、#460、#468、#500、#511 给出局部或选定范围内的新界和归约。#342 的混合符号反控、#351 的 relaxation vector、#500 的 scalar residual 是独立于主结论的限定。#396、#400 缺完整 inert cutoff，#511 的二阶矩限于 Gaussian 权。#505 则以粗中心化后的负交叉项反驳少算协方差，记 NEGATIVE。
- #354 认证 4,785/4,788 个状态，剩余三个状态由 #356 补证。#356 的 348,499/348,511 个物理行与指定 n 的指数高度是两个量词。#361 针对从周期质量推出指定窗口幸存的推论，记 NEGATIVE。#364 构造了固定目标的低高度真范数，记 POSITIVE。
- #371 的 joint cap 改善给出固定窗口的幸存证书，另有一个 LP gap 控制。#383、#388、#392 改进 solver 而保留原最优 cap，#530 以新方法复算原面板，#554 独立再证原 cutoff，均记 NEUTRAL。#391 是有限包的三种结果汇总，closure checker 在其他输入上可返回未决，也记 NEUTRAL。#404 在另一原生包上认证新 cap。
- #435 的主结果是可行 shift 的精确 spectrum 和无穷多真见证。#448 保留 box compatibility、strict contraction 与 affine residual 条件。#458、#513、#520 分别限制固定坐标预算、共同阶分组和 pairwise reconstruction。#518、#523、#527 的主结果是可用的新计数归约，矩形平移或曲率的反控记录在各行。
- #543、#550、#558、#560、#600、#603、#618 记录明确范围内的最优值、下界或证书归约。#546 和 #609 的主结果分别针对 common binary focus 和 fractional relaxation 的失败。#550 的权重 17 是指定 encoding 内最优。#560 的 geometric price 仍需逐项检查实际 lift，#600、#603 优化的是固定整数上的模数。
- #630、#633、#637、#650、#654、#657、#662、#667 限制 local certificate 的排除能力，方向记 NEGATIVE。#633 只有 log-star 界无条件，log-log 界另需阶条件。#637 不提高增长阶。#650 明确保留 unit second carry 假设。#662 的物理和有效深度不同，固定 reserve 数时的高度指数没有渐近锐性结论。#641、#643、#646、#664 记录新的有限幸存归约或下界，分别保留跨轴周期、截断高度、triple overlap 和 skew lattice 的控制范围。
- #631、#639、#642、#647、#665、#668、#671、#690、#694、#743、#753、#757、#773 的收益均按其块、窗口、谱分量或端点计。#639 的固定幂次删尾反例与可证明的 ultrasmooth 删尾分开。#690 在较低筛限可变号。#743 的全深度界依赖较大根积阈值，平衡块仍缺素数项。#757 的改进仍高于完整预算。#773 只改善端点阶。
- #651、#655、#676、#680、#744、#750 的主结果分别反驳只留一阶差分、先截原始阶数、统一吸收小对侧、统一估计同模数四路符号、逐模 Hölder 预算和逐对取正部。这些障碍针对各自方法，原完整 signed sum 仍未解决。
- #649 保留两种 displacement parity 后得到扇区归约。#675、#679、#682、#692 仅在各自冻结 correction family 内给出障碍。#670 反驳局部标签决定真范数。#673 构造同一整数的三个真范数，#677 证明其既有固定行列式几何需要平方级高度。#681 给出 balanced-divisor 等价条件，两个除数尚未求得。#684、#688 的障碍限于各自的振幅模型。
- #721、#725 缩小需检查的 cross support 并给出精确判据，三个 gcd 的完整因子仍未查清。#739–#742 有原尺度整化或素数支撑归约，旧 CRT 代表和全局整数点仍未决。#746、#751、#754、#758 限制固定 tangent sections 或指定 degree-two covers 的单极点方案，单个整数点仍可能存在。
- #765、#774 有同一目标的三组整数坐标，但未达到普通高度。#768 有低于 2H 的两个早范数，第三个只有判据。#781 记录前式漏掉的 `-s k^2`，并把两个坐标都纳入高度窗。其随机平移相位平均只适用于明确给出的模型，原相位仍未决定。
- #783、#788、#793、#796、#798、#804、#809、#811 逐步缩小两深或单深分支，保留各自的相位、短带、cofactor、每方向或每 block 的量词。#796 排掉的是实际商的第七个 cofactor，其余六个只已有高点。#816 只给初始窗的唯一性上界。#818 的原生 floor-surd digit 未算，#821 的三图 disjunction 未指出原图是否为空，#824 的 completion test 要先知道原生方向。
- #827 的六个本地中高度控制均严格非整数，真正的 fractional cancellation 例子用的是小标签。#831 在各 pole depth 构造真高点，并排除普通高度的长方向。#837 排除顶部 1,186,591 个深度。#842 的深区间至多一个数值目标，原生 normalized inverse 尚未算出。#847 排除三枚惰性素数下同时落在 residual axis 的配置，浅带 11 个深度的投影也未决定实际 inverse 或目标。

## TASK CARD

```
=== TASK CARD ===
Task: K01-B33
Result (one sentence): 完成 B33 第一遍台账，111 个 PR 各有一条带原文证据的记录。
Exact scope (which PRs or files, how many): 冻结 batches.json 的 B33 全部 111 个 PR，编号 #342 至 #847 中按清单选定的条目；本目录 README.md、REPLAY.md、SHA256SUMS、rows.jsonl 共 4 件。
Validator result (errors / warnings): 0 / 0（--strict）。
Mismatches / failures / UNKNOWN items: 0 条缺失、0 条 UNKNOWN；#781 记录前式漏项，各主张的未决范围见上。
How to verify (one command): S=analysis/consolidation/_seed; python3 -B "$S/tools/validate_ledger.py" --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" --batches "$S/seed/batches.json" --batch B33 --repo . --strict analysis/consolidation/K01-B33/rows.jsonl
Out-of-scope leads (at most 3 lines): #631 may supersede #599，供 K03 对照原适用范围。
=== END CARD ===
```
