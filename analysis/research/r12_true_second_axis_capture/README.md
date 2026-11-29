# True second-axis capture and a rigorous barrier for split-prime switching

**在真实两平方第二轴上，可以无重叠地捕获超过 \(20\%\) 的点；整个允许的分裂素数换元区域也只能捕获不到 \(43.1\%\)。** 上界允许依实际 \(e\) 选择第一轴素数 \(d\)，并包含指数余量趋零的边界。分母是 \(X<n\le2X\) 中实际满足 \(b(n+h)=1\) 的整数数目。

## 定理

记
\[
 B_h(X)=\#\{X<n\le2X:b(n+h)=1\},
\]
其中 \(b\) 为两平方的真布尔指示。令 \(C_\eta(X,h)\) 数同一集合中存在分裂素数 \(d,e\equiv1\bmod4\)，满足
\[
 e\mid n+h,\qquad d\mid n,\qquad
 \frac{X^{1+\eta}}e<d< e^{1/2}X^{-\eta}
\tag{1}
\]
的整数。每个整数只计一次。无条件有
\[
\boxed{\begin{aligned}
 \liminf_{X\to\infty}\inf_{1\le h\le2X}
    \frac{C_{1/1000}(X,h)}{B_h(X)}
    &\ge L_{1/1000}>\frac15,\\
 \limsup_{X\to\infty}\sup_{1\le h\le2X}
    \frac{C_0(X,h)}{B_h(X)}
    &\le U<\frac{431}{1000}.
\end{aligned}}
\]
其中 \(h\) 取整数，并且
\[
\begin{aligned}
 L_\eta&=\int_0^{\sqrt{(1-4\eta)/5}}
  \frac{g\!\left(\tfrac12\log\frac{1-t^2}{4(t^2+\eta)}\right)}{1-t^2}\,dt,
 &g(u)&=
 \begin{cases}
 u-u^2/2,&0\le u\le1,\\
 u/(1+u),&u\ge1,
 \end{cases}\\
 U&=\int_0^{1/\sqrt3}
 \frac{\min\{1,\tfrac12\log((1-t^2)/(2t^2))\}}{1-t^2}\,dt .
\end{aligned}
\]
下文的有理数复验证明 \(L_{1/1000}\ge0.200810737655\) 和 \(U\le0.430856799991\)。

条件 (1) 强制 \(e>X^{(2+4\eta)/3}\)。因 \(n+h\le4X\)，这样的 \(e\) 至多一个。再选满足条件的最小 \(d\)，得到按 \((e,d)\) 的实际不交分解。此前分裂素数上界桥所允许的任意固定有限组指数矩形，最终都落在 \(\eta=0\) 的区域内。

## 可转移的阶乘矩公式

固定 \(1/2<b_0<b_1<1\)，让 \(e\) 遍历 \((X^{b_0},X^{b_1}]\) 内的分裂素数。令 \(N(n)\) 为 \((X^{a_0},X^{a_1}]\) 内整除 \(n\) 的分裂素数个数。对固定整数 \(j\ge1\)，假设
\[
 1-b_0<a_0<a_1,\qquad j a_1<b_0/2 .
\]
在真实 \(b(n+h)=1\) 且存在该区间内 \(e\mid n+h\) 的点上，记 \(T_j=\sum_n\binom{N(n)}j\)。则一致于 \(1\le h\le2X\)，
\[
 \frac{T_j}{B_h(X)}
 =\Psi(b_0,b_1)\frac{\mu^j}{j!}+o(1),\qquad
 \mu=\tfrac12\log(a_1/a_0),\qquad
 \Psi(b_0,b_1)=\frac12\int_{b_0}^{b_1}\frac{d\beta}{\beta\sqrt{1-\beta}} .
\tag{2}
\]
\(j=0\) 的公式只需 \(b_0>1/2\)。

换元 \(n+h=ek\)。因为 \(e\equiv1\bmod4\)，有精确等式 \(b(ek)=b(k)\)。固定一个无序 \(j\) 元组，令 \(q=\prod_i d_i\)。若某个 \(d_i\mid h\)，该行为空，因为 \(k\le4X^{1-b_0}<d_i\)。其余行中 \(ek\equiv h\bmod q\) 与 \(e\equiv1\bmod4\) 给出模 \(4q\) 的一个既约类。不同无序元组给出不同模数。

将 \(e\) 分成二进区块 \(T<e\le2T\)。逐个 \(k\) 对实际的 \(e\) 区间用最大端点形式的 Bombieri–Vinogradov。每块的模数上限比 \(T^{1/2}\) 小一个固定幂，且 \(k\le4X/T\)，故合并误差为 \(O_A(X/\log^A X)\)。主项是
\[
 \frac12\sum_{\substack{d_1<\cdots<d_j\\d_i\nmid h}}
 \prod_i\frac1{d_i-1}
 \int_{X^{b_0}}^{X^{b_1}}
 \frac{\displaystyle\sum_{(X+h)/t<k\le(2X+h)/t} b(k)}{\log t}\,dt .
\]
这保留了两个真实商端点。固定模素数定理给出外层和 \(\mu^j/j!+o(1)\)，因为删去的 \(d_i\mid h\) 至多 \(O_{a_0}(1)\) 个，重复素数项由 \(\sum_{d>X^{a_0}}d^{-2}\) 控制。Landau 渐近给出内和 \((c_{\rm LR}+o(1))X/(t\sqrt{\log(X/t)})\)，而 \(B_h(X)\sim c_{\rm LR}X/\sqrt{\log X}\)，两者都对所述 \(h\) 一致。代入 \(t=X^\beta\) 即得 (2)。 [Bombieri，On the large sieve](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/S0025579300005313) [Landau 渐近及误差](https://arxiv.org/abs/2111.12662)

## 从矩到去重捕获

**下界。** 当 \(2a_1<b_0/2\)，去重计数至少为 \(T_1-T_2\)，也至少为 \(T_1^2/(T_1+2T_2)\)。前者是逐点 Bonferroni，后者是 Cauchy–Schwarz。代入 (2)，每个 \(e\) 区间的条件捕获率下界为
\(\max\{\mu-\mu^2/2,\mu/(1+\mu)\}=g(\mu)\)。在 \(\beta=\log e/\log X\) 的细分区间上，取安全内接的 \(d\) 指数区间，左端趋向 \(1-\beta+\eta\)，右端从下方趋向 \(\beta/4\)。不同 \(e\) 区间互不重叠。先对固定有限细分取 \(X\to\infty\)，再细化并让端点趋近 \(1\)。用 \(t=\sqrt{1-\beta}\) 化简，得到 \(L_\eta\)。

**上界和边界。** 对固定 \(\eta>0\)，在紧的 \(\beta\) 区间内细分到宽度小于 \(\eta\)，用安全外接的 \(d\) 区间计算 \(T_1\)。去重计数同时受 \(T_0,T_1\) 控制。细分趋细后，条件上界至多
\[
 \min\!\left\{1,\left[\tfrac12\log\frac{\beta}{2(1-\beta)}\right]_+\right\}.
\]
这里外接区间仍满足 \(a_0>1-b_0,\ a_1<b_0/2\)。

移除 \(\eta\) 余量时，只需控制两条边界带。先限制 \(e\le X^{1-\lambda}\)，其中 \(0<\lambda<1/6\) 固定。在每块 \(T<e\le2T\)，两带分别包含于
\[
 X/(2T)<d\le X^{1+\eta}/T,\qquad
 T^{1/2}X^{-\eta}\le d\le(2T)^{1/2}.
\]
保留 \(d<\sqrt e\) 后，模 \(4d\ll\sqrt T\)。对 \(d\nmid h\)，Brun–Titchmarsh 给出每个 \(k,d\) 的素数上界 \(O(T/(d\log T))\)。每条带的 \(\sum_d1/d\) 为 \(O_\lambda(\eta+1/\log X)\)，而 \(\sum_{k\le4X/T}b(k)\ll_\lambda X/(T\sqrt{\log X})\)。求和所有二进块，边界带贡献为 \(O_\lambda(\eta B_h(X))+o(B_h(X))\)。若 \(d\mid h\)，则 \(d\mid k\)，并且该范围内 \(d\gg X^\lambda\)。每块至多 \(O_\lambda(1)\) 个这样的 \(d\)，直接数倍数的总贡献为 \(o(B_h(X))\)。 [Montgomery–Vaughan，Brun–Titchmarsh 区间界](https://doi.org/10.1112/S0025579300004708)

最后 \(e>X^{1-\lambda}\) 蕴含 \(k\le4X^\lambda\)。即使省略 \(d\) 条件，素数上界和分部求和也给出
\[
 \ll \frac X{\log X}\sum_{k\le4X^\lambda}\frac{b(k)}k
 \ll (\sqrt\lambda+o(1))B_h(X).
\]
先令 \(\eta\downarrow0\)，再令 \(\lambda\downarrow0\)，得到 \(U\)。因此边界再加密也无法将这个换元区域变成全覆盖。


Run `python replay.py` for rational integral enclosures and exact native h=6,12 pointwise deduplication. Bounds are normalized by all true second-axis points and do not measure the unrestricted double-indicator correlation.
