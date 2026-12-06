# Verify odd class-order obstructions for the original rank-7 candidate

On the same five-prime box as #1829, checks all 3,125 midpoint words (and all 3,124 nonzero difference words) for an odd prime-power divisor of the order greater than 4,096. Checks the projected anchor and split-3 class orders exceed 2^28 and excludes the complete swap interval |u| ≤ 2^28. The order need not have a prime >4,096. Both literal C and T remain UNKNOWN. Root standard-library replay passed.

**原 \(C,T\) 仍为 UNKNOWN。** 这轮保持原来的五素数支撑，没有增加二进投影次数。对字面 \(C\)，得到两条严格的奇阶下界：

- 原盒内全部 **3125 个中点词**的奇阶都含一个 **大于 4096 的素数幂因子**，因此它们的奇阶均大于 4096。3124 个非零差词也满足同一结论。
- 起始邻素数类 \(g\) 和分裂 3 理想类 \(h_3\) 的奇阶分别都 **大于 \(2^{28}\)**。同时，全部 \(|u|\le 2^{28}\) 的 \(g h_3^u\) 都保留非平凡奇阶分量。因而仅用 3 理想类换源，在这个完整指数区间内无法得到歧义类。

### 字面检验

取 \(L=\operatorname{lcm}(1,3,\ldots,4095)\)，它是 5913 位。沿用已证能消去整个 2-主部的指数 \(2^{831}\)，令 \(K=2^{831}L\)。先算 \(g^K\) 与五个 \(h_p^K\)，再重建原来的 243 状态，不扩张指数盒。实算结果仍有 243 个不同类，且与共轭集合的交集为零。

若某个中点 \(gH(v+w)\) 的奇阶整除 \(L\)，则两个对应状态升到 \(K\) 次幂后应互为共轭。若某个非零差词的奇阶整除 \(L\)，则相应状态应重合。两者都没有发生。这里得到的是**素数幂**下界，并未断言存在一个大于 4096 的素因子。

第二项在奇阶像中用精确类乘法做婴儿步—巨步。步长 \(m=2^{14}\)，每个 \(1\le v\le m^2\) 都恰可写成 \(mi-j\)，其中 \(1\le i\le m,\ 0\le j<m\)。检查单位、起始类和起始类的逆三个轨道，分别覆盖 3 理想类的阶，以及 \(g h_3^u\) 的正、负指数。起始类的阶另作同范围检验。

严格对照说明消去奇阶分量后的两种结果。\(425\) 的起始类奇阶为 3，立方得到歧义型 \((21,4,21)\)，实际分出饱和块 \(17,25\)，并且 \(425=13^2+16^2\)。\(129\) 的起始类奇阶也为 3，立方却只得到已知二进类 \((2,1,65)\)。所以即使找到正确奇指数，仍需检查剩余类能否提取真因子。

Portable checker 已运行，SHA-256 为 `2433379413bb297f3b4b3d28e04dca45e4bbe2638c2ff8551f11a65be75519f0`。没有发现字面真因子或两平方坐标。以下为自包含标准库源码。

Run `python3 -I -B check.py` from this directory.
