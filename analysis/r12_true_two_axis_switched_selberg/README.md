# True two-axis switched Selberg means with a co-root product

**双轴换元有一个可证明的分解，但两个实际单轴边际之间有非平凡的共根因子。** 第二轴的支撑可以超过商尺度 \(K\) 的平方根。以惯性截断 \(Y=3\) 为例，原生位移 \(6\) 的归一化双轴均值严格小于独立边际乘积，位移 \(42\) 则严格大于。两者的极限因子之比恰为 \(6/5\)。

## 定理

固定 \(Y\ge2\)，令 \(\mathcal P=\{p>Y:p\equiv3\bmod4\}\)。在由 \(\mathcal P\) 组成的平方自由整数上，令
\[
w(r)=\prod_{p\mid r}(p-1)^{-1},\qquad
V(R)=\sum_{r\le R}w(r),\qquad
W_R(m)=\left(\sum_{\substack{r\mid m\\r\le R}}
 \frac{\mu(r)r w(r)V_{(r)}(R/r)}{V(R)}\right)^2.
\]
这里 \(V_{(r)}\) 只计与 \(r\) 互素的项，其余系数为零。

取
\[
E=X^\beta,\quad D=X^\alpha,\quad K=X/E,\quad
R_1=X^\gamma,\quad R_2=K^\theta,
\]
其中
\[
0<1-\beta<\alpha,\qquad 0<\gamma<\alpha,\qquad
\alpha+2\gamma<\beta/2,\qquad 0<\theta<\beta/(1-\beta).
\]
在实际集合
\[
\mathcal R_h=\{(d,e,n):D<d\le2D,\ E<e\le2E,\ d,e\in\mathcal P,\ 
                 X<n\le2X,\ d\mid n,\ e\mid n+h\}
\]
上，记 \(M_0=|\mathcal R_h|\)，\(M_1,M_2\) 为分别加权 \(W_{R_1}(n),W_{R_2}(n+h)\) 的和，\(M_{12}\) 为两权重乘积之和。固定任意有限素数集 \(\mathcal H\subset\mathcal P\)。对所有 \(1\le h\le2X\) 且 \(\{p\in\mathcal P:p\mid h\}\subseteq\mathcal H\)，一致有
\[
\boxed{\quad
 M_1=(1+o(1))\frac{M_0}{V(R_1)},\qquad
 M_{12}=(\mathfrak S_Y(h)+o(1))\frac{M_2}{V(R_1)},\qquad
 \frac{M_{12}M_0}{M_1M_2}=\mathfrak S_Y(h)+o(1),
 \quad}
\]
其中
\[
\mathfrak S_Y(h)=
 \prod_{p\in\mathcal P}\left(1+\frac{p\mathbf1_{p\mid h}-1}{(p-1)^2}\right).
\]
\(\theta\) 可在上述开区间的任意固定紧子区间变动。例如 \((\beta,\alpha,\gamma,\theta)=(4/5,1/4,1/20,3/4)\) 给出 \(R_2=X^{3/20}=K^{3/4}\)。这超过逐项计算第二轴地板误差所用的 \(\beta+2\log_X R_2<1\) 范围。

## 证明

**把第一轴换成商变量上的单位平均。** 写 \(W_{R_1}(n)=\sum_{r\mid n}\rho(r)\)，其中 \(r\le R_1^2\) 平方自由，\(|\rho(r)|\le3^{\omega(r)}\)。这个界来自每个素因子在两个除数中的三种分配，以及 \(|\lambda_d|\le1\)。

换元 \(n+h=ke\)。有 \(e>R_2\)、\(k\le4K<d\)，因此第二轴权重为 \(W_{R_2}(k)\)。对每个 \(r\) 置 \(r_0=(r,h),\ r_1=r/r_0\)。条件 \(r\mid ke-h\) 精确要求 \(r_0\mid k\) 与 \((k,r_1)=1\)，然后给 \(e\) 一个模 \(r_1\) 的既约类。特别地，**共同根 \(p\mid r_0\) 强制 \(p\mid k\)，并不向 \(e\) 增加模 \(p\) 条件**。连同 \(d\mid ke-h\) 与 \(e\equiv3\bmod4\)，素数模数是 \(4dr_1\)。

令 \(G_{1,h}(k)=V(R_1)\mathbb E_u W_{R_1}(uk-h)\)，其中 \(u\) 在第一轴所涉素数的单位类上取 CRT 均匀平均。Bombieri–Vinogradov 给出
\[
 M_{12}
 =\frac1{2V(R_1)}\sum_d\frac1{d-1}
   \int_E^{2E}
   \sum_{(X+h)/t<k\le(2X+h)/t}
      W_{R_2}(k)G_{1,h}(k)\,\frac{dt}{\log t}
   +O_A(X/\log^A X).
\tag{1}
\]
这里右侧保留了原来的两个端点。具体地，\(d>\max\mathcal H\) 时 \(d\nmid h\)；\(d\) 也是 \(dr_1\) 中唯一大于 \(R_1\) 的素因子。固定 \(k\)，模数的权重至多 \(O_{\mathcal H}(3^{\omega(4dr_1)})\)。对最大端点误差 \(\mathcal E_q\)，用 Cauchy 将 \(\sum 3^{\omega(q)}\mathcal E_q\) 分成无权的 Bombieri–Vinogradov 和，以及由 \(\mathcal E_q\ll E/\varphi(q)\) 控制的平方权重和。模数上限比 \(E^{1/2}\) 小固定幂。最后 \(\sum_{k\le4K}W_{R_2}(k)\ll K(\log K)^C\)，因为 \(W_{R_2}(k)\le4^{\omega(k)}\)。这就给出任意固定 \(A\) 的误差。 [Bombieri，On the large sieve](https://doi.org/10.1112/S0025579300005313)

**单位平均可以逐素数精确对角化。** 置 \(H_p(k)=1-p\mathbf1_{p\mid k}\)，\(H_q=\prod_{p\mid q}H_p\)。将 \(V(R)W_R\) 展开成 \(\sum_q b_R(q)H_q\)。由最优振幅的展开 \(V(R)A_R=\sum_{\ell\le R}w(\ell)H_\ell\) 和 \(H_p^2=(p-1)+(2-p)H_p\)，得到
\[
 b_R(q)=\frac1{V(R)}
 \sum_{abc=q} w(ab)\!
    \prod_{p\mid c}\frac{2-p}{(p-1)^2}
    V_{(q)}\!\left(\frac R{c\max(a,b)}\right).
\]
因而 \(b_R(1)=1,\ |b_R(q)|\le3^{\omega(q)}w(q)\)，且对固定 \(q\)，\(b_R(q)\to w(q)\)。最后一步用 \(V_{(q)}(R/C)/V(R)\to\prod_{p\mid q}(1-1/p)\)，再对每个 \(p\mid q\) 合并三种分配。该极限也可由固定有限个 Euler 因子删去后的半维渐近直接得到。 [Granville–Koukoulopoulos，定理 1](https://doi.org/10.1007/s11139-018-0119-3)

对均匀单位 \(u\bmod p\)，直接计数有
\[
\mathbb E_u H_p(uk-h)
  =H_p(k)\frac{p\mathbf1_{p\mid h}-1}{p-1}.
\]
从而
\[
 G_{1,h}(k)=\sum_q b_{R_1}(q)H_q(k)
    \prod_{p\mid q}\frac{p\mathbf1_{p\mid h}-1}{p-1}.
\tag{2}
\]
对所有 \(Z\ge\max\mathcal H\)，删去含 \(p>Z\) 的项，其逐点误差至多
\[
 C_{\mathcal H} B_3(k)
 \left(\sum_{p>Z}\frac1{(p-1)^2}
             +\sum_{\substack{p>Z\\p\mid k,\ p\in\mathcal P}}\frac1{p-1}\right),
 \qquad B_j(k)=\prod_{\substack{p\mid k\\p\in\mathcal P}}
                    (1+j/(p-1)).
\tag{3}
\]
这是对 (2) 的绝对 Euler 展开作并集上界。共同根全部留在固定前缀中。

**在实际第二轴权重下控制 (3)。** 令 \(L=\log(4K)\)。所需的商尺度估计是，对每个固定 \(j\ge0\)，
\[
\begin{aligned}
&\sum_{k\le4K} B_j(k)W_{R_2}(k)\ll K/\sqrt L,\\
&\sum_{\substack{k\le4K\\p\mid k}} B_j(k)W_{R_2}(k)=o(K/\sqrt L)
                       &&(p\in\mathcal P\text{ 固定}),\\
&\lim_{Z\to\infty}\limsup_{K\to\infty}
 \frac{\sqrt L}{K}\sum_{k\le4K} B_j(k)W_{R_2}(k)
           \sum_{\substack{p>Z\\p\mid k,\ p\in\mathcal P}}\frac1p=0.
\end{aligned}
\tag{4}
\]
以下是从单轴实频率估计到 (4) 的额外步骤。

- 在硬截断核的双除数估计中，以 \(\sum_{k\le4K,\,r\mid k}B_j(k)\ll (K/r)B_j(r)\) 代替整数倍数计数。该界来自 \(B_j(rm)\le B_j(r)B_j(m)\) 和 \(\sum_{m\le x}B_j(m)\ll x\)。因此原来的 \(O(K\log L/L^{3/2})\) 平方误差保留。分解两个除数为 \(ga,gb\) 后，自由变量的对数箱只多出局部 \(1+O_j(1/p)\) 权重，箱质量仍为 \(O_j((1+\ell)^{-1/2})\)。
- 实频率高尾的归一化平方误差仍是 \(O_j(T^{-1/16})\)，阈值为 \(T/L\)。在非负乘法函数均值估计里，\(B_j\) 对两频率素数和只增加 \(O_j(\sum p^{-2})\)。当 \(s_k=\prod_{p\mid k,p\in\mathcal P}p>1\)，低频振幅至多 \(C_T\log p_{\min}/L\)。在 \(s_k=1\) 的层上，直接保留真权重 \(1\)。
- 对 \(p\le\sqrt K\) 加上 \(p\mid k\)，写 \(k=pm\)。在 \(p_{\min}>e^u\) 的限制下，计数的乘法均值上界为 \(\ll_j K(p\sqrt L)^{-1}(L/(1+u))^{1/2}\)。用 \(2u/L^2\) 对 \(0\le u\le L\) 积分，得到低频平方和的上界 \(O_{j,T}(K/(p\sqrt L))\)。对固定 \(p\) 还可直接用 \(\log p_{\min}\le\log p\)，得到 \(o(K/\sqrt L)\)。对 \(p>Z\) 按 \(1/p\) 求和得到 \(\sum_{p>Z}p^{-2}\) 的尾界。超过 \(\sqrt K\) 的素因子至多两枚。回到高频和硬截断误差时，\(B_j(k)\sum_{p\mid s_k}1/p\ll_j B_{j+4}(k)\)，所以可先固定 \(T\) 取 \(K\to\infty\)，随后取 \(Z\to\infty\)，最后令 \(T\to\infty\)。

由 (3)–(4)，可以在真实商区间上先保留固定前缀。前缀下 \(W_{R_2}\) 的质量渐近集中在所有保留素数都不整除 \(k\) 的整数上，所以各 \(H_p(k)=1\)。令 \(R_1\to\infty\) 后，(2) 的前缀正是 \(\mathfrak S_Y(h)\) 的前缀乘积。于是对 \(I\subseteq[K/2,4K]\) 一致有
\[
 \sum_{k\in I}W_{R_2}(k)G_{1,h}(k)
 =\mathfrak S_Y(h)\sum_{k\in I}W_{R_2}(k)+o(K/\sqrt L).
\]
对 \(W_{R_2}\) 换成 \(1\) 的情况，(3) 的尾用无权倍数计数即可；前缀各 \(H_q\) 的整数均值在 \(q>1\) 时为零，故 \(\sum_{k\in I}G_{1,h}(k)=|I\cap\mathbb Z|+o(K)\)。将两式代入 (1)，并分别对 \(M_2,M_0\) 用无第一轴的同一换元。积分内区间长度为 \(X/t\ge K/2\)，而避开 \(\mathcal P\) 的整数在该区间贡献 \(\gg K/\sqrt L\) 的第二轴权重。这保证所有相对误差成立。

对 \(Y=3\)，\(h=6\) 无保留的共同根，故 \(\mathfrak S_3(6)<1\)。\(h=42\) 额外保留共根 \(7\)，因此 \(\mathfrak S_3(42)=(6/5)\mathfrak S_3(6)>1\)。最后一个严格不等式可用 \(\mathfrak S_3(6)\ge1-\sum_{j\ge0}(6+4j)^{-2}\ge67/72\) 核对。两个位移分别是 \((27+5)-(1+25)\) 和 \((27+25)-(9+1)\)。

## 精确复验

用 \(Y=3,\ R_1=R_2=11\) 的两枚小素数权重。脚本比较原 CRT 与真实换元区间的全部三元组，并在模 \(77\) 上逐点核对单位平均和共根规则。


Run `python3 -B verify.py` for exact CRT/direct native comparisons and an independent prime-wise test of the co-root eigenvalues. Analytic proof uses earlier one-axis hard-cutoff and Fourier estimates with a bounded harmonic Euler-product weight. It does not assert independence of the integer axes.

For the coefficient bound in the first expansion, \(\sum_{m\le R/d,(m,d)=1}w(m)\prod_{p\mid d}(1+w(p))\le V(R)\), by considering the disjoint products \(m b\) with \(b\mid d\). Since the product is \(d\,w(d)\), this proves \(|\lambda_d|\le1\). In the \(H_q\) expansion the two local ways of taking a prime only once have combined coefficient \(2/(p-1)\); the shared way contributes \((2-p)/(p-1)^2\). Deleting the prime from the truncated \(V\) contributes the asymptotic factor \((p-1)/p\), giving the claimed limit exactly \(1/(p-1)\). The restriction on common inert factors keeps both the BV modulus multiplicities and the weighted Euler tails within the stated fixed constants.

In the finite CRT control, each unit reindexes \(k\) without changing \(W(k)\), and \(k\mapsto-k\) replaces a minus shift by the corresponding plus shift. The real asymptotic factor, unlike the small finite ratio, has the exact relative value \(6/5\) between \(h=42\) and \(h=6\). No complete two-square correlation bound is changed.
