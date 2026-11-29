# Finite-layer quotient sieve lower bounds from actual inert prime factors

**把可证的主阶正偏差阈值从 \((\pi/2)^2\approx2.4674\) 降到了 \(571/250=2.284\)。** 改进来自标准最优 Selberg 平方在恰有一个、两个大惯性素因子的商上的实际贡献。得到的是对真实换元积分的下界，对 \(1\le h\le2X\) 一致。区间 \(1/2<\theta<2.284\) 内的完整均值仍未确定。

### 有限层定理

令 \(D=X^\alpha,\ E=X^\beta,\ K=X/E,\ R=K^\theta\)。固定 \(\theta>0\) 及
\[
1-\beta<\alpha<\beta/2,\qquad \theta(1-\beta)<\alpha.
\]
令 \(d,e\) 分别取 \((D,2D]\)、\((E,2E]\) 内的惯性素数。固定筛下界 \(Y\)，用 \(p>Y,\ p\equiv3\bmod4\) 构造标准最优一轴 Selberg 平方 \(W_R\)。其 CRT 均值为 \(1/V_Y(R)\)，其中
\[
V_Y(R)=\sum_{\substack{v\le R\ \mathrm{平方自由}\\
                   p\mid v\Rightarrow p>Y,\ p\equiv3(4)}}
                 \prod_{p\mid v}(p-1)^{-1}.
\]
定义实际混合项和它的 CRT 主项
\[
\mathcal M_X(h)=
\sum_{d,e}\ \sum_{\substack{X<n\le2X\\d\mid n,\ e\mid n+h}}W_R(n+h),
\qquad
\mathcal C_X=\frac{X}{V_Y(R)}\sum_d\frac1d\sum_e\frac1e.
\]

设 \(\Delta_j=\{\mathbf v:v_i>0,\ \sum_i v_i<1\}\)，并令
\[
F_{j,\theta}(\mathbf v)=
\sum_{S\subseteq\{1,\dots,j\}}(-1)^{|S|}
 \sqrt{\left(1-\frac{\sum_{i\in S}v_i}{\theta}\right)_+}.
\]
对每个固定整数 \(m\ge0\)，有
\[
\boxed{\displaystyle
\liminf_{X\to\infty}\ \inf_{1\le h\le2X}
\frac{\mathcal M_X(h)}{\mathcal C_X}
\ge
\frac{2\sqrt\theta}{\pi}
\left(1+\sum_{j=1}^m\frac1{2^j j!}
\int_{\Delta_j}
\frac{F_{j,\theta}(\mathbf v)^2}
     {\sqrt{1-\sum_i v_i}\prod_i v_i}\,d\mathbf v\right).}
\tag{1}
\]

### 为什么是真实商积分

写 \(n+h=ke\)。由于 \(e>R\)，有 \(W_R(n+h)=W_R(k)\)。先保留整个 \(W_R(k)\)，固定 \(k\) 后对 \(e\equiv h\bar k\bmod d\) 用最大端点 Bombieri–Vinogradov。这里 \(k<d\)，且 \(d\mid h\) 的行实际为零。标准系数给出 \(\sum_{k\le4K} W_R(k)\ll K(\log X)^{O(1)}\)，所以对任意固定 \(A>0\)，实际混合项等于
\[
\frac12\sum_{d\nmid h}\frac1{d-1}
  \int_E^{2E}
  \frac{\displaystyle\sum_{(X+h)/t<k\le(2X+h)/t}W_R(k)}
       {\log t}\,dt
+O_A(X(\log X)^{-A}).
\tag{2}
\]
这一步保留了两个实际端点。 [Bombieri 原文](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346)

在 (2) 内保留 \(k=p_1\cdots p_j\ell\)，其中 \(p_i\) 是不同的大惯性素数，\(\ell\) 没有大于 \(Y\) 的惯性素因子。先在紧子单纯形 \(v_i=\log p_i/\log K\ge\epsilon,\ \sum v_i\le1-\epsilon\) 上计算。Selberg 的精确系数公式给出平方根权重 \(F_{j,\theta}(\mathbf v)+o(1)\)：对子集积 \(d\mid p_1\cdots p_j\)，权重的比例是 \(V_Y(R/d)/V_Y(R)\) 加 \(o(1)\)，因为所排除的有限个素因子全都趋于无穷。截断边缘用 \(V_Y(z)\ll_Y\sqrt{\log(2z)}\) 控制。

由 Landau 渐近剥离惯性平方，可得没有大惯性素因子的 \(\ell\) 的计数常数 \(c_Y\)。在 (2) 的每个实际区间内，固定这些 \(p_i\) 后，其贡献为
\[
(1+o(1))\frac{c_Y X}
 {t\,p_1\cdots p_j\sqrt{\log K}\sqrt{1-\sum_i v_i}}.
\]
误差对 \(t,h\) 和紧子单纯形一致，因为剥离后的区间长度仍有固定幂尺度。素数 AP 调和和给出每轴 \(dv_i/(2v_i)\)，无序素因子再除以 \(j!\)。随后令 \(\epsilon\downarrow0\)，利用各层非负，得到 (1)。这里使用 \(V_Y(R)\sim 2\sqrt{\log R}/(\pi c_Y)\)，它由互补 Euler 乘积和非负 Tauberian 定理给出。 [Landau 渐近](https://arxiv.org/pdf/2111.12662) · [Tauberian 公式，Lemma 2](https://emis.de/ft/23138)

### 阈值的精确证书

对 \(\theta>1\)，第一层积分带上 \(1/2\) 后，恰为
\[
I_1(\theta)=\sum_{j=2}^{\infty}\frac{\theta^{-j}}{j(2j-1)}.
\]
这是把 \((1-\sqrt{1-z})^2\) 展成正项级数后逐项做 Beta 积分得到的。第二层中，凹性差的绝对值至少为 \(v_1v_2/(4\theta^2)\)，因此带上 \(1/8\) 后的第二层积分至少为 \(1/(840\theta^4)\)。于是 (1) 的右端至少为
\[
\frac{2\sqrt\theta}{\pi}
\left(1+\sum_{j=2}^{8}\frac{\theta^{-j}}{j(2j-1)}
        +\frac1{840\theta^4}\right).
\tag{3}
\]
在 \(\theta=571/250\)，用 \(\pi<355/113\) 作纯有理比较，(3) 严格大于 \(1.00003\)。这个有限下界在 \(\theta\ge2\) 递增，逐项求导即可核对。比如取 \((\alpha,\beta)=(3/10,9/10)\)，新阈值对应 \(R=X^{571/2500}\)，且 \(R<d<e\) 有固定幂余量。

### 标准库复验

脚本核对有理阈值，并用两个原生移位 \(6=3^2-3\)、\(42=7^2-7\) 逐项比较 CRT 与真实商计数。有限核验也检查了最优系数的等价公式
\[
\sum_{d\mid k}\lambda_d
=\frac1{V_Y(R)}
 \sum_{\ell\le R}w(\ell)\prod_{p\mid(\ell,k)}(1-p),
\]
其中 \(\ell\) 仅取筛支撑内的平方自由数，\(w(\ell)=\prod_{p\mid\ell}(p-1)^{-1}\)。这为商均值提供了一个无需展开平方的精确复验入口。


Run `python3 -B verify.py`. The proof retains nonnegative layers of the **actual** switched sum; no bound on ignored layers, no lower threshold claim, and no improvement of the full two-square constant is inferred. For the threshold derivative, after removing the positive factor \(1/(2\sqrt{\theta})\), the derivative of \(\sqrt{\theta}\) times the stated parenthesis is \(1-\sum_{j=2}^8 1/(j\theta^j)-1/(120\theta^4)\), positive at 2 and thereafter. For the first layer, the coefficient of \(z^j\) in the necessary squared bracket is \(-2(-1)^j\binom{1/2}{j}\) for \(j\ge2\); multiplying by \(\frac12 B(j,1/2)\) gives \(1/[j(2j-1)]\). For the second layer the mixed finite difference is integrated against the magnitude of the second derivative of \(\sqrt{1-t/\theta}\), at least \(1/(4\theta^2)\); the relevant simplex beta integral is \(16/105\), producing \(1/(840\theta^4)\) after the \(1/8\) layer normalization.
