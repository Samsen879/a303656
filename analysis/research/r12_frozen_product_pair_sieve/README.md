# A uniform frozen-product upper-bound sieve on actual pair indicators

**上一轮用于证明遗漏下界的具体光滑族，其真实双指示贡献是 \(o(X/\log X)\)。** 该族仍有远多于 \(X/\log X\) 个真实第二轴点。绕开动态素数门槛的办法是冻结整个分裂素数乘积 \(P\)，在实际余商区间上同时筛 \(k\) 和 \(Pk-h\)。

## 冻结乘积引理

令 \(b\) 为两平方布尔指示。设 \(P\) 没有 \(3\bmod4\) 素因子，\(h\ne0\)，\(I\) 是长度 \(K\ge2\) 的真实区间，所计的 \(k,Pk-h\) 均为正。则一致于 \(P,h,I\)，
\[
 \boxed{\displaystyle
 \sum_{k\in I\cap\mathbb Z}b(k)b(Pk-h)
 \ll \frac{K}{\log(2K)}\,\mathcal D(h).}
\tag{1}
\]
这里
\[
 \mathcal D(h)=
 \prod_{\substack{p\mid h\\p\equiv3(4)}}
       \frac{1-g_h(p)}{1-2(p-1)/p^2},
 \qquad
 g_h(p)=\frac1{p^2}
 \begin{cases}
 2(p-1),&p\nmid h,\\
 p,&v_p(h)=1,\\
 p-1,&v_p(h)\ge2 .
 \end{cases}
\]
特别地，\(1\le\mathcal D(h)\ll\sqrt{\log\log X}\) 对 \(1\le h\le2X\) 一致。

**证明。** 对惯性素数 \(p\)，在模 \(p^2\) 上剔除 \(k\) 或 \(Pk-h\) 中任一者恰有赋值 \(1\) 的类。因为 \(P\) 是模 \(p^2\) 的单位，两个模 \(p\) 根在 \(p\nmid h\) 时不同，各贡献 \(p-1\) 类；在 \(v_p(h)=1\) 时，二者覆盖同一个模 \(p\) 纤维的全部 \(p\) 类；在 \(v_p(h)\ge2\) 时，两组坏类重合。由此得到表中的 \(g_h\)。所有真双指示命中都存活。

令 \(D=\lfloor K^{1/12}\rfloor\)，\(w(p)=g_h(p)/(1-g_h(p))\)，并将 \(w\) 乘法延拓到惯性平方自由整数。写 \(V(D)=\sum_{d\le D}w(d)\)，\(I_p(k)\) 为坏类指示。使用平方权重
\[
 \left[\frac1{V(D)}\sum_{d\le D}w(d)
                \prod_{p\mid d}\left(1-\frac{I_p(k)}{g_h(p)}\right)\right]^2 .
\]
在存活点上括号等于 \(1\)。各 CRT 局部因子的均值为零、平方均值为 \(1/w(p)\)，故平方主项为 \(K/V(D)\)。展开成除数权重时，每个系数的绝对值至多 \(1\)，因为 \(V(D)\ge V_{(d)}(D/d)\prod_{p\mid d}(1+w(p))\)。

对每对除数的最小公倍数 \(q\le D^2\)，坏类数至多 \(\prod_{p\mid q}2p\le q^2\)。每个剩余类的真实整数计数与长度主项相差至多 \(1\)，因此总误差为 \(O(D^6)=O(K^{1/2})\)。这个误差与 \(P\) 的大小无关。

最后只取 \(p\le D^\xi\) 的 Euler 乘积，其中 \(\xi>0\) 为充分小的绝对常数。在该乘积的归一化权重下，\(\log d\) 的期望为 \(\sum g_h(p)\log p\ll \xi\log D\)，所以至少一半的权重落在 \(d\le D\)。未碰撞的乘积 \(\prod(1-2(p-1)/p^2)^{-1}\asymp\log D\)，撞根的损失至多 \(\mathcal D(h)\)。由此 \(V(D)\gg\log D/\mathcal D(h)\)，证明 (1)。最后，\(\log\mathcal D(h)\le\sum_{p\mid h,\ p\equiv3(4)}(1/p+O(p^{-2}))\)。在 \(p=\log X\) 拆分即可得一致界。一般仿射两平方组的筛法见 Nowak；这里的应用只需模 \(p^2\) 的逐类计数和真实区间地板误差。 [Nowak，On the distribution of \(M\)-tuples of B-numbers](https://emis.de/ft/23138) [Williams，等差数列 Mertens 定理](https://doi.org/10.1016/0022-314X(74)90032-8)

## 应用于上一轮的光滑族

写 \(L=\log X,\ \ell=\log L\)。固定 \(0<\delta<1/8\)，取 \(2\le r\le\ell\) 和 \(v_r=1/r-3/(16r^2)\)。令 \(\mathcal P_r\) 为由 \(r\) 枚不同分裂素数组成的乘积集合，要求每枚素数的对数指数落在
\[
 (v_r-\delta/(2r),\,v_r+\delta/(2r)]
\]
且乘积满足 \(X^{1-1/(4r)}<P\le X^{1-1/(8r)}\)。这包含上一轮网格构造用于证明遗漏下界的全部乘积。

对每个 \(P\)，使用真实端点 \((X+h)/P<k\le(2X+h)/P\)。令 \(B_r\) 为该族内 \(b(n+h)=1\) 的点数，\(A_r\) 为其中还满足 \(b(n)=1\) 的点数。余商小于所选的每枚素数，故 \(P\) 由 \(n+h\) 的最大 \(r\) 枚素因子唯一决定。相应地，\(B_r\) 和 \(A_r\) 是以下逐乘积统计的去重总和：
\[
 \sum_k b(k),\qquad \sum_k b(k)b(Pk-h).
\]

对 \(K=X/P\)，有 \(\log K\asymp L/r\)。Landau 渐近一致给出第一项 \(\gg K/\sqrt{\log K}\)。另一方面，整个素数带的倒数和至多 \(\delta\)，对充分大的 \(X\) 一致于 \(r\le\ell\)。这是因为带宽为 \(\delta/r\)，左端至少 \(3/(4r)\)，固定模素数定理给出主项至多 \(2\delta/3\)。因此 \(\sum_{P\in\mathcal P_r}1/P\le\delta^r/r!\)。将 (1) 逐乘积应用，得到
\[
 \boxed{\displaystyle
  A_r\ll \frac{X}{L}\,\mathcal D(h)\frac{r\delta^r}{r!},
  \qquad
  \frac{A_r}{B_r}\ll \mathcal D(h)\sqrt{\frac rL}.}
\tag{2}
\]
两式对 \(1\le h\le2X\) 一致。若 \(r\sim A\ell/\log\ell\) 且 \(0<A<1/2\)，则上一轮的下界和 (2) 分别给出
\[
 B_r\ge X L^{-1/2-A-o(1)}\gg X/L,\qquad
 A_r\le X L^{-1-A+o(1)}=o(X/L).
\]
所以这批第二轴遗漏仍然很大，但它本身并不构成同尺度的双指示障碍。冻结乘积引理还给出一个可转移的充分条件：对任意这样的分裂乘积族，若 \(\mathcal D(h)\sum_P L/[P\log(2X/P)]=o(1)\)，且每行 \(X/P\ge2\)，其双指示贡献就是 \(o(X/L)\)。


The particular smooth family from #304 proves a second-axis missed-mass obstruction, but its own actual first-and-second-axis intersections are now shown negligible. This does not classify the rest of the smooth points. Run `python replay.py` for native endpoints and 100 independent exact collision cases.
