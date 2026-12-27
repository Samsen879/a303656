=== RESULT CARD ===
Claim ID: W4-R01-S3
Lane / sub-task / target: L / Q1–Q8 / LIT
Headline (one sentence): (N) 未获文献定论，同底数的两个相邻问题有可复算的有限支集障碍，而改变底数后存在五个 inert 素数的完整二维覆盖。
Claim type: MEMO
Polarity: NEUTRAL
Exact statement(s): S3 候选推论：固定整数 u，若每对正指数 a,b 都有奇素数 p∈T 整除 u−2^a−2^b，则 |T|≥8。若 M 中至多 11 个不同素数 p≡3 mod 4 满足 p²∣M，则每个模 M 类中有正下密度的两平方加恰好两个 2 的幂的整数。对 A=561229、B=3061937、Z=21241、D=11878363，所有非负 m,n 均有 gcd(Z−A^m−B^n,D)>1。
Hypotheses / conditions (verbatim): (N) 的量词为 ∀c∈{0,1}² ∀有限不同素数集 T⊂{p>3:p≡3 mod 4} ∀(z_p∈F_p) ∃(u,v)∈Z/N3×Z/N5 ∀p∈T：3^{c1}9^u+5^{c2}25^v≢z_p mod p。N3=lcm ord_p 9，N5=lcm ord_p 25。Q1 的 T 是有限不同奇素数集。Q2 的 M 是任意正整数，计下密度时按全体正整数归一。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): ACP 4548059e32dbbec29cc6bf597bea3591698a380c；Wave 3 b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa 的 P1 正向、A2、V 仅用于条件链；此前无 Wave 4 claim。Chen arXiv:2312.04120v3 §4 Lemma 4.3；Pintz–Ruzsa, Acta Arith. 109 (2003), Lemmas 3、10；BBMST, Acta Math. Hungar. 161 (2020), Def. 3.1、Lemma 3.2；Corvaja–Zannier, JEMS 15 (2013), Th. 2；Pomerance–Shparlinski, ANTS V (2002), Th. 3；Hough–Nielsen, Duke Math. J. 168 (2019), Appendix C, Th. C.1。
Proof location (section numbers of this report): §§1–2 给同底数必要条件及等差数列证明，§3 给五素数构造，§§4–6 说明工具范围，§§7–8 给类比、反例和有限证书，§9 给定位，§10 列未核实项。
Most fragile step: §2 必须先取得同一指数同时避开所有相关 inert 素数，再用固定 D 吸收允许的素因子；重数上界按 Pintz–Ruzsa 的 sieve 函数逐项比较。§4–5 的整块估计也不能替代真实条件 fibre 的联合矩。
Numerical checks done (what, code location, result): 随附 W4-R01-S3-verify.zip 含 9 份 Python 源码与运行日志。Q1 行分类 187 个前缀；Q2 inert 行 39775 个前缀、无覆盖，且 [2,2^36] 有 123494 个例外；Q3 的 3×3 表全覆盖；Q7 的 A303656 在 [2,240000000000] 无例外，Sun (iii) 首例 18836421387；Q8 全部 50000000 个奇 Q≤10^8 经独立判据只剩 11 个候选。
What this does NOT show: 未证明或推翻 (N)、A303656 的 every-n 或 almost-all，也未决定 Q1、Q2 的两幂例外密度。改换底数的覆盖不能用作 (N) 的反例，有限复算不能确立渐近结论。
Inputs still missing for the target: §10 所列四份早期原始全文及部分新稿的独立评审仍有缺口。若要解 (N)，尚缺适用于真实底数、同一组固定目标、所有素数的共同避点定理或完整反例。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在 LIT 内补核 §10 的早期原件，并独立审阅 §§1–2 的阶覆盖穷尽及其等差数列推论。
=== END CARD ===
