=== RESULT CARD ===  
Claim ID: W4-R01-S4  
Lane / sub-task / target: C / C1 / EQBASE  
Headline (one sentence): 两个方向的 315 一维供给可以任意混用，仍有共同二维避点，同向局部对齐及若干无界周期的缩放与 tower 模拟也不能覆盖。  
Claim type: NEGATIVE STRUCTURAL  
Polarity: POSITIVE (toward (N))  
Exact statement(s): 下列各条件分别足以保证四个 parity class 对各自任意固定目标存在共同避点。315 混合条件还有 528 个居中整数点的统一名单。非零 fibre 的 Sidon 判据、affine 叶子判据及不受素数上界限制的零目标补全见正文。  
Hypotheses / conditions (verbatim): 固定 c∈{0,1}²，T 为有限互异素数 p>3、p≡3 mod 4 的集合，每个 p 使用一个跨所有行和叶子固定的 z_p。令 U={p∈T:z_p≠0}，m_p=ord_p(9)，n_p=ord_p(25)。下列任选一项。(i) 对每个 p∈U，m_p|315 或 n_p|315。(ii) 对全部 p∈U，m_p|n_p 且 n_p<32768，或对全部 p∈U，n_p|m_p 且 m_p<32768。(iii) 有同一整数 |k|≤10000，在全部 U 上 9=25^k，或在全部 U 上 25=9^k。(iv) 有同一对 1≤r≤100、1≤|s|≤100 的整数，在全部 U 上 9^r=25^s。幂等式均模各自 p。(v) 不同 m_p 至多三种，或这些不同值两两互素。(vi) 固定 D∈{3,5,7}，每个 m_p 是奇素数 ℓ 或 Dℓ。(vii) 各 m_p 为奇素数幂 q^e，每个 q 出现的不同 e 数至多为 k(3)=4、k(5)=5、k(7)=k(11)=6、k(q)=8（q≥13）。(v)–(vii) 仅限制 U，所有各项均容许任意额外零目标。  
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): ACP 4548059e32dbbec29cc6bf597bea3591698a380c 的定义，Wave 3 b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa 的冻结门槛仅作定位。无较早 Wave 4 claim 依赖。历史对照为 Crocker 1971 Theorem I，Platt–Trudgian arXiv:1610.01672v2 Theorem 1、Lemmas 1、3、4，Sun arXiv:1701.05868v10 Conjecture 4.1(i),(iii)，OEIS A303637。Crocker 2008 原文 UNVERIFIED，不作为新定理前提。  
Proof location (section numbers of this report): §§2–4 历史机制、重标与构造类，§§5–8 共同避点证明，§9 剩余搜索与补全，§10 可执行复核。  
Most fragile step: 任一大余因子的所有可能素因子都必须计入 315 证书，且同一 z_p 必须贯穿全部测试点。§8.2 的递归 gcd 与 §10.2 的固定整数 Vandermonde 检验给出相同矩阵。  
Numerical checks done (what, code location, result): W4_R01_S4_verify.py 验证 3,147/3,140 个单向对齐素数、两个方向各 20,001 个整数对数、20,000 个带符号指数对，以及 315 证书 28 个分支的逐类最小余量 3/52/48/5。42,356 个原生格点与冻结 fibrekit 逐点相符。其他 controls 和交叉核验代码见 §10。  
What this does NOT show: 一般 (N)、A303656、3,794 素数混合对齐池的覆盖性及 genuine lift 仍未判定。新结论均未获独立 referee 或人工审查。  
Inputs still missing for the target: 不限阶的不相容局部对数、混合方向及共享低位的换标签 tower 仍需统一排除，或给出使用固定目标并经原生全域验证的 cover。  
Suggested target status: PARTIAL  
Proposed next sub-task (at most 3 lines): 对 §9.1 的 3,794 素数混合池运行带 proof log 的 master/survivor 分离搜索，保留固定目标、原生 CRT 避点和零素数的明确授权范围。  
=== END CARD ===
