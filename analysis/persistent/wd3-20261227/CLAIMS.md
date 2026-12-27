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
