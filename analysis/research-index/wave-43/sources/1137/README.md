**在原 \(\Theta((\log X)^4)\) 标签矩形上，两个固定幂筛深度之间确有 \(X(\log X)^3\) 量级的漏项。** 这些漏项由真实素数 \(q\) 和一枚赋值恰为 \(1\) 的中间惯性素数认证。它们还给出一个有正有负的布尔比较下界，以及一个对任意标量归一化成立的两块障碍。

## 定理与适用范围

记 \(L=\log X\)。保留原来的两个独立标签族
\[
\begin{aligned}
h=3^c+5^d\le X/2,&\qquad (c,d)\equiv(4,d_0)\pmod{(40,360)},\\
h'=3^{c'}+5^{d'}\le X/2,&\qquad (c',d')\equiv(12,d_0)\pmod{(40,360)},
\end{aligned}
\]
其中 \(d_0=0,1\) 对应 \(n\equiv10,14\pmod{24}\)。保留所有指数标签重数。令 \(\delta=(h-h')/9\)，并取原宏观盒
\[
X^{.280}\le9A\le X^{.284},\qquad X^{.351}\le p\le X^{.355}.
\]
计数对象满足 \(b(A)=1,\ 3\nmid A\)，\(p<q\) 均为 \(3\bmod4\) 的真素数，\(n=h+9Apq\)，且 \(\gcd(Apq,|\delta|)=8\)。这里 \(b\) 是两平方的 \(0/1\) 指示。结论分别适用于整个 \((X,2X]\)，也适用于任意预先固定的子窗 \((uX,vX]\)，其中 \(1\le u<v\le2\)。

令 \(m=Apq+\delta\)。记 \(S_\xi(m)\) 为检查所有惯性素数 \(\ell\le X^\xi\) 的完整奇赋值筛。存在绝对常数 \(s_0\ge1\)，使得对任意预先固定的
\[
0<\alpha<\beta,\qquad s_0\alpha+\beta\le 17/100,
\]
在任一上述切片与子窗上，都有
\[
e:=\sum(S_\alpha-S_\beta)\asymp_{\alpha,\beta,u,v} XL^3.
\tag{1}
\]
所有 \(e\) 个元组均有 \(b(m)=0\)。下界甚至只用那些通过低深度的**不整除门**、且至少有一枚 \(X^\alpha<\ell\le X^\beta\) 满足 \(v_\ell(m)=1\) 的元组。

记 \(s=\sum S_\alpha\) 和 \(T=\sum b(m)\)。由同窗上界 \(s\ll_{\alpha,u,v}XL^3\)，可取一个与 \(X\) 无关的 \(\eta>0\)，使
\[
\sum\bigl((1-\eta)S_\alpha-b(m)\bigr)\ \ge\ e/2\ \gg XL^3.
\tag{2}
\]
这里每个真实两平方命中贡献 \(-\eta\)，失败的低深度通过点贡献 \(1-\eta\)。式 (2) 来自对两类贡献的同窗比较。

还有一个不依赖 \(\eta\) 的精确归一化障碍。按 \(E=\{S_\alpha=1,S_\beta=0\}\) 及其补集分块，允许标量 \(\lambda\) 依赖 \(X\)，则
\[
\min_{\lambda\in\mathbb R}
\max\left(
\left|\sum_E(\lambda S_\alpha-b)\right|,
\left|\sum_{E^c}(\lambda S_\alpha-b)\right|
\right)=\frac{e}{s}T.
\tag{3}
\]
两块的带符号误差分别为 \(\lambda e\) 与 \(\lambda(s-e)-T\)。以 \(s-e\) 和 \(-e\) 加权相加得到 \(eT\)，在 \(\lambda=T/s\) 取等。由 (1)，\(e/s\) 有固定正下界。因此，若 \(T\) 在某子序列上有 \(XL^3\) 量级，即使标量精确配平总量，两块误差仍是主阶。对任何固定正标量，\(E\) 上的主阶误差本身已经无条件成立。

## 证明与审计

**真实窗和模 3。** 指数类给出 \(h\equiv h'\pmod{864}\)，且 \(11\nmid h-h'\)。所以 \(96\mid\delta\)，跨侧标签数值互异。因 \(3\nmid A\) 且 \(p,q>3\)，有 \(3\nmid m\)，模 3 行可逐点删去。最大公因子门给 \(v_2(A)=3\)，又因 \(b(A)=1\)、\(pq\equiv1\pmod4\)，有 \(m\equiv8\pmod{32}\)。实际 \(q\) 窗始终取
\[
I=\left(\frac{uX-h}{9Ap},\frac{vX-h}{9Ap}\right].
\]
记右端为 \(Z\)。固定 \(u,v\) 时，\(|I|\asymp Z\)、\(Z\asymp X/(Ap)\)，且 \(Z\gg X^{.361}\)。下界的素数误差对两个端点分别控制。整窗若误把 \(X\) 算入，每个外层元组至多多一项，总影响 \(O(X^{.639}L^4)=o(XL^3)\)。复验采用左开右闭。

**保留一枚中间惯性素数。** 固定 \(h,h',A,p\)，先要求 \(\gcd(A,|\delta|)=8,\ p\nmid\delta\)。对每枚
\[
X^\alpha<\ell\le X^\beta,\quad \ell\equiv3\pmod4,\quad \ell\nmid Ap\delta
\]
要求 \(q\equiv-\delta(Ap)^{-1}\pmod\ell\)。同时，对所有惯性素数 \(r\le X^\alpha\) 要求 \(r\nmid m\)。若 \(r\mid Ap\delta\)，最大公因子门及 \(q>X^\beta\) 使该行自动满足。其余行恰排除一个可逆类，局部筛密度为 \(g(r)=1/(r-1)\)。

取筛除子水平 \(D=X^{.17-\beta}\)。每个平方自由筛除子 \(d\le D\) 与标记 \(\ell\) 合成模 \(4\ell d\) 的一个可逆类，且 \(4\ell d\le4X^{.17}<Z^{.48}\) 对充分大的 \(X\) 成立。**模数 \(4\ell d\) 唯一恢复标记 \(\ell\)**，因为 \(d\) 的素因子全在 \(X^\alpha\) 以下。因此，带最大端点的 Bombieri–Vinogradov 可在对 \(\ell\) 求和之后使用，绝对余项总和为 \(O_B(ZL^{-B})\)，没有额外乘上标记素数的个数。[Bombieri–Vinogradov 最大端点版](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/)

半维筛常数可以对整个移动族统一选取。任意素数区间的局部逆乘积由**未删行**的乘积控制，而 \(1-1/(r-1)\) 与 \(1-1/r\) 的比值为 \(1+O(r^{-2})\)。因此只需固定模 4 的 Mertens 常数。选 \(s_0\) 使基本引理的相对误差至多 \(1/2\)。由于 \(\log D/\log(X^\alpha)\ge s_0\)，标记计数的下界由
\[
\frac{\operatorname{Li}(Z)-\operatorname{Li}(\inf I)}{2}\,
\prod_{\substack{r\le X^\alpha\\r\equiv3(4),\ r\nmid Ap\delta}}
  \left(1-\frac1{r-1}\right)
\sum_{\substack{X^\alpha<\ell\le X^\beta\\\ell\equiv3(4),\ \ell\nmid Ap\delta}}
  \frac1{\ell-1}
\]
乘一个固定正因子给出。中间素数和趋于 \(\frac12\log(\beta/\alpha)>0\)。删去整除 \(Ap\delta\) 的素数只损失 \(O_\alpha(X^{-\alpha})\)，因为该乘积的大小至多为 \(X\) 的固定幂。故标记计数 \(\gg_{\alpha,\beta,u,v} Z/L^{3/2}\)。[Williams 的等差数列 Mertens 定理](https://doi.org/10.1016/0022-314X(74)90032-8) · [筛基本引理](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)

接着去掉 \(\ell^2\mid m\)。每枚标记只有一个模 \(\ell^2\) 的坏类，故即使放宽到所有整数 \(q\)，删失也至多
\[
O\!\left(Z\sum_{\ell>X^\alpha}\ell^{-2}+X^\beta\right)
=O(ZX^{-\alpha}+X^\beta)=o(Z/L^{3/2}).
\]
再去掉 \(q\mid\delta\)。这样的 \(q\) 有 \(O(1)\) 个，而每个 \(m\ll X\) 至多有 \(O_\alpha(1)\) 枚标记。用同一重数上界将标记计数换回元组计数，得到每条外层进程 \(\gg Z/L^{3/2}\) 个 \(E\) 点。

**回到全矩形。** 外层 \(\sum 1/(Ap)\asymp L^{9/2}\)，其中保留精确最大公因子门。简要说，先在固定素数上限内用 Landau 计数及容斥处理 \(A\)。排除一个整除 \(\delta\) 的分裂或惯性素数，倒数权比例分别为 \(1-1/\ell\) 或 \(1-1/\ell^2\)。大于固定 \(Y_0\) 的漏项，以真实指数周期在标签对上平均，至多占
\[
O\!\left(\frac1{\log Y_0}+\frac{\log L}{L}\right).
\]
这里用 \(\Pr(\ell\mid\delta)\ll1/\operatorname{ord}_\ell(3)+1/L\) 及 \(\operatorname{ord}_\ell(3)\gg\log\ell\)。平均有限乘积有独立于 \(Y_0\) 的正下界，因为平均 \(\sum_{\ell\mid\delta}1/\ell\) 有界。乘 \(Z\asymp X/(Ap)\) 即得 (1) 的下界。

其余方向用同窗素数幂上筛。对 \(\ell\nmid2Ap\delta\)，模 \(\ell^2\) 上，\(q\equiv0\pmod\ell\) 占 \(\ell\) 类，低深度惯性行的 \(v_\ell(m)=1\) 另占 \(\ell-1\) 类。两批互不相交。筛分母下界给每条进程 \(O(Z\Gamma(A)\Gamma(\delta)/L^{3/2})\)，其中 \(\Gamma(w)=\prod_{\ell\mid w}(1+2/\ell)\)。\(\sum b(A)\Gamma(A)/A\ll\sqrt L\)，且从同一真实标签矩形得到 \(\mathbb E\Gamma(\delta)\ll1\)。后者按整模阶数对平方自由除子分组，阶数至多 \(U\) 的除子均整除 \(\prod_{j\le U}(3^j-1)\)，其 Euler 权总和是 \((\log(2U))^{O(1)}\)，足以支付阶数倒数。故 \(s\ll XL^3\)，也就有 \(e\ll XL^3\)。[Nowak 的素数幂筛，Lemma 1](https://ftp.gwdg.de/pub/EMIS/journals/PIMB/091/8.html)

## 真实两半窗复验

在 \(X=80\,000\,000\,000\,000\)、\(A=968\)、\(p=80039\) 的原生进程中，两个实际半窗分别得到 \(S_{127}=1568,1526\)，完整布尔计数为 \(934,961\)。两半窗分别要求标量 \(934/1568\) 和 \(961/1526\) 才能配平。若共用一个标量，最小的最大绝对误差恰为 \(40782/1547\)。这是物理半窗的有限控制。式 (3) 则是按中间惯性障碍分块的渐近量级结论。

以下程序计算完整的两平方指示。因为 \(m/8\equiv1\pmod4\)，若存在奇赋值惯性素数，必有至少两枚。较小的一枚至多为 \(\sqrt{m/8}\)，所以代码中的查验上限足以确定真值。

Run `python3 -I -S -B verify.py`.

实跑输出的最后一列是有限控制中取 \(\lambda=7/8\) 的带符号误差。

```text
10 0 2411 1568 1297 934 271 438
10 1 2347 1526 1275 961 251 1497/4
14 0 2411 1568 1297 934 271 438
14 1 2347 1526 1275 961 251 1497/4
```

式 (2) 的归一化常数由证明选取。它没有给出 \(\sqrt{\alpha}\,S_\alpha-b\) 在**全窗总和**上的符号。式 (3) 给出了这种校准即使配平总和仍须面对的块间误差。真实中心化布尔相关和总体例外界仍未改变。

For clarity, in the prime-power sieve denominator take only squarefree products of primes at most Z^ε and with product below Z^(1/4). The local terms are ≥ (1+1_{p≤X^α,p≡3 mod4})/p. Normalizing the unrestricted product weights to a probability distribution gives E(log d) ≪ ε log Z, so a sufficiently small fixed ε keeps at least half of their mass below Z^(1/4). The unrestricted product has size comparable to log Z times √log X for fixed α>0; omitting bad primes costs at most Γ(A)Γ(δ) and an absolute factor for 2,p. This makes the uniformity of the upper sieve explicit.
