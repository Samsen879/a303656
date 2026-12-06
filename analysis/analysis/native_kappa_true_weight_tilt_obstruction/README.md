在原来的 \(71/179\bmod216\) 实际短窗上，低重数格线的总质量有严格的对数节省。设 \(M_n\) 是上一轮构造在目标 \(n\) 上留下的有序格线数，\(L=\log X\)。对原来互异标签且差值素因子预算有界的配对，
\[
\boxed{\displaystyle \sum_{0<M_n\le L}M_n\ll YL^{-1/16}.}
\]
所以把每个目标的格线数截到 \(O(L)\)，无法保住上一轮的 \(\Omega(Y)\) 表示质量。更精确地，在上一轮已证明 \(\sum M_n\gg Y\) 的配对上，任意固定比例的表示质量可以集中在 \(L^{2\log 2}\exp(O(\sqrt{\log L}))\) 的重数尺度内，并且承载该比例质量所需的目标数为
\[
\frac{Y}{L^{2\log 2}}\exp\!\bigl(O(\sqrt{\log L})\bigr).
\]
这是对实际格线降重的障碍。真 \(\kappa\) 对可能有更多低重数或零格线的目标，下面给出同窗复验。

### 真实低重数质量

固定 \(A>0\)，取 \(I=(x,x+Y]\subset[X/2,X]\)，\(Y\ge X/L^A\)。取两个不同的原生标签 \(s=3^c+5^d,t=3^{c'}+5^{d'}\)，\(s,t\le X/4\)。始终在 \(I_r=\{n\in I:n\equiv r\bmod216\}\) 上计数，\(r=71,179\)。令
\[
u=n-s,\quad v=n-t,\quad B_n=\kappa(u)\kappa(v),\quad
K_n=\omega_1(u)+\omega_1(v),
\]
其中 \(\omega_1\) 只数不同的 \(1\bmod4\) 素因子，在两轴分别计数。在 \(B_n=1\) 上设
\[
W_n=\prod_{p^j\parallel u}(j+1)\prod_{p^j\parallel v}(j+1),
\qquad D_n=W_n/2^{K_n}.
\]
两余量均为奇数。每条格线唯一确定两个有序带符号的平方表示，反过来两个表示也唯一确定 \((a,b,x,y)\)。因此 \(M_n\le16B_nW_n\)。\(B_n=0\) 时以下含 \(B_n\) 的权重定义为零。

对 \(z\in[1/2,2]\)，有统一上界
\[
\begin{aligned}
\sum_{I_r} B_nz^{K_n}&\ll Y\,\mathcal D(h)L^{z-2},\\
\sum_{I_r} B_nW_nz^{K_n}&\ll Y\,\mathcal D(h)L^{2z-2},\\
\sum_{I_r} B_nW_nD_n&\ll Y\,\mathcal D(h),
\qquad
\mathcal D(h)=\prod_{p\mid h}(1+C/p),\quad h=t-s.
\end{aligned}
\tag{1}
\]
这里的标记是不同分裂素因子数 \(K_n\)，未对 \(M_n\) 改用另一阶矩。三个单轴乘法权在分裂素数的 \(p^j\) 上分别为 \(z,(j+1)z,(j+1)^2/2\)，在 \(2\) 和惰性素数的正幂上都为零。它们统一满足 Henriot 的乘法增长条件。为作上界可扩到同一 \((x,x+Y]\) 的全部整数，对首一线性式 \(n-s,n-t\) 用修正后的推论 2。多项式范数 \(O(X^2)\)，可取其短窗参数 \(\alpha=3/4,\delta=1/4\)。在 \(p\nmid h\) 处有两个不同根，各权在一次素数项的值分别是 \(z,2z,2\)。模 \(4\) 的素数倒数和给出 (1) 的三个指数。碰撞素数 \(p\mid h\) 仍使用同点根数。修正局部计数中的任一非零赋值条件都至少固定模 \(p\) 的一个根，所以各因子至多 \(1+O(1/p)\)。所有权在紧区间 \(z\in[1/2,2]\) 可共用增长常数。扩窗仅用于这三个非负上界，格线和布尔命中仍在原切片。 [Henriot，推论 2](https://arxiv.org/pdf/1102.1643#page=7)；[2014 勘误](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum_uniform_with_respect_to_the_discriminanterratum.pdf)

令 \(\ell=\log L\)。在 \(K_n\le3\ell/2\) 上，用第二条取 \(z=3/4\)；在 \(K_n>3\ell/2\) 上，每点至多付款 \(L\)，用第一条取 \(z=3/2\)。于是
\[
\sum_{0<M_n\le L}M_n
\ll Y\mathcal D(h)
\left(L^{-1/2+(3/2)\log(4/3)}
      +L^{1/2-(3/2)\log(3/2)}\right).
\]
两指数都严格小于 \(-1/16\)，可分别用 \(\log(4/3)<47/162\) 和 \(\log(3/2)>3/8\) 核对。原来差值预算 \(\sum_{p\mid h}1/p\le C_0\) 的配对满足 \(\mathcal D(h)\ll_{C_0}1\)。即使取消该预算，在所有 \(0<|h|\le X\) 上也有 \(\mathcal D(h)\ll(\log L)^C\)：对 \(p\le L\) 用 Mertens 界，对 \(p>L\) 用 \(\sum_{p\mid h,p>L}1/p\le1/\log L\)。两指数的严格余量足以吸收这一因子。故盒中的低重数上界实际对整个互异标签网格一致成立。

### 匹配的质量尺度与未决的真命中

设 \(\gamma_*=2\log2\)。对 \(1\le b\le\sqrt\ell/2\)，令 \(T_\pm=L^{\gamma_*}e^{\pm b\sqrt\ell}\)。把低重数部分按
\[
K_n=\left(2-\frac{b}{\log2\,\sqrt\ell}\right)\ell
\]
切开。记括号为 \(a\)。两侧分别用第二条 \(z=a/2\) 和第一条 \(z=a\)，后一侧每点至多付款 \(T_-\)。两边恰好给出同一个指数
\[
-J_2(a),\qquad J_2(a)=2-a+a\log(a/2).
\]
因此连整个截顶量 \(\sum_n\min(M_n,T_-)\) 也有这一上界。高端若 \(M_n>T_+\)，则对充分大的 \(X\)，至少有 \(K_n>2\ell+b\sqrt\ell/(2\log2)\) 或 \(D_n>e^{b\sqrt\ell/4}\)。分别用第二、第三条 (1)。由 \(J_2''(a)=1/a\)，得到
\[
\sum_{n\in I_r}\min(M_n,T_-)+\sum_{M_n>T_+}M_n
\ll Y\mathcal D(h)\left(e^{-b^2/32}+e^{-b\sqrt\ell/4}\right).
\tag{2}
\]
在已有 \(\sum M_n\gg Y\) 且 \(\mathcal D(h)\) 有界的配对, 先取足够大的固定 \(b\)，则 \([T_-,T_+]\) 内承载所需比例的质量。该带内点数介于带内质量除以 \(T_+\) 和总质量除以 \(T_-\) 之间。任何承载同样固定比例的集合也必须在扣除高端后至少留下 \(\gg Y/T_+\) 个目标。这给出首段的匹配尺度。

还有一个直接的真布尔接口。对 \(0<\eta<1/2\) 固定，第一条 (1) 取 \(z=1\pm\eta\) 表明
\[
\#\{n\in I_r:B_n=1,\ |K_n-\ell|>\eta\ell\}=o(Y/L)
\]
对所有互异原生标签一致。若有自然阶 \(Y/L\) 的真命中，主体必须来自 \(K_n\) 接近 \(\ell\) 的区域。然而该区域的格线质量，由第二条取 \(z=(1+\eta)/2\)，至多 \(O(Y\mathcal D(h)L^{-J_2(1+\eta)})\)。当 \(\eta\downarrow0\)，节省指数趋向 \(1-\log2\)。剩下的输入是在这个真实低分裂素因子区对 \(B_n=1\) 作无权下估计。现有 \(\Omega(Y)\) 格线质量无法提供它。本轮没有得到有符号二点估计或零率改进。


## Reproduce

Run `python3 -I -B verify.py`. Both original finite line histograms and the exact verified true low-K points missed by the full direction box are reproduced. These controls do not themselves prove the analytic moment. Dependencies: #1803 and #1810, and [Henriot's published correction](https://doi.org/10.1017/S0305004114000280). This is a statement about the true constructed weighted mass and true unweighted support, not a conjectured signed average.
