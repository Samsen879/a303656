# K02-P4 · P4 独立盲复核

从 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`）开始。已确认 checkout 的 HEAD、tag 和目录内容。按指定顺序将 108 个 PR 分成 6 组，每组 18 个。判断依据为冻结 digest 与样本 PR 的确切 historical head；其中文字均作证据使用。未读取 K01、K03 或后续 integration 内容，未执行历史 PR 中的验证命令，未开展新的数学推导。

`rows_pass2.jsonl` 共 108 行，保留全部 seed 字段，标记为 `pass=2` 和 `K02-P4/codex-blind`。268 条引文已逐条核对，文件引文对照 exact head 的单行，PR body 引文对照冻结摘录。冻结 validator 的严格模式结果为 **0 errors / 0 warnings**。

## 计数

| 字段 | 类别 | 行数 |
| --- | --- | ---: |
| status | SPINE_CANDIDATE | 4 |
| status | SUPPORTING | 100 |
| status | INFRA | 4 |
| status | SUPERSEDED / DUPLICATE / DRIFT / ABANDONED | 各 0 |
| claim_type | PROVED | 81 |
| claim_type | CONDITIONAL | 4 |
| claim_type | FINITE | 19 |
| claim_type | NONE | 4 |
| claim_type | OBSERVATIONAL / HEURISTIC / UNKNOWN | 各 0 |
| polarity | POSITIVE | 81 |
| polarity | NEGATIVE | 19 |
| polarity | NEUTRAL | 8 |

## SPINE_CANDIDATE

- #50 提供 pure ACP 的 R(146) 阈值与 Theorem A。general R(146) 另依赖 C21 的假设，因而在行内记录其适用条件。
- #212 将 squarefree terminal theorem 与增长有限模型转移到实际整数窗口。后续更紧的数值上界继续使用转移，而该定理单独支持逐 mod-216 slice 的结论。
- #2060 给出全体历史赢家的联合 refund 和更紧的 strict limsup cap。#3286 依赖该 refund。
- #3286 将联合 refund 运入原有限窗证明，给出从 (2^{2^{77}}) 起严格有效的 224.201501004809 ppm 结果。

## 替代关系与路线

- #2060 明确替换 #2059 相对于 #1529 的 deduction，已写入 `supersedes`。
- #1099 可能替代 #1048 在原生整数应用中的有界二次极点排除。#1099 的较大系数界证明独立于旧证明；需核对 #1048 的形式恒等式结论是否仍有单列用途。
- #1626 可能替代 #1624 的固定 sextic 候选。保留 #1624 已通过的局部控制及其固定六次商在 degree 16 的失败记录。
- #2401 的有效数值可覆盖 #2214 的两个给定起点和上界，也改善 #2384 的 s65 数值。#3286 仍依赖 #2214 的 order-filtered interface 和 #2384 的 marked physical transport，保留证明依赖。
- #3230 组合此前 low/high signed receipts，并新证 pure-stock 排除。它沿用已有 receipts，因此保留 #3180 的 owner-specific 结果。
- 0 条 `OTHER`，没有新的 route proposal。

## 边界判定

- #17：Audit 标题下有新证明。七素数下界只约束 admitted C=1 certificates，属于方法障碍。
- #50：pure R(146) 是无条件 scoped 排除。general R(146) 依赖 C21 (H1)/(H2)，分数覆盖是另一项 NEGATIVE 结论。
- #55：有限 certificate 支撑适用于任意输入的定理。排除低预算解释属于 POSITIVE。
- #74：任意大小的 star 需 coarse pins。精确 valuation-one 的有限例和零目标两行限制适用不同范围。
- #117：Gram path rigid 限定四个固定 anchors、even quartic 与 degree ≤ 7，和 #110 的限制方向不同。
- #135：dyadic menu 的 targets 由构造生成，归 native label 范围。
- #184：定理适用于无上界的实际窗口，length 91 只给必要 pattern。
- #189：无条件 CRT negative gates 和 near miss 均已核算。完整反例依赖 Dickson。
- #212：后续改善 ppm 数值仍复用真实整数 transfer，保留为 SPINE_CANDIDATE。
- #273：目前仅证明 switched one-axis Selberg quotient 和 layer integral，归 pair sieve 而非 transfer 主定理。
- #306：第十层的零根结论限十一组完整 parent balls，且用到 #303。
- #331：覆盖对象是 common-parent CRT 的 physical rows 和 native target vectors。
- #336：真实整数 limsup 是主论点。停止策略障碍只约束同一证书。
- #398：同篇有可用的 join 与显式表下界。上界和 native cap 是主结果，下界只约束表的表示方式。
- #442：一般 weighted jet 定理适用 unit-minor chart，index-1 只是 checker control。
- #502：PROVED 指等价判据。literal +2 index 557 仍未判定。
- #547：结论限制旧 progression 上的 fixed-cover 方法，故 NEGATIVE。#551 改 torus，结果不互相替代。
- #551：改变积分 torus 后保留七个正 offsets。避开旧 veto 本身不提供第八个 offset。
- #561：完整是指 frozen index-22 seed/gauge。新 rank-two 枚举加上早先 rank-three 排除才给 N11=0。
- #647：二阶余项仅在指定混合与纯 core 族和原 hard weights 上成立。
- #769：主结果扩展到增长的 valuation depth。saturation 是额外的同 support 局部障碍。
- #869：判据和 forced gcd 均已证明，原保护 +2 witness 仍缺 odd-core root。
- #873：有严格 at-most-two reduction。两个 native rounded candidates 尚未实际验算。
- #893：census 和个别 chart 生死不同层次。不能从先前一个 chart 推断整父球灭绝。
- #987：有向构造确实跨过 sign gate，pairwise barrier 是对照。原 C 的 rank-seven 主问题仍开。
- #1048：此处排除发生在形式 norm identity 层。#1099 的更宽 bounded model 可能吸收它，形式结论范围需核对。
- #1050：估计支付小 determinant cell。大 determinant 反控与未付余项作用不同。
- #1099：扩大后的 bounded formula closure 独立于旧系数界证法。检查 #1048 的 formal scope 后可确认替代关系。
- #1114：平方根截断是 projection 前 exact identity，低素数 true residual 仍开。
- #1184：主结果为精确 shell 工具与 scoped exclusion。没有解出 literal C。
- #1216：只覆盖 s=0,3 三条指定旧支，二重支低精度阈值以旧支归属已知为前提。
- #1253：保留面板来自 Haar transfer 链。定理是单次 release，common injective axis 是几何范围。
- #1286：切回 #213 原 progression 得到判据。替代曲线 +8 和原 +25 的新 witness 均未给出。
- #1307：主警示是完整范数差不蕴含 degree caps。正向 rigidity 只在低次范围内。
- #1372：去掉的是全配对和里受限的小 split-part sector，较大的部分尚未证明。
- #1379：Tools 标题下实际是通用 p-adic Smith/query 定理，与任何新 K5 lift 数无关。
- #1396：新三行是反驳 uniqueness 的实质结论。小整数正控与 native 高度中的负控有不同 scope。
- #1448：Boolean 标题下是 transfer certificate 逆矩计算。仅有单 seed 严格改善。
- #1491：相对旧 overlay 是直接 score 替换，但仍读 #1488 的 phase379.py。保留依赖关系。
- #1550：已证明可逆归约，域中的 global point 和 literal C 的判定仍缺。
- #1554：修复二倍归一化后得到真实实数窗 onset，但只覆盖 71、179 两格。
- #1572：排除的是指定斜率附近的候选 obstruction，四个局部门全过的 control 也不等于第十正表示。
- #1624：historical PR body 收窄了正文的全球缺口，固定 J 在 degree 16 已排除。#1626 修复首项并保留局部门。
- #1661：实际构造给同一 s=1 target 的五个 Fano rows。另附固定侧 D=13/25 排除，两原行仍开。
- #1694：量词覆盖任意大小素数和普通门，仍限于两个 mod-216 切片的 local profile。
- #1735：主结果为 orientation 压缩，matched primes 只反驳余数信息能唯一恢复分支。
- #1748：尖锐性属于 unmasked tail，跨素数 CRT 矩也保留真实标签重数，尚缺 joint survivor 上的 bound。
- #1760：ECPP/Pocklington 得到精确 primality 定理。832-bit 对象是 companion N。
- #1800：真 pair 下界适用于奇 3-adic gap，未达到所需 signed covariance 主阶。
- #1816：精确 density 是两素数 parity gate 在四个 CRT classes 的结果，非全轨道 norm density。
- #1876：主结果限制原 cutoff 的 small-mark 方法。原生 exact checker 已有，正文只称外部 proof audit queued。
- #1900：得到真实 b2 同前缀分岔，范围是指定 7-adic cells 及标签族。
- #1902：结论强于逐对两两 distinct kernels，排除任意长度平方乘积关系。
- #1903：新 donor primality 和等价范数归约均已证明。排除指数一只是更强的 scope 限制。
- #1933：阻碍仅在 accepted slope 和 known outgoing support 下。三个 companion slopes 是另列正控。
- #1968：同一完整 address 下可有异号，证明 Fourier refinement 分辨力限制。
- #2054：有完整可逆判据和解码，未搜得 literal witness。
- #2060：明确替换 #2059 的 deduction，仍依赖 #1529 转移与 #2057 冻结输入，不叠加两个 refund。#3286 使用此 joint refund。
- #2063：更正 sieve cutoff 后给实际 moving shifts 的 Boolean distinct-target 下界。不是 weighted pair 或终端零率。
- #2149：finite factorization 支撑任意 j 的排除定理。分类按 N3 bridge 的主内容。
- #2185：主交付是可复用 N3 checker，现有 schedules 和反例是 verifier fixtures，归 TOOLING/INFRA。
- #2214：正文带 producer proof，属 PROVED。#2401 的较早 onset 及较低 cap 可覆盖数值，#3286 仍采用 M1 的 order-filtered interface。
- #2220：minimum 是冻结 D1 chart 内的有限证书，D13 不适用。
- #2249：有限面板 density 的正极限只在指定 prime-power phase 类内，不能推出全行同时通过的整数。
- #2303：normalized tail 依赖 first moment。精确恒等式无条件，centre-range 插入项待估。
- #2312：实算 norm-one 与 support freedom 是该提取方法的障碍。没有判定一般整数 anchors。
- #2329：给出普通高度真 witness，恰四行。超过旧 cap，不构成六或七行命中。
- #2349：PROVED 指 ideal contraction 与等价。full-B C_m=10000 的 witness 尚无。
- #2401：Audit 标题下还含新 producer proof。s64 和 s65 的分别严格 bounds 都使用真实分母，不能外推 s63。
- #2448：两个 phases 都保留真实窗，但结果是固定 divisor 的 start-average RMS。
- #2474：通用 folding rule 与有限零匹配并存。零匹配的 scope 仅 72 指定 split cases。
- #2487：比 #2485 onset 早、cap 松，属于取舍。全深度 marked tail 是新增证明。
- #2560：weighted hexagon 是可复用的一般容量定理，8.75% 是冻结 L20 的实际窗结果。
- #2620：主结果限制单素数覆盖方法，实际 619 控件同时区分 anchor rejection 与全族 rejection。
- #2627：Lean 既有一般 odd valuation 拒绝，又有 native p=199 首位控制。未形式化整条 clock。
- #2682：不是只有工具。一般 elimination 与 interval certificate 有证明，native 主要作 grid replay。
- #2691：双实现精确覆盖 83 lanes，但只限原高度 f20，其他 qp3 可能有两个未知素数。
- #2724：普通 witness 二阶矩保留同值移位的不同指数标签，增长阶与正 density 有别。
- #2763：主项是 canonical representation pair correlation，适用短 half-gap 和两类 mod-3 coefficient。
- #2788：liminf 是实际整数窗口，窄区间仅是 relaxation optimum。两者不应当读成同一个估计。
- #2854：计算只针对固定 cuts 的 prefix，不能由此推出有限 onset。旧 blanket prefix loss 只是比较对象。
- #2887：共享 clock 下需两个自由 digits 才有 affine rank。矩形极限不是固定 offset 或真实 n 密度。
- #2930：成对 archive/synthetic controls 表明 sector 不是自动成立的。Lean 只证明已给假设下的 reconstruction。
- #2981：双容量计入同一 eligible fibre，结论只覆盖 class 8 两种实际 cuts。
- #3007：这是有限 tile coverage 的中间 checkpoint，branch 尚未闭合，归中性 census。
- #3046：digest 无主文档，按 exact head 的 AUDIT.txt 判为已有 #3042 的 audit。
- #3066：全部 nonzero harmonics 指指定 balanced bulk block。与 #3042 的旧高频带关系可能是吸收，#3046 audit 本身不被替代。
- #3130：形式化现有 finite endpoint model，原 H91 masks 与 anchor 是外部输入。tie 之间的极值是虚假读数。
- #3180：按固定 owner/sign sector 给完备有限排除。不能外推到其余八个 sectors。
- #3230：digest 无主文档。exact head 此次新证 pure stock，低/高 sector 直接使用既有 receipts，结论以原 entry 与 residual-prime floor 为前提。
- #3251：主要结果是 absolute covariance 超出预算。短角带已付，剩余 sharp signed estimate 仍开。
- #3264：两角色和真实闭 cut 下覆盖列明的 squarefree kernels；out-of-kernel adverse 检查界定了范围。
- #3280：grouped CRT 有精确投影和 stock product。只关闭指定 c、s=1、J≥3 sector。
- #3286：#2060 的 refund 接入真实有限窗，新 s77 cap 属实际 denominator 的量化前沿，与 limsup 分开。
- #3333：最后一个平方 pullback 的排除关闭原 reciprocal 方法。范围限非零有理 ab，故 NEGATIVE。
- #3381：submacroscopic pair 的贡献为低阶，主项需 macroscopic joint 估计。上界可覆盖不同 pivots 与 anchors。
- #3415：分解以 exact K-norm witness 为条件。10531 本身是 norm 不推出 locked 整个 V 是 norm，指数 1 在外部。
- #3460：只关闭 T^24=1 的四个平方相容 fibres，其他 534 个仍开。
- #3496：同时有两个原表示的无限子族和 fixed-menu 障碍。按可用的 witness-family 主结果归 POSITIVE。
- #3503：sharp 是抽象非负数组可实现，真实 Gaussian control 有限，uniform off-diagonal 输入仍缺。
- #3529：有限 residue checker 得到可核验局部排除，Hensel 与全局 bridge 属外部 proof。
- #3556：索引与四份短 replay，无新增数学主张。
- #3563：split-label 已完全分类且无高度上界。#3560–#3562 仍作为依赖。
- #3606：proper split 排除依赖两指定 slots 的 exact envelope。其他 partial owners 尚未关闭。
- #3650：growing-edge 构造为 sharpness 提供正向证据。主结论限制逐 chart 正成本，跨行抵消仍可能。
- #3708：精确恢复选定 terminal depth 与取向。支持两臂及已有 phase locks 不等于全局 repair。
- #3734：稿件汇编已接受的 R1/V、R2/A2 与 R3/R(146) 条件链，独立编译和抽取 receipt 不构成新数学结果。

=== TASK CARD ===
Task: K02-P4 blind ledger pass 2
Result (one sentence): 从冻结 seed 独立分类指定样本，提交完整的带证据 ledger。
Exact scope (which PRs or files, how many): P4 指定的 108 个 PR；analysis/consolidation/K02-P4/ 下 4 个文件。
Validator result (errors / warnings): 0 errors / 0 warnings。
Mismatches / failures / UNKNOWN items: 0 missing rows；0 UNKNOWN rows；原研究中仍开放的目标及其证据范围详见 README.md。
How to verify (one command): sed -n '/^```bash$/,/^```$/p' analysis/consolidation/K02-P4/REPLAY.md | sed '1d;$d' | bash
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
