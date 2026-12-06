**冻结整条 3 进指数坐标后，#447 的森林障碍仍然成立。** 对任意预先固定的有限素数坐标集，即使冻结这些坐标的全部位，也存在一个避开前缀和冻结集、共同读取另一条指数坐标的正密度原生 3/5 尾行族。只要组内按剩余阶坐标分离、边返还仍受 \(d_i d_j\) 限制，对任意 \(Y(X)\to\infty\)，每个固定模 \(216\) 切片中能取得正证书的实际目标比例趋于零。分组、森林和冻结值都可以随目标选择。此结论扩展了 [#447 的模 3 障碍，固定版本](https://github.com/Samsen879/a303656/blob/17b5895/analysis/tilted_forest_scaling_barrier/README.md)。

### 避开任意固定冻结集的尾行族

沿用模 \(64\cdot27\) 的核心相位 \(c=c_0+16u,\ d=d_0+144v\) 和原四个加权前缀块。四块的两轴剩余周期是 \((315,35),(11,11),(23,23),(29,29)\)。核心与前缀周期用到的奇素数是 \(F_0=\{3,5,7,11,23,29\}\)。对任意固定的冻结素数集 \(S\)，置 \(F=F_0\cup(S\setminus\{2\})\)，选一个奇素数 \(\ell\notin F\)。考虑
\[
\mathcal P_{\ell,F}=\left\{p>71:
\begin{array}{l}
p\ \text{为素数},\quad p\nmid 4\ell\prod_{r\in F}r,\quad
p\equiv3\pmod4,\quad p\equiv1\pmod\ell,\\
p\not\equiv1\pmod r\quad(r\in F),\qquad
3^{(p-1)/\ell}\not\equiv1\pmod p
\end{array}\right\}.
\]
每行的剩余阶 \(a_p=\operatorname{ord}_p(3^{16})\) 和 \(b_p=\operatorname{ord}_p(5^{144})\) 都是奇数，且与 \(F\) 中所有素数互素。最后一个幂条件保证 \(\ell\mid a_p\)。所以这些行的边缘律在前缀加权、额外冻结后都保持原值，同时这些行仍共同读取 \(u\bmod\ell\)。前缀的坐标和加权律沿用 [#438 固定版本](https://github.com/Samsen879/a303656/blob/264daa8/analysis/tilted_tail_blocks/README.md)。

这个族的素数密度恰为
\[
\delta_{\ell,F}=\frac1{2\ell}\prod_{r\in F}\frac{r-2}{r-1}>0.
\]
令 \(K=\mathbb Q(\zeta_\ell,3^{1/\ell})\) 和 \(M=4\ell\prod_{r\in F}r\)。由 Eisenstein 和次数互素，\(K\) 的 Galois 群是 \(C_\ell\rtimes(\mathbb Z/\ell)^\times\)，其交换子群是 \(C_\ell\)。因此 \(K\cap\mathbb Q(\zeta_M)=\mathbb Q(\zeta_\ell)\)，合成域的次数是 \(\ell\varphi(M)\)。每个允许的模 \(M\) 剩余类恰有 \(\ell-1\) 个非平凡平移提升。因为 \(p\equiv1\bmod\ell\)，这些提升恰好对应 \(3\) 在 \(\mathbb F_p^\times\) 中不是 \(\ell\) 次幂。允许的剩余类共 \(\prod_{r\in F}(r-2)\) 个。固定域的无条件 Chebotarev 素数定理和分部求和给出
\[
\mu(T):=\sum_{\substack{p\le T\\p\in\mathcal P_{\ell,F}}}\frac1{p+1}
=\delta_{\ell,F}\log\log T+O_{\ell,F}(1).
\]
这里没有对随 \(X\) 变化的数域使用一致估计。 [Lagarias–Odlyzko，式 (1.1) 与定理 1.3](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=5)

### 实际切片上的量化障碍

记 \(e_p=\frac p{p+1}\mathbb E I_p\) 为抽薄命中率，\(D=\sum_i d_i\) 为组缺额之和，\(U\) 为未分组行的扣减。设 \(m=\max_i d_i<1\)。把含最大缺额的树以该顶点为根，每条边的返还至多为 \(m\) 乘子顶点的缺额。因此原始证书满足
\[
1-D-U+\sum_{ij}c_{ij}
\le (1-m)(1+m-D-U).
\]
正值要求 \(D+U<2\)。按阶坐标分离的组至多容纳一条族内行，且 \(d_i\ge e_p\)，故正值要求族内行的总扣减小于 \(2\)。

**同一个障碍也适用于小型精确耦合组。** 若每组至多容纳 \(B\) 条族内行，即使用真实组缺额 \(d_i=1-\mathbb E\prod_{p\in B_i}(1-\frac p{p+1}I_p)\)，仍有 \(d_i\ge\max_{p\in B_i}e_p\)。因此正值要求族内扣减小于 \(2B\)。这个结论允许组之间耦合，组内也允许完整联合求值。

对族内行，指数标签的边缘分布至多依赖 \(\eta=(c_0\bmod2,d_0\bmod2)\)。这是因为原始乘法阶与 \(16,144\) 的公因子至多为 \(2\)。给定四个 \(\eta\) 中的一个，均匀 CRT **目标**下各 \(e_p^\eta(n\bmod p)\) 独立，均值为 \(1/(p+1)\)。共同指数产生的命中事件仍然可以相关。对 \(0<t<\mu(T)\)，由指数函数弦界及 Markov 不等式，
\[
\Pr\left(\sum_{\substack{p\le T\\p\in\mathcal P_{\ell,F}}}e_p^\eta<t\right)
\le e^{-\mu(T)}\left(\frac{\mathrm e\,\mu(T)}t\right)^t .
\]

对实际窗口 \(X<n\le2X,\ n\equiv r\bmod216\)，取
\[
T=\min\left(Y(X),\left\lfloor\frac{\log X}{4\log\log X}\right\rfloor\right).
\]
必要条件只读取 \(p\le T\) 的目标余类。联合模数至多为 \(216T^T\le216X^{1/4}\)，故实际切片相对该模数均匀律的总变差为 \(O(X^{-3/4})\)。对四种 \(\eta\) 取并集即可，**无需对冻结值或前缀目标取并集**。取 \(t=2\)，得到每个固定切片的正证书比例上界
\[
O_{\ell,F}\!\left((\log\log T)^2(\log T)^{-\delta_{\ell,F}}+X^{-3/4}\right).
\]
对精确耦合组取 \(t=2B\)，只要 \(2B\le(1-\varepsilon)\mu(T)\) 且 \(\varepsilon>0\) 固定，比例同样趋零。因此在这个森林边上限下，\(B=o(\log\log T)\) 的耦合组仍然不够。 [实际切片的余类计数公式](https://github.com/Samsen879/a303656/blob/a0247aca327a327150169d6fefac1d7e8fad4c0a/analysis/.r12_finite_x_transfer/TRANSFER.md)

### 原生复验

用原来的 \(2^{15}<n\le2^{16}\) 窗口、切片 \(11\)、目标 \(32843\)、核心子相位 \((c_0,d_0)=(0,0)\)。两组对照均在原截点 \(35801\)。下表的协方差针对前缀加权并冻结后的**未抽薄**命中指示。抽薄只乘正因子，所以两组的真实联合缺额均严格超过边缘乘积。

| 冻结坐标 | 新共享素数 \(\ell\) | 族密度 | 截点内行数 | 原生尾行对 | 精确联合命中 | 精确协方差 |
|---|---:|---:|---:|---|---:|---:|
| \(3\) | 13 | \(729/73216\) | 36 | \(443,1847\) | \(321/246207481\) | \(3539/41609064289\) |
| \(3,13\) | 17 | \(243/34816\) | 27 | \(647,1259\) | \(180/142826401\) | \(1466/41276829889\) |


### Replay

Run `python forest_fixed_freezing.py`. Both literal joint counts and positive covariances are checked. The obstruction leaves open growing freezes, sufficiently large coupled groups, and edge corrections exceeding the product cap.
