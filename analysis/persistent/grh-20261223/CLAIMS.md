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
