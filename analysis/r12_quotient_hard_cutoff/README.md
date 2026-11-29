# Complete switched quotient mean at the hard boundary R proportional to K

**\(\theta=1\) 的匹配渐近已经闭合。** 更一般地，令 \(R=\tau K\)，结论对 \(\tau\) 落在任意固定正紧区间上一致。相较于固定 \(\theta>1\) 的证明，新的步骤是把 Selberg 分母拆成有限 Laplace 积分与一个可在实际整数上平方求和的误差。这样即使惯性平方自由核超过 \(R\)，也能控制高层、小素因子和重次层。

### 边界定理

固定 \(Y\)，令 \(\mathcal P=\{p>Y:p\equiv3\bmod4\}\)。设 \(W_R=A_R^2\) 是用这些素数的标准最优一轴 Selberg 平方。令 \(c_Y\) 为无 \(\mathcal P\) 素因子的整数的计数常数，即其至 \(z\) 的计数渐近为 \(c_Yz/\sqrt{\log z}\)。定义
\[
F_j(\mathbf v)=\sum_{S\subseteq\{1,\ldots,j\}}(-1)^{|S|}
                 \sqrt{1-\sum_{i\in S}v_i},
\qquad
I_j=\frac1{2^j j!}\int_{\substack{v_i>0\\ \sum v_i<1}}
        \frac{F_j(\mathbf v)^2}
             {\sqrt{1-\sum v_i}\prod_i v_i}\,d\mathbf v .
\]
则一致于 \(1/2\le a\le b\le4\) 和固定区间 \(0<\tau_0\le\tau\le\tau_1<\infty\)，
\[
\boxed{\displaystyle
\sum_{aK<k\le bK}W_{\tau K}(k)
=(b-a)\frac{c_YK}{\sqrt{\log K}}\left(1+\sum_{j\ge1}I_j\right)
+o\!\left(\frac K{\sqrt{\log K}}\right).}
\tag{1}
\]
这里 \(I_j\le 2^{1-j}\)。固定 \(\theta>1\) 的级数从右侧连续到此边界。

实际换元中取 \(D=X^\alpha,\ E=X^\beta,\ K=X/E\)，其中 \(1-\beta<\alpha<\beta/2\)。对 \(d,e\) 分别取 \((D,2D]\)、\((E,2E]\) 中的惯性素数。原混合项保留实际商区间，等于
\[
\frac12\sum_{d\nmid h}\frac1{d-1}
\int_E^{2E}
 \frac{\displaystyle\sum_{(X+h)/t<k\le(2X+h)/t}W_{\tau K}(k)}
      {\log t}\,dt
+O_A(X(\log X)^{-A}).
\]
这是先保留 \(W_{\tau K}(k)\)、再对素数 \(e\) 用最大端点 BV 的结果。式 (1) 可直接用于上述两个端点。因此，实际混合项除以 CRT 主项，一致于 \(1\le h\le2X\) 收敛到 \(\frac2\pi(1+\sum_{j\ge1}I_j)\)。这里沿用 \(V_Y(R)\sim2\sqrt{\log R}/(\pi c_Y)\) 的一轴归一化。 [Bombieri 原文](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346) · [Landau 渐近](https://arxiv.org/pdf/2111.12662)

### 证明

**1. 用有限 Laplace 积分跨过硬截止。** 写 \(s_k=\prod_{p\mid k,\ p\in\mathcal P}p\)，\(r=\omega(s_k)\)，\(L=\log(4K)\)。最优系数给出精确恒等式
\[
V_Y(R)A_R(k)=\sum_m c_k(m)\sum_{d\mid s_k}\mu(d)V_Y(R/(md)),
\qquad c_k(p^j)=(-1/(p-1))^j\quad(p\mid s_k),
\tag{3}
\]
其余素数上的系数为零。取 \(V_Y(u)=0\) 当 \(u<1\)。

令 \(U(z)=V_Y(e^z)\)。对 \(nw(n)\) 作任意固定阶的 Selberg–Delange 展开再分部求和，其中 \(w\) 是 \(V_Y\) 的系数。\(nw(n)\) 由 \(\tau_2(n)\) 控制，素数加权均值为 \(1/2\)，有任意对数幂误差。故 \(U(z)\) 在正端有常数项与 \(z^{1/2-j}\) 的展开。给定足够大的固定 \(N\) 和充分小的固定 \(\eta>0\)，选实多项式 \(P\) 与常数 \(c_0\)，使
\[
G(z)=c_0+\int_0^\eta(1-e^{-zt})P(t)t^{-3/2}\,dt,\qquad
|U(z)-G(z)|\ll e^{2\eta(-z)_+}(1+z_+)^{-N}.
\tag{4}
\]
匹配是逐项的：常数核给出 \(\sqrt z\)，\(t^j\) 核给出 \(z^{1/2-j}\)，最后调 \(c_0\)。负端指数界直接来自有限积分。 [Granville–Koukoulopoulos，Theorem 1](https://doi.org/10.1007/s11139-018-0119-3)

将 \(G\) 代入 (3)，所得振幅记为 \(A_G\)。当 \(r\ge1\) 时，有限差分消去常数，积分中的乘积变成
\[
\left(\frac{s_k}{R}\right)^t
       \prod_{p\mid s_k}\frac{1-p^{-t}}{1+p^t/(p-1)}
\]
乘一个符号。对 \(k\le4K\)，\(s_k/R\le4/\tau_0\)，每个分式至多为一。只保留最小素因子的分式，就得到与 \(r\) 无关的界
\[
|A_G(k)|^2\ll \frac{\log p_{\min}(s_k)}L.
\tag{5}
\]
这一步允许 \(s_k>R\)。\(r=0\) 时直接置 \(A_G=1\)。

**2. 硬截止误差的实际 \(L^2\) 控制。** 记 \(T(z)=U(z)-G(z)\)。我得到
\[
\sum_{k\le4K}|A_R(k)-A_G(k)|^2\ll K/L^{3/2}.
\tag{6}
\]
证明如下。\(m>K^{1/8}\) 的部分用 \(c_k\) 的小正幂矩，得到固定幂节省。对其余 \(m\)，用 \(\sum_m|c(m)|m^{-\sigma}<\infty\) 作加权 Cauchy–Schwarz，其中 \(c_k(m)=c(m)\mathbf1_{\operatorname{rad}(m)\mid k}\)。需要估计
\[
\sum_{\substack{k\le4K\\M\mid k}}
 \left(\sum_{d\mid s_k}|T(\log(R/(md)))|\right)^2,
 \qquad M=\operatorname{rad}(m).
\]
展开平方，写两除子为 \(ga,gb\)，并置 \(u=\log(4K/(gab))\)。式 (4) 把两个误差的乘积上界为
\[
\ll m^{4\eta}(1+\log(4m))^{2N}
       (1+u+\log a)^{-N}(1+u+\log b)^{-N},
\]
常数可依赖 \(\tau_0,\tau_1\)。将 \(M\) 的每个素因子分到 \(g,a,b\) 或三者之外。数实际倍数时，分到外部的因子进入最小公倍数，其余三个从各自的调和和中提出。合计得到 \(4^{\omega(M)}/M\)。

若 \(ab\le(4K)^{1/2}\)，除去 \(g\) 中指定的 \(M\) 因子后，\(g\) 的剩余对数区间仍有长度 \(\gg L\)。惯性支撑整数的计数上界 \(O(z/\sqrt{\log(2z)})\)，按从右端往回的单位对数箱求和，给出 \(O(L^{-1/2})\) 的核和。若 \(ab>(4K)^{1/2}\)，则 \(\log a,\log b\) 中至少一个 \(\ge L/4\)，可直接花掉一个固定对数幂。故上面平方和至多为
\[
\ll \frac K{\sqrt L}\,
 \frac{4^{\omega(M)}}M\,m^{4\eta}(1+\log(4m))^{2N}.
\]
乘上 \(|c(m)|m^\sigma\) 后在所有 \(m\) 上可求和。每个新素数的局部代价为 \(O(p^{-2+\sigma+4\eta+o(1)})\)，重次是收敛的几何级数。最后除以 \(V_Y(R)^2\asymp L\)，得到 (6)。

**3. 三类边界的实际尾界。** 对 \(1<z<2\)，定义 \(g_v(k)=z^{\omega(s_k)}\)，但若 \(k\) 含 \(Y<p\le e^v\) 的惯性素因子就置零。一个统一上界是
\[
\sum_{k\le4K}g_v(k)
 \ll \frac K{\sqrt L}\left(\frac{L}{1+v}\right)^{z/2}.
\]
只需先对 \(\sum g_v(k)\log k\) 按恰好的素数幂拆开，再用 Chebyshev 界和 Euler 乘积。相同证明给出上一步的惯性支撑计数上界。将此式对 \(v\) 积分，并用 (5) 和 (6)，得到：

- \(r>J\) 的质量至多为 \(O(z^{-J}K/\sqrt L)+o(K/\sqrt L)\)。
- 有 \(\log p_{\min}\le\epsilon L\) 的质量至多为 \(O(\epsilon^{1-z/2}K/\sqrt L)+o(K/\sqrt L)\)。
- 去掉这些小素因子后，有重次的整数只有 \(O(K^{1-\epsilon})\) 个。由 (5) 和 (6)，重次层的总质量是 \(o(K/\sqrt L)\)。

最后，固定层数并保留 \(\log p_i>\epsilon L\) 后，每个单位对数箱的素数调和质量为 \(O_\epsilon(1/L)\)。按箱号总和计数，\(\sum\log p_i\) 位于 \(\log K\) 的最后 \(\delta L\) 内时，剩余无惯性部分的平方根和给出 \(O_{J,\epsilon}(\sqrt\delta\, K/\sqrt L)+o(K/\sqrt L)\)。在剩下的紧单纯形上，逐层用真实区间的 Landau 计数，即得 \(I_j\)。按以上次序去掉截断，证明 (1)。

级数本身还有一个独立尾界。在 \(\theta=1\)，平方根的 Laplace 表示给出 \(|F_j(\mathbf v)|\le\sqrt{\min_i v_i}\)。径向积分中的 \(1/\sqrt{1-\sum v_i}\) 将无此因子的积分恰好乘二。再把单纯形扩大到单位立方体，\(\int\min_i v_i\,\prod_i dv_i/v_i=j!\)，所以 \(I_j\le2^{1-j}\)。同一包络可用于 \(\theta\ge1\) 的右连续性。

### 原生精确复验

程序对 \(h=6,42\) 核对最优系数与恒等式 (3)，再互查 CRT 和实际 \(n=ke-h\) 的加权计数。列为 \(R,h\)、\(s_k>R\) 的质量、重次质量、总质量。\(R=K\) 的前两行确实含有硬截止之外的非零质量。


Run `python3 -B verify.py` for exact native replays and real nonzero contributions above the nominal cutoff. The analytic result does not infer a lower support power \(R=K^\theta\) with \(\theta<1\), and does not improve the entire two-square pair constant.

For the uniform multiplicative bound used here, any of the nonnegative multiplicative functions in question has bounded values at all prime powers. Expanding \(\log k\) into exact prime-power components and separating that power from the complementary integer yields, by Chebyshev's bound, \(\sum_{k\le x}g(k)\log k\ll x\sum_{m\le x}g(m)/m\). Restricting first to \(k>\sqrt{x}\) and bounding the initial portion by the same divisor-power majorant proves \(\sum_{k\le x}g(k)\ll x/\log x\prod_{p\le x}(1+\sum_{j\ge1}g(p^j)/p^j)\). Fixed-AP Mertens bounds give the displayed estimate for \(g_v\) uniformly, including when the cutoff \(e^v\) varies. The identical argument also bounds counts of integers with only inert prime factors.

For the hard-cutoff \(L^2\) estimate, the two squarefree divisors are written \(ga,gb\) with \(g,a,b\) pairwise coprime. Using \(\log(R/(mga))=u+\log b-\log m+O(1)\) and its analogue for \(gb\) yields the stated kernel bound once \(\tau\) is in a fixed positive compact interval. When \(ab\le(4K)^{1/2}\), the remaining \(g\) scale after extracting assigned factors of \(M=\operatorname{rad}(m)\) is at least a fixed power of \(K\) because \(m\le K^{1/8}\). Near its upper endpoint, split into unit logarithmic boxes and use the inert-support integer upper bound to gain \(L^{-1/2}\); the lower part incurs a fixed power \(L^{-N}\). When \(ab>(4K)^{1/2}\), the larger of \(\log a,\log b\) yields the required power outright. Harmonic sums of the remaining \(a,b\) are finite after the \((1+\log a)^{-N},(1+\log b)^{-N}\) losses (or absorb the logarithmic loss in the large case by choosing \(N\) high). The finite Euler-factor estimate after weighting by \(|c(m)|m^\sigma\) then sums these losses uniformly.

The right-continuity argument uses a uniform radial majorant: since \(F_j^2\le \min(v_i)\) for every \(\theta\ge1\), expressing \(v_i=s u_i\) makes the radius integral exactly double when multiplied by \((1-s)^{-1/2}\). The integral of \(\min(v_i)\) on the unit cube under \(\prod dv_i/v_i\) is \(j!\), by integrating the minimum as a layer integral. This independently justifies the geometric limiting series envelope.
