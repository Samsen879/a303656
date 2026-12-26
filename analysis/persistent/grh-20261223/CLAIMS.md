# RESULT CARD 索引

A303656 尚未解决。P-GRH 按取得结果的顺序编号。基线引用 P-NTAIL 均指 746e4ff051208df29c8ecaf2069cc1875ced14c8。前置定义不另记成果卡。

=== RESULT CARD ===
Claim ID: P-GRH-01
Lane / sub-task / target: A / 原价分窗 / N-COND
Headline (one sentence): 四十亿前缀的完整二进窗内项下降，增量增长来自两方向跨窗项。
Claim type: FINITE COMPUTATION
Polarity: NEUTRAL
Exact statement(s): GRH.md §5 两张表与三行整数区间。F0 有 94650316 个标签、400820586648 个有序项，F 再加 102372 项后 10^18 Y(F) 在 [5181480010946251,5181480011638148]。
Hypotheses / conditions (verbatim): 取 10^7 < p ≤ 4000000000 的全部惰性素数为 F0，另加 5415470351、8705089891 为 F。按 schedule C 和 1/H 计 (9)，每对按两端较大素数所在二进窗计入，额外两颗单列。无 GRH 输入。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P113 (Y5)、P208 生成器与两颗越界标签，D-CRIT §5。无外部定理。
Proof location (section numbers of this report): GRH.md §§5、5.1。
Most fragile step: 按窗反演时下整质量和人数分别作差，异组乘 2，同组全阵不乘。
Numerical checks done (what, code location, result): code/regen.sh、code/windows.sh。全量合并哈希一致，六段四类逐格与旧表相交，四门槛的小面板真实及形式项对照通过。
What this does NOT show: 不给任何无限尾部衰减率，未复证小共同阶枚举的完备性。
Inputs still missing for the target: (1) 的剩余原价及双向交叉上界。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 保留共同低位和两轴不平衡的 Euler 抽样，检查窄窗偏差。
=== END CARD ===

=== RESULT CARD ===
Claim ID: P-GRH-02
Lane / sub-task / target: A / (W5) 量级 / N-COND
Headline (one sentence): 保留低位 gcd 和双轴的主模型预估余价约 0.01279，支持继续研究。
Claim type: HEURISTIC
Polarity: POSITIVE (toward (N))
Exact statement(s): GRH.md §6 的 M4 对 q≤10^8 的 (W5) 左端模拟值 0.0127893212，两方向前缀交叉 0.0056628491，尾内 0.0071264721。后续十进段按 0.20 几何比外推后为 0.0127906162。
Hypotheses / conditions (verbatim): 对 p=2CD+1 用 GMP probable-prime 测试。C=1 时测真实两阶。C>1 时把 9、25 视作阶 CD 的循环群中两个独立均匀元素，不同 p 间独立。对角独立于异素数求和另算。q>10^8 的每十进段费用假设为前段的 0.20 倍。无 GRH 输入。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): 746e4ff051208df29c8ecaf2069cc1875ced14c8 的 P113、P208、P211；P-GRH-01；无外部定理作为证明。
Proof location (section numbers of this report): GRH.md §§6.1–6.3，模型及检验。
Most fragile step: 大 C 上的随机元素模型和未观察到的极端价格，批间波动不能度量这些误差。
Numerical checks done (what, code location, result): bash code/model.sh，12 批 214800000 次，71528 对形式核等式，后四窗校准差约 −1.11%。
What this does NOT show: 不推出 T 或收敛，未给出数学意义上的置信上界。
Inputs still missing for the target: 显式的全范围加权证明。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 处理主导的跨窗及中等 top，并把指标数量估计与原价分开。
=== END CARD ===
