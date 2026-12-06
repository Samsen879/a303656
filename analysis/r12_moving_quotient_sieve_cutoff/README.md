# Quantitative stability of the actual quotient mean below a moving cutoff

**移动截止可以降到 \(R=K\exp[-(\log K)^{1/4}]\)，真实商均值仍与 \(R=K\) 同主项。** 更一般地，只要 \(\log(K/R)=o((\log K)^{1/3})\)，就保留边界定理的完整级数。这包括每个固定 \(A>0\) 的 \(R=K/(\log K)^A\)。

### 定量稳定性

固定惯性筛下界 \(Y\)。令 \(W_R=A_R^2\) 为标准最优一轴 Selberg 平方，置
\[
L=\log(4K),\qquad B=\log(K/R),\qquad T=1+B.
\]
对 \(R\le K\) 且 \(T\le L^{1/3}\)，一致有
\[
\boxed{\displaystyle
\sum_{K/2<k\le4K}|A_R(k)-A_K(k)|^2
 \ll_Y K\left(\frac{T}{L}+\frac{T^3}{L^{3/2}}\right).}
\tag{1}
\]
因此对 \(1/2\le a\le b\le4\)，
\[
\sum_{aK<k\le bK}|W_R(k)-W_K(k)|
 \ll_Y \frac K{\sqrt L}
 \left(\frac T{\sqrt L}+\frac{T^3}{L}\right)^{1/2}.
\tag{2}
\]
例如 \(B\le(\log K)^{1/4}\) 时，(2) 相对商均值的 \(K/\sqrt{\log K}\) 尺度节省 \(O((\log K)^{-1/8})\)。

在素数换元中取 \(D=X^\alpha,\ E=X^\beta,\ K=X/E\)，保持 \(1-\beta<\alpha<\beta/2\)。对 \(h\) 的实际积分仍是
\[
\frac12\sum_{d\nmid h}\frac1{d-1}
 \int_E^{2E}
 \frac{\displaystyle\sum_{(X+h)/t<k\le(2X+h)/t}W_R(k)}
      {\log t}\,dt
 +O_A(X(\log X)^{-A}).
\]
两个商端点都落在 \([K/2,4K]\)，所以 (2) 可直接代入。\(V_Y(R)/V_Y(K)=1+O_Y(T/L)\)，故实际混合项除以相应 CRT 主项后，一致于 \(1\le h\le2X\) 收敛到 \(R=K\) 时同一个常数 \(\frac2\pi(1+\sum_{j\ge1}I_j(1))\)。这里 BV 仍只用于换元后的素数 AP。 [Bombieri 原文](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346)

### 证明

**缩短积分，交换增长与局部化。** 原边界证明使用固定长度的 Laplace 积分。其乘积里有 \((s_k/R)^t\)，其中 \(s_k\) 是 \(k\) 的惯性平方自由核。移动 \(R\) 后，这个因子可达到 \(4^\eta e^{\eta B}\)，原来的有界包络失效。

本次取 \(\eta=\eta_0/T\)，其中 \(\eta_0>0\) 是充分小的固定常数。记 \(U(z)=V_Y(e^z)\)，在 \(z<0\) 时取零。用任意固定阶的 Selberg–Delange 展开，选一个**与 \(T\) 无关**的多项式 \(P\)，再调常数 \(c_\eta\)，使
\[
G_\eta(z)=c_\eta+\int_0^\eta(1-e^{-zt})P(t)t^{-3/2}\,dt
\]
匹配 \(U(z)\) 的正端展开。对任意预先固定的充分大 \(N\)，有
\[
|U(z)-G_\eta(z)|
 \ll_{Y,N}\sqrt T\,e^{2\eta(-z)_+}(1+z_+/T)^{-N}.
\tag{3}
\]
正端的积分截断尾由 \(O(\sqrt T e^{-\eta z/2})\) 控制。负端直接估计有限积分。于是增长 \(e^{\eta B}\) 变为有界，代价是误差的对数窗口宽度变为 \(T\)。 [Granville–Koukoulopoulos，Theorem 1](https://doi.org/10.1007/s11139-018-0119-3)

**硬截止误差仍可在实际整数上平方求和。** 将 \(G_\eta\) 代入精确系数式
\[
V_Y(R)A_R(k)=\sum_m c_k(m)\sum_{d\mid s_k}\mu(d)\,
U\!\left(\log\frac R{md}\right),
\qquad c_k(p^j)=(-1/(p-1))^j\quad(p\mid s_k).
\]
所得平滑振幅记为 \(A_R^{\rm sm}\)。对 \(m>K^{1/8}\)，用 \(c_k(m)\) 的小正幂矩，得到固定幂节省。对较小的 \(m\)，在 \(m\) 上用 \(\sum_m|c(m)|m^{-\sigma}<\infty\) 作加权 Cauchy–Schwarz。

固定 \(m\) 后展开平方，写两除子为 \(ga,gb\)，令 \(u=\log(4K/(gab))\)。两个 (3) 的乘积至多为
\[
\ll T\,m^{4\eta_0}(1+\log(4m))^{2N}
 (1+u/T)^{-N}
 (1+\log a/T)^{-N/2}(1+\log b/T)^{-N/2}.
\tag{4}
\]
这里用到真实恒等式 \(\log(R/(mga))=u+\log b-B-\log(4m)\)，另一项交换 \(a,b\)。

令 \(M=\operatorname{rad}(m)\)。按每个 \(p\mid M\) 落在 \(a,b,g\) 或三者之外，数 \(k\) 的实际倍数，得到 \(4^{\omega(M)}/M\) 的因子。用惯性支撑整数的计数界 \(O(x/\sqrt{\log(2x)})\) 按单位对数箱求和，\(a,b\) 的两个调和和各为 \(O(\sqrt T)\)。若 \(ab\le(4K)^{1/2}\)，剥去 \(g\) 中指定的 \(M\) 因子后，其右端对数尺度仍为 \(\gg L\)，故 \(g\) 的核和为 \(O(T/\sqrt L)\)。若 \(ab>(4K)^{1/2}\)，至少一轴可从 (4) 花掉 \((T/L)^{N/4}\)，补回所需的 \(L^{-1/2}\)。两种情形都得到
\[
\sum_{\substack{k\le4K\\M\mid k}}
 \left(\sum_{d\mid s_k}
  \left|U\!\left(\log\frac R{md}\right)
       -G_\eta\!\left(\log\frac R{md}\right)\right|\right)^2
 \ll \frac{KT^3}{\sqrt L}\,
       \frac{4^{\omega(M)}m^{4\eta_0}(1+\log(4m))^{2N}}{M}.
\]
乘以 \(|c(m)|m^\sigma\) 后可求和，因新素数局部代价为 \(O(p^{-2+\sigma+4\eta_0+o(1)})\)，重次为几何级数。除以 \(V_Y(R)^2\asymp L\)，得到
\[
\sum_{k\le4K}|A_R(k)-A_R^{\rm sm}(k)|^2
 \ll KT^3/L^{3/2}.
\tag{5}
\]
取同一个 \(\eta\) 平滑 \(R=K\)，也得到 (5)。

**直接比较两个平滑振幅。** 对 \(s_k>1\)，有限差分消去常数。两个未归一化平滑振幅的差只在积分中多出 \(e^{Bt}-1\)。其余乘积在 \(0\le t\le\eta\) 有界，因为
\[
(s_k/K)^t\le4^{\eta_0},\qquad
0\le \frac{1-p^{-t}}{1+p^t/(p-1)}\le1 .
\]
所以差的绝对值为 \(O(B\sqrt\eta)=O(\sqrt T)\)。归一化后，平方和贡献 \(O(KT/L)\)。分母改动 \(V_Y(R)/V_Y(K)=1+O(T/L)\) 由同一个对数展开给出，其代价更小。\(s_k=1\) 上两个真实振幅均为一。结合 (5)，得到 (1)。再用 \(R=K\) 的边界均方界与 Cauchy–Schwarz，得到 (2)。

### 精确原生复验

下面取 \(K=64\)，把截止移到 \(R=16\)。用 \(h=3^2-3=6\) 与 \(h=7^2-7=42\)，分别计算真实 \(ke-h\) 计数及 CRT 计数。输出依次为移位、权重发生变化的命中对数、惯性平方自由核超过移动截止的命中对数，以及两种截止下的混合项。加权量乘 \(10^6\) 后向下取整。这是有限换元与硬截止对照，渐近误差由上面的证明给出。


Run `python3 -B verify.py` for two exact native CRT and switch controls. These finite controls check the arithmetic, not the asymptotic bound.

In the tail calculation the gain for the common divisor is \(T/\sqrt L\): on the long-scale half, a unit log box contributes \(O(L^{-1/2})\) to the inert harmonic sum, and the decay kernel over the log distance has total \(O(T)\). If the common divisor falls below the half-scale, that same kernel pays \((T/L)^N\). The other two axes integrate separately to \(O(\sqrt T)\) each. With the initial factor \(T\) from the two pointwise error envelopes this explains the \(T^3\) numerator before normalization. The exact amplitude estimate at \(R=K\) bounds both squared norms via (1) when \(T\le L^{1/3}\); Cauchy–Schwarz on the difference of their squares gives (2). Nothing here asserts a positive power gap between \(K\) and \(R\), a sharp \(1/3\) threshold, or a better bound for the complete two-square correlation.
