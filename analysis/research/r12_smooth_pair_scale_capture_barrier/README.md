# An arithmetic smooth-number barrier on the double-indicator scale

**真实整数上有两个达到 \(X/\log X\) 尺度的障碍。** 写 \(L=\log X,\ \ell=\log L\)。

- 若每次换元的动态素数都至少为 \(X^{C\log\ell/\ell}\)，其中 \(C>2\) 固定，那么无论允许冻结多少枚素因子，遗漏的真实第二轴点都远多于 \(X/\log X\)。
- 即使没有动态素数门槛，若每次至多使用 \(c\ell/\log\ell\) 枚素因子，且仍要求 \(X/P<d<\sqrt e\)，其中 \(c<1/2\) 固定，也会遗漏远多于 \(X/\log X\) 的点。这里 \(P\) 是所选素因子之积，\(e\) 是其中的动态素数。

两条结论均对整数 \(1\le h\le2X\) 一致。证明直接数真实整数，允许所用因子数随 \(X\) 增长。

## 增长因子数的真实整数下界

记 \(b\) 为两平方布尔指示，\(P^+(u)\) 为最大素因子。固定 \(0<\delta<1/8\)。对充分大的 \(X\)、所有整数 \(2\le r\le\ell\) 和 \(1\le h\le2X\)，有
\[
\boxed{\displaystyle
 \#\{X<n\le2X:\ b(n+h)=1,\ P^+(n+h)\le X^{(1+\delta)/r}\}
 \ \ge\ \frac{c_{\rm LR}}4\,\frac{X}{\sqrt L}
             \frac{(\delta/4)^r}{r!\sqrt r}.}
\tag{1}
\]
其中 \(c_{\rm LR}\) 为 Landau–Ramanujan 常数，充分大阈值可依赖 \(\delta\)。

**选择真实素数元组。** 在对数指数上取中心 \(v=1/r-3/(16r^2)\)、宽度 \(\delta/r\) 的区间。其下端至少为 \(3/(4r)\)，上端小于 \((1+\delta)/r\)。将每个坐标区间均分为 \(m=\lceil64\delta r\rceil\) 格，单格宽度 \(\Delta=\delta/(rm)\)。保留所有与中央薄层
\[
 \left|\sum_i a_i-rv\right|\le 1/(32r)
\]
相交的 \(r\) 维格。由于 \(r\Delta\le1/(64r)\)，每个保留格内都有
\[
 1-\frac1{4r}<\sum_i a_i<1-\frac1{8r}.
\tag{2}
\]
中央薄层体积至少为整个立方体的 \(1/(2r)\)。理由是独立均匀坐标的和有对称单峰密度，所以中央区间的质量至少为其长度在总支撑长度中的比例。这里两个长度分别为 \(1/(16r)\) 和 \(\delta\)，比例超过 \(1/(2r)\)；若中央区间覆盖支撑，质量就是 \(1\)。

在每个坐标格 \((a,a+\Delta]\) 内，固定模 \(4\) 的素数定理经分部求和给出
\[
 \sum_{\substack{X^a<p\le X^{a+\Delta}\\p\equiv1(4)}}\frac1p
 =\frac12\log\frac{a+\Delta}{a}+O(r/L)
 \ge \frac{r\Delta}{4}.
\]
该估计统一成立，因为 \(\Delta\asymp_\delta r^{-2}\) 且 \(r\le\ell\)。因此保留格中的有序素数元组倒数积和至少为 \((\delta/4)^r/(2r)\)。重复素数元组的总权重为 \(O(r^2D_\delta^r X^{-3/(4r)})\)，由任意一对重复位置及 \(\sum p^{-2}\le X^{-3/(4r)}\sum p^{-1}\) 得到。这比下界小，统一于 \(r\le\ell\)。去掉重复再除以 \(r!\)，得到无序元组倒数积和至少为 \((\delta/4)^r/(4r\,r!)\)。 [Williams，等差数列 Mertens 定理](https://doi.org/10.1016/0022-314X(74)90032-8)

**接回实际整数。** 对每个乘积 \(P\)，余商使用两个真实端点
\[
 \frac{X+h}{P}<k\le\frac{2X+h}{P}.
\]
由 (2)，\(\log(X/P)\in[L/(8r),L/(4r)]\)，所以 Landau 渐近一致给出至少 \(c_{\rm LR}X\sqrt r/(P\sqrt L)\) 个真 \(b(k)=1\) 的余商。所选素数均为 \(1\bmod4\)，故 \(b(Pk)=b(k)\)。又有 \(k\le4X^{1/(4r)}<X^{3/(4r)}\)，所以所选 \(r\) 枚素数恰为 \(Pk\) 最大的 \(r\) 枚，且余商没有越过光滑门槛。于是不同无序元组产生的整数互不重叠。求和即得 (1)。 [两平方判据与 Landau 渐近](https://arxiv.org/abs/2111.12662)

## 对换元预算的后果

**动态素数门槛。** 固定 \(C>2\)，取 \(r=\lfloor(1+\delta)\ell/(C\log\ell)\rfloor+1\)。由 (1) 得到的整数，其全部素因子都严格小于 \(X^{C\log\ell/\ell}\)，所以在该门槛下必然遗漏。因为 \(r\log r=((1+\delta)/C+o(1))\ell\)，对任意固定 \(\nu>0\)，选择足够小的 \(\delta\) 后可得
\[
 \text{遗漏数}\ \ge\ X L^{-1/2-1/C-\nu}
 \quad\text{对充分大的 }X.
\]
取 \(\nu<1/2-1/C\)，此数与 \(X/L\) 的比值趋于无穷。这个结论允许动态素数为任意类型的素因子。

例如，若每行预算为
\[
 dR_{\rm sv}^{\,2}M^2\le e^{1/2}X^{-\eta},
 \qquad d\ge X^a,\quad R_{\rm sv}\ge X^\gamma,\quad M\ge X^m,
\]
则所有动态素数被迫满足 \(e\ge X^{2(a+2\gamma+2m+\eta)}\)。若右侧指数在所有行上都有统一下界 \((2+\epsilon)\log\ell/\ell\)，便不能将遗漏压到 \(O(X/\log X)\)。具体地，固定正幂的 Selberg 支撑就足以导致这一障碍。

**因子数上限。** 固定 \(c<1/2\)，选小 \(\delta\) 和常数 \(A\) 使 \((1+\delta)c<A<1/2\)，再令 \(r\sim A\ell/\log\ell\)。对 (1) 中的整数，任何至多 \(c\ell/\log\ell\) 枚素因子的选择，即便允许重数，都有
\[
 P\sqrt e\le
 X^{(1+\delta)(c\ell/\log\ell+1/2)/r}<X .
\]
所以 \(X/P<d<\sqrt e\) 无解。遗漏下界为 \(X L^{-1/2-A-o(1)}\)，同样远大于 \(X/L\)。

## Gamma–Poisson 仅给出模型尺度

对强度 \(\frac12e^{-z}dz/z\) 的 Poisson 跳跃，令 \(Y_1=J_{\max}/T\)，其中 \(T\) 为跳跃总和。模型有精确的对数级结论
\[
 \log\Pr(Y_1\le u)\sim -u^{-1}\log(1/u)
 \qquad(u\downarrow0).
\]
下界可要求 \([1,1+\rho]\) 内恰有 \(\lceil(1+\rho)/u\rceil\) 枚跳跃，且其上无跳跃，再令固定 \(\rho\downarrow0\)。上界用 \(T\) 与归一化跳跃的独立性。这个独立性可直接由对 \(e^{-vT}\) 倾斜得到：倾斜只把强度变为 \(\frac12e^{-(1+v)z}dz/z\)，即统一缩放跳跃。于是可加上 \(1\le T\le1+\rho\)，只损失固定概率因子。置 \(B=(1+\rho)u\)，事件要求不超过 \(B\) 的跳跃之和至少为 \(1\)。对其用指数 Markov，取指数参数 \(\lambda/B\)、\(\lambda=\log(1/B)\)，得到
\[
 \log\Pr(T_{\le B}\ge1)\le -B^{-1}\log(1/B)+O(B^{-1}).
\]
再令 \(\rho\downarrow0\) 即得模型上界。

所以在 \(u=C\log\ell/\ell\) 时，模型遗漏概率是 \(L^{-1/C+o(1)}\)。真实整数中，(1) 独立给出了同一对数尺度的**下界**。它没有给出真实整数的匹配上界，也没有解决临界 \(C=2\) 或门槛更低时能否做到 \(o(X/\log X)\)。


Run `python replay.py` for exact grid slack and native true-indicator controls. The stated lower bounds count missed second-axis points; they do not say how many are also first-axis two-square points.
