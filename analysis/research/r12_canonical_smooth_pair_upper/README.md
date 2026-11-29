# Canonical frozen-product upper bound for an entire growing smooth region

**规范停止规则可以控制整个指定的光滑区域。** 记 \(L=\log X,\ \ell=\log L\)，\(b\) 为两平方布尔指示。无条件有
\[
\boxed{\displaystyle
\sup_{1\le h\le2X}
\sum_{\substack{X<n\le2X\\ P^+(n+h)\le X^{1/(4\log\ell)}}}
 b(n)b(n+h)
 \ll \frac{X}{L\sqrt{\ell}} .}
\tag{1}
\]
这里 \(h\) 取整数。截止 \(X^{1/(4\log\ell)}\) 最终大于上一轮的 \(X^{C\log\ell/\ell}\)，对任意固定 \(C>0\) 都成立。在上一轮的截止上，同一证明还给出 \(O_{C,\epsilon}(X L^{-1-1/C+\epsilon})\)。

## 规范停止与两个例外

取
\[
 z=X^{(\log\ell)/(10\ell)},\qquad y=X^{1/(4\log\ell)}.
\]
对真第二轴点 \(N=n+h\)，写 \(M=\prod_{p\le z}p^{v_p(N)}\)。先处理两个例外。

- 若有惯性素数 \(p>z\) 整除 \(N\)，则 \(p^2\mid N\)。这样的整数至多 \(O(X/z)\) 个。
- 若 \(M>X^{1/4}\)，则 \(N\) 有一个超过 \(X^{1/4}\) 的 \(z\)-光滑除数。这样的整数至多 \(X L^{-3/2+o(1)}\) 个。证明见下。

其余点中，所有大于 \(z\) 的素因子都是分裂素数。按降序**带重数**列出这些因子，取乘积首次超过 \(X^{3/4}\) 的前缀 \(P\)。停止必然发生，因为全部大因子的乘积为 \(N/M>X^{3/4}\)。相同素数重复出现时依次乘入，所得整数 \(P\) 唯一。并且
\[
 X^{3/4}<P\le X^{3/4}y,\qquad
 X^{1/4}/y\le K=X/P<X^{1/4}.
\tag{2}
\]
所以即使冻结整个合数 \(P\)，余商区间仍有正幂长度。实际端点始终是
\[
 (X+h)/P<k\le(2X+h)/P .
\]

**小素因子部分的尾界。** 对 \(M'\le4X\)，区间内 \(M'\mid n+h\) 的点数至多 \(5X/M'\)。取 \(\sigma=10\ell/L\)，则
\[
 \sum_{\substack{M'>X^{1/4}\\P^+(M')\le z}}\frac1{M'}
 \le X^{-\sigma/4}\prod_{p\le z}(1-p^{-1+\sigma})^{-1}
 \le L^{-3/2+o(1)}.
\]
最后一步中，\(X^{-\sigma/4}=L^{-5/2}\)。Euler 乘积的对数为至多 \(\ell+o(\ell)\)。具体地，高次素数幂的贡献有界，零倾斜的一次项为 \(\log\log z+O(1)\)。用 Chebyshev 上界对 \(\sum_{p\le z}(p^\sigma-1)/p\) 按单位对数区间求和，得到
\[
 \ll 1+\int_0^{\sigma\log z+O(\sigma)}\frac{e^u-1}{u}\,du
 \ll \ell/\log\ell,
\]
因为 \(\sigma\log z=\log\ell\)。这是对所有这样的光滑除数计数，未向真双指示额外收费。 [Rankin，光滑数估计所用的指数加权方法](https://doi.org/10.1112/jlms/s1-13.4.242)

## 带重数的倒数预算与真实双指示

记 \(\Omega(P)\) 为带重数的素因子数。由 (2) 及 \(p\le y\)，每个停止乘积都有 \(\Omega(P)\ge3\log\ell\)。因此把所有可能的前缀扩大到全乘积族后，
\[
 \sum_P\frac1P
 \le 2^{-3\log\ell}
 \prod_{\substack{z<p\le y\\p\equiv1(4)}}(1-2/p)^{-1}
 \ll \ell^{\,1-3\log2}.
\tag{3}
\]
几何 Euler 因子将重复素因子全部计入。最后一步来自
\[
 \sum_{\substack{z<p\le y\\p\equiv1(4)}}\frac1p
 =\tfrac12\log\frac{\log y}{\log z}+O(1)
 \le\tfrac12\log\ell+O(1),
\]
而二次及以上项合计为 \(O(1/z)\)。 [Williams，等差数列 Mertens 定理](https://doi.org/10.1016/0022-314X(74)90032-8)

应用已核验的冻结乘积界。对没有惯性素因子的 \(P\)，实际长度 \(K=X/P\) 上
\[
 \sum_{(X+h)/P<k\le(2X+h)/P} b(k)b(Pk-h)
 \ll \frac{K}{\log K}\,\mathcal D(h),
 \qquad \mathcal D(h)\ll\sqrt{\ell}.
\]
其一致性来自模惯性 \(p^2\) 的坏类计数。两根不相撞、\(v_p(h)=1\)、\(v_p(h)\ge2\) 时，坏类数分别为 \(2(p-1),p,p-1\)。Selberg 平方取支撑 \(K^{1/12}\)，真实端点的总地板误差为 \(O(K^{1/2})\)，与 \(P\) 的大小无关。撞根损失的对数至多 \(\sum_{p\mid h,\ p\equiv3(4)}(1/p+O(p^{-2}))\)，故对全部 \(h\le2X\) 得到所述一致界。 [Nowak，仿射两平方组的筛法](https://emis.de/ft/23138)

对一个固定 \(P\)，扩大到整条商区间只会增大上界。由 (2)，\(\log K\gg L\)。求和 (3) 后，主贡献为
\[
 \ll \frac XL\,\ell^{3/2-3\log2}\ll\frac{X}{L\sqrt{\ell}},
\]
因为 \(3\log2>2\)。两个例外比这更小，故得 (1)。

对旧截止 \(y=X^{C\log\ell/\ell}\)，将停止位置改为 \(X^{1-\kappa}\)，其中 \(\kappa>0\) 固定且足够小。取 \(z=X^{B\log\ell/\ell}\)，\(B<C\) 足够小。小因子例外同理为 \(X L^{1-\kappa/B+o(1)}\)。此时 \((z,y]\) 的分裂素数倒数和是 \(O_{B,C}(1)\)，而 \(\Omega(P)\ge r_0=\lceil(1-\kappa)\ell/(C\log\ell)\rceil\)。在 (3) 中用与 \(r_0\) 成比例的加权参数替换 \(2\)，得到 \(\sum_P1/P\le \exp(-r_0\log r_0+O(r_0))=L^{-(1-\kappa)/C+o(1)}\)。先选 \(\kappa/C<\epsilon\)，再将 \(B\) 取得足够小，就得到开头的旧尺度上界。


Run `python replay.py` for exact canonical assignments, repeated prime factors and actual integer interval endpoints. This is an upper bound for true pairs in the specified smooth region, uniform over the displayed h range, not the full pair problem.
