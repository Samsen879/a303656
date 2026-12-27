=== RESULT CARD ===
Claim ID: W4-R01-S1
Lane / sub-task / target: A / A1 / D-CRIT
Headline (one sentence): 按完整 prime-primary 坐标逐轮适应固定 targets，可用显式对角线与有序 pair 二阶矩判据证明共同避点存在。
Claim type: PROVED
Polarity: POSITIVE (toward (N))
Exact statement(s): 在下列条件下，(4) 控制任意已揭示坐标子集的边际，(5) 给出 E_{P_{k-1}}[α_k²]≤Φ_k，且 Σ_k Φ_k/[4δ_k(1−δ_k)]<1 蕴含同一指数对避开所有 F_p。另列 FINITE COMPUTATION：全部 332397 个 p≤10^7 的面板在四类、所有固定 targets 下均满足判据，C（ℓ≤31 时 δ=1/4，其余 δ=1/2）的全类费用上界为 0.626804。
Hypotheses / conditions (verbatim): 固定 $c\in\{0,1\}^2$，$T$ 为有限个互异的素数 $p>3,\ p\equiv3\bmod4$，每个 $z_p\in\mathbb F_p$ 在所有行和低位状态中固定，按素数递增揭示完整 prime-primary 坐标，$0<\delta_k\le1/2$。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): ACP 冻结定义与 Proposition H 的适用范围，4548059e32dbbec29cc6bf597bea3591698a380c；H 的 W3 TRIAGE 记录，b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa。无先前 Wave 4 claim ID。BBMST, Erdős covering systems, arXiv:2211.01417v1, Definition 3.1, Lemmas 3.2, 4.2；本文从核定义证明所需推广。Lemma 4.1 仅核对适用范围。
Proof location (section numbers of this report): §§2–5 给出乘积、逐轮测度、边际与 Φ_k 的全部证明；§§6、8、9 给出有限证书及核对；§§7、10 给出尾部输入接口。
Most fragile step: 只在 Haar 测度下，给定两个指数轴的共同低位后才分解两条 trace 的条件均值；回到实际 P_{k-1} 时对低位支撑并集收取一次 inflation。每个 target 跨行固定，新块 trace 的分母是 s_p t_p。
Numerical checks done (what, code location, result): 重放包 coarse.py 用全部周期和 53393428 个有序异素数 pair 得 0.892035；verify_divisors.py 用另一求和式得 0.981198；orbit_upper.py、mixed_projection.py、exterior.py、summarize.py 给 C 的四类上界 0.305457、0.534760、0.626804、0.442877；three_round.py 与 three_round_direct.py 在四素数原环面核对每类全部 662501 组 targets 的最少共同避点数。
What this does NOT show: (N) 的未截断情形、A303656 原猜想及单一 parity class converse 仍未解决。本槽证明和计算尚未经独立 AI referee 或人类审查。
Inputs still missing for the target: D-CRIT 的通用判据已给出。用于 (N) 尚缺对所有未列举素数的有效总量界，含小 top 的大素数；若另行处理 head，还需其坏质量及 tail 所需边际。
Suggested target status: DONE
Proposed next sub-task (at most 3 lines): 建议 D-ARITH 检验 §10 对所有仅含 p>10^7 的有限子族所需的新新费用界，先用 (9) 或带共享坐标折扣的 (11)，并给出显式常数和有效起点。
=== END CARD ===
