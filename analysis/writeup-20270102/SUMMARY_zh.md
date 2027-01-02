# A303656 的惰性素数覆盖与例外集

**Samsen（郭企洋）**　[英文预印本](main.pdf) · [原稿异文与核验记录](ISSUES.md)

孙智伟猜想，每个整数 $n>1$ 都能写成 $a^2+b^2+3^c+5^d$，四个变量均为非负整数。记不能表示的整数集合为 $E$。**$E$ 为空和 $E$ 的自然密度为零都未解决。** 本文整理现有研究，主要推导与核验由 AI 完成，未经人工同行评审。

**有限核验。** [L §1](../triage_wave_2026_11_14/source/full_reports/A303656_L_Research_Report_2026-11-14.md#L26-L30) 引述孙智伟的 OEIS 注记，Jiao-Min Lin 验至 2400 亿，原算法未详。[S3 §7](../wave4/rounds/R01/S3-L-LIT/report.md#L301-L308) 另报用位图和滑动窗口复算该范围，[X06](../wave4/rounds/R01/X06/VERIFICATION.md#L57-L58) 核对了两处长幂表示。仓库两套独立 C++ 程序再以圆环格点枚举核验紧随其后的 16 亿个整数，至 2416 亿未发现例外，见 [F-001](../../docs/FINITE_COMPUTATIONS.md)。

**已证归约与 Lean 范围。** 任意指定两个指数各自的奇偶性。对任意有限组 $p>3$、$p\equiv3\bmod4$ 的素数，各指定一个余数。(N) 要求存在同一对指数，使两幂之和避开全部指定余数。英文稿 §2 的归约为

$$
  \mathrm{(N)}\ \Longrightarrow\ \mathrm{LP}
  \ \Longleftrightarrow\ \mathrm{POS}
  \ \Longrightarrow\ \#(E\cap[2,x])=o(x).
$$

LP 指所有有限模数、所有剩余类的局部密度均为正，POS 指极限密度函数对 Haar 测度几乎处处为正。[Lean 状态表 F5–F8、G1–G5](../persistent/lean-20261223/STATUS.md) 记录了 P1 正向、A2 和 D-CRIT 等证明。整数转移 V 的形式证明保留 Chamizo 相关和估计。主入口还需旧素数证书与尾条件 T。

**有限证书与尾条件。** [D-CRIT §§6、10](../wave4/rounds/R01/S1-A-D-CRIT/report.md) 用 schedule C 的二阶矩排除了 $p\le10^7$ 的覆盖。本轮重跑整数程序，得到向上舍入的上界 $0.892035<1$。T 要求对任意由 $p>10^7$ 的惰性素数组成的有限集合，D-CRIT 式 (9) 的加权和严格小于 $0.044$。[P113 (Y3)](../persistent/n-tail-20261213/SHAPES.md) 按两阶之比给出非负展开。[P211 (W5)](../persistent/n-tail-20261213/WEIGHTED.md) 的精确等价版本保留未算部分与已算前缀之间的两向交叉项。

**已证障碍。** [P196 (P13)](../persistent/n-tail-20261213/SMOOTH.md) 表明，T 要求在指定的 $p-1$ 光滑素数族中，有足够多的素数使 $9,25$ 两阶的较大者超过 $p^{0.7734}$。仓库给出的无条件估计仍有差距。[WALL B(2)](../persistent/wall-20261223/BRIDGE.md) 允许底数随素数改变，两表可有相同的阶、纤维大小和给定低位后的命中比例，却有相反的覆盖性质。

**条件结论。** [WD3 (20)](../persistent/wd3-20261227/CONDITIONAL.md) 只假设 MSS 猜想对 $(9^n-1)/8$ 的上界，得到同阶见证计数及指定整行分配的亏缺。期刊版为猜想 1.4，预印本为 2.3。[GRH 归约](../persistent/grh-20261223/REPORT.md) 需要两族数域的 GRH **和**联合上界 (5600)，再结合有限证书得到 (N)。放宽条件后的形式表反例没有推翻 (5600)。

**开放问题。** 三条路线共同涉及同阶素数的联合分布。英文稿 §9 沿用 [WD3 (36)、(41)](../persistent/wd3-20261227/DIRECTIONS.md) 的一个独立问题。固定 $0<v\le 1/1000$。令 $\mathcal D_v(X)$ 为区间 $(X^{1/3+3v/2},X^{1/2+3v/4}]$ 内所有素因子均在 $(X^{v/12},X^{43v/20}]$ 中的无平方因子整数。对每个 $d$ 取最大素因子 $q$。记 $M_{d,t}$ 为满足以下条件的不同惰性素数 $p>3$ 的个数，其中 $s$ 取模 $d$ 的离散对数。

$$
 \operatorname{ord}_p 9=\operatorname{ord}_p25=d,\quad
 5^d\equiv-1\pmod p,\quad 9\equiv25^s\pmod p,\quad s\equiv t\pmod q.
$$

当 $X\to\infty$ 时，同阶且方向相同的有序异素数对是否满足

$$
 \sum_{d\in\mathcal D_v(X)}\frac{q-1}{d}
 \sum_{t=1}^{q-1}M_{d,t}(M_{d,t}-1)
 =o_v(X^{24v/5}\log X)\,?
$$

该上界足以推出指定请求表的亏缺。它与 T 或 (5600) 的等价性没有得到证明。
