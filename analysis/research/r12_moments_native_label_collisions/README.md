# Collision moments over the actual 3/5 labels

**实际 \(3/5\) 标签的碰撞因子，每个固定阶矩都一致有界。** 因此，在按指数标签计重的平均下，真实光滑双指示的截止可以提高到任意 \(y=X^{o(1)}\)，平均贡献仍为 \(o(X/\log X)\)。这个平均界不可能直接换成逐位移的常数界：原生位移 \(3^c-1\) 已给出无界的碰撞因子。

## 实际标签与归一化

令 \(L=\log X\)，取
\[
 \Lambda_X=\{(c,d)\in\mathbb Z_{\ge0}^2:3^c+5^d\le2X\}.
\]
写 \(N_X=|\Lambda_X|\)，\(r_X(h)\) 为值差等于 \(h\) 的**有序指数标签对数**。于是
\[
 N_X=\frac{L^2}{\log3\,\log5}+O(L),\qquad
 H_X:=\sum_{h>0}r_X(h)=\frac{N_X^2-r_X(0)}2 .
\]
第一式是在高度 \(X\) 与 \(2X\) 的两个指数矩形间夹逼。若 \(m_X(s)\) 是值 \(s\) 的标签数，则 \(r_X(0)=\sum_s m_X(s)^2=O(L^3)\)：固定另外三个指数后，至多有一个 \(5\) 的指数补成等式。比如 \(3+25=27+1\) 的两个标签都保留。下文用
\[
 \mathbb E_X F=\frac1{H_X}\sum_{h>0}r_X(h)F(h).
\]

对 \(h>0\)，冻结乘积筛的惯性碰撞因子为
\[
 \mathcal D(h)=\prod_{\substack{p\mid h\\p\equiv3(4)}}D_p(h),
 \qquad
 D_p(h)=\frac{p^2-\omega_p(h)}{p^2-2(p-1)},\qquad
 \omega_p(h)=
 \begin{cases}p,&v_p(h)=1,\\p-1,&v_p(h)\ge2.\end{cases}
\]
令 \(\mathcal D_{\le Y}\) 只取 \(p\le Y\)。对每个固定整数 \(j\ge1\)，有
\[
 \boxed{\displaystyle \mathbb E_X\mathcal D(h)^j\ll_j1.}
\tag{1}
\]
还有一致的截断估计，令 \(a_j=3((7/5)^j-1)\)，则
\[
 \mathbb E_X\bigl(\mathcal D^j-\mathcal D_{\le Y}^j\bigr)
 \ll_j
 \frac{(1+\log\log(3Y))^{a_j}}{\log(2Y)}
 +\frac{(\log(2L))^{a_j}}{L}
 \qquad(Y\ge3).
\tag{2}
\]

## 用整个除数模数的阶控制碰撞

对所有惯性 \(p\ge3\)，
\[
 1\le D_p(h)\le1+\frac{p-1}{p^2-2p+2}\le1+\frac{6}{5p}.
\]
故 \(0\le D_p(h)^j-1\le a_j/p\)。展开乘积后，只需控制平方自由惯性除数 \(q\mid h\) 的权 \(a_j^{\omega(q)}/q\)。

对每个这样的 \(q\)，\(5\) 是单位。固定其余三个指数，剩余指数 \(d\) 满足形如 \(5^d\equiv u\bmod q\) 的条件，解集为空或是模 \(\tau(q)=\operatorname{ord}_q(5)\) 的一个类。可用指数位于长度 \(O(L)\) 的区间。于是
\[
 \frac1{H_X}\sum_{\substack{h>0\\q\mid h}}r_X(h)
 \ll \frac1{\tau(q)}+\frac1L .
\tag{3}
\]
这里控制的是整个 \(q\) 的阶。各素数的指数条件可共享周期。

关键的阶加权和收敛。若 \(\tau(q)\le K\)，则 \(q\) 的每个素因子都整除
\(F_K=\prod_{i\le K}(5^i-1)\)，且 \(\log F_K=O(K^2)\)。因此对固定 \(a>0\)，
\[
 \sum_{\tau(q)\le K}\frac{a^{\omega(q)}}q
 \le \prod_{p\mid F_K}(1+a/p)\ll_a(\log(2K))^a .
\]
最后一个界在 \(p=K^2\) 拆分。大素数的倒数和由 \(\log F_K\) 控制，小素数用 Mertens 界。按阶的二进区间求和，得到
\[
 \sum_q \frac{a^{\omega(q)}}{q\,\tau(q)}<\infty .
\]
若 \(q\) 含 \(p>Y\)，则 \(5^{\tau(q)}>Y\)，所以同一二进求和给出 (2) 的第一项。 [Romanoff 型阶加权和的相关方法](https://doi.org/10.4213/im9306e)

为控制 (3) 的端点项，先只展开 \(p\le L^2\)。其 Euler 和为 \(O_j((\log(2L))^{a_j})\)。对于 \(h\le2X\)，较大的惯性素因子的总倒数至多 \(\log(2X)/(L^2\log(L^2))\)，所以移去该临时截断的乘法损失为 \(1+O_j(1/(L\log L))\)。这证明 (1)–(2)。特别地，标签对中 \(\mathcal D(h)>U\) 的比例为 \(O_j(U^{-j})\)，每个固定 \(j\) 都成立。

**精确的固定前缀极限。** 令 \(Q_Y=\prod_{p\le Y,\ p\equiv3(4)}p^2\)，并令 \(\nu_{Q_Y}\) 为 \(3^c\) 与 \(5^d\) 在**整个模数** \(Q_Y\) 上的最终周期测度之卷积。高度标签集与以 \(X\) 为高度的内接指数矩形只差 \(O(L)\) 个标签。因此
\[
 \lim_{X\to\infty}\mathbb E_X\mathcal D_{\le Y}(h)^j
 =\sum_{u,v\bmod Q_Y}\nu_{Q_Y}(u)\nu_{Q_Y}(v)
                      \mathcal D_{\le Y}(u-v)^j .
\]
右边的零类按 \(p^2\mid u-v\) 计算，仅用于有限模平均，实际零差标签对的比例趋零。再由 (2) 令 \(Y\to\infty\)，得到全碰撞矩的极限。

## 对真实光滑双指示的改进

写
\[
 A(X,h;y)=\sum_{\substack{X<n\le2X\\P^+(n+h)\le y}}b(n)b(n+h).
\]
对任意 \(\beta(X)\to0\)，有
\[
 \boxed{\displaystyle
 \frac1{H_X}\sum_{h>0}r_X(h)A(X,h;X^\beta)=o(X/L).}
\tag{4}
\]

这里只需使用已经证明的停止乘积界，并保留其中的 \(\mathcal D(h)\)。取停止指数 \(3/4\)，小因子阈值 \(z=X^{(\log\ell)/(10\ell)}\)，其中 \(\ell=\log L\)。上一轮的两类例外贡献为 \(XL^{-3/2+o(1)}+O(X/z)\)，对 \(h\) 一致。若 \(y\le z\)，小因子例外已覆盖全部点。否则取 \(w=\log(1/\beta)\)、\(\sigma=w/\log y\)。停止倒数预算满足
\[
 \mathcal S\ll
 \beta\exp\{-3w/(4\beta)+\Gamma(y,\sigma)+2w\},
 \qquad \Gamma(y,\sigma)\ll e^w/w+1 .
\]
因此 \(\mathcal S\to0\)，只依赖 \(X,y\)。在实际端点 \((X+h)/P<k\le(2X+h)/P\) 上，商长至少为 \(X^{1/4-\beta}\)，冻结乘积筛给出主上界 \(\ll(X/L)\mathcal D(h)\mathcal S\)。应用 (1) 的一阶矩即得 (4)。未归一化的标签计数因而为 \(o(XL^3)\)。比如 \(\beta=1/\sqrt{\log\ell}\) 已比此前移动 \(h\) 的统一截止更大。 [仿射两平方组的筛法](https://emis.de/ft/23138)

同值纤维可独立处理。\(h=0\) 的真实计数至多 \(O(X/\sqrt L)\)，乘以相对于 \(N_X^2\) 的标签权 \(r_X(0)/N_X^2=O(1/L)\)，贡献为 \(O(X/L^{3/2})\)。 [Landau 渐近](https://arxiv.org/abs/2111.12662)

**原生不利位移。** 取 \(Y=c_0\log\log X\)，其中 \(c_0>0\) 充分小，令 \(c=\operatorname{lcm}_{7\le p\le Y,\ p\equiv3(4)}(p-1)\)。Chebyshev 界给出 \(\log c\ll Y\)，故 \(3^c\le X\) 对充分大的 \(X\) 成立。实际标签 \((c,0),(0,0)\) 的差 \(h=3^c-1\) 含该素数前缀。由于两种正赋值分支都满足 \(\log D_p(h)=1/p+O(p^{-2})\)，
\[
 \mathcal D(h)\gg\sqrt{\log Y}\asymp\sqrt{\log\log\log X}.
\]
所以 (4) 的增益确实来自标签平均。 [Williams，等差数列 Mertens 定理](https://doi.org/10.1016/0022-314X(74)90032-8)


Run `python replay.py` for the exact joint modular moment, finite equal-value fibre and adverse shift. The series argument uses the order of 5 modulo the entire squarefree divisor, never independent prime collisions. The actual smooth-pair consequence is a multiplicity-weighted average for subpower cutoffs, not a pointwise outcome.
