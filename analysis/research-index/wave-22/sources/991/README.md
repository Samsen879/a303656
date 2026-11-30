# Batch native resultant divisibility separately from actual integer recovery

对字面原生 \(R\)，得到一个**无需展开或分解 \(R\) 的批量整因子判别**。同一批模幂读数还足以检查两组 Cramer 分子和六个标记，所以最终输出可以区分 \(J(a)\mid R\) 与实际整数坐标。用它也得到原生普通高度的两个明确排除子类：上一轮等差族的索引 \(t\equiv6,9\pmod{41}\) 全部失败。这里沿用已用过的分裂素数 \(41\)，没有新增惰性比例测试。

### 区间判据

对一块有限参数 \(I\)，置 \(L_I=\operatorname{lcm}_{a\in I}|J(a)|\)，并令 \(\Lambda\) 含所需的坐标读取模数。一次模幂计算 \(D_1,D_2\bmod 8L_I\Lambda\) 即可完成以下检查。

1. 用这两个余数计算 \(R\bmod L_I\)。对任意子块 \(I'\)，从父块继承的 gcd 再取 \(\gcd(\,\cdot\,,L_{I'})\)，就得到 \(g_{I'}=\gcd(R,L_{I'})\)。若 \(g_{I'}<\min_{a\in I'}|J(a)|\)，整块均无整因子。叶处通过当且仅当 \(|J(a)|\mid R\)。
2. 对通过的叶，用**同一批差值余数**计算两个 Cramer 分子模 \(2J(a)\Lambda\)。两分子都被 \(2J(a)\) 整除时，重建坐标才是整数，且直接得到坐标模 \(\Lambda\)。因此可以在同一 \(z\) 上检查六标记和早端点的精确估值。

证明只用到 \(L_{I'}\mid L_I\) 及 Cramer 分子含 \(D_1/4\)。LCM 不重复累计跨候选共用的素因子。对 \(N\) 个已给参数和块宽 \(B\)，只需 \(\lceil N/B\rceil\) 次差值读取，模数位长至多 \(O(B\max_a\log |J(a)|+\log\Lambda)\)。它仍需生成候选 \(J(a)\)，剪枝也没有最坏情形的次线性保证。原生普通窗里单个 \(J(a)\) 的位长已经不可实存，所以**没有运行整个原生普通窗**。

### 字面原生读数和独立整数对照

原生模幂直接给出
\[
R\equiv7\pmod{41},\qquad
J(a)\equiv a^2+15a+10=(a-7)(a-19)\pmod{41}.
\]
上一轮 \(a=a_0+St\) 满足 \((a_0,S)\equiv(2,37)\bmod41\)，故 \(t\equiv6,9\) 时 \(41\mid J(a)\) 而 \(41\nmid R\)。两类都在已证明的原生普通实高度区间内出现，并继承六标记与 \(19427\) 的正局部读数。它们全部不能通过整数门。

独立对照用实际 \(3,5\) 标签 \((206,2,14)\)。在 2,000 个测试参数中，5 个通过整因子门，只有 \(a=-4\) 给出实际整数坐标，目标为 \(274\)。例如 \(a=-6\) 的有理端点 \((-13/8,-5/4)\) 也在普通实高度，且 \(J(-6)=48\mid R=-6912\)，但它没有整数坐标。


## Replay

Run `python3 -I -S -B replay.py`. The actual positive target is in a smaller label triple. The bounded literal batch is explicitly not in the giant native ordinary-height interval. The two original excluded residue classes are proved by modular powering without materializing the resultant. This does not resolve all ordinary-height indices.
