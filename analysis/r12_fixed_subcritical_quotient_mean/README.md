# Complete actual quotient mean for fixed 1/2 < theta < 1

**固定 \(1/2<\theta<1\) 的完整商均值已闭合，包括 \(s_k>R\) 的重平方自由核区。** 新的关键是用实频表示精确 Selberg 振幅。高频部分在双频素数平均中获得非对角节省；硬截止近似误差则由“两个近截止除子必须有大公因子”控制。两项都在实际整数上估计。

### 定理

固定 \(Y\)，令 \(\mathcal P=\{p>Y:p\equiv3\bmod4\}\)。设 \(W_R(k)=A_R(k)^2\) 为标准最优一轴 Selberg 平方，\(s_k=\prod_{p\mid k,\ p\in\mathcal P}p\)，取 \(R=K^\theta\)。记 \(c_Y\) 为无 \(\mathcal P\) 素因子整数的 Landau 型计数常数。定义
\[
F_{j,\theta}(\mathbf v)=
 \sum_{S\subseteq\{1,\ldots,j\}}(-1)^{|S|}
 \sqrt{\left(1-\frac{\sum_{i\in S}v_i}{\theta}\right)_+},
\quad
I_j(\theta;\mathcal B)=
 \frac1{2^j j!}\int_{\mathcal B}
 \frac{F_{j,\theta}(\mathbf v)^2}{\sqrt{1-\sum_i v_i}\prod_i v_i}\,d\mathbf v .
\]
写 \(\Delta_j=\{v_i>0,\ \sum_i v_i<1\}\)。一致于 \(1/2\le a\le b\le4\)，有
\[
\begin{aligned}
\sum_{aK<k\le bK}W_R(k)
 &=(b-a)\frac{c_YK}{\sqrt{\log K}}
       \left(1+\sum_{j\ge1}I_j(\theta;\Delta_j)\right)
   +o(K/\sqrt{\log K}),\\
\sum_{\substack{aK<k\le bK\\s_k>R}}W_R(k)
 &=(b-a)\frac{c_YK}{\sqrt{\log K}}
       \sum_{j\ge1}I_j(\theta;\Delta_j\cap\{\textstyle\sum v_i>\theta\})
   +o(K/\sqrt{\log K}).
\end{aligned}
\tag{1}
\]
级数收敛，误差可对 \(\theta\) 在 \((1/2,1)\) 的固定紧子区间上一致。重核区的一素因子层已有精确贡献
\[
I_1(\theta;\,v>\theta)=\operatorname{arctanh}\sqrt{1-\theta}.
\]
例如 \(\theta=3/4\) 时，该层在 (1) 的归一化下贡献 \(\tfrac12\log3\)。二素因子层中两个素因子各自低于 \(R\)、乘积超过 \(R\) 的区域，也由同一积分精确计入。

### 证明的两个上界

**硬截止误差。** 令 \(U(z)=V_Y(e^z)\)，在 \(z<0\) 时取零。对 \(nw(n)\) 应用任意固定阶 Selberg–Delange，再分部求和，得到 \(U\) 的正端半整数幂展开。展开中的常数为零：其 Laplace–Stieltjes 变换在 \(s\downarrow0\) 时是 \(c s^{-1/2}+O(s^{1/2})\)，常数项若存在会直接出现在这里。这一变换展开来自惯性素数 Euler 乘积。 [Granville–Koukoulopoulos，Theorem 1](https://doi.org/10.1007/s11139-018-0119-3)

取 Fourier 变换在零附近等于一的实偶 Schwartz 核，且其变换紧支撑于 \([-\eta,\eta]\)。用 \(\sqrt{z_+}\) 与该核卷积后所得函数及其若干导数，匹配上述展开，记近似为 \(G\)。所有非零阶矩消失，故可使
\[
|U(z)-G(z)|\ll_N (1+|z|)^{-N}.
\]
把 \(G\) 代入最优系数的精确式
\[
 V_Y(R)A_R(k)=\sum_m c_k(m)\sum_{d\mid s_k}\mu(d)
                   U\!\left(\log\frac R{md}\right),
\qquad c_k(p^a)=(-1/(p-1))^a\quad(p\mid s_k),
\]
所得振幅记为 \(A_G\)。则
\[
\sum_{k\le4K}|A_R(k)-A_G(k)|^2
 \ll \frac{K\log\log(4K)}{(\log(4K))^{3/2}}.
\tag{2}
\]

式 (2) 的平方和可直接验证如下。大 \(m>K^\delta\) 用 \(c_k\) 的小正幂矩，得到幂节省。对小 \(m\)，用 \(\sum_m|c(m)|m^{-\sigma}<\infty\) 作加权 Cauchy–Schwarz，再展开旧除子对 \(ga,gb\)。设 \(L=\log(4K)\)、\(Z=\log(R/m)\)。两个有效误差核分别集中在 \(\log(ga),\log(gb)\approx Z\)。由于 \(gab\le4K\) 且 \(2Z-L\gg L\)，只要两核距离中心均小于足够小的固定倍数 \(L\)，便有 \(\log g\gg L\)。选择 \(\delta\) 足够小，剥去 \(g\) 中指定的 \(\operatorname{rad}(m)\) 因子后仍成立。

因此，先对 \(g\) 的单位对数箱求和，得到
\[
 O(L^{-1/2})(1+|\log a-\log b|)^{-N}
\]
的核界。对 \(a,b\) 的调和箱再用 Cauchy–Schwarz，每轴的箱质量平方和为 \(O(\log(2L))\)，因为惯性支撑整数的计数上界为 \(O(x/\sqrt{\log(2x)})\)。若任一误差核远离中心，则直接使用 \(O(L^{-N})\)。把 \(\operatorname{rad}(m)\) 的素因子按落入 \(a,b,g\) 或外部分类，所得倍数计数因子为 \(4^{\omega(m)}/\operatorname{rad}(m)\)，乘 \(|c(m)|m^\sigma\) 后可求和。最后除以 \(V_Y(R)^2\asymp L\)，即得 (2)。这正是固定 \(\theta>1/2\) 所提供的余量。

**高频平方尾。** 当 \(s_k>1\) 时，有限差分消去常数，使平滑振幅具有形式
\[
 V_Y(R)A_G(k)=\int_{|t|\le\eta}
 b(t)|t|^{-3/2}e^{it\log R}
 \prod_{p\mid s_k}\frac{1-p^{-it}}{1+p^{-it}/(p-1)}\,dt,
\tag{3}
\]
其中 \(b\) 有界。现在 \(R\) 只通过单位模相位进入。令 \(A(x)=|1-e^{ix}|\)。对 \(0<s\le t\le\eta\)，有
\[
\frac12\int_1^L A(tx)A(sx)\frac{dx}{x}
\le \log(1+sL)
 -\frac1{16}\log\!\left(1+L\min(s,|t-s|)\right)+O(1).
\tag{4}
\]
在 \(x<1/s\) 的部分用 \(A(sx)\le sx\)。其余部分用
\(AB=(A^2+B^2-(A-B)^2)/2\) 以及
\((A(tx)-A(sx))^2\ge(\cos(tx)-\cos(sx))^2/4\)。在
\(x\ge\max(1/s,1/|t-s|)\) 展开余弦差平方，常数项积分给出对数，其余振荡积分一致有界。

模 \(4\) 素数定理将素数调和和换成 (4)，误差一致为 \(O(1)\)，因为两个实频有界，根因子是 Lipschitz 函数。将 (3) 平方，对 \(k\) 先用非负乘法平均上界。每个素数幂的因子有绝对上界，故可按 \(\log k=\sum_{p^a\parallel k}a\log p\) 展开后用 Chebyshev 界，得到所需 Euler 乘积上界。由 (4)，截取 \(|t|\ge T/L\) 的部分满足
\[
\frac{\sqrt L}{K}\sum_{k\le4K}|A_{G,\ge T/L}(k)|^2
 \ll \int_T^\infty\int_T^\infty
 \frac{1+\min(u,v)}
 {(uv)^{3/2}(1+\min(u,v,|u-v|))^{1/16}}\,du\,dv
 \ll T^{-1/16}.
\tag{5}
\]
最后一步在 \(u\ge v\) 时分成 \(u\ge2v\) 与 \(v\le u\le2v\)。因此非对角节省使平方尾可积。 [模 \(4\) 素数分布的解析输入](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346)

固定 \(T\) 后，低频部分逐点由 \(C_T\min_{p\mid s_k}(\log p/L)\) 控制：其余根因子各至多为一，除去至多 \(O(T)\) 个大对数素因子。带 \(z^{\omega(s_k)}\)、\(1<z<2\) 的非负乘法平均，再对最小素因子阈值积分，控制高层数和小对数素因子。去掉小素因子后，重次层有固定幂节省。固定层中，\(\sum v_i\) 接近 \(1\) 的部分由剩余无大惯性素因子整数的平方根计数界控制，归一化质量为 \(O_{j,\epsilon}(\sqrt\delta)\)，其中 \(\delta\) 为边界带宽。在剩余紧单纯形上，实际整数分层给出 \(F_{j,\theta}\) 和 (1) 的积分。对重核条件再去掉 \(\sum v_i=\theta\) 附近的薄带即可。阶次是先取 \(T\) 大，再取有限层和小素因子截断，最后取 \(K\to\infty\)。 [无大惯性素因子计数所用的 Landau 渐近](https://arxiv.org/pdf/2111.12662)

### 实际换元与精确对照

取 \(D=X^\alpha,E=X^\beta,K=X/E\)，满足 \(1-\beta<\alpha<\beta/2\) 与 \(\theta(1-\beta)<\alpha\)。按 \(n+h=ke\) 换元后，实际 AP 积分仍使用
\[
(X+h)/t<k\le(2X+h)/t.
\]
这些端点在 \([K/2,4K]\) 内，故 (1) 直接适用，对 \(1\le h\le2X\) 一致。全混合项除以 CRT 主项的极限为 \((2\sqrt\theta/\pi)(1+\sum_j I_j)\)；若只取重核，则去掉常数 \(1\) 并限积分到 \(\sum v_i>\theta\)。

下面的标准库复验取 \(\theta=3/4\)、\(K=16,\ R=8\)。它用 \(h=6,42\) 的原生移位，逐层比较实际 \(ke-h\) 枚举和 CRT。最后三列依次是一个素因子越界、两个素因子各自不越界但乘积越界、全部权重。


Run `python3 -B verify.py` to reproduce the two native exact controls at \(\theta=3/4\), including one prime above the cutoff and two primes individually below it whose product crosses it. These examples verify the natural stratification; the upper-tail estimates are proved separately.

Some details of the frequency argument: after dividing the two root factors by their local denominator factors, replacing the reciprocal denominators by 1 in the Euler-product logarithm incurs only a bounded error, because the local distortion is \(O(1/p)\) before the additional harmonic weight \(1/p\). The fixed-AP prime number theorem with partial summation transfers the harmonic sum uniformly for bounded frequencies: the test is uniformly bounded and Lipschitz in \(\log p\). For \(0<s\le t\), the integral before \(1/s\) is bounded by using \(A(sx)\le sx\). In the remaining range, the mean of the square \(A(tx)-A(sx)\) is bounded from below by one quarter of the cosine-difference square. Past \(\max(1/s,1/|t-s|)\) its diagonal constant term gives the logarithmic gain; each oscillatory primitive has a uniformly bounded logarithmic integral. At \(s=t\) no such gain is asserted. Scaling both frequencies by \(L\), the L² remainder replaces the original amplitude; the non-diagonal gain makes the remaining tail integrable uniformly. On \(u\ge2v\) it is a convergent \(v^{-1-1/16}\)-tail; for \(v\le u\le2v\), integration over \(u-v\) incurs at most \(O(v^{1-1/16})\) against \(O(v^{-2})\).

The band-limited model uses the Fourier transform of the tempered square-root function. On the frequency side the first nonempty inert product vanishes at zero, making its \(|t|^{-3/2}\) singularity locally integrable; the case of empty inert support is handled exactly by amplitude 1. At low frequencies \(|t|\le T/L\), all small-log prime factors have modulus at most 1 in the displayed product, and there are \(O(T)\) exceptions by the logarithmic size constraint of one integer. Thus the min-log-factor envelope is uniform in the layer index for fixed \(T\). The cutoff-error estimate (2) is the only step that uses a strictly positive buffer \(2\theta-1\), and does not give \(\theta=1/2\). This is a one-axis statement and not an improved bound on the full two-square correlation.
