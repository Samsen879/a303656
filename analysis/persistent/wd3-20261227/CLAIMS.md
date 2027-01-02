# WD3 结果卡

下列卡片只记录本次问题。项目状态不变，未经过人工复核。

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-01
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 存在一条可接的单位零线等价于同阶整除和第二底数负号。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 对给定 D，存在 s 的充要条件是 h=g=d|D 且 5^d=−1，后者等价于 5 非平方。指定 s 还需 25^s=9。见证整除 gcd(Φ_d(9),Φ_{2d}(5))。
Hypotheses / conditions (verbatim): ℓ>3 为惰性素数，D>1 奇，c=01，整行及所有 lifts，原生零 target。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WALL-65，PAIRED §1。
Proof location (section numbers of this report): WD3.md §§1–2。
Most fragile step: d 未必等于 D，提升时必须仍为单位，不限制 3 的符号。
Numerical checks done (what, code location, result): code/check_wd3.py 的 258200 对检验，见 P-WD3-03。
What this does NOT show: 未得见证数上界。
Inputs still missing for the target: 准确阶上的联合整除计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在分圆因子上保留负号。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-02
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 违反原始 (JZ2) 至少需要 (2−o(1))T 颗 WD3 见证。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): T=X^(1/2+71v/30)。X^v≥2^120 时若 L_k<r/2 则原零线的 WD3 不同见证数超过 T。limsup N_v(X)/T<2 足以对同类所有充分晚的表推出 (JZ2)。
Hypotheses / conditions (verbatim): 固定 0<v≤.001，u=v/12，k=⌊X^(.2v)/2⌋，r≥X^(2.5v)，P≤X，各 D 无平方因子、X^(.5+v/15)<D<X^(.5+.75v)，所有素因子在 (X^u,X^(2.15v)]，原始 PAIRED 请求。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-01，P-WALL-15、56、57、63、65、85。
Proof location (section numbers of this report): WD3.md §§3–5。
Most fragile step: 用 B11 的严格下端，补点只计指定点，取整个零线集的邻接并一次去重。
Numerical checks done (what, code location, result): code/check_wd3.py 核三项损失和取整。
What this does NOT show: 没有证明上界，也没有从 L_k≥r/2 推出无覆盖。
Inputs still missing for the target: 验证真实见证个数或表的更细约束。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验去除数值截断后的等价命题。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-03
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 小模数上单位提升、第一底数两种符号和基线分配均复现。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): 100 个奇模数与 2582 颗惰性素数，1238 个斜率见证三元组，1221 个由真约数生效。旧三程序全部通过。
Hypotheses / conditions (verbatim): 3≤D≤201，7≤ℓ≤50000。旧程序范围见 WD3.md §5。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WALL-65、85 的两个程序和 wave4/tools/fibrekit.py。
Proof location (section numbers of this report): WD3.md §5。
Most fragile step: 每组 (D,ℓ) 先由 G₀ 枚举所有 s。
Numerical checks done (what, code location, result): code/check_wd3.py，另外见 WD3.md §5 四条命令。
What this does NOT show: 不是对全尺度 WD3 区间的穷举。
Inputs still missing for the target: 大样本的条件计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 分准确阶侧和素数侧独立计算。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-04
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 十万内的分圆 gcd 给出 8566 对，其中 3615 对有原生零线所需符号和惰性。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): 奇 3≤d≤10^5，ℓ>d 且 ℓ|gcd(Φ_d(9),Φ_d(25)) 的不同配对 8566，对 e≥10、30 分别 693、226。6882 对惰性，3615 对惰性且 5^d=−1。
Hypotheses / conditions (verbatim): 无 ℓ 上限，e=(ℓ−1)/(2d)，只计不同素因子。另按无平方和素因子区间分组。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-01，GMP 整数计算。
Proof location (section numbers of this report): NUMERICS.md §§1、4–5。
Most fragile step: d=1 与 ℓ|d 要从准确阶配对中排除，遗漏的 gcd=1 行要靠完整重放检查。
Numerical checks done (what, code location, result): code/cyclo.cpp、audit.py、summary.py。两路交集 6882 对逐项相符，d≤2001 递归重算。
What this does NOT show: WD3 真区间在此为空。
Inputs still missing for the target: 大尺度的统一平均。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用已保存配对检验平均的不同权重。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-05
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 四十亿内全部惰性素数中 60565983 颗两阶相同，32939440 颗还满足负号。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): 7≤ℓ≤4·10^9 惰性共 94982713 颗。十组 θ 下按 d≤ℓ^(1−θ) 及六种素因子条件分格，θ=1/3 时同阶 91、另限负号 34。
Hypotheses / conditions (verbatim): 两阶为 ord 9 与 ord 25，素数侧不设 d 上限。θ 按 NUMERICS §2，负号为 5^d≡−1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-01，fibrekit，SMOOTH §5.1 仅作上半区独立对照。
Proof location (section numbers of this report): NUMERICS.md §§2、4–5。
Most fragile step: 阈值按有理幂精确比较，不能把 < 改作 ≤ 或依赖浮点临界值。
Numerical checks done (what, code location, result): code/inert.cpp、model.cpp、audit.py，10^5 内全部格和全表 1451 颗复核。
What this does NOT show: 不能外推稀疏尾。
Inputs still missing for the target: 需要对全部素数而非给定上限计数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对照保留 5 的二次特征的独立模型。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-06
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 独立平方模型预测幂指数 1/2−0.8v，精确阶与符号会改变常数。
Claim type: HEURISTIC
Polarity: POSITIVE
Exact statement(s): 用 q=(2φ(d)/(ℓ−1))² 并保留第二底数的真实符号。若在模 20d 的两个类中使用均匀素数密度，预测总量级为 X^(1/2−.8v)/(log X)²。
Hypotheses / conditions (verbatim): 固定 v。以独立均匀平方预测真实 9、25，另假定变化大模数上的密度近似。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-04、05，阶集估计 P-WD3-07。
Proof location (section numbers of this report): NUMERICS.md §3。
Most fragile step: 模数接近素数的幂 1，未获等分布主项。
Numerical checks done (what, code location, result): code/model.cpp、summary.py。十万内原生符号列 3615 对比有限截断均值 3631.47。
What this does NOT show: 不推出确定性不等式。
Inputs still missing for the target: 需要双底数的实际相关性上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 将平均命题写成可判真的秩与因子计数。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-07
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 允许阶的数目为 Θ_v(Y/log X)，最大的固定比例段已经同量级。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): (5) 上下界，∑d 在 e^(−24)c_vY²/log X 与 C_vY²/log X 之间。
Hypotheses / conditions (verbatim): 0<v≤.001，u=v/12，b=1/2+3v/4，m=⌈b/v⌉，V=log X≥480m/v，𝒟_v(X) 如 WD3 §1。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-NTAIL-33 的 GROWTH §2 初等素数和。
Proof location (section numbers of this report): ARITHMETIC.md §1。
Most fragile step: 最后一个因子必须大于前 m−1 个因子，以保证无重复。
Numerical checks done (what, code location, result): code/window.py 五组参数与 298 个乘积检验。
What this does NOT show: 仅靠允许阶的数目没有固定幂节省。
Inputs still missing for the target: 每阶的算术平均。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用 (5) 标定平均所需的精确尺度。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-08
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 独立模型使用的显式素数和可无条件达到所预测的幂上界。
Claim type: PROVED
Polarity: NEUTRAL
Exact statement(s): 𝓜≤128 C_v X^(1/2−.8v)/((31/20)v(log X)²)，另有不需分布定理的 4Y²/L₀。
Hypotheses / conditions (verbatim): 固定 0<v≤.001，X 充分大，𝓜 按 ARITHMETIC §2。初等版只需 L₀≥8Y 且 d 为奇数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-07。M. R. Murty、F. Séguin，JNT 201 (2019) 1–22，Thm 2.4 p.6，θ<1 固定、模数<x^θ、x 充分大。
Proof location (section numbers of this report): ARITHMETIC.md §2。
Most fragile step: 2d<(2L)^(1−v)，且每段要用 log(L/d) 的正下界。
Numerical checks done (what, code location, result): code/window.py 与 code/model.cpp 逐项精确截断。
What this does NOT show: 这是对给定权重的和式估计，不是对原生见证的上界。
Inputs still missing for the target: 由算术见证到模型权重的控制。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 转查实际同阶 gcd 的非加权素因子计数。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-09
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 无任何素数截点的带符号分圆公因子平均 (S) 与 WD3-count 等价。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): W(d)=ω₃(gcd(Φ_d(9),Φ_{2d}(5)))。0≤∑_{𝒟}W−N_v≤L₀+44Y^(3/2)/H。目标等价于平均 W=o_v(X^(97v/60) log X)，也可删除 d 的下限。
Hypotheses / conditions (verbatim): 固定 0<v≤.001，u=v/12，X 趋于无穷，𝒟 为 WD3 §1 的阶集，ω₃ 只计不同惰性素因子。误差式取 X^u>5。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-01、02、07，P-WALL-15。M. R. Murty、F. Séguin (2019) Proposition 2.1 p.5，p∤ma 时 ord_p(a)=m 当且仅当 p|Φ_m(a)，正文也给出检验。
Proof location (section numbers of this report): ARITHMETIC.md §§1、3。
Most fragile step: 先用 d>P⁺(d)² 排除 ℓ|d 的非本原因子。扩大阶集时必须另计这类因子。
Numerical checks done (what, code location, result): code/reduction.py，见 P-WD3-11。
What this does NOT show: 没有证明 (S)，也没有给一般 log-gcd 平均的必要性。
Inputs still missing for the target: 原生 (S) 中尚缺平均上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 定位足以承载反例的剩余范围。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-10
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 删去短关系、较小阶、小指标及过大素数后只剩 (9) 仍与原目标等价。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): V=log X，U=V/log V。只需数 λ>(TU)^(1/3)、d>(TU)^(2/3)、ℓ>TU、log ℓ≤(Y^(3/2)/T)log V、e>(T/Y)VU 的 WD3 见证。删去量 O_v(T/log V)。
Hypotheses / conditions (verbatim): 固定 0<v≤.001，u=v/12，X 充分大，λ 为 9、25 最短非零关系的无穷范数，e=(ℓ−1)/(2d)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-07–09，P-WALL-15。Murty–Séguin 2019 p.6 Theorem 2.4，θ<1 固定、模数<x^θ、x 充分大。
Proof location (section numbers of this report): ARITHMETIC.md §4。
Most fragile step: e 截点须在所有 d 上使用一致的 Brun–Titchmarsh 范围。
Numerical checks done (what, code location, result): code/reduction.py 核指数与缩小参数后的截点、最短半径。
What this does NOT show: 没有估出同时落在这些条件内的总量。
Inputs still missing for the target: (9) 中去重的二底数因子平均。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 测 rank 2 预算和逐项界尚差多少。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-11
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): d≤10^5 带符号表中所有非本原惰性项均落在 (7) 排除的形状之外。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): 26 个非本原惰性配对，17 个 d 无平方因子。无平方且 d>P⁺(d)² 的 5453 个 d 上 W 总和 305，平方和 315。
Hypotheses / conditions (verbatim): 3≤d≤100000 奇，A_d 为带符号 gcd，只取惰性素数。另在 7≤ℓ≤5000 惰性同阶负号处检查最短关系。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-04、05，fibrekit。
Proof location (section numbers of this report): ARITHMETIC.md §4 末段。
Most fragile step: 原始小 d 数据若直接读 W，不能省略 ℓ|d 的项。
Numerical checks done (what, code location, result): code/reduction.py，45 组截点、四组参数及 42 个非空半径格。
What this does NOT show: 不是实参范围中 (S) 的检验。
Inputs still missing for the target: 更大尺度的证明。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用相同口径继续检验算术约束。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-12
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 每颗真素数获配行的总覆盖比例受全部单位提升的前 k 大项控制。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): 违反 (JZ2) 时，Σ_d min(W₁(d)D_*b_k(d)/k,B/(kd))≥(2−o_v(1))T。W₁ 只数满足 (9) 的见证，b_k(d) 取 TABLE §1 的多重集。
Hypotheses / conditions (verbatim): 每个固定 0<v≤.001，u=v/12，THIN 时 v=a²、0<a≤.001。WD3 §3 的原始零线与指定补点表，同 (D,s) 不重复，e|D 的行数≤B/e，B=X^(.5+β)，LAST β=24v，THIN β=4a。X 充分大。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-01、02、09、10，PAIRED §2，LAST §4、THIN §3。
Proof location (section numbers of this report): TABLE §1 (10)。
Most fragile step: 求质量前先作统一匹配。同一素数能用 k 次，同一 (D,s) 只能用一次。
Numerical checks done (what, code location, result): code/capacity.py，四个窗口的 1465 条真边，见 P-WD3-14。
What this does NOT show: 不能对不去重的零线用同一上界，不能用于换坐标的见证。
Inputs still missing for the target: 对 (10) 左侧的算术上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 用提升的整数计数估计 b_k(d)。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-13
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 逐阶只需 o_v(X^(2.4v)√log X) 就够排除整类表的 (JZ2) 失败。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): b_k(d)≤(2+8/(5u))√(k/V)/d。(12)、(13)、(14) 各自足够。失败时至少 X^(1/3+(373/90)v−β)U^(2/3)/2 个阶过 TABLE §2 的重数门槛，合计至少 T 颗原生素数实际获配。
Hypotheses / conditions (verbatim): 每个固定 0<v≤.001，u=v/12，THIN 时 v=a²、0<a≤.001。WD3 §3 的原始零线与指定补点表，同 (D,s) 不重复，e|D 的行数≤B/e，B=X^(.5+β)，LAST β=24v，THIN β=4a。X 充分大。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-07、10、12；GROWTH §2。
Proof location (section numbers of this report): TABLE §2 (11)–(15)。
Most fragile step: m≤√(kV) 时 m>1 必素，单 m 的全部提升合计至多 1/d，超过该段只数 k 格。
Numerical checks done (what, code location, result): code/capacity.py，472 组容量检查及两族各四组指数。
What this does NOT show: 算术上界自身未证，逐阶条件和 (S) 的平均条件不同。
Inputs still missing for the target: 控制高重数的阶对总质量的贡献。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 查同一短整数方向能含多少种实际见证。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-14
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 小模数的真实邻接表通过总提升权重检验。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): 四窗口中含边的 59 个窗口与素数对，边共 1465 条，真约数 1420 条。10000<D≤100000、无平方、所有因子素数>7、k=16 的 2156 颗可用本原见证，归一权重和约 116.580498。
Hypotheses / conditions (verbatim): code/capacity.py 中四窗口与所有 7≤ℓ≤10000 惰性素数，另用 P-WD3-04 的奇数 d≤100000 本原表做九个分组。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-04，fibrekit。
Proof location (section numbers of this report): TABLE §3。
Most fragile step: 合并真约数时对同一颗的所有提升统一使用 k。
Numerical checks done (what, code location, result): python3 -I -B -S code/capacity.py 全通过。
What this does NOT show: 缩小参数没有满足 WD3 的全部渐近条件。
Inputs still missing for the target: 不同尺度上的算术估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把方向信息独立地加入必要条件。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-15
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 违反 (JZ2) 迫使单个序列 9^n+5 在每段指定长度内几乎处处有很多不同素因子。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): 令 γ=(β−77v/30)/2、Δ=X^(−u)/u。在任何长度≤D_* 的正整数区间，ω(9^n+5)≤X^(2.3v) 者少于 1+2X^(2γ)/(1−Δ)。更强的带筛选方向界见 (16)–(17)，TABLE §4.2 两个低分位上界各自足以推出 (JZ2)。
Hypotheses / conditions (verbatim): 固定 0<v≤.001，u=v/12。WD3 §3，P≤X^(.5+β)，LAST 的 β=24v，THIN 的 β=4a、v=a²、0<a≤.001。X 充分大。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-01、02，PAIRED §2、RADIUS §1。
Proof location (section numbers of this report): TABLE §4 (16)–(18)。
Most fragile step: 用模 D 不整除行列式代替小方框，(2n,1) 间行列式是 2(n−m)。5 非剩余决定加号。
Numerical checks done (what, code location, result): code/directions.py 逐方向核 312544 个单位倍数点，见 P-WD3-17。
What this does NOT show: 没有证明所需分位估计，也没有把它当成标准猜想。
Inputs still missing for the target: 序列小值个数的下界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 查短方向留给补点的匹配代价。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-16
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): B16 和整表的匹配共同要求另有规模 TX^(2ρ) 的真补点支持。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): 若违反 (JZ2)，至少 (1−o_v(1))M₁ 个不同惰性真素数获配指定补点并满足 (19)，其中 M₁=T X^(2ρ)。
Hypotheses / conditions (verbatim): 固定 0<v≤.001，u=v/12。WD3 §3，P≤X^(.5+β)，LAST 的 β=24v，THIN 的 β=4a、v=a²、0<a≤.001。X 充分大。 原负表的所有零线对每个本原 (i,j) 有 D‖(i,j)‖∞/gcd(D,si+j)≥X^ρ，LAST ρ=9v，THIN ρ=a。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-02，RADIUS §§1–2 (SR1)，MOMENTS §3，GROWTH §2。
Proof location (section numbers of this report): TABLE §5 (19)。
Most fragile step: 只用指定补点作一次收费，两阶只需 lcm 整除 D。两组素数可以重合。
Numerical checks done (what, code location, result): code/directions.py 有 61 个共享补点见证配对，其中 8 个异阶。
What this does NOT show: 不主张 (19) 有足够强的上界，不将它和 (10) 的颗数直接相加。
Inputs still missing for the target: 联合阶及两阶公因子的上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 量化已知高度与实际需求的差距。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-17
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 小方框和长单变量方向的单位倍数及两种因子计数逐项相合。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): TABLE §6 的两组三行统计。至 d=100000 的 3615 个带符号本原惰性配对在 10000 个单变量方向有 10198 次贡献，3384 个方向一次都没有。
Hypotheses / conditions (verbatim): 奇无平方因子 3≤D<130、惰性 7≤ℓ≤10000 的模数检验，P-WD3-04 的 d≤100000 见证全表，偶奇本原方框 1≤i,j≤96，1≤n≤10000。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-04，fibrekit。
Proof location (section numbers of this report): TABLE §6。
Most fragile step: 在阶上截断后，得到的是受限的不同素因子计数。
Numerical checks done (what, code location, result): python3 -I -B -S code/directions.py 全部通过。
What this does NOT show: 没有穷尽任一大方向值的所有素因子。
Inputs still missing for the target: 渐近上界仍缺。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较高度上界与 (S) 要求的平均。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-18
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 已发表的二阶递推猜想只取一例的上半部就推出 WD3-count。
Claim type: CONDITIONAL
Polarity: POSITIVE
Exact statement(s): 每个固定 0<v≤.001，u=v/12，N=⌊Y⌋≥N₀ 时，N_v(X)≤K Y log Y=o_v(T)，故 LAST、THIN 的这类原始表充分大时全部满足 (JZ2)。
Hypotheses / conditions (verbatim): 存在实常数 K>0 及整数 N₀≥2，使得对每个整数 N≥N₀，ω(∏_{n=1}^N ((9^n−1)/8))≤K N log N。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-01、02。M. Ram Murty、François Séguin、Cameron L. Stewart (2019), J. Number Theory 194, 8–29, DOI 10.1016/j.jnt.2018.06.017，p.10 Conjecture 1.4 上半部，p.11 §2 (2.1)。原文与实例见 CONDITIONAL §1。
Proof location (section numbers of this report): REPORT §§3.1–3.2，CONDITIONAL §§1–2 (20)，WD3 §§3–4。
Most fragile step: 取 u₀=0、u₁=1、r=10、s=−9，u_n=(9^n−1)/8 非退化，ℓ>3 故归一化不丢 ℓ。ω 对整个乘积只计一次。
Numerical checks done (what, code location, result): code/mss.py，前 31 项全分解，3615 个带符号配对逐项核验，见 P-WD3-20。
What this does NOT show: 没有证明该猜想、无条件 WD3-count 或原生 (N)。常数和起点取决于未证假设。
Inputs still missing for the target: 去掉该假设仍缺 (S) 的平均上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 估计 DIRECTIONS (41) 中最大素因子处同斜率的不同素数对。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-19
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 对固定 v，单底数的阶计数允许有 3v 的指数余量。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): F₉(N)=1+#{p>3 素数:ord_p 9≤N}（N≥2）。若 F₉(N)=O_v(N^(1+3v)) 则 WD3-count 成立，临界 little-o 幂为 1+97v/(30(1+3v/2))。
Hypotheses / conditions (verbatim): 固定 0<v≤.001，F₉ 为 CONDITIONAL §3 中规范化乘积的不同素因子数。这里只断言恒等式和蕴涵。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-02、09，CONDITIONAL §2 的初等整除关系。
Proof location (section numbers of this report): CONDITIONAL §§2–3。
Most fragile step: 2 从第二项才出现。阈值用 Y 的幂计，须除以 1/2+3v/4。
Numerical checks done (what, code location, result): code/mss.py 核五组指数和小 N 恒等式。
What this does NOT show: 未证单底数上界，与 (S) 的双底数计数不能等同。
Inputs still missing for the target: 无条件控制大于 (9) 下端的候选素数。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 判断比 (S) 更粗的高度约束有多大损失。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-20
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 规范化递推的整除及不同因子并集通过有限核验。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): F₉(31)=76，其中 30 个惰性且>3。对 3615 个本原带符号配对，全部有 9^d≡1 mod 8ℓ。d≤2001 的 106 个均在 1≤n≤d 有唯一 ℓ|9^n+5。
Hypotheses / conditions (verbatim): 1≤n≤31 全项分解，3<p≤100000 的递推项检验到 n=64，奇数 d≤100000 的带符号配对取 P-WD3-04 全部本原解。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-04，fibrekit。
Proof location (section numbers of this report): CONDITIONAL §4。
Most fragile step: 试除拆成 3^n±1 两因子后再扣 8，以集合并集计数。
Numerical checks done (what, code location, result): python3 -I -B -S code/mss.py 全通过。
What this does NOT show: 有限计数不验证猜想的一致常数或所需渐近。
Inputs still missing for the target: 无条件平均估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 完成条件假设与现有无条件定理的范围对照。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-21
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 用真实 9 的阶没有小素因子，无条件多删除一段小素数和有中间约数的指标。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): V=log X，T≤x≤TV² 时，WD3 带符号见证落在 ℓ≤x 的至多 1000x/(log x log log x) 颗。因此 (22) 与任意固定 σ 的 (23) 各只含 o(T) 颗。
Hypotheses / conditions (verbatim): 固定 0<v≤.001，u=v/12，X 充分大。(23) 取固定 0<σ<1/3，ℓ≤TV^(1+2σ)，存在 m|e 满足 V^σ log V≤m≤V^(1/3)/(5 log V)。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。WINDOWS §2.1 单式 Selberg 权，M.R. Murty、V.K. Murty、N. Saradha (1988)，Amer. J. Math. 110, 253–281，Propositions 3.3、3.4，Theorem 6.2 证明 p.279 的 Stark 式。假设原页详 SIEVE §2.1。
Proof location (section numbers of this report): SIEVE §§1–4 (21)–(30)。
Most fragile step: 小阶因子筛所用 Frobenius 是单向必要筛选。二阶矩只到 s≤(log x)^(1/100)。所有例外实零点由正规扩张的根判别式估计吸收。
Numerical checks done (what, code location, result): code/sieve.py 的仿射参数、指数、实际素数与平方权已核，见 P-WD3-22。
What this does NOT show: 大素指标不满足 (23)。有效绝对常数未数值化，仍不能对全段求和。
Inputs still missing for the target: 剩余大指标的大素数尾部。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 对照仅有联合阶总高度时的最优可能数量级。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-22
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): Frobenius 局部条件与带阶筛的精确平方展开均通过。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): 12 组共 1570486 个仿射参数命中数与 (26) 完全相符。9005 颗惰性素数上有 81045 次指数整除检验与 38620 个平方筛样本。
Hypotheses / conditions (verbatim): code/sieve.py 明列 m,s，7≤ℓ≤200000 惰性，z=11,23,41,71。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。fibrekit，wall/code/switch.py。
Proof location (section numbers of this report): SIEVE §5。
Most fragile step: E_q 只要求充分地表明 q|h，不能当作等价。
Numerical checks done (what, code location, result): python3 -I -B -S code/sieve.py 全部 PASS。
What this does NOT show: 没有在小范围验证外部有效起点。
Inputs still missing for the target: 无条件大指标估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 记录大小截断外的障碍。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-23
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 联合阶前缀高度加上全体 n 的近平方根约数和约束仍推不出 (S)。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 在 LIMITS (31) 两组纯数值约束下，Σ⌊w_d/J⌋ 的上确界为 Θ_v(Y^(3/2)/J)，特别 J=V² 时仍远大于 T。
Hypotheses / conditions (verbatim): 固定 0<v≤.001，u=v/12，V=log X，X 充分大。只问所列不等式的蕴涵。 V≤J≤Y^(3/2) log V/T，变量非负且只在允许的 d 上取值。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-07，MOMENTS §3。
Proof location (section numbers of this report): LIMITS §1 (31)–(32)。
Most fragile step: 一切 n 的约数和须同时满足，利用只能选 n 中大于 X^u 的素因子。
Numerical checks done (what, code location, result): code/budgets.py 在三个区间核前缀与约数数量。
What this does NOT show: 不赋值给任何素数，没断言真实高度能接近上确界。
Inputs still missing for the target: 实际共同整除带来的额外信息。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 检验表的行数约束可否单独补足。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-24
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 把相同数值约束限制到有记录的 D 并加行数预算，仍不能单凭这些上界排除 (10)。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): 加 (33)、J=V² 后，TABLE 的提升质量泛函除以 X^(5v/2) 的上确界仍趋于无穷。
Hypotheses / conditions (verbatim): 固定 0<v≤.001，u=v/12，V=log X，X 充分大。只问所列不等式的蕴涵。 Q 是 SCALED §1 有记录的模数，B₀≥5 固定，B 取 TABLE §1 的两种之一。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-12、23，SCALED §1（P-WALL-56）。
Proof location (section numbers of this report): LIMITS §2 (33)–(34)。
Most fragile step: E 为空时第二个供给选项不可能，每个 D 对应的板内素数至多 X/D。
Numerical checks done (what, code location, result): code/budgets.py 核零线数、B/e 和幂次余量。
What this does NOT show: 没有给一套实际方向或覆盖数据，未处理所有方向的联立命中。
Inputs still missing for the target: 真共同因子在每个可用方向上的分布。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 比较按指标逐个估计的误差量级。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-25
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 对所有按大小列出的奇指标逐项付平方根误差，账面在 d² 的尺度之前就已超出目标。
Claim type: NEGATIVE STRUCTURAL
Polarity: NEGATIVE
Exact statement(s): P≥8Y 时固定允许 d，P<2ed+1≤2P 的奇 e 至少 P/(8Y) 个。每项按 √P 计，和至少 P^(3/2)/(8Y)。密度主项的和满足 (35)。
Hypotheses / conditions (verbatim): 固定 0<v≤.001，u=v/12，V=log X，X 充分大。只问所列不等式的蕴涵。 不假设误差有同号或下界，不作 GRH 条件推论。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-21 的 (26) 与约数和估计。
Proof location (section numbers of this report): LIMITS §3 (35)。
Most fragile step: 指标先按整数区间列出，不适用于在求和前已大幅筛过的集合。
Numerical checks done (what, code location, result): code/budgets.py 逐数 3020 组指标区间。
What this does NOT show: 不排除整体误差抵消或其它方法，未推所谓 d² 全段估计。
Inputs still missing for the target: 大指标的实际总余项。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 尽量直接控制同阶的分圆共同因子计数。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-26
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): WD3-count 等价于只数在每个局部斜率上经短乘法调整后仍有很多同伴的见证。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): 对每个 q|d 取 U_q=⌈(q−1)X^(−3v/2)⌉、R_q=⌊X^(7v/60)⌋，逐次删掉在某个 q 上没有一个位置 (36) 有 R_q 颗其它见证的素数。最大余集唯一，(38) 给其总量与 N_v(X) 之差为 o_v(T)。
Hypotheses / conditions (verbatim): 固定 0<v≤.001，u=v/12，X^u>5，d∈𝒟_v(X)，初始集合为 ω₃(A_d) 中的全部素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-01、07、09。
Proof location (section numbers of this report): DIRECTIONS §§1–2 (36)–(38)。
Most fragile step: 同一位置第一次记账时尚存至多 R_q 颗，未来收费也只在这几颗中。每次删除同时计入 U_q 个不同位置。
Numerical checks done (what, code location, result): code/collisions.py 穷举 344 个重复阶的子集，另核指数和局部条件，见 P-WD3-28。
What this does NOT show: 不同 q 的同伴不一定相同。未得余集的无条件平均上界。
Inputs still missing for the target: 估计各阶余集总量。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在精确局部同斜率情形先估计同一位置有大量共同因子的贡献。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-27
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 若整表违反 (JZ2)，至少 (2−o_v(1))T 颗已配素数在每个局部原斜率上都要有很多已配同伴。
Claim type: PROVED
Polarity: POSITIVE
Exact statement(s): 同一余集中每颗对每个 q|d，至少另有 ⌊X^(12v/5)/(q−1)⌋≥⌊X^(v/4)⌋ 颗同阶且同模 q 斜率，且满足 (39) 的行质量、(41) 的有序对下界。还可要求 (42) 的 e>X^(12v/5)V^(3/2)/log V。(40) 充分推出 (JZ2)。
Hypotheses / conditions (verbatim): 固定 0<v≤.001，u=v/12，LAST 或 THIN 原始去重请求按 TABLE §1 条件，X 充分大。只数已配零线，排除 (9) 外真素数。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-07、10、12、13、26。Murty–Séguin (2019) Theorem 2.4，精确前提同 P-WD3-10。
Proof location (section numbers of this report): DIRECTIONS §3 (39)–(43)。
Most fragile step: 必须对获配集合执行筛选，再按每颗实际行质量及各阶倒数和控制损失。按素数数目直接扣不足以证明。
Numerical checks done (what, code location, result): code/collisions.py、capacity.py 和 repetitions.cpp，见 P-WD3-14、28。
What this does NOT show: 没有用“每个 q 都有同伴”代替“同一个同伴适用于全部 q”。未无条件排除整表。
Inputs still missing for the target: 对局部公共因子的多重性给出有效平均。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 先考察 (40) 中 q=P⁺(d) 的那些高重数位置。
=== END CARD ===
~~~

~~~text
=== RESULT CARD ===
Claim ID: P-WD3-28
Lane / sub-task / target: A / 真实双方向见证 / WD3-count 与 (JZ2)
Headline (one sentence): 四十亿内带符号同阶惰性素数有 86308 个重复阶，指定的无平方因子样本中局部同斜率很少。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): 四十亿内 32939440 颗按阶分为 32853094 组，最大重数 3。无平方且 P⁺≤251 的 344 对有 1527 次 q 比较，64 次相同，在最大 q 上 2 次相同，全分量同时相同 0 对。
Hypotheses / conditions (verbatim): 7≤ℓ≤4·10^9 惰性，h_ℓ=g_ℓ=d，5^d=−1 mod ℓ。另检验分圆侧 d≤10^5 的全体 48 个有两颗的阶。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 2b1cd817f893f9400ad3fd704d34d83537c1ccf3。P-WD3-04、05。
Proof location (section numbers of this report): DIRECTIONS §4，code/repetitions.cpp、collisions.py、receipts/{double,repetitions}.csv。
Most fragile step: 仅在限定素数上端内观测重数。局部相同需逐 q 检查，没有把某个因子处相同当作整阶相同。
Numerical checks done (what, code location, result): C++ 分组及逐轮删除，Python 核 688 颗素数、686 个位置的短关系及全部子集。分圆样本 95 次比较有 8 次相同。
What this does NOT show: 真正的 WD3 窗口在这些尺度内为空。不能推出 (40) 或无限范围上的结论。
Inputs still missing for the target: 从有限重复数转入理论平均。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 转向大组的算术上界，不用有限观察外推。
=== END CARD ===
~~~
