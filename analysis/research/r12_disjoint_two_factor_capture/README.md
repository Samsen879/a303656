# A disjoint two-factor switch for the actual second-axis indicator

**两个中等分裂素因子的换元，额外捕获超过 \(1.3\%\) 的全部真实第二轴点。** 这些点的 \(n+h\) 没有大于 \(X^{2/3}\) 的素因子，与此前单大素因子的换元区域完全不交。与上一轮的去重下界合并，两个机制覆盖超过 \(21.3\%\) 的真实第二轴点。新的乘积窗口也保留了第一轴平方层上界所需的指数余量。

## 不交换元定理

记
\[
 B_h(X)=\#\{X<n\le2X:b(n+h)=1\},
\]
其中 \(b\) 为真两平方指示。取分裂素数 \(\ell,e\equiv1\bmod4\)，要求
\[
 X^{a_0}<\ell\le X^{a_1},\qquad
 X^{s_0}<\ell e\le X^{s_1},\qquad \ell e\mid n+h,
\]
其中
\[
 0<a_0<a_1,\qquad 2a_1<s_0<s_1<1,\qquad
 1-s_0<a_0,\qquad s_1-a_0<2/3.
\tag{1}
\]
再令 \(N(n)\) 为 \((X^{c_0},X^{c_1}]\) 内整除 \(n\) 的分裂素数个数，假设
\[
 1-s_0<c_0<c_1<a_0,\qquad 2c_1<(s_0-a_1)/2.
\tag{2}
\]

满足乘积窗口的 \(n\) 有唯一的 \((\ell,e)\)。确实，\(e>X^{s_0-a_1}>X^{a_1}\)，而余商 \(k=(n+h)/(\ell e)\le4X^{1-s_0}<X^{a_0}\)。所以 \(n+h\) 中达到候选尺度的素因子恰为 \(\ell,e\)，两者也都只能出现一次。由 (1)，\(\ell,e,k<X^{2/3}\) 对充分大的 \(X\) 成立。这证明了与旧换元区域的严格不交性。

在满足乘积窗口的真实第二轴点上，令 \(T_j=\sum_n\binom{N(n)}j\)。对 \(j=0,1,2\)，一致于整数 \(1\le h\le2X\)，有
\[
 \frac{T_j}{B_h(X)}
   =\Phi\,\frac{\mu^j}{j!}+o(1),\qquad
 \mu=\tfrac12\log(c_1/c_0),\qquad
 \Phi=\frac14\int_{a_0}^{a_1}\int_{s_0}^{s_1}
          \frac{ds\,da}{a(s-a)\sqrt{1-s}} .
\tag{3}
\]
因此，若 \(C_h^{(2)}\) 数这些点中至少有一枚候选 \(d\) 的整数，每个整数只计一次，则
\[
 \liminf_{X\to\infty}\inf_{1\le h\le2X}\frac{C_h^{(2)}}{B_h(X)}
 \ge \Phi\max\!\left\{\mu-\frac{\mu^2}{2},\frac{\mu}{1+\mu}\right\}.
\tag{4}
\]
这两个下界分别来自逐点 Bonferroni 和 Cauchy–Schwarz。

### 保留真实端点的证明

固定 \(\ell\)，只对较大素因子 \(e\) 应用素数分布定理。对一个无序 \(j\) 元组 \(d_1,\ldots,d_j\)，设 \(q=\prod d_i\)。若 \(d_i\mid h\)，本行为空，因为这要求 \(d_i\mid k\)，而 \(k<d_i\)。其余可用行上 \(\ell k\) 是模 \(q\) 的单位，故 \(e\) 落在模 \(4q\) 的一个既约类。真第二轴权重精确为 \(b(\ell e k)=b(k)\)。

对固定 \(\ell\)，把 \((X^{s_0}/\ell,X^{s_1}/\ell]\) 分成二进区块 \(T<e\le2T\)。每块 \(k\le4X/(\ell T)\)，而 (2) 保证 \(4q\le T^{1/2-\varepsilon}\)，其中 \(\varepsilon>0\) 固定。各无序元组的模数不同。逐 \(k\) 使用 Bombieri–Vinogradov 的最大端点形式，累加误差为 \(O_A(X/\log^A X)\)，因为 \(\sum_{\ell}1/\ell=O(1)\)。主项为
\[
 \frac{\sigma_j}{2}
 \sum_\ell\int_{X^{s_0}/\ell}^{X^{s_1}/\ell}
 \frac{\displaystyle\sum_{(X+h)/(\ell t)<k\le(2X+h)/(\ell t)}b(k)}
      {\log t}\,dt,\qquad
 \sigma_j=\sum_{\substack{d_1<\cdots<d_j\\d_i\nmid h}}
                  \prod_i\frac1{d_i-1}.
\]
左右端点均来自原整数窗口。固定模素数定理给出 \(\sigma_j\to\mu^j/j!\)；被删去的 \(d_i\mid h\) 至多 \(O_{c_0}(1)\) 枚。 [Bombieri，On the large sieve](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/S0025579300005313)

商尺度 \(X/(\ell t)\ge X^{1-s_1}\)。由 Landau 渐近，真实商和一致为
\[
 (c_{\rm LR}+o(1))\,\frac{X}{\ell t\sqrt{\log(X/(\ell t))}},
 \qquad B_h(X)\sim c_{\rm LR}\frac X{\sqrt{\log X}} .
\]
令 \(a=\log\ell/\log X,\ s=\log(\ell t)/\log X\)。较大素数的积分给出 \(ds/[2(s-a)]\)，较小分裂素数的倒数和经固定模素数定理给出 \(da/(2a)\)。于是得到 (3)。 [Landau 渐近及误差](https://arxiv.org/abs/2111.12662)

### 严格的新增比例

取
\[
 (a_0,a_1,s_0,s_1,c_0,c_1)
 =\left(\frac{17}{50},\frac9{20},\frac{19}{20},
         \frac{999}{1000},\frac{11}{200},\frac3{25}\right).
\]
较大素因子的指数在 \(0.50\) 和 \(0.659\) 之间，余商上界指数为 \(0.05\)。第一轴候选素数指数从 \(0.055\) 起，二阶模数指数至多 \(0.24<0.25\)。

这里 \(77/200<\mu=\frac12\log(24/11)<1\)。由 \(a(s-a)\le1/4\)，
\[
 \Phi\ge2(a_1-a_0)\bigl(\sqrt{1-s_0}-\sqrt{1-s_1}\bigr)
       >2\cdot\frac{11}{100}\cdot\frac{191}{1000}.
\]
代入 (4) 的 Bonferroni 项，得严格下界 \(13/1000\)。上一轮超过 \(1/5\) 的捕获使用 \(e>X^{2/3}\)，故两份下界可以直接相加。

## 第一轴上界也能转移

固定 \(h>0\)。仍用此前的精确二进门和惯性平方层上界，记其局部因子为
\[
 A(h)=C_2(h)\prod_{p\equiv3(4)}\sum_{i=0}^{v_p(h)}p^{-i}.
\]
在上述新区域取 \(R=X^\gamma\)、惯性平方层截到 \(m\le X^\delta\)。如果
\[
 c_1+2\gamma+2\delta<(s_0-a_1)/2,\qquad 2\delta<1-s_1,\qquad 0<\gamma<c_0,
\]
则有
\[
 \limsup_{X\to\infty}
 \frac{V(R)\,\#\{n\text{ 被新机制捕获且 }b(n)=1\}}{B_h(X)}
 \le \Phi\,\mu\,A(h).
\tag{5}
\]
上面的具体窗口可取 \(\gamma=1/20,\ \delta=1/10000\)，模数指数为 \(0.2202<0.25\)。

转移的关键是固定 \(\ell\) 后，\(e\mapsto\ell e\) 保持所需的单位平均。\(\ell\) 与第一轴素数 \(d\) 及所有惯性模数互素，且 \(\ell\equiv1\bmod4\)。因此它也保持固定二进精度下的素数单位类。原平方层展开的模数变为
\(2^Jd\,m^2r/(m^2r,k)\)，重复系数仍由 \(3^{\omega(q)}\tau(k)^2\) 控制。逐 \(\ell\) 的误差仍只支付倒数和。原平方层尾界在商尺度 \(X/(\ell t)\ge X^{1-s_1}\) 上一致可和，因为 \(m^2\le X^{2\delta}\)。所以实际商积分保留同一个 \(A(h)\)，再由 (3) 的第一矩给出 \(\Phi\mu\)。第一轴存在多个 \(d\) 时，上界按 \(d\) 求和，仍支配去重点数。规范 \(m>X^\delta\) 的真整数尾为 \(O(X^{1-\delta})\)。


Run `python replay.py` for exact rational slack and native rectangle deduplication at h=6,12. This is a positive lower bound on capture, and a separate majorant on captured intersections only.
