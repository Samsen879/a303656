# A narrow stopping-shell bound for smooth true pairs

**保留“首次越界”条件后，光滑截止可以显著提高。** 记 \(L=\log X,\ \ell=\log L,\ t=\log\ell\)，并令
\[
 A(X,h;y)=\sum_{\substack{X<n\le2X\\P^+(n+h)\le y}}b(n)b(n+h).
\]
这里 \(b\) 是真实两平方布尔指示。得到两条结论：

- **移动 \(h\)。** 对每个固定 \(\varepsilon>0\)，取
  \[
  y=X^{\,2(\log t-1-\varepsilon)/t}.
  \]
  则对整数 \(1\le h\le2X\) 一致有
  \[
  \boxed{\displaystyle A(X,h;y)\ll_\varepsilon
      \frac XL\exp\!\left(-\frac{\varepsilon t}{3\log t}\right).}
  \]
- **固定 \(h>0\)。** 对任意 \(\beta(X)\to0\)，有
  \[
  \boxed{\displaystyle A(X,h;X^{\beta(X)})=o_h(X/L).}
  \]
  这也一致适用于惯性撞根因子有统一常数上界的位移族。

改进来自停止乘积的真实窄窗口。按最小素因子拆开后，窗口宽度抵消了先前扩大到全部大乘积时出现的小素数 Euler 因子。

## 停止乘积的倒数界

设 \(a\) 有固定正下界，\(y=X^\beta\)、\(0<\beta<a/2\)。冻结乘积的素因子均为 \((z,y]\) 内的分裂素数，保留重数。定义
\[
 \mathcal S=\sum_{\substack{P>X^a,\ P/p_{\min}(P)\le X^a\\
                   p\mid P\Rightarrow z<p\le y,\ p\equiv1(4)}}\frac1P .
\]
对 \(0<\sigma\le1/4\)，令 \(w=\sigma\log y\)，以及
\[
 \Gamma(y,\sigma)=\sum_{\substack{q\le y\\q\equiv1(4)}}\frac{q^\sigma-1}{q},
\]
其中 \(q\) 遍历素数。则
\[
 \boxed{\displaystyle
 \mathcal S\ll
 \beta\exp\{-a\sigma L+\Gamma(y,\sigma)+2w\}.}
\tag{1}
\]

证明时令 \(p=p_{\min}(P)\)，写 \(P=pQ\)。首次越界精确等价于
\[
 X^a/p<Q\le X^a,\qquad q\mid Q\Rightarrow p\le q\le y .
\]
于是 \(\log Q\ge(a-\beta)L\gg L\)。在加权和 \(\sum Q^{-1+\sigma}\) 中插入
\(\log Q=\sum_{q^j\mid Q}\log q\)，再写 \(Q=Nq^j\)。固定 \(N\) 后，\(j=1\) 的素数落在一个端点比至多 \(p\) 的区间中。Chebyshev 上界和分部求和给出
\(\sum \log q/q\ll1+\log p\)，所以一次项至多 \(O(y^\sigma\log p)\)。\(j\ge2\) 的总和有界。因此
\[
 \sum_Q Q^{-1+\sigma}
 \ll \frac{y^\sigma\log p}{L}
      \prod_{\substack{p\le q\le y\\q\equiv1(4)}}(1-q^{-1+\sigma})^{-1}.
\]
该乘积至多
\[
 O(1)\left(\frac{\log y}{\log p}\right)^{1/2}
                \exp\{\Gamma(y,\sigma)\}.
\]
其中零倾斜部分用固定模 Mertens 定理，高次素数幂的差有界。乘上 \(p^{-1+\sigma}\)，再对 \(p\) 求和。由于 \(\sum_{p\le y}\sqrt{\log p}/p\ll\sqrt{\log y}\)，得到因子 \(\log y/L=\beta\)。最后用 \(P>X^a\) 提出 \(X^{-a\sigma}\)，即得 (1)。全程保留任意重数。 [Williams，等差数列 Mertens 定理](https://doi.org/10.1016/0022-314X(74)90032-8)

## 真实整数转移与倾斜优化

取停止指数 \(a=1-\kappa\)，小素数阈值
\[
 z=X^{(\kappa/10)t/\ell}.
\]
对 \(N=n+h\)，设 \(M=\prod_{p\le z}p^{v_p(N)}\)。真 \(b(N)=1\) 时，若有惯性 \(p>z\) 整除 \(N\)，则 \(p^2\mid N\)，总共只有 \(O(X/z)\) 个点。若 \(M>X^\kappa\)，按其可能的光滑除数计数，取 \(u=t/\log z\) 得
\[
 \#\{N:\ M>X^\kappa\}
 \ll X X^{-\kappa u}\prod_{p\le z}(1-p^{-1+u})^{-1}
 \le X L^{-9+o(1)}.
\]
这里 \(\kappa uL=10\ell\)，而 Euler 乘积为 \(L^{1+o(1)}\)。后者可由 \(\sum_{p\le z}(p^u-1)/p\ll 1+\int_0^t(e^v-1)\,dv/v=O(\ell/t)\) 得到。若 \(y\le z\)，所有点已落入这个小因子例外。 [Rankin，指数加权法](https://doi.org/10.1112/jlms/s1-13.4.242)

其余点按降序取大于 \(z\) 的分裂素因子，首次越过 \(X^a\) 时停止。于是 \(P\le X^a y\)，真实商区间仍为
\[
 (X+h)/P<k\le(2X+h)/P,\qquad K=X/P\ge X^{\kappa-\beta}.
\]
若 \(\beta<\kappa\) 且此长度趋于无穷，冻结乘积筛给出
\[
 A(X,h;y)\ll X L^{-9+o(1)}+X/z+
      \frac XL\,\frac{\mathcal D(h)}{\kappa-\beta}\,\mathcal S .
\tag{2}
\]
这里 \(\mathcal D(h)\) 是惯性撞根因子。它对固定 \(h\) 有界，对 \(1\le h\le2X\) 一致为 \(O(\sqrt{\ell})\)。每条筛仍作用于 \(b(k)b(Pk-h)\)，不需要将合数 \(P\) 作为动态素数处理。 [Nowak，仿射两平方组的筛法](https://emis.de/ft/23138)

**移动 \(h\) 的下一阶截止。** 取
\(\kappa=(\log t)^{-2}\)、\(\beta=2(\log t+c)/t\)，并设 \(w=\log t+d\)，其中 \(c,d\) 固定。固定模素数倒数和经分部求和给出
\[
 \Gamma(y,\sigma)=(1+o(1))\frac{e^w}{2w}.
\]
可在 \(\sqrt y\) 拆分：低段为 \(O(e^{w/2})\)，高段由固定模 Mertens 误差转成积分 \(\tfrac12\int_{w/2}^w(e^v-1)\,dv/v\)。代入 (1)–(2)，除去 \(X/L\) 后，有效预算的对数上界为
\[
 \frac{c-d+e^d+o(1)}{2}\frac{t}{\log t}.
\]
其中 \(t/2\) 的最坏撞根损失与 \(-a\sigma L\) 的首项抵消，停止和商长度的其余前因子只支付 \(O(\log t)\)。\(e^d-d\) 在 \(d=0\) 取最小值 \(1\)。取 \(c=-1-\varepsilon\) 即得开头的一致估计。

**固定 \(h\)。** 取 \(\kappa=1/4\)。当 \(y>z\) 且 \(\beta\to0\) 时，取 \(w=\log(1/\beta)\)。Chebyshev 上界给出 \(\Gamma\ll e^w/w+1\)，而 \(a\sigma L=a w/\beta\)，所以 \(\mathcal S\to0\)。此时撞根损失有界，(2) 即给出任意亚幂光滑截止上的结论。

### 这个预算的首阶边界

在 \(a=1-(\log t)^{-2}\)、\(\beta=C\log t/t\) 且 \(C>0\) 固定时，停止乘积倒数和满足
\[
 \log\mathcal S=-(1/C+o(1))t.
\]
上界见 (1)。下界可取 \(r=\lceil(1+\rho)/\beta\rceil\)，其中 \(\rho>0\) 固定且小。让 \(r\) 枚不同分裂素数的对数指数落在中心 \((a+3/(16r))/r\)、宽度 \(c_\rho/r\) 的窄带，并令总和在 \((a+1/(8r),a+1/(4r))\)。每个因子的指数大于 \(1/(2r)\) 且小于 \(\beta\)，所以这些乘积都满足真正的停止条件。对称均匀坐标和的中央薄层保留 \(\gg_\rho1/r\) 的体积。用 \(O_\rho(r^{-2})\) 网格和固定模 Mertens 计数，删去可忽略的重复项，再除以 \(r!\)，给出 \(\gg_\rho c_\rho'{}^r/(r\,r!)\) 的倒数和。最后令 \(\rho\downarrow0\)。

另一方面，取 \(h\) 为 \(p\le c_0L\) 的惯性素数之积，其中 \(c_0>0\) 充分小，便达到 \(\mathcal D(h)\asymp\sqrt{\ell}\)。所以对所有 \(h\) 使用同一全前缀预算和最大撞根因子时，首阶临界系数确为 \(C=2\)。这是该预算的边界；实际双指示在临界线以上的大小仍未确定。


Run `python replay.py` for exact first-crossing product enumeration, multiplicity weights and native endpoint controls. The critical C=2 is for the shared stopping budget with the maximal collision factor, not a lower bound on actual pair counts.
