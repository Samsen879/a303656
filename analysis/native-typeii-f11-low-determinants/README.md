# Save a power on the low-determinant f=11 native near-neighbor sector

Uses the actual inverse-root coefficients from #940 and the stated interior shape. The result handles the entire designated low-determinant growing sector, not the high-determinant near band or full crossed Type II. The exact fixture verifies a literal native k=1 phase, not the asymptotic estimate.

**#940 的近邻核中，行列式 \(k=\pm1\) 可以严格支付。** 同一证明覆盖整个增长区间 \(0<|k|\le X^{.065}\)，合计为 \(O(HJ^2X^{-1/100})\)，其中 \(J=E/c\)。节省来自实际 Vaughan 权下的逆元振荡。估计对原硬 \(D\) 窗和 #940 的平方上界窗都成立。 [#940 的近邻核](https://github.com/Samsen879/a303656/pull/940/files) [#914 的原指数盒](https://github.com/Samsen879/a303656/pull/914/files)

### 一个行列式只读一对频率

在 #940 的固定低模类 \(D=\rho+Cz\) 内，\(C=ct_0\)，其中 \(t_0\) 固定。对不同读素数 \(p,q\)，将 \(aq-bp\bmod pq\) 的居中代表记作 \(k\)。若 \((k,pq)=1\)，频率由
\[
a=k\bar q\bmod p,\qquad b=-k\bar p\bmod q
\]
唯一决定。所选 \(k\) 区间远小于原读素数下界，故这里每个非零 \(k\) 都满足单位条件。这个计数同时处理绕过频率圆周端点的近邻。

对固定 \(p\) 和非零 \(a\)，实际逆元根是
\[
z_p(e)=-\bar C(\rho+w\bar e)\pmod p.
\]
因此系数 \(A_\rho(a/p)\) 是 \(1/p\) 倍的带符号逆元和。固定低相位后，可把 \(e\) 分到有限个原低模类，每类读取步长为 \(c\) 的倍数的实际进程。在 #940 的内窗矩形上，每一类的伴随素数权是对原合格真素数 \(r\) 的 \(\chi_4(p)/r\) 之和，保持原乘积门。

使用精确恒等式
\[
B(e)=\log e-\sum_{\substack{d\mid e\\d\le X^{1/80}}}\Lambda(d).
\]
每个截断除子分支仍是与 \(p\) 互素步长的进程。逆元系数为 \(aw\bar C\not\equiv0\bmod p\)。完成后，零完成频率的和为 \(-1\)，其余由 Weil 的素数模 Kloosterman 界控制。区间完成和分部求和给出
\[
|A_\rho(a/p)|
\ll \frac{X^{1/80}(\log X)^C}{p}
       \left(\frac Jp+\sqrt p\right).
\tag{1}
\]
这一步保留真实 Vaughan 权和原伴随素数权。 [Weil 的原始界](https://doi.org/10.1073/pnas.34.5.204)

### 低行列式区的预算

设 \(P_-\) 和 \(P\) 分别为读素数的下、上界。将 (1) 的统一上界对 \(p\) 求和，得到
\[
\ll X^{1/80}(\log X)^C
       \left(\sqrt P+J/P_-\right).
\]
对固定 \(k\)，每对素数只有一对频率。窗核绝对值至多 \(O(H/c)\)，对实际硬窗也是如此，包括在窗内保留 \((D,w)=1\) 时。再对 \(O(c)\) 个低模类求和，得
\[
|\mathcal N_k|\ll H X^{1/40}(\log X)^C
                   \left(\sqrt P+J/P_-\right)^2.
\]
原盒中 \(P\le X^{.430}\)、\(P_-\ge X^{.425}\)、\(J\gg X^{.267}\)。所以固定 \(k\) 的上界相对 \(HJ^2\) 节省 \(X^{-.079+o(1)}\)。累加至 \(X^{.065}\) 后仍有 \(0.014\) 个指数的余量。

剩下的是 #940 近邻窗内 **\(|k|>X^{.065}\)** 的带符号核。这里没有对整个近邻核套用同一范数，也没有得到该剩项的节省。

### 原生 \(k=1\) 复验

沿用 #940 的双命中，将低模原点向左移一步。两枚素数的实际逆元根均为 \(1\)，因此 \(k=1\) 的混合相位精确为 \(\mathrm e_{pq}(-1)\)。复验的是相位和原地址，幂节省由 (1) 给出。

