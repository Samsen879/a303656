**移动首矩推进到任意固定 \(B>0\)**。在原 \(71/179\bmod216\) 对数短窗上，\(Z=(\log X)^B\) 的全部惯性本原频率都满足逐频平方误差 \(o(1)\)。关键是先在本原频率上合并主特征的单位类与非单位类。Ramanujan 和的精确相消让解析误差保留 \(1/m\)，因此无需再逐频支付同一份进程误差。

## 任意固定对数幂的估计

令 \(L=\log X\)、\(T=|I_r|\)，\(\mathcal D\) 为只含惯性素数 \(p\ge7\) 的导子集合。沿用固定谱系数 \(c_m(a)\)。对任意固定 \(A,B>0\)，一致于长度至少 \(X/L^A\) 的原窗口，
\[
\sum_{\substack{m\le L^B\\m\in\mathcal D}}
\ \sum_{\substack{a\bmod m\\(a,m)=1}}
\left|\left\langle R/L^{3/2},e(an/m)\right\rangle_{I_r}
-c_m(a)\right|^2
\ll_{A,B}
e^{-c\sqrt{\log L\,\log\log L}}+\frac{1+\log L}{L}.
\tag{1}
\]
对 \(R_H\)，右侧再加 \(O_A((\log L)^{-1/2})\)。以下内积采用共轭测试频率。

### 先合并主特征，再减实际端点

固定标签 \(s_0=3^c+5^d\)。正剩余 \(v=n-s_0\) 在每个字面进程类中，仍按上轮的规则抽取强制平方 \(g\)，得到模 \(Q'\mid216m\) 的单位类，并把两个实际端点同时除以 \(g\)。对于保留的偶 \(c\ge4\)，主特征与提升后的 \(\chi_4\) 同号。由此得到主特征的 Dirichlet 级数分量。

对 \(p^k\parallel m\)，先合并所有 \(v\bmod p^k\)。恰为偶数赋值 \(j<k\) 的类，每类在主分量中带因子
\[
\frac{p^{-js}(1-p^{-2s})}{\varphi(p^{k-j})}.
\]
零类的因子为 \(p^{-2\lceil k/2\rceil s}\)。在本原频率上，赋值 \(j\) 的类之和是 \(c_{p^{k-j}}(a_p)\)，其中 \(a_p\) 是 CRT 给出的单位频率。于是 \(k-j\ge2\) 的项全部消掉，留下
\[
B_{p^k}(s)=
\begin{cases}
p^{-ks},& k\text{ 偶},\\[2mm]
\dfrac{p\,p^{-(k+1)s}-p^{-(k-1)s}}{p-1},& k\text{ 奇}.
\end{cases}
\tag{2}
\]
尤其 \(B_{p^k}(1)=(-1)^k/p^k\)。这一步在复变量 \(s\) 上成立，因此也保留了首项之外的解析控制。

设 \(A_{216,d}(s)\) 为固定模 \(216\) 的主分量乘子。它是支撑有界的 Dirichlet 多项式，且 \(216A_{216,d}(1)=2w_d/3\)，其中 \(w_d\) 为原 \(3\) 进相位权。于是逐标签的本原主分量是两平方级数乘
\[
A_{216,d}(s)\prod_{p^k\parallel m}B_{p^k}(s),
\]
再乘标签平移相位。这个有限卷积的变量至多为 \(C m^2\)，在 \(s=1\) 的绝对权重至多为
\[
\frac{C}{m}\prod_{\substack{p^k\parallel m\\k\ {\rm 奇}}}
\frac{p+1}{p-1}
\ll \frac{1+\log m}{m}.
\]
对每个卷积变量 \(b\)，先在实际端点 \((\inf I-s_0)/b,(\sup I-s_0)/b\) 相减固定 Selberg–Delange 展开。保留的标签满足 \(s_0\le X/4\)，而 \(b\le C L^{2B}\)。展开首项的导数与 \(K/\sqrt L\) 的差为 \(O((1+\log b)L^{-3/2})\)，其余项和端点余项可分别用导数及任意固定阶展开支付。最终，归一化后的逐频误差为
\[
O_{A,B}\!\left(\frac{(1+\log m)^2}{mL}\right)+O_{A,B,D}(L^{-D}),
\]
其中 \(D\) 任取固定大数。对全部本原频率平方求和，这笔解析误差为 \(O_B((1+\log L)^5/L^2)\)。[Tenenbaum，§II.5 Selberg–Delange 方法](https://doi.org/10.1090/gsm/163)

### 统一 Perron 的复核

其余单位类特征满足 \(\chi,\chi\chi_4\) 均非主。扭曲级数是 \(L(s,\chi)^{1/2}L(s,\chi\chi_4)^{1/2}G_\chi(s)\)，其中 \(G_\chi\) 在 \(\Re s\ge3/4\) 一致有界。取 Perron 高度 \(\exp(\sqrt L)\) 和左边界 \(1-c/\sqrt L\)。对可能的实零点，选择固定 \(\varepsilon<1/(2(B+1))\)，使 \(Q'\ll L^B\) 时的 Siegel 间隙 \(\gg_\varepsilon (Q')^{-\varepsilon}\) 大于移线宽度。在零点自由矩形内取延拓的平方根。用特征部分和 \(\le Q'\)，在 \(Q'(|t|+2)\) 截取 \(L\) 级数，可得矩形内 \(L(s,\chi)\ll\sqrt L\)。

每个锐端点可替换成对应半整数而保持整数和不变。因系数绝对值至多 \(1\)，截断 Perron 误差为 \(O(y(\log y)^2e^{-\sqrt L})\)，其中 \(y\) 是归约后的端点。矩形积分同样比任意逆对数幂小。随后对余数类、标签和频率求和只损失固定对数幂。这一论证适用于任意固定 \(B\)，阈值仍含 Siegel 输入的非有效性。[Siegel 原文](https://geodesic.mathdoc.fr/articles/10.4064/aa-1-1-83-86/)，[Tenenbaum，§II.8](https://doi.org/10.1090/gsm/163)

### 有限标签周期的平方和

取 \(Y=L^{1/2}\)。对 \(m\le Y\)，完整共享周期与有限指数矩形的误差仍为 \(O(m/L)\)，乘 \(1/m\) 后平方求和为 \(O(L^{-1})\)。

对 \(Y<m\le Z\)，直接使用有限矩形的真实加权分布 \(\rho_{X,m}\)。设偶 \(c\) 轴长度为 \(I_c\asymp L\)。固定 \(d\) 后，某个目标余数至多命中一个模 \(\operatorname{ord}_m(9)\) 的半指数类，故
\[
\max_x\rho_{X,m}(x)\le \frac1{\operatorname{ord}_m(9)}+\frac1{I_c}.
\]
由 Parseval，
\[
\sum_{(a,m)=1}\frac{|\widehat{\rho}_{X,m}(a)|^2}{m^2}
\le \frac1m\left(\frac1{\operatorname{ord}_m(9)}+\frac1{I_c}\right).
\]
第一项使用上轮已证的整个导子乘积尾界，第二项求和为 \(O((1+\log Z)/L)\)。固定谱的对应尾也由同一界支付。这里保留的是**真实共享指数分布**，包括标签同值重数。

最后，矩形外及 \(c<4\) 的标签只有 \(O(L)\) 条，归一化平方范数 \(O(L^{-1})\)。实际窗 Gram 界对所有固定 \(B\) 仍为 \(I+o(1)\)，因此这些边界标签只需统一支付一次。\(R_H-R\) 同理用已有的真实短窗截断二阶界支付，得到 (1)。


## Reproduce

Run `python3 -I -B verify.py`. Verifies exact finite local controls only; the analytic argument above is separate. This builds on #1765 and #1769; it does not establish the orthogonal second moment or improve the zero-rate bound. Independent analytic audit requested.
