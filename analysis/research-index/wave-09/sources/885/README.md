**把两个大惯性素数之外的小商限制为 \(X^{o(1)}\)，只能捕获 \(o(1)\) 的真实校正。** 这一点即使在固定多项式阈值 \(Y=X^{9/20-\varepsilon}\) 上也成立。证明同时保留两条原素数带、两个真实两平方商和 \(g=1\)，并给出校正在高轴素数带上的局部上界。 [#553 的原窗口与归一化](https://github.com/Samsen879/a303656/pull/553/files)

### 真实校正的局部上界

令 \(L=\log X\)，\(Y=X^{9/20}e^{-w}\)，其中 \(0\le w\le L/30\)。保持原定向块积、空掩码和真实窗口。写低轴假阳性商为 \(k=a\ell r\)，其中 \(\ell<r\) 是两个不同的 \(3\bmod4\) 大素数，\(\ell,r>Y\)，且 \(b(a)=1\)。这是上一轮模 \(4\) 校正中的唯一分解。

令 \(\Delta_X(A,J)\) 为这项**实际扣除量**中 \(a\le A\)、\(\log p/L\in J\) 的部分，\(J\subseteq(2/3,7/10]\) 可随 \(X\) 变动。沿用原归一化，有一致估计
\[
\boxed{\displaystyle
0\le\Delta_X(A,J)\ll
 \left(\frac{1+w}{L}\right)^2
 \sqrt{\frac{1+\log\min(A,e^{2w})}{L}}\,
 \left(|J|+\frac1L\right)
 + L X^{-1/10}.}
\]
所以在整个所报阈值范围内，任何固定数量的 \(a\)、任何 \(a\le X^{o(1)}\) 的截断，以及任一宽度 \(o(1)\) 的高轴对数子带，都无法承担非零归一化主项。这是对真实校正的删项界。若完整校正有正主量，必须在这些部分之外寻找。

### 双素数换序

写高轴商为 \(m\)，令 \(Z=qa\ell\)，仍记 \(h=(t-s)/4\)。原方程是
\[
mp+h=Zr.
\]
因为 \(m\ll X^{1/3}<\ell,r\)，完整商互素条件在这里精确等价于 \(\gcd(m,a)=1\)。可以去掉 \(q\mid h\) 的项，它们有原余量共同因子 \(q>X^{1/10}\)，实际窗口的倍数预算是 \(O(LX^{-1/10})\)。其余命中有 \(q\nmid m\)，故 \((m,Z)=1\)。于是
\[
r=r_0+mj,\qquad p=p_0+Zj,\qquad mp_0-Zr_0=-h
\]
是唯一的整数参数化。\(r\) 同时满足 \(r>Y\)、\(r>\ell\)、原 \(p\) 子带，以及
\[
\frac{X-s}{4Z}<r\le\frac{2X-s}{4Z}.
\]
这些交集保留原窗口两端。

对固定 \(q,a,\ell,m,t,s\)，直接在这个 \(j\) 区间筛 **\(p,r\) 同时为素数**。好素数 \(\nu\nmid mZh\) 有两个不同禁根；删除坏行付 \(D(a)D(m)D(h)\)，其中 \(D(v)=\prod_{\nu\mid v}(1+c/\nu)\)，而 \(q,\ell\) 的两个因子可吸收。名义长度 \(X/(Zm)\gg Y/m\gg X^{1/12}\)，取 Selberg 尺度 \(X^{1/30}\)，实际区间即使被裁得很短，长度加筛余项仍由该名义长度控制。维数二的筛给
\[
\# j\ll \frac{X}{ZmL^2}D(a)D(m)D(h).
\]
这里外层仍保留 **\(b(a)b(m)\)**，两轴素性也已进入筛。 [Nowak，实际进程上的 Selberg 不等式](https://arxiv.org/pdf/math/0410010)

乘回原归一化后，\(q,\ell\) 的倒数和各为 \(O((1+w)/L)\)。小商给
\(\sum_{a\le A'} b(a)D(a)/a\ll\sqrt{1+\log A'}\)，其中 \(A'=\min(A,e^{2w})\)。高轴商位于
\[
\frac{X-t}{4X^{\sup J}}<m\le\frac{2X-t}{4X^{\inf J}},
\]
从而其布尔加权倒数和为 \(O((1+|J|L)/\sqrt L)\)。这里可将 \(D(m)\) 作平方自由展开，对惯性除子 \(d\mid m\) 强制 \(d^2\mid m\)，再应用 Landau 上界与收敛的除子尾。\(D(h)\) 的标签平均也有界，#553 的阶数分组同样适用于全素数支持的 \(c^{\omega(d)}/d\)。这给出所报乘积界。 [#553 的共享标签差平均](https://github.com/Samsen879/a303656/pull/553/files)

### 余下的解析门

这一步还不能将剩余配对换成独立素数密度。单独移动 \(r\) 要读模 \(m\gg X^{3/10}\)，而 \(r\le X^{29/60}\)；单独移动 \(p\) 要读模 \(Z\gg X^{31/60}\)，而 \(p\le X^{7/10}\)。两种模数都超过对应素数变量的平方根。因此，逐纤维的经典半级分布不能评估剩余主项，需要对多个 \(m,Z\) 的联合素数对求和。

原生命中也可核对这一换序：用 \(X=10^9,\ t=1594448,\ s=32\)，取 \(q=13,\ a=1,\ \ell=5659,\ m=281\)。得到 \(Z=73567,\ h=398604\)，两条实际直线为 \(r=28+281j,\ p=5912+73567j\)。在 \(j=23\) 时得到 \(r=6491,\ p=1697953,\ n=1910093620\)，且 \(m=5^2+16^2\)、\(a=1\)、\(g=1\)。这确认 \(a=1\) 层确有真校正项，而上界证明它们的总归一化质量趋于零。

本轮没有完成多项式深度有限门的全体平均，也没有判定剩余校正或中心化短线余项的主阶。

Run `python -I -S check.py` for the exact native line and actual target. For the (D(m)) harmonic estimate with all prime support, the squarefree expansion extracts one factor of each split prime and a square for each inert prime, preserving the Boolean norm condition; the extra Euler sums then converge. Large extracted factors can be cut at a small fixed power of X with a decaying divisor tail. No value of the full correction's principal coefficient is inferred.
