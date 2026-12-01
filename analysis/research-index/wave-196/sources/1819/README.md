在原来的 \(71/179\bmod216\) 短窗和四指数矩形上，可以无条件得到**自然阶的真低 \(K\) 命中**。做法是在每枚小分裂素数上，每轴只允许一个高斯素因子方向。两轴合计只付一维筛损失，筛后每个整数目标的有序表示数有绝对上界，因而可以直接去重。

### 定理

固定 \(A>0,\ 0<\theta<1,\ 0<\eta<1/2\)。令 \(L=\log X\)，取实际窗 \(I=(N,N+Y]\subset[X/2,X]\)，其中 \(Y\ge X/L^A\)。沿用原生标签矩形
\[
\begin{aligned}
&s=3^c+5^d,\qquad t=3^{c'}+5^{d'},\\
&c,c'\equiv0\pmod8,\quad d\equiv8\pmod{216},\quad d'\equiv80\pmod{216},\\
&\log_X3^c\in[\theta/4,\theta/3],\qquad
\log_X3^{c'}\in[\theta/2,2\theta/3],\\
&\log_X5^d,\ \log_X5^{d'}\in[\theta/12,\theta/6].
\end{aligned}
\]
对其中固定正比例、即 \(\gg_{\theta} L^4\) 个有序指数对，以下结论对两个切片及所有上述物理窗同时成立。设 \(K(n)=\omega_1(n-s)+\omega_1(n-t)\)，其中 \(\omega_1\) 数不同的 \(1\bmod4\) 素因子。则
\[
\boxed{\displaystyle
\#\bigl\{n\in I:\ n\equiv r\pmod{216},\
\kappa(n-s)\kappa(n-t)=1,\
|K(n)-\log L|\le\eta\log L\bigr\}
\asymp_{A,\theta,\eta}\frac{Y}{L},
\quad r=71,179.}
\]
这是逐标签对的无权下估计。它没有给出带符号二点渐近或总体零率。

### 证明

**标签与实际窗。** 写 \(R=\sqrt X,\ h=t-s,\ H=h/4\)。矩形保证 \(0<h\le X^\theta\)（充分大的 \(X\)）、\(864\mid h\)，且
\[
r-s\equiv r-t\equiv1+y_r^2\pmod{216},
\qquad y_{71}=54,\quad y_{179}=0.
\]
取 \(a,b\in[R/16,R/8]\)，\(a\equiv1,\ b\equiv0,\ y\equiv y_r\bmod216\)，并要求 \((a,H)=(a,b)=1\)。用
\[
ax+by=H,\qquad
n=s+(x+a)^2+(y+b)^2=t+(x-a)^2+(y-b)^2
\]
构造目标。对固定 \(a,b\)，在 \(y>Hb/(a^2+b^2)\) 的支路上，
\[
n-s=S+2H+\frac{H^2}{S}+\frac{S}{a^2}\left(y-\frac{Hb}{S}\right)^2,
\qquad S=a^2+b^2.
\]
代入实际两端点得到长度 \(\asymp Y/R\) 的 \(y\) 区间。因 \(S\le X/32\)、\(H,s=o(X)\)，两条端点曲线对 \(b\) 的导数一致为 \(O(1)\)。把 \(b\) 轴切成宽度为足够小常数乘 \(Y/R\) 的区间，每段取全部端点区间的交集。得到 \(O(X/Y)\) 个不交内接矩形，总面积 \(\gg Y\)，每个点都保留原来的开左闭右窗。

只需在差值预算
\[
\sum_{p\mid h}p^{-1}\le C_0
\tag{1}
\]
的配对上做筛。固定另外三个指数，对 \(p\le L,\ p\ne3\)，\(p\mid h\) 至多指定 \(c/8\) 的一个 \(\operatorname{ord}_p(3^8)\) 剩余类，而该阶 \(\gg\log p\)。所以矩形上这部分倒数和的平均有界。\(p=3\) 只贡献 \(1/3\)，\(p>L\) 的总贡献至多 \(1/\log L\)。取固定且足够大的 \(C_0\)，至少半数配对满足 (1)。

**只删一个分裂方向。** 对每枚 \(5\le p\le z\)、\(p\equiv1\bmod4\)，选 \(i_p^2\equiv-1\bmod p\)。在两轴分别禁止
\[
x+a=i_p(y+b),\qquad x-a=i_p(y-b)\pmod p.
\tag{2}
\]
对 \(p\equiv3\bmod4,\ 7\le p\le z\)，禁止任一轴的两坐标同时为零。两余量在原切片均为奇数，且均为 \(1\bmod3\)，所以 \(2,3\) 无须另外筛。

固定 \(a\)。若 \(p\nmid a\)，以 \(p^2\) 个 \((b,y)\) 为条件空间。若 \(p\mid a\)，则 \(p\nmid H\)，条件空间改为 \(b\ne0,\ y=H/b,\ x\) 自由，共 \(p(p-1)\) 个状态。记坏状态比例为 \(g_a(p)\)。

- 分裂 \(p\nmid aH\) 时，两个坏条件是 \((b+i_pa)(y\pm i_pa)=H\)。各有 \(p-1\) 个状态，且不交，故 \(g_a(p)=2(p-1)/p^2\)。
- 分裂 \(p\mid H\) 时，\(p\nmid a\)，坏集为三条线的并，故 \(g_a(p)=(3p-2)/p^2\)。
- 分裂 \(p\mid a\) 时，每个 \(b\ne0\) 恰有两个坏 \(x\)，故 \(g_a(p)=2/p\)。
- 惰性素数至多有四个坏状态。若 \(p\mid a\)，仍可坏，此时 \(x=0\) 且 \(b^2=\pm H\)，用 \(p(p-1)\) 作分母。

这些是两轴坏集的联合计数。由 (1) 及模 \(4\) 的 Mertens 估计，一致有 \(\prod_{p\le z}(1-g_a(p))\asymp_{C_0}1/\log z\)。任意子区间上的逆积也满足基本引理所需的 \(C_{C_0}\log v/\log w\) 上界。

**含 \(p\mid a\) 的实际窗余项。** 设 \(d\) 为筛用平方自由模数，\(m=216d,\ g=(a,d),\ q=ag\)。固定一个局部兼容地址 \((b_0,x_0,y_0)\bmod m\)。在一个内接矩形 \(B\times J\) 上，实际条件为
\[
b\equiv b_0,\ y\equiv y_0\pmod m,\qquad
by\equiv H-a x_0\pmod q,\qquad (b,q)=1.
\tag{3}
\]
确实，(3) 保证 \(x=(H-by)/a\) 为整数并满足模 \(g\) 的读取。\(m/g\) 与 \(a\) 互素处的 \(x\) 读取已由地址兼容保证。模 \(q\) 的右端是单位。

对 \(b,y\) 的两个区间进程在模 \(q\) 完成。设它们分别有 \(J_b,J_y\) 个整数。频率均为 \(a\) 的倍数时，相加得到精确主项
\[
\frac{\phi(a)}{a^2}\frac{g}{\phi(g)}J_bJ_y.
\tag{4}
\]
这是因为这些频率投影到 \(b,y\bmod g\)，兼容单位根数为 \(\phi(q)/\phi(g)\)。对其余频率，完全 Kloosterman 和的 Weil–Estermann 界给出 \(O_\epsilon(R^{1/2+\epsilon}d^2)\) 的单地址误差。具体地，进程步长 \(m\) 在模 \(q\) 的频率像周期为 \(a\)。对任一进程变换 \(\widehat B\)，按 \(k\bmod a\) 分组再用几何级数，有
\[
\sum_k|\widehat B(k)|\ll q\log(2a),\qquad
\sum_{a\nmid k}|\widehat B(k)|\sqrt{(k,q)}
 \ll q\sqrt g\,\tau(a)\log(2a).
\]
后一式用 \((k,q)\le g(k,a)\)，以及
\(\sum_{j=1}^{a-1}\sqrt{(j,a)}/\min(j,a-j)\ll\tau(a)\log(2a)\)。
至少一轴可用后一式，再除以 Fourier 归一化 \(q^2\)，即得所述误差。

把 (4) 中两进程长度换为区间长度除以 \(m\)，并对模 \(d\) 的坏地址求和。地址数至多 \(d^2\)。因子 \(g/\phi(g)\) 正好把 \(p\mid a\) 的分母从 \(p^2\) 改为 \(p(p-1)\)。因此同时命中所有 \(p\mid d\) 坏门的实际点数是
\[
\frac{|B||J|}{216^2}\frac{\phi(a)}{a^2}
       \prod_{p\mid d}g_a(p)
 +O_\epsilon(R^{1/2+\epsilon}d^4).
\tag{5}
\]
这一步保留了共享模因子，尤其未丢弃 \(p\mid a\) 的读取。

取 \(D=X^{1/100}\)，\(z=X^\delta\)，\(\delta>0\) 固定且足够小，使 \(\log D/\log z\) 足够大。对每个 \(a\) 和内接矩形用筛法基本引理的下界权，权只支持 \(d\le D\) 且有界。所有 (5) 的误差合计
\[
O_\epsilon\bigl(R^{3/2+\epsilon}D^5 X/Y\bigr)=o(Y/L).
\]
另一方面，\(\sum_{a\equiv1(216),\,(a,H)=1}\phi(a)/a\gg_{C_0}R\)，求和仍限于原来的 \(a\) 区间。展开 \(\phi(a)/a=\sum_{e\mid a}\mu(e)/e\) 后用 CRT，主项包含 \(\prod_{p\mid H,p\nmid216}(1-1/p)\) 和一个正的平方倒数积。误差为 \(O(\tau(H)\log R)=o(R)\)。结合内接面积与筛积，得到 \(\gg Y/L\) 条通过小素数门的实际有序表示。 [筛法基本引理，Lemma 2.5](https://www.cambridge.org/core/journals/compositio-mathematica/article/on-gaussian-primes-in-sparse-sets/A0778B21557539003BAFE5D2908444E6)

**删去大惰性因子，再直接去重。** 任何残余惰性 \(p>z\) 都强制某余量被 \(p^2\) 整除。对 \(p\le X^{1/10}\)，把该轴换成商 \(u\)，保留原窗除以 \(p^2\) 后的两个端点，并用 \(r_2(p^2u)=r_2(u)\)。若 \(v_p(h)=1\)，另一轴无平方表示。若 \(p^2\mid h\)，两轴都除以 \(p^2\)。若 \(p\nmid h\)，应用于两本原线性式 \(u,p^2u\pm h\)。修正后的 Henriot 推论 2 对 \(r_2/4\) 给出 \(O_{C_0}(Y/p^2)\)：新坏素数只多 \(p\)，缩后起点 \(\asymp X/p^2\)，窗长 \(\gg(X/p^2)^{3/4}\)，多项式系数范数 \(O(X^2)\)。对 \(p>X^{1/10}\)，直接数平方倍数并用除数界，合计 \(O_\epsilon(X^\epsilon(YX^{-1/10}+\sqrt X))\)。两轴总删除量为 \(o(Y/L)\)。留下的每条表示都是真 \(\kappa\) 对。 [Henriot，推论 2](https://arxiv.org/pdf/1102.1643#page=7)；[2014 勘误](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum_uniform_with_respect_to_the_discriminanterratum.pdf)

在 \(\mathbb Z[i]\) 中，(2) 禁的是 \(p\) 上方两个素理想中的一个。若 \(p^j\) 整除目标余量，整个小素数幂的分配因此只有一种。每轴剩余 \(p>z\) 的指数和至多 \(1/\delta\)，分配数至多 \(2^{1/\delta}\)。再计两轴单位，每个整数目标最多承载 \(16\cdot2^{2/\delta}\) 条有序表示。两表示唯一恢复 \((a,b,x,y)\)，故得到 \(\gg Y/L\) 个不同真目标。

最后沿用已证的**无权**素因子标记界 \(\sum_{n\in I_r}\kappa(n-s)\kappa(n-t)w^{K(n)}\ll_{C_0}YL^{w-2}\)。取 \(w=1\pm\eta\)，区间外的真目标为 \(o(Y/L)\)；取 \(w=1\) 给出上界。这里未用高阶表示矩作降重。


## Reproduce

Run `python3 -I -B verify.py`. This verifies all exact local shared-modulus cases, both genuine low-count short-window fixtures, and four distinct exponent congruences. The argument invoking the corrected Henriot upper bound, completed composite-modulus Kloosterman estimate and the cited [sieve fundamental lemma](https://www.cambridge.org/core/journals/compositio-mathematica/article/on-gaussian-primes-in-sparse-sets/A0778B21557539003BAFE5D2908444E6) is to be independently audited. Dependencies: #1803, #1810, #1814. The order-of-magnitude assertion is on a positive fraction of one specified native four-exponent box, not an asymptotic coefficient and not an improvement in actual zero rate.
