# K02-P3 盲法第二轮分类

在 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`）上核验了起始 HEAD、工作区和冻结标签，确认工作区没有 K01 或 K03 交付物。按给定顺序分六组，每组 18 个 PR，独立判断原始 PR 的主结论、适用范围和证据。108 行均保留冻结 seed 字段，设为 `pass: 2`、`classified_by: K02-P3/codex`。249 条引文均来自该 PR 的精确历史 head，单条最多 25 词。历史脚本及 PR 描述仅作证据，复验执行的是冻结 ledger validator。

## 统计

| 字段 | 精确计数 |
| --- | --- |
| `status` | `SUPPORTING` 101，`SPINE_CANDIDATE` 6，`INFRA` 1，`SUPERSEDED` 0，`DUPLICATE` 0，`DRIFT` 0，`ABANDONED` 0 |
| `claim_type` | `PROVED` 82，`FINITE` 21，`CONDITIONAL` 4，`NONE` 1，`OBSERVATIONAL` 0，`HEURISTIC` 0，`UNKNOWN` 0 |
| `polarity` | `POSITIVE` 78，`NEGATIVE` 28，`NEUTRAL` 2 |
| `verification` | `SELF_CHECK` 101，`NONE` 6，`REFEREED` 1，`INDEPENDENT_REPLAY` 0 |
| `confidence` | `HIGH` 104，`MEDIUM` 4，`LOW` 0 |

`SELF_CHECK` 包含随同一个 PR 提交的复验；跨 PR 的独立复验或 referee 需有另一个 PR 的明确引用。`UNKNOWN` 计数针对 PR 的主结论。保留可证的局部结论时，未决的全局目标见下表和各行 `notes`。严格校验得到 **108 行、0 errors、0 warnings**。

## Spine candidates

- **#208** 提供 weighted Gaussian count 的 growing congruence profile，承接 #197，并支撑实际整数 transfer。
- **#2059** 按实际物理地址重算 Jensen refund；#2336 和 #2465 使用其精确整数 head。
- **#2111** 证明 pairwise density-form Selberg squares 在该证书类内的最优 `π/2` 障碍。
- **#2276** 给出实际 determinant-24 两相位、每个合格窗口的 `θ>2/3` Boolean 下界。
- **#3457** 确立全实数窗口较紧 cap 的后起点，带完整 B ledger 及 selector 和 transport 证明。
- **#3540** 给出比较集中更早的起点和严格 cap，与 #3457 构成早起点与低 cap 的权衡。

## 替换线索和 route proposals

- **#2059 supersedes #2056**。其正文明确重新从 #1529 扣除同一笔 refund；`supersedes` 已记录。#2057 的 effective 结论有独立适用范围。
- **#3457 may supersede #3402** 的 frontier 数值点。起点和 cap 均改进，仍复用 #3402 的 source pins 及 inherited 证明，ledger 保留该依赖。
- **#3540 may supersede #3523** 的早窗数值点。两坐标均严格改进；#3523 仍是原始比较和复验基线。
- **#2060 may supersede #2059** 的 asymptotic cap。仅据样本 #2336 第 37 行所述后续 refund 记为线索；#2059 仍是 #2336、#2465 的 effective head。
- **#736 may supersede #731** 的 rational witness 存在性表述，限于原六个 marks；可能复用的原构造留待核对。
- **#1390** 扩张 #1333 的 aligned gate 至非单位系数并使用其 lattice，故保留依赖。**#3678** 形式化 #3554 的矩阵返回阶子结论，后者另有 synchronization 障碍。
- 36 行的 `route` 与 `seed_route` 不同。所有主结论均适合冻结 taxonomy 的现有 route。`OTHER` 和 `route_proposal` 各 0。

## 逐项范围与边界判断

### PR #14–#553

| PR | 分类依据与边界 |
| --- | --- |
| #14 | C=1 的 free-coordinate blocker 是算术 subclass no-go，含 (10^7) 素数范围推论；主结论是限制 two-root 证书。 |
| #51 | 精确重放给出 literal second gate 的 2 对 47 差异；combined AJT5 的有界成功为另一结果。 |
| #66 | 正文证明依赖面板自身数据的 Helly 上界；七素数最小反例针对同时 valuation-one hits。 |
| #68 | 逐方向有限穷举，在同一目标已有两 endpoint norms 时仍阻断 chord-window 机制。 |
| #110 | 零变形结论靠 mod-11 穷举和 ramified rescaling 延伸到有理系数；原 formal 7-adic branches 仍成立。 |
| #166 | 有限 inverse moment 与解析无限尾共同证明 local zero mass 上界；实际整数联系限于早期固定模 bridge。 |
| #208 | 两族带重数的 Gaussian count 具有实际窗口 (L^2) 近似；weighted count 是 transfer 的对象。 |
| #213 | Pell-250 构造对无限进程保留九个 positives 和 47 个 H91 negatives，归入 `PELL_JR`；有限脚本核验无限恒等式。 |
| #256 | 主结果是固定 (	heta>1) 的完整 quotient mean；CRT 偏差和唯一 crossing 为其推论。 |
| #263 | 任意平移的足长指数菜单给出小掩码，稀疏菜单阻碍是对照；实际目标存在于区间。 |
| #303 | mod-(11^{10}) 排除只覆盖 11 个指定 graph charts；普通 mod-121 parent balls 范围更大。 |
| #321 | 存在 common parent 的量词逐相位及 target vector；修正 anchor masks 后仍有 14 个缺行。 |
| #327 | 以 #238 和 #326 的输入锐化 ppm；shared-row 对照给出 fresh multiplier 的适用边界。 |
| #439 | 固定 index-7 seed 在第十一层清零；全闭合承接既有 rank-one 和 rank-zero 转换。 |
| #441 | 五个整数 norms 属于 non-Pell H91 构造；保留原 47 个负门需要替换四个 witnesses。 |
| #524 | 两个 squareclass 的分母障碍封闭 common-trace 模型，包括未加原保护条件时。 |
| #552 | 12 个 branches 全灭仅针对一个原 rank-two parent；其余 parents 另行处理。 |
| #553 | 证明同一 shared-phase 常数的上下界；(pi/2) 为已知界之差，中心化抵消仍未证明。 |

### PR #632–#1359

| PR | 分类依据与边界 |
| --- | --- |
| #632 | 四个第九层 subfibres 无提升，另一个完整原坐标根证明第十层仍有存活。 |
| #736 | 切平面给出六 marks 同时成立的有理目标和位长上界；整数目标仍未解决。 |
| #750 | signed 频带求和后逐对取正部已经超预算；结论限制逐对估计。 |
| #761 | 原 hard support 的无权 collision energy 饱和；绝大多数附加 twists 的均方估计不控制原 zero twist。 |
| #852 | 深度无关的字符排除候选 residual norm 类；113 是 local projection 的最小值。 |
| #853 | (10cdot11^{43}) 只计一个 index-14 j9 intersection，其他块沿用 #845。 |
| #855 | 两个保护类使 moving chart 失效；一个原始 norm 在 1319 局部实际可行。 |
| #899 | 两种 Type II 换序的短窗有限实例反驳丢弃大本原导子；跨模抵消仍开放。 |
| #925 | congruence pair 的充要性及 Gaussian gcd recovery 已证；Gram-anchored shortcut 有明确反例。 |
| #1034 | 固定模、平衡 companion classes 和原门条件给出两槽零频节省；主结论为 `CONDITIONAL`。 |
| #1035 | 完成 K9(4) 第十四层计数；两个父点只检验同块的第十五层分裂。 |
| #1121 | 理想类阶等价是主结论；有限下界给出时还不知道首个返回长度的模 4 类。 |
| #1172 | 分组使用原 winner 和 #1170 envelope，沿用 #367 的 selector，改进是渐近 cap。 |
| #1235 | 主结论排除 unaligned reducible ansatz；与锚行是否含 (xv) 对应两种适用范围。 |
| #1250 | 新素数在正概率事件中杀死一条保护 fiber；另一 fiber 保持 posterior 有正质量，反驳 per-fiber extension。 |
| #1285 | 两分母与两椭圆归约保留同一保护进程；原 +8 cofactor 状态未判定。 |
| #1310 | 新结论属于可完整求解的 affine Pell family；literal C 的搜索没有推进。 |
| #1359 | 算出最大互补因子的 signed mean；总混合矩还需要较小互补范围的估计。 |

### PR #1390–#1886

| PR | 分类依据与边界 |
| --- | --- |
| #1390 | 修复 #1333 的 5-unit 接缝，非单位 (t
e0) 仍导致非整目标；保留 fully (T^2)-aligned 范围。 |
| #1484 | 冻结 #1464 winners，提前计入 379 并扣回原付款；结果覆盖全部 216 个渐近切片。 |
| #1510 | 固定 even H91 squareclass 的小乘子 no-go；(h>1) 的高度起点未有效化，变 (h) 尚开放。 |
| #1540 | 加权 Gaussian product 可保全 split support；字面 C 缺实际种子，五个空壳只是有限搜索。 |
| #1548 | 给出可用于实际整数 transfer 的显式 raw-moment error；独立 Wave 115 审计和有限 replay 均随历史 PR 保存，实际 (X_0) 需要其他误差。 |
| #1562 | 89 个实际代表均受 factor coordinate 限制；早标签仍可有其他坐标，主结论属范围内排除。 |
| #1588 | 固定非自适应 trace screen 无法区分两类；保持同一许可 residue，adaptive screen 在量词之外。 |
| #1611 | 候选族随 (Z) 增长，但全部过局部门而败于实平方测试；主结论是针对构造的排除。 |
| #1664 | 完全局部 Boolean 条件均值有 (L^2) 尾界；实际非局部 covariance 仍开放，归入 `BOOLEAN_SIEVE`。 |
| #1688 | ancestry core 保持支持集，并排除小 core 和 (10^7) 内有限灭绝；较长历史和实际整数 zero rate 未定。 |
| #1692 | 秩二真坐标及七行 local CRT 是分开的 controls；最小代表不整除也不排除整个 CRT 类。 |
| #1753 | dyadic character 简式曾误用，修正后需 (Cequiv1mod8) 或保留完整属向量；原半元仍缺。 |
| #1771 | 给出全部固定 log powers 的解析论证；独立解析 audit 在该 head 待办，有限 checker 仅做 controls。 |
| #1783 | 高 dyadic 投影可与 triadic、惯性 conductors 同时压低；非局部二阶差项不在证明范围。 |
| #1811 | 两个 cofactor 的 (
ho=-1) 定向因子基完整覆盖指定上界；四个已知真因子被重建。 |
| #1845 | 写出了特定 single-mark subtraction 类的解析 ceiling，独立解析 audit 待办；真实 residual 的符号另待确定。 |
| #1877 | Jacobi 读数无条件区分 7680 类；大 split support 的结论另以相应 norm 成立为前提。 |
| #1886 | 428-bit 第一幂条带搜索完整；字面 C、T 以及更大参数和高奇幂仍未定。 |

### PR #1934–#2414

| PR | 分类依据与边界 |
| --- | --- |
| #1934 | 适用于每个冻结 index、分母至 26129 的 rational anchor no-go；正例覆盖与分母域有明确界限。 |
| #1990 | 修正未缩放 progression 造成的 (Mmid k_0) 限制；全 conductor 区间尚未控制，局部 signed 界待独立解析 audit。 |
| #2007 | 7-adic septic word 约束负赋值根数；六根例的 scalar norm 与完整 word 分开。 |
| #2048 | 加强冻结 quotient 构造的高度排除并排除 (11mid k)；真实 split control 位于原 orbit 外。 |
| #2059 | 替换 #2056 的 asymptotic refund，原 #2057 的有效结论为独立接口；精确 parity caps 分开。 |
| #2111 | (pi/2) 为证书类的 sharp lower limit；实际 pair count 可利用 signed 或 coupled 信息。 |
| #2117 | 原 (D=1) refined stock 的 invariant 将真端点分开；结论是指定图内 single-piece path 障碍。 |
| #2194 | 在两固定 keys 枚举所有低块分配并修复一个惯性门；缺失的小行和 unrestricted seventh 仍开放。 |
| #2202 | 精确最小 modulus 解决有实际高度限制的逐点检测；固定 (d) 的逃逸是另一个无界指数对照。 |
| #2229 | 任意有限组已实现的低惯性读数可与 1523 veto 同时保留；范围为固定原 ladder class。 |
| #2258 | 402-bit block 的 proper squareclass 限制提供 witness 筛选；原 C 仍未判定。 |
| #2276 | 独立 analytic audit 在同一提交中确认两相位的 every-window 结论；精确 (2/3) 边界仅较弱下界。 |
| #2297 | 四种稀疏地址与平方层 gate 排除原 forced-68477 组合中的两大行，保留其他地址分支。 |
| #2311 | 2-SAT 等价需要双 orientation 与每个物理素数唯一 free-valuation reader。 |
| #2336 | 组装实际 s67 整窗证明及账目；专门的全输入 audit 仍待完成，保留 `SUPPORTING`、`MEDIUM`。 |
| #2364 | Lean 证明 signed pruning，780 到 156 是原 stock 的 residue branch 计数，未要求实际 divisor 存在。 |
| #2407 | auxiliary cubic polynomial family 的函数域 no-go 同时覆盖 smooth 和 singular；specialized fibers 另有正控。 |
| #2414 | 物理 Gap-24 Q4 的共偶频 signed remainder 在分组后仍有负变差；全行有符号和未获界。 |

### PR #2453–#3138

| PR | 分类依据与边界 |
| --- | --- |
| #2453 | 解析排除固定 D13 gap 的两取向；实际 product pair 恰因 oriented cube 门失败。 |
| #2465 | s61 和更早起点各使用自己的 safe、physical moment 与固定的两端点；旧 s61 账只用于同尺度比较。 |
| #2556 | 实际 axial orders 的确定性层划分排除部分 comonotone coupling；延用 #2550 three-capacity 证明。 |
| #2605 | moving offset 归约到 (V) 的范数，冻结 progression 中 (v_{11}(V)=1) 封闭该构造。 |
| #2651 | 新 61-adic 门覆盖原两 factor positions；精确产品排除所有 mask 内地址，其余十个 pairs 未闭合。 |
| #2704 | `2^79000000` 起点的两种 scaler 都通过；相位质量不等且保留真实 rounding cross term。 |
| #2738 | 原七查询 scope 中 shortcut 的 false accepts 为主结果；一般 exact-order guard 为附带充分条件。 |
| #2752 | 普通计数的二阶常数和两个窗口的 support liminf；与更强的 whole-window finite caps 使用不同量词。 |
| #2784 | 联合 CRT 在完整矩阵类上证明 individual-pair correlation，适用于固定奇 squarefree modulus。 |
| #2805 | 区别不同数值 shift 与重复原标签，得到完整三阶矩的 sharp order；主常数未计算。 |
| #2823 | 双引擎一致的是新增 clips，累计证书仅到 3839；完整窗口缺 `[3840,16001)`。 |
| #2824 | Lean 完成有限 signed energy 和两个 support certificates 的比较；普通 ratio 需正分母。 |
| #2825 | 最优性局限于给定 directed triangle 和 pinned envelope；支持比例只在 (8mod60) 类内。 |
| #2972 | 同时覆盖新 bit-length block 的两个物理 cuts；4096 处 carried signed prefix 单项已经超预算。 |
| #2983 | 没有 digest main doc，按固定 head 读取 `INDEX.txt`；主内容为 #2976 独立复验及记录，属 `INFRA`。 |
| #3054 | 扩大指定 split-semiprime bulk 的 signed frequency 范围；比新下界更低的频率仍开放。 |
| #3125 | Lean 区间计数公式允许任意 decidable predicate；native Pell valuation 与原 C++ panel 是外部输入。 |
| #3138 | (9/112+o(1)) 适用于较长窗口，critical width 上剩下不同 anchors 且分离 pivots 的 covariance。 |

### PR #3153–#3713

| PR | 分类依据与边界 |
| --- | --- |
| #3153 | 原 fixed-U j9 low-s signed ledger 的 74 keys 全闭合；这是局部账本完成。 |
| #3164 | frozen H91 目标的 constructive iff 是主结论；对一个 variable Pell family 的排除属于次要结果。 |
| #3227 | 两个 residue classes 的 (7,24) band 完整排除；下一个 shared band 和 distinct-order 情形仍待处理。 |
| #3259 | Lean 验证同一个 labeled factor 的联合 lift；联合 floor 仍低于物理起点，未排除整 row。 |
| #3276 | 逆向存在性针对 relaxed prefix，足以覆盖原候选；两个完整产品遍历给出精确 stock 排除。 |
| #3366 | 较长窗口每窗和原 (H) 窗好起点比例是两个结论，两个相位均保持原端点。 |
| #3383 | 原 Pell origin 与 held representatives 必须区分；normalized gcd 给出必要条件，完整 reachability 另需检查。 |
| #3424 | Lean 核验 bounded language inclusion 的充要证书；native projected slice 的 stock membership 在外。 |
| #3447 | 19-adic 双射依赖真正 signed loss、原相位与 reduction guards；另有 dyadic 条件用于联合指数过滤。 |
| #3457 | 完整 reconstructed B ledger 支持较晚的较紧 cap；C 的 sealed-vector reprice 属于别的证书。 |
| #3481 | 主结论是三个实际状态的中性有限复核，两种 mutation 是带误差符号的对照。 |
| #3517 | 历史 head 内的 proof audit 认证连续谱含 double-high 的贡献；实离散谱尚待估计。 |
| #3540 | 提供新的共享 conductor proof 与早窗账本；#3457 的较小 cap 对应另一个起点。 |
| #3554 | 原 211/479 锁下同步障碍为主结论；任意偶数 full order 的构造和个别 hit 是独立结果。 |
| #3570 | 给定候选 norm 的 Gaussian gcd lift 至多一个；两个原 zero-phase slots 的候选 norm 尚未穷尽。 |
| #3660 | 五元素 obstruction basis 对原固定菜单及任意实际 full return order 精确；扩充菜单可改变覆盖率。 |
| #3678 | Lean 的原矩阵阶定理需 (mge2)，另核验原三 witnesses 修复；#3554 的同步结果不受影响。 |
| #3713 | 两条实际径向分支可饱和逐行 harmonic inequality；同一窗口多行之间的抵消仍开放。 |

=== TASK CARD ===
Task: K02-P3，指定样本独立盲法第二轮分类。
Result (one sentence): 已在冻结 seed 上完成 108 条原始 PR 的 pass-2 ledger，每条引文均定位到历史 head。
Exact scope (which PRs or files, how many): 指定 P3 的 108 个 PR，任务目录内 4 个文件。
Validator result (errors / warnings): 0 / 0。
Mismatches / failures / UNKNOWN items: 缺行 0，UNKNOWN 主结论 0，#51 的历史 second-gate 差异及 #1753 等修正见逐项表。
How to verify (one command): `bash <(sed -n '/^set -euo pipefail$/,/sha256sum -c SHA256SUMS)/p' analysis/consolidation/K02-P3/REPLAY.md)`
Out-of-scope leads (at most 3 lines): 见上方具体 replacement 线索；其中仅 #2059 → #2056 已有显式证据。
=== END CARD ===
