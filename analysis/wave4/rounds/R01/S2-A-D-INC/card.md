=== RESULT CARD ===
Claim ID: W4-R01-S2
Lane / sub-task / target: A / A2 / D-INC
Headline (one sentence): 固定目标的单素数对角项由命中数和有序碰撞数精确给出，原生不等阶双活跃非零 trace 的 sharp 上界为 2/27，完整平方母群的三次低位商可逐格求出条件二阶矩。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 记 H=h3·h5，n=ℓ^e，m=ℓ^f，b=nm，L=max(n,m)，F=|F_p^c(z)|，q=F/H。z≠0 时 E_U[τ²]=(F+C_z)/(Hb)，0≤C_z≤(n−1)(m−1)−(min(n,m)−1)，固定 z 的精确 sup 由 (7.4a) 下方的双母陪集检验给出。n,m>1 且 n≠m 时 sup τ=2/27 为跨参数 sharp 常数。z=0 时 τ=L⁻¹1_D，D 为空或为质量 1/lcm(h3/n,h5/m) 的低位陪集。指数 J、质量 σ 的低位陪集并在非零目标下的 Haar 条件偏差至多 (√p/H)√((J−1)(1−σ)/σ)，并有 (5.1)、(5.4)、(7.1a) 的 incidence 加强。单块另有一般次数的 Wronskian 界 (3.1)。h3=h5=(p−1)/2 且 p≡7 mod 12 时，两个三次标签所成商的一次条件均值方差乘 H²，在 (ε,δ)≠(−1,−1) 时为 p+1，在 (ε,δ)=(−1,−1) 时为 2p。式 (6.5) 给出九个带标签格的点数，式 (7.9) 给出逐格条件二阶矩。z≠0 且 H≥4p^(3/2) 时 E_U[τ²]/q²≥4p/(5b)。
Hypotheses / conditions (verbatim): p>3 为素数，p≡3 mod 4，c∈{0,1}²，ℓ 为素数且 ℓ|h3·h5，h3=ord_p 9，h5=ord_p 25，z 对全部低位状态和行固定。U 为均匀测度，S 为非空低位柱集。原生 sharp 常数使用完整 ℓ 主层。三次低位应用另要求末轮 ℓ≠3，ε、δ 分别为 3^c1/z、5^c2/z 的二次特征。式 (7.5)、(7.7)、(7.8)、(7.10) 的失真假设为“实际低位边际 P 对均匀低位测度 U 有密度 g，满足 0≤g≤D_inf 且 E_U g=1”。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): ACP 定义、L4 与边界案例固定于 4548059e32dbbec29cc6bf597bea3591698a380c，W3 integration 固定于 b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa，附带 REF-N1a 审查的 N1a head 为 75a9f606000b77cfa6592e15880e9d2fdc8e21af。无先前 Wave 4 claim 依赖。新推导自含。W3 L1 五列 Wronskian 未经该 referee 签署。§3.1 自证其一般次数版本，GV/HBK 原文未核。
Proof location (section numbers of this report): §§2–4 为原生 trace、零目标与 sharp 常数，§5 为多陪集 incidence，§6 为 Jacobi 与三次商，§7 为精确矩、失真输入和 P-proj，§8 为全素数有限证书，§§9–10 为回放、剩余输入及计时。
Most fragile step: (3.1) 在三处都须核对极端阶数模 p 互异。用锚比值求固定 z 时须分别核对 X、Y 的母陪集。粗格内的二阶矩须累加细格碰撞。三次精确式还须核对两个母群均为完整平方群。
Numerical checks done (what, code location, result): §8 的 23 种原生阶形状作全素数候选证书，并直接还原 46 个取等见证。§9 完整枚举 p≤30000 的 1632 个 inert primes、3590 个 (p,ℓ) 和 161592 张非零母表，另验零目标、斜商、辅助多项式参数以及 p=7/19 的 adverse controls。p≤473899 的 3547 个适用原生素数上，逐一验过 127692 个带标签的三次格。冻结池的 19789 个素数中检验 19451274 张母类与核表。代码及回执见 §§9–10。
What this does NOT show: 没有得到能令全轮费用小于 1 的预算，没有跨素数共同避开者，没有证明 (N)、LP 或 A303656。新结果仅为本槽候选，尚无独立 referee 或人工审查。
Inputs still missing for the target: 从实际先前目标导出的可用边际或失真界，以及将单素数输入接入同轮交叉矩和有效无限尾的估计。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 把 (7.7) 与可证明的边际上界接入 A1，对完整平方母群的三次支撑用 (6.5)、(7.9) 逐格核算。跨素数项留给 D-CORR 单独核算。
=== END CARD ===
