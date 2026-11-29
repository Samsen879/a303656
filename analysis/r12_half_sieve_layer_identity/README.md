# Half-support switched quotient mean and the closed subcritical layer identity

**临界点 \(\theta=1/2\) 已闭合。** 对固定的惯性素数截断，标准最优单轴 Selberg 平方在真实商区间上的均值，等于它的 Selberg 主项加 \(O(K/\log^2 K)\)。这个误差由实际系数的绝对和得到。另一个独立估计补齐了实频率证明的小公因子区间，因此临界点的分层积分也能与主项严格对上。

## 1. 真实商均值

固定 \(Y\ge2\)，记 \(\mathcal P=\{p>Y:p\equiv3\bmod4\}\)，\(\mathcal D\) 为由这些素数组成的平方自由整数集，包含 \(1\)。定义
\[
w(d)=\prod_{p\mid d}(p-1)^{-1}\quad(d\in\mathcal D),\qquad
V(R)=\sum_{\substack{d\le R\\d\in\mathcal D}}w(d),
\]
并令 \(V_{(d)}\) 表示同一和式中只取与 \(d\) 互素的项。标准最优系数及其平方为
\[
\lambda_d=\frac{\mu(d)d\,w(d)V_{(d)}(R/d)}{V(R)},\qquad
A_R(k)=\sum_{\substack{d\mid k\\d\le R}}\lambda_d,\qquad
W_R(k)=A_R(k)^2.
\]
其余系数置零。对所有实数 \(0\le u\le v\) 和 \(R\ge2\)，有
\[
\boxed{\displaystyle
\sum_{u<k\le v}W_R(k)=\frac{v-u}{V(R)}
   +O_Y\!\left(\frac{R^2}{\log^2(2R)}\right).}
\tag{1}
\]

证明从精确有限恒等式开始：
\[
V(R)A_R(k)=
\sum_{\substack{\ell\le R\\\ell\in\mathcal D}}w(\ell)
    \prod_{p\mid\ell}(1-p\mathbf1_{p\mid k}).
\]
用独立的 Bernoulli\((1/p)\) 变量代换整除指示，各项彼此正交，平方范数为 \(1/V(R)\)。展开左右两边即得 \(\sum_{d,e}\lambda_d\lambda_e/[d,e]=1/V(R)\)。真实区间用两个地板函数计数，每一对的误差绝对值至多 \(1\)。

这里可支付的总误差比 \(R^2\) 小两个对数因子。非负乘法函数均值界给出
\[
\sum_{\substack{d\le x\\d\in\mathcal D}}d\,w(d)
\ll_Y \frac{x}{\sqrt{\log(2x)}}.
\]
具体地，对素数幂上一致有界的非负乘法函数 \(g\)，先展开 \(\sum_{n\le x} g(n)\log n\) 并用 \(\sum_{p^a\le y}a\log p\ll y\)，再对 \(\sum g(n)/n\) 作 Euler 乘积上界，就得到 \(x(\log x)^{-1}\exp(\sum_{p\le x}g(p)/p)\) 型估计。这里 \(g(p)=p/(p-1)\) 在 \(\mathcal P\) 上成立，其素数倒数和为 \(\tfrac12\log\log x+O_Y(1)\)。

再用 \(V(t)\asymp_Y\sqrt{\log(2t)}\)，在 \(R/2^{j+1}<d\le R/2^j\) 上有 \(V_{(d)}(R/d)\ll_Y\sqrt{j+1}\)。将 \(d>\sqrt R\) 的二进区间求和，另将 \(d\le\sqrt R\) 用上述乘法函数界直接处理，得到
\[
\sum_{d\le R}|\lambda_d|\ll_Y R/\log(2R).
\]
平方后即为 (1) 的误差。反向数量级也成立，取 \(R/2<d\le R\)，此时 \(V_{(d)}(R/d)=1\)，而该区间有 \(\asymp_Y R/\sqrt{\log R}\) 个 \(\mathcal D\) 元素。因此 \((\sum|\lambda_d|)^2\) 的数量级确为 \(R^2/\log^2R\)。这个下界只约束逐项取绝对值的预算。所用半维计数与 \(V\) 的渐近可对 \(1_{\mathcal D}\) 和 \(d\,w(d)\) 分别应用定理 1。 [Granville–Koukoulopoulos，定理 1](https://doi.org/10.1007/s11139-018-0119-3)

于是对 \(1/2\le a\le b\le4\)，在 \(R=\sqrt K\) 时一致有
\[
\sum_{aK<k\le bK} W_R(k)=\frac{(b-a)K}{V(R)}
    +O_Y(K/\log^2 K).
\]
同一证明也覆盖固定 \(0<\theta<1/2\) 的 \(R=K^\theta\)，以及移动支撑 \(R=\sqrt K\,L_K\)、\(1\le L_K=o((\log K)^{3/4})\)。这些是绝对误差估计，允许区间端点靠拢。

## 2. 小公因子如何补齐分层证明

令 \(L=\log(4K)\)、\(s_k=\prod_{p\mid k,\ p\in\mathcal P}p\)、\(U(z)=V(e^z)\)，其中 \(U(z)=0\) 若 \(z<0\)。精确振幅可写成
\[
V(R)A_R(k)=\sum_{m}c_k(m)\sum_{d\mid s_k}\mu(d)
              U\!\left(\log\frac R{md}\right),
\qquad c_k(p^j)=\left(-\frac1{p-1}\right)^j\quad(p\mid s_k).
\tag{2}
\]
\(c_k\) 按乘法延拓，其余素数幂取零。这个恒等式把每个 \(p\mid s_k\) 的 Euler 因子从 \(1+p^{-z}/(p-1)\) 改为 \(1-p^{-z}\)。

固定足够大的 \(N\)，取实频带限平滑 \(G\) 使 \(|U(z)-G(z)|\ll_{Y,N}(1+|z|)^{-N}\)。构造方法是把 \(\sqrt{z_+}\) 与实偶 Schwartz 函数卷积，再取有限个导数的线性组合。核的 Fourier 变换在零附近恒等于 \(1\)，从而可逐项匹配 \(U\) 的半整数幂展开。分部求和产生的潜在常数项为零，因为 \(\sum_d w(d)d^{-s}=b_0s^{-1/2}+O(s^{1/2})\) 在 \(s\downarrow0\) 没有常数项。这一展开由 \(\zeta(1+s)^{1/2}L(1+s,\chi_4)^{-1/2}\) 乘解析 Euler 因子得到。 [Selberg–Delange 展开的适用条件](https://doi.org/10.1007/s11139-018-0119-3)

设 \(A_G\) 是 (2) 中替换 \(U\) 后的振幅。对任意固定 \(0<\theta_0\le\theta_1<\infty\)，一致于 \(K^{\theta_0}\le R\le K^{\theta_1}\)，有
\[
\boxed{\displaystyle \sum_{k\le4K}|A_R(k)-A_G(k)|^2
       \ll_{Y,\theta_0,\theta_1,N} K\log L/L^{3/2}.}
\tag{3}
\]
证明中取 \(0<\delta<\theta_0/32\)。\(m>K^\delta\) 的部分可用 \(\sum_m |c_k(m)|m^\sigma\ll C^{\omega(s_k)}\) 控制，其中 \(0<\sigma<1/4\) 固定。平方后用乘法均值界，得到带 \(K\) 的负幂节省。

对 \(m\le K^\delta\)，用 \(\sum_m |c(m)|m^{-\sigma}<\infty\) 作 Cauchy，再置两个除数为 \(ga,gb\)，其中 \(g,a,b\) 两两互素。记 \(q=\operatorname{rad}(m)\)，把其素因子分配到 \(g,a,b\) 或三者之外。计数满足
\[
\#\{k\le4K:[q,gab]\mid k\}\le 4K/[q,gab].
\]
剥除指定的 \(q\)-因子后，每种分配留下 \(4K/q\) 乘三个自由变量的倒数权。指定因子的对数总共至多 \(\delta L\)。自由变量在单位对数箱 \([j,j+1)\) 的倒数质量是 \(O_Y((1+j)^{-1/2})\)。

令 \(Z=\log(R/m)\)。只需处理 \(Z-\log(ga)\) 和 \(Z-\log(gb)\) 都在 \([-\theta_0 L/8,\theta_0 L/8]\) 内的部分。其余部分至少有一个核贡献 \(O(L^{-N})\)。在保留部分：

- 若 \(\log g\ge\theta_0 L/4\)，对 \(g\) 的箱求和，两个衰减核的乘积给出 \(O(L^{-1/2}(1+|\log a-\log b|)^{-N/2})\)。剩下两个倒数箱序列的 \(\ell^2\) 范数各为 \(O(\sqrt{\log L})\)，所以三变量总和为 \(O(L^{-1/2}\log L)\)。指定因子引起的箱平移不改变这个估计。
- 若 \(\log g<\theta_0 L/4\)，两个核条件迫使 \(\log a,\log b\ge\theta_0 L/2\)，对充分大的 \(K\) 成立。给定 \(g\) 后分别对 \(a,b\) 的箱求和，各付 \(O(L^{-1/2})\)。再对 \(g\) 求倒数和 \(O(\sqrt L)\)，总计 \(O(L^{-1/2})\)。

最后 \(\sum_m 4^{\omega(m)}|c(m)|m^\sigma/q<\infty\)，而 \(V(R)^2\asymp L\)，得到 (3)。这个小公因子分支在 \(\theta=1/2\) 仍有固定的对数缓冲。

为核对分层常数，记 \(c_Y\) 为避开 \(\mathcal P\) 的正整数计数常数，即计数渐近为 \(c_Y x/\sqrt{\log x}\)。Euler 乘积给出 \(V(R)\sim 2\sqrt{\log R}/(\pi c_Y)\)。对固定 \(\theta>0\)，令
\[
I_j(\theta)=\frac1{2^j j!}
  \int_{\substack{v_i>0\\\sum v_i<1}}
  \frac{\left[\displaystyle\sum_{S\subseteq[j]}(-1)^{|S|}
       \sqrt{\left(1-\sum_{i\in S}v_i/\theta\right)_+}\right]^2}
       {\sqrt{1-\sum v_i}\prod_i v_i}\,d\mathbf v .
\]
(3) 允许在临界点使用实频率截断。具体地，\(s_k>1\) 时平滑振幅的 Fourier 积分核含有
\[
|t|^{-3/2}\prod_{p\mid s_k}
       \frac{1-p^{-it}}{1+p^{-it}/(p-1)}.
\]
用 \(B(x)=|1-e^{ix}|\)，对 \(0<s\le t\) 在固定频带内，有
\[
\tfrac12\int_1^L B(tx)B(sx)\frac{dx}{x}
 \le \log(1+sL)
       -\tfrac1{16}\log(1+L\min(s,|t-s|))+O(1).
\]
这是平方差恒等式加上 \((B(tx)-B(sx))^2\ge(\cos tx-\cos sx)^2/4\) 的积分。固定模素数定理把它转为素数倒数和。再用非负乘法函数均值界并对两个频率积分，\(|t|\ge T/L\) 的振幅平方和为 \(O_Y(KT^{-1/16}/\sqrt L)\)。该估计不需要 \(2\log R-L>0\)。

低频振幅在 \(s_k>1\) 时是 \(O_T(\log p_{\min}/L)\)，因为至多 \(2T\) 个素因子的对数超过 \(L/(2T)\)。对 \(1<z<2\) 以 \(z^{\omega(s_k)}\mathbf1_{p_{\min}>e^u}\) 作乘法均值估计，得到
\[
\sum_{k\le4K} z^{\omega(s_k)}\mathbf1_{p_{\min}>e^u}
\ll_Y \frac K{\sqrt L}\left(\frac{L}{1+u}\right)^{z/2}
\quad(0\le u\le L).
\]
因此可先固定 \(T\)，再丢弃任意高的层和任意小的素数对数坐标。剩下层中，大素数重复整除的整数为 \(o(K/\sqrt L)\)。对固定层和固定坐标下界，按素数对数箱计数，\(\sum v_i\ge1-\varepsilon\) 的边缘贡献为 \(O(\sqrt\varepsilon\,K/\sqrt L)\)。在内部，\(V_{(d)}(R/d)/V(R)\) 给出积分中的正部平方根，素数倒数测度给出 \(dv/(2v)\)，避开 \(\mathcal P\) 的余商计数给出 \((1-\sum v_i)^{-1/2}\)。这证明实际均值的归一化常数是 \(1+\sum_{j\ge1}I_j(\theta)\)。同样可以加上 \(s_k>R\) 的限制，此时每层只积分 \(\sum v_i>\theta\)，且没有零素数层。

现在才与 (1) 比较。对每个固定 \(0<\theta\le1/2\)，两种计算在同一非空比例区间给出
\[
\boxed{\displaystyle
1+\sum_{j\ge1}I_j(\theta)=\frac{\pi}{2\sqrt{\theta}}.}
\]
特别地，临界点的全层常数为 \(\pi/\sqrt2\)，而重根基层 \(s_k>R\) 中仅一枚惯性素数的贡献为 \(\log(1+\sqrt2)\)。

## 3. 保留原换元端点的结果

固定 \(1-\beta<\alpha<\beta/2\) 且 \(\beta<1\)，取 \(E=X^\beta,\ D=X^\alpha,\ K=X/E,\ R=\sqrt K\)。令 \(d,e\) 分别遍历 \((D,2D]\)、\((E,2E]\) 的惯性素数。对所有整数 \(1\le h\le2X\) 一致有
\[
\sum_{d,e}\sum_{\substack{X<n\le2X\\d\mid n,\ e\mid n+h}} W_R(n+h)
=(1+o(1))\frac X{V(R)}
              \left(\sum_d d^{-1}\right)\left(\sum_e e^{-1}\right).
\]
换元 \(n+h=ke\)，因 \(e>R\) 所以权重是 \(W_R(k)\)。又因 \(k\le4K<d\)，行 \(d\mid h\) 无解，其余行中 \(e\) 落在模 \(4d\) 的一个既约类。Bombieri–Vinogradov 的最大端点误差可逐 \(k\) 使用，得到真实积分
\[
\frac12\sum_{d\nmid h}\frac1{d-1}
\int_E^{2E}
 \frac{\sum_{(X+h)/t<k\le(2X+h)/t}W_R(k)}{\log t}\,dt
+O_H(X/\log^H X)
\]
对任意固定 \(H>0\) 成立。这里 \(D<E^{1/2-\varepsilon}\) 对某个固定 \(\varepsilon>0\) 成立，且由 (1) 有 \(\sum_{k\le4K}W_R(k)\ll K/\sqrt{\log K}\)。实际内区间长度为 \(X/t\)，代入 (1) 后再用固定模素数定理即可。此结论也覆盖落在所述范围内的全部原生 \(3/5\) 位移。 [Bombieri，On the large sieve](https://doi.org/10.1112/S0025579300005313)

## 4. 原生精确复验

以下标准库代码核对两种振幅、原 CRT 与换元得到的全部三元组、以及单一商区间的地板计数。\(h=6=(27+5)-(1+25)\) 的 \(n=X\) 行被排除，\(h=12=(9+5)-(1+1)\) 的 \(n=2X\) 行被纳入。最后一行检查小公因子除数对 \(7,11\)，其最小公倍数 \(77\) 超过该次真实商区间的长度，仍恰好命中一次。


Run `python3 -B verify.py` for exact CRT-switch endpoints, finite Bernoulli/formal-amplitude equivalence and the tangible low-gcd floor control. The analytic conclusion holds uniformly in bounded-proportion real intervals; no numerical extrapolation is used.

The small-gcd argument does not claim the two divisors are nearly equal as integers. Both of their logarithms are localized by the two rapid kernels. If their common factor has small logarithm, each independent cofactor instead has logarithm of order \(L\). This gives two square-root bin savings. Explicitly, fixing \(g\) gives two factors \(O(L^{-1/2})\), and summing \(g\) with its harmonic mass \(O(\sqrt L)\) gives \(O(L^{-1/2})\), even without any improvement to the trivial multiple count. The removed \(q=\operatorname{rad}(m)\) components shift any involved logarithm by at most \(\delta L\), smaller than the buffer. For the large-gcd alternative, the two single-bin decay kernels produce a summable convolution in the difference of the cofactor logs and the two \(\ell^2\) masses cost only \(\log L\). Either proof then uses the same bounded real-frequency tail as #267. Comparing the result with the independent finite-floor identity identifies the full layer constant for every fixed \(0<\theta\le1/2\).

The scope is the standard optimal preliminary one-axis sieve and the specified switched mixed term. This does not change the full two-square correlation bound.
