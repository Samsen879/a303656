# Factorization-free +13 coordinates and two proved moving charts for Pell-29

This uses the two protected eight-positive Pell-29 progressions in [#766](https://github.com/Samsen879/a303656/pull/766) and [#770](https://github.com/Samsen879/a303656/pull/770). The literal m=1 control is outside the protected phases and also fails +36; it is not a new protected positive. For offsets 0≤e≤44 the fixed-curve theorem requires a single fixed geometrically integral source curve over Q, a nonconstant rational map to Pell-29, and a function-field two-square identity. It gives finiteness, not pointwise nonexistence. The two specific moving charts exclude actual Pell indices past their explicit cutoffs. The attached replays independently checked both 47-gate panels, e=73, the full local obstruction panel, all 32 seed directions, both cutoff charts, and the corrected extractor on 256 ordered seed pairs.

Run `python -I -S a303656_c1_pell29_single13_corrected.py` and `python -I -S a303656_c1_pell29_moving13_replay.py` with both files beside each other. The corrected extractor tries both Gaussian orientations 2+i and 2−i.

**两条受保护的 Pell-29 进程仍各有八个已证正项。** 本轮得到了 \(+13\) 的无分解坐标恢复判据，同时排除了由真实 \(m=1\) 点生成的全部 32 条单偏移曲线。更一般地，任何固定的一维代数覆盖，如果要求第九偏移在函数域中恒为两平方范数，都只能命中这两条进程的有限多个整数点。这个有限性没有给出逐点排除。

### 单独处理 \(+13\)

记 \(Y+W\sqrt{29}=(9801+1820\sqrt{29})^m\)，\(t=40500W^4+1620W^2\)。令
\[
F=450W^2+5,\qquad G=F+8.
\]
则 \(t+13=(F/5)G\)，且 \(\gcd(F/5,G)=1\)，因为 \(G-5(F/5)=8\)，两因子均为奇数。乘除因子 \(5\) 不改变惰性素数的赋值。因此 \(t+13\) 是整数两平方和，当且仅当 \(F,G\) 都是整数两平方和。

**精确判据**是存在整数 \(K>0,V\) 使
\[
V^2=1800KW^2-K^2+36K-64.
\]
从两套高斯坐标 \(f,g\) 出发，取 \(\gamma=f-g\)、\(K=N(\gamma)\)、\(V=2\operatorname{Im}(f\bar\gamma)\) 即得。反过来，\(V^2\equiv-64\pmod K\)。在 \(K\) 的奇部上，\(V/8\) 是 \(-1\) 的平方根。它与奇部做一次高斯 gcd，再乘上相应的 \(1+i\) 幂，即得 \(N(\gamma)=K\)。然后
\[
\frac{\gamma(K-8+iV)}{2K},\qquad
\frac{\gamma(-K-8+iV)}{2K}
\]
分别具有范数 \(F,G\)。

这一步可以直接恢复整数坐标。对任一所得分数 \(z/d\)，先约去 \(z\) 两坐标与 \(d\) 的公因子。此时 \(d\) 只能含奇分裂素数，且每个分母素数只以一个高斯方向整除 \(z\)。令 \(a=\gcd_{\mathbb Z[i]}(z,d)\)，便有 \(N(a)=d\)、\(a^2\mid z\)。于是 \(z/a^2\) 是同范数的整数高斯坐标。最后将两套整数坐标相乘并除以 \(2+i\) 或 \(2-i\) 中整除乘积的那个。**恢复只用高斯欧几里得算法，无须分解 \(F,G,K\)。** 找到 \(K,V\) 仍是待解步骤。

固定有理 \(K>0\) 后，该方程在原 Pell 圆锥曲线上的拉回恰为亏格一。常数项 \(C_K=-K^2+36K-64\) 不为零，且 \(C_K-1800K/29<0\)，故两个简单零点均避开 \(W\) 映射的分歧值，拉回共有四个简单分歧点。

真实对照 \(m=1\) 给出
\[
K=429399056,\quad V=1541373104,\qquad
t+13=251872962^2+617191837^2.
\]
但同一个 \(t\) 也有 \(t+36=430672944^2+508808970^2\)，违反负门。由这个点的 \(F,G\) 的全部整数表示得到恰好 32 个不同的 \(K\)。把每个 \(K\) 放回原来的两条进程，旧进程在模 \(11,19,23\) 下的幸存数为 \(32\to21\to11\to0\)，新进程在模 \(11,19,23,29,31,37\) 下为 \(32\to21\to11\to5\to2\to1\to0\)。这是对该种子全部整数方向的穷尽排除。

### 固定代数曲线的限制

设 \(C'\) 是固定的光滑几何整曲线，非恒定地映到 Pell-29 圆锥曲线，并且 \(t+e\) 在 \(\mathbb Q(C')\) 中是两平方和。若 \(C'\) 有无限多个有理点映到任一受保护进程，则 \(W\) 在这些点上是整数。把 \(W\) 的极点去掉后，\(W\) 给出到仿射直线的有限映射。将坐标环生成元的首一整关系一次性清除分母，即得同一个有限 \(S\) 下的 \(S\)-整数点。Siegel 定理迫使 \(C'\) 亏格为零，且 \(W\) 至多有两个几何极点。 [Siegel 原文及英译](https://link.springer.com/book/10.1007/978-88-7642-520-2)

原 Pell 曲线有两个无穷远点，所以两点上方各只能有一个点。取任一受保护的有理提升为归一化基点后，映射必为范数一环面上的 \(X=c\,u^d\)，其中 \(c=(9801+1820\sqrt{29})^m\) 来自受保护进程。对已有有限面板中的每个坏偏移，存在一个 \(p\equiv3\bmod4\) 和局部环面点 \(a\)，使 \(v_p(t(a)+e)=1\)，且 \(a,c\) 的模 \(p\) 约化均为奇阶。于是 \(a/c\) 可先在 \(\mathbb Q_p\) 中开掉 \(d\) 的二次幂部分，再在某个奇次扩张中开掉剩余奇次部分。后一步成立是因为该根的有限 étale 纤维有奇数次数。奇次扩张保留惰性及奇赋值，与两平方恒等式矛盾。例如 \(+13\) 使用 \(p=7\)，\(t(a)+13\equiv7\bmod49\)。在这样的局部点，两平方的两个坐标也不能有极点，因为最低阶项若相消就会产生 \(\sqrt{-1}\)。

同一块面板在**两条**进程上均只留下 \(0,5,9,16,17,18,26,29\)。因此任何固定的统一第九项曲线都只能有有限多个受保护的整数命中。逐点变化的 \(K\)、单个整数例外，以及另选 Pell 模型，仍在此结论范围之外。


 The finiteness conclusion applies to a fixed geometrically integral curve over \(\mathbb Q\), with a nonconstant \(\mathbb Q\)-rational map to the Pell-29 conic and a two-square identity in the curve’s \(\mathbb Q\)-function field. The offset must be one of the offsets excluded by the replayed panel in \(0\le e\le44\), and the rational lifts must map to actual points of either protected progression. Smoothness and projectivity can be obtained by passing to a smooth projective model and discarding finitely many points. No separate assumption about denominators on the source is needed. After removing the poles of \(W\), its coordinate ring is finite over \(\mathbb Q[W]\). Clearing the coefficients of finitely many monic integral relations gives one fixed set of allowed denominator primes for every lift with \(W\in\mathbb Z\).

Siegel’s theorem then reduces any infinite set of lifts to a genus-zero curve with two poles, one over each Pell pole. The resulting map is \(X=c\,u^d\) in norm-one torus coordinates, with \(c\) chosen from a protected image. For a panel witness, the local ratio \(a/c\) lies in the odd-order reduction subgroup. The two-power part of \(d\) can be inverted there and in the pro-\(p\) kernel. The remaining odd-degree root fiber has a point over an odd-degree extension of \(\mathbb Q_p\), preserving the odd valuation and the nonsquareness of \(-1\). This contradicts the function-field identity. The conclusion is finite intersection for each fixed curve. Isolated protected witnesses and independently chosen pointwise representations remain open.

### 

## Two moving-chart bounds



Take \(K=aW^2+b\), with \(0<a<1800\). The \(+13\) certificate requires
\[
V^2=\alpha W^4+\beta W^2+\gamma,\qquad
\alpha=a(1800-a),\quad \beta=(1800-2a)b+36a,\quad
\gamma=-b^2+36b-64 .
\]
Two slope classes admit effective bounds on the **actual integers** \(W\).

- **\(\alpha=s^2\) with \(s>0\) rational.** Set \(U=sW^2+\beta/(2s)\). Then \(V^2=U^2-H\), where
  \[
  4\alpha H=(1800b-36a)^2+256\alpha>0.
  \]
  If \(L\) clears the denominators of \(s,\beta/(2s)\), then \(U>LH\) gives \(0<U-|V|\le H/U<1/L\), impossible on the denominator-\(L\) lattice.
- **\(\alpha=29s^2\) with \(s>0\) rational.** On the actual Pell orbit, \(Y^2=1+29W^2\). Take \(V\ge0\), let \(L\) clear the denominators of \(a,b,s\), and put \(j=L(V-sWY)\), \(E=\beta-s^2\). Then
  \[
  |j|\le J=\left\lceil L(|E|+|\gamma|)/s\right\rceil,\qquad
  \left|L^2E-2Ls\sqrt{29}\,j\right|
  \le \frac{L^2|\gamma|+J^2+2LsJ}{W^2}.
  \]
  The expression on the left is nonzero. Vanishing would force \(E=j=0\), hence \(\gamma=0\), which has no rational \(b\). Its algebraic norm is a nonzero integer, so its absolute value is at least \(1/(L^2|E|+12LsJ)\). This gives an explicit upper bound on \(W^2\).

These estimates also constrain a changing intercept \(b\). With bounded denominators for \(a,b\), the square-slope class requires \(1+|b|\gg W\). The \(29\)-times-square class requires \(1+|b|\gg W^{2/3}\). For the latter bound, when \(|b|\le W\), retain \(|\gamma|/W^2\) in the bound for \(j\) and use \(|\gamma|/W^2\le101\). This gives \(J=O(1+|b|)\) and \(W^2=O((1+|b|)^3)\).


For the seed (K,V)=(429399056,1541373104), the verified last possible m is 2 for (a,b)=(900,−2551760944) and 5 for (60,230655056). Neither intersects the protected progressions. Other slopes and moving intercepts remain open.
