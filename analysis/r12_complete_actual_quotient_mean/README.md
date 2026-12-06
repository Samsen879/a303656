# Complete actual quotient Selberg mean for fixed theta greater than one

**固定 \(\theta>1\) 时，完整商均值已得到匹配的上下渐近。** 小对数素因子、惯性重次以及高层数都可一致控制。一个严格的负偏差对照是 \(\theta=2\)：实际混合项与 CRT 主项之比的极限在 **\(0.9482\) 与 \(0.9490\)** 之间。结合 \(\theta=2.284\) 的正偏差证书，完整模型在两点之间恰有一次向上穿越 \(1\)。

### 完整商均值

固定筛下界 \(Y\)，令 \(\mathcal P=\{p>Y:p\equiv3\bmod4\}\)。记 \(W_R\) 为使用 \(\mathcal P\) 的标准最优一轴 Selberg 平方，\(R=K^\theta\)。令 \(f_Y\) 指示没有 \(\mathcal P\) 素因子的整数，且
\[
\sum_{k\le z} f_Y(k)\sim c_Y z/\sqrt{\log z}.
\]
定义
\[
\begin{aligned}
F_{j,\theta}(\mathbf v)
 &=\sum_{S\subseteq\{1,\ldots,j\}}(-1)^{|S|}
       \sqrt{1-\theta^{-1}\sum_{i\in S}v_i},\\
I_j(\theta)
 &=\frac1{2^j j!}\int_{\substack{v_i>0\\\sum v_i<1}}
       \frac{F_{j,\theta}(\mathbf v)^2}
       {\sqrt{1-\sum v_i}\prod_i v_i}\,d\mathbf v,\qquad
\mathfrak S(\theta)=1+\sum_{j\ge1}I_j(\theta).
\end{aligned}
\]
则对固定 \(\theta>1\)，一致于 \(1/2\le a\le b\le4\)，
\[
\boxed{\displaystyle
 \sum_{aK<k\le bK}W_R(k)
 =(b-a)\frac{c_Y K}{\sqrt{\log K}}\mathfrak S(\theta)
 +o_{\theta,Y}\!\left(\frac K{\sqrt{\log K}}\right).}
\tag{1}
\]
级数收敛。误差也可取为对 \(\theta\) 在 \((1,\infty)\) 的任一固定紧子区间上一致。

在实际素数换元中，取 \(D=X^\alpha,\ E=X^\beta,\ K=X/E\)，要求
\(1-\beta<\alpha<\beta/2\) 且 \(\theta(1-\beta)<\alpha\)。写 \(n+h=ke\) 并先保留整个 \(W_R(k)\)，实际混合项仍由
\[
\frac12\sum_{d\nmid h}\frac1{d-1}
 \int_E^{2E}
 \frac{\displaystyle\sum_{(X+h)/t<k\le(2X+h)/t}W_R(k)}
      {\log t}\,dt
\tag{2}
\]
加 \(O_A(X(\log X)^{-A})\) 给出。式 (1) 直接用于这两个端点。由 \(V_Y(R)\sim 2\sqrt{\log R}/(\pi c_Y)\)，实际混合项除以原来的 CRT 主项，一致于 \(1\le h\le2X\) 收敛到
\[
\boxed{\displaystyle \mathcal L(\theta)=\frac{2\sqrt\theta}{\pi}\mathfrak S(\theta).}
\tag{3}
\]
这里 BV 只作用于换元后的素数计数。商均值由 (1) 证明。 [Bombieri 原文](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346) · [Landau 渐近](https://arxiv.org/pdf/2111.12662) · [非负 Tauberian 定理](https://emis.de/ft/23138)

### 匹配上界的关键估计

写 \(W_R(k)=A_R(k)^2\)，\(s_k=\prod_{p\in\mathcal P,\ p\mid k}p\)，\(r=\omega(s_k)\)。最优系数公式给出精确恒等式
\[
V_Y(R)A_R(k)=
 \sum_m c_k(m)\sum_{d\mid s_k}\mu(d)V_Y(R/(md)),
\quad
c_k(p^a)=(-1/(p-1))^a\quad(p\mid s_k),
\tag{4}
\]
其中 \(c_k\) 只支撑在 \(s_k\) 的素因子上。对每个 \(p\mid s_k\)，这相当于把 \(V_Y\) 的 Euler 因子 \(1+p^{-z}/(p-1)\) 换成 \(1-p^{-z}\)。

令 \(L=\log(4K)\)。对 \(m\le K^\varepsilon\) 取固定 \(\varepsilon<(\theta-1)/4\)；所有 \(d\mid s_k\) 都满足 \(\log(R/(md))\gg_\theta L\)。对乘法函数 \(n w(n)\) 应用任意阶 Selberg–Delange，再分部求和，得到 \(V_Y(u)\) 的任意阶对数展开，由常数项和 \((\log u)^{1/2-j}\) 组成。这里 \(n w(n)\) 由 \(\tau_2(n)\) 控制，在素数上的加权均值为 \(1/2\)，误差可取任意对数幂。 [Granville–Koukoulopoulos，Theorem 1](https://doi.org/10.1007/s11139-018-0119-3)

将展开代入 (4)。对 \(r\ge1\)，常数项精确消失，其余项是步长为 \(\log p\) 的 \(r\) 重有限差分。用混合导数的积分公式，得到常数 \(B,C\) 使
\[
|A_R(k)|\le C B^r r!\prod_{p\mid s_k}\frac{\log p}{L}
             +|\mathrm{err}(k)|,
\qquad
\sum_{k\le4K}|\mathrm{err}(k)|^2=o(K/\sqrt L).
\tag{5}
\]
误差有两个来源。对大 \(m\)，用
\(\sum_m |c_k(m)|m^{1/4}\le C_0^r\) 得到幂节省。对有限差分中的展开余项，绝对求和至多放大 \(2^r C_0^r\)，其平方均值至多是固定对数幂，因而可通过提高展开阶数吸收。\(r=0\) 时 \(A_R(k)=1\)。

下面的分箱估计把 (5) 变成**可求和的层尾**。写
\(k=\ell\prod_{i=1}^r p_i^{a_i}\)，其中 \(f_Y(\ell)=1\)。当
\(j\le\log(p^a)<j+1\) 时，单箱权重满足
\[
\sum_{p,a\ \mathrm{在该箱}}\frac{(\log p/L)^2}{p^a}\ll j/L^2
\qquad(j\ge1).
\]
一次幂用素数计数粗界。全部 \(a\ge2\) 的总箱质量已经是 \(O(L^{-2})\)，因为 \(\sum_{p,a\ge2}(\log p)^2/p^a<\infty\)。对 \(\ell\) 用 \(c_Y z/\sqrt{\log z}\) 的相应上界。若箱号和为 \(s\)，其剩余对数分母至少为常数倍的 \(\sqrt{1+(L-s-r)_+}\)。再用
\[
\sum_{j_1+\cdots+j_r=s}\prod_i j_i
 =\binom{s+r-1}{2r-1},
\]
以及对 \(s\) 求和时 \(\sum_{s\le L}(1+(L-s-r)_+)^{-1/2}\ll\sqrt L+r\)，得到第 \(r\) 层的归一化上包络
\[
\ll\frac{C_1^r r!}{(2r-1)!}(1+r/\sqrt L).
\tag{6}
\]
这里已除以 \(K/\sqrt L\)。将 \(1+r/\sqrt L\) 放大到 \(1+r\) 后，右侧仍可求和。

对固定 \(r\)，同一分箱估计允许标记一个因子：

- 若标记重次 \(a\ge2\)，总标记质量为 \(O(L^{-2})\)，归一化贡献趋于零。
- 若标记 \(\log p\le\epsilon L\) 的一次幂，标记质量为 \(O(\epsilon^2+L^{-2})\)。
- 若 \(\sum_i\log(p_i^{a_i})\ge(1-\epsilon)\log K\)，分箱末端的平方根和缩短到 \(O_r(\sqrt{\epsilon L}+1)\)，归一化贡献为 \(O_r(\sqrt\epsilon)+o(1)\)。

所以可以先去掉高层数，再去掉固定层的三类边界。其余紧子单纯形逐层使用实际区间上的 Landau 计数和惯性素数调和和，得到 \(I_j(\theta)\)。这给出 (1) 的匹配上界，并保留了 (2) 的实际端点。

### 严格负偏差与穿越

在 \(\theta=2\)，第一层的精确级数为 \(I_1(2)=\sum_{j\ge2}2^{-j}/[j(2j-1)]\)。对 \(r\ge2\)，令 \(a_r\) 是 \(1-\sqrt{1-z}\) 的第 \(r\) 个系数。用有限差分的导数界和 Dirichlet 积分，得到
\[
I_r(2)\le U_r=\frac{a_r^2r!}{2^{r+1}(1/2)_{2r}},
\qquad
U_2=\frac1{1680},\quad U_{r+1}/U_r<\frac1{10}.
\]
所以高层总和至多 \(1/1512\)。第一层截到 \(j=8\)，余项至多 \(1/(2^8\cdot153)\)。这些有理界证明
\[
0.9482<\mathcal L(2)<0.9490.
\]
另一方面，保留第一层的前七项和第二层下界 \(1/(840\theta^4)\)，在 \(\theta=571/250\) 得 \(\mathcal L(\theta)>1\)。

对 \(\theta>1\)，有限差分的二项式展开在取平方后给出非负的 \(\theta^{-1}\) 幂级数。积分和加总都保留这一性质。所以 \(\sqrt\theta\,\mathfrak S(\theta)\) 作为 \(\log\theta\) 的函数严格凸，并趋于无穷。结合上述两点，\(\mathcal L(\theta)\) 在 \([2,\infty)\) 恰有一次穿越 \(1\)，位置在 \((2,2.284)\)。结论限于固定 \(\theta>1\) 的商均值，未处理 \(\theta=1\) 的边界，也未给出两平方相关常数的改进。

### 可复验检查

以下标准库脚本核对两个渐近符号的有理证书，并用原生移位 \(6,42\) 比较 (4)、原最优系数及实际 CRT 换元计数。有限例确有非零重次层和二素因子层。


### Reproduction and upper-tail details

Run `python3 -B verify.py` for the exact numerical enclosures, convolution identity, native shift counts and layer-bound ratios. The asymptotic proof, not the finite calculation, uses the cited primary sources.

To justify the Selberg–Delange input precisely, let the coefficient function be the squarefree supported \(n w(n)\) with value \(p/(p-1)\) at the allowed primes and 0 at excluded prime powers and other primes. It is at most \(\tau_2(n)\); the fixed-residue prime number theorem gives its log-weighted prime sum \(\frac12 x+O_A(x/(\log x)^A)\) for every fixed \(A\). The partial-sum expansion from Granville–Koukoulopoulos Theorem 1 therefore has arbitrarily high fixed order. A single partial summation yields the claimed expansion of \(V_Y(u)\), with a possible additive constant, for \(u\) on the buffered power range. With \(m\le K^\epsilon\) and \(d\mid s_k\), all arguments used there are uniformly buffered when \(\theta\) is in a compact subset of \((1,\infty)\). For the discarded \(m\) tail, absolute Euler factors at exponent \(1/4\) are bounded by \(C^{\omega(s_k)}\). The remainder and its finite-difference factor \(2^{\omega(s_k)}\) cost only a fixed power of \(\log K\) in mean square, since \(A^{\omega(k)}\le\tau_{\lceil A\rceil}(k)\) for a fixed \(A\ge1\). Take the input expansion order larger than this fixed cost. Its constant is annihilated when there is at least one difference.

For the normalized layer envelope one can bound \(\binom{s+r-1}{2r-1}\le (2L)^{2r-1}/(2r-1)!\) since each positive box index contributes at least 1 to \(s\le L\). This combines with the \(1/r!\) unordered correction and the squared \(r!\) derivative bound to give the factorial tail in (6). For \(\theta=2\), the derivative bound for the \(r\)-fold difference is \(r!a_r/\sqrt2\) times the product of the \(v_i\); integrating its square gives the explicit \(U_r\). Its successive ratio is \(((r-1/2)/(r+1))^2(r+1)/[2(2r+1/2)(2r+3/2)]<1/10\). Thus no numerical integration or unproved large-layer extrapolation is required for the sign enclosure.

This is an asymptotic for a specified optimal preliminary sieve on the **actual switched quotient**. It neither settles the boundary \(\theta=1\) nor changes the best available upper constant for the unweighted two-square pair problem.
