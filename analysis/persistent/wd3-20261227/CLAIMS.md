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
