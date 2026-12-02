**对任意固定 \(0<B<1\)，\(Z=(\log X)^B\) 的移动惯性导子面板满足所需的逐频平方误差估计。** 这个结论适用于真实两平方计数 \(R\) 和高奇赋值截断 \(R_H\)。它控制移动投影的首矩，尚未闭合投影外的真实方差。

## 移动首矩定理

沿用 \(71/179\bmod216\) 的实际窗口 \(I_r\)，其中 \(I\subset[X/2,X]\) 长度至少 \(X/(\log X)^A\)，\(A>0\) 固定。记 \(L=\log X\)、\(T=|I_r|\)，内积取窗内均匀测度。令 \(\mathcal D\) 为素因子均是 \(p\ge7,\ p\equiv3\bmod4\) 的导子集合，并保留常数频率。对固定谱系数 \(c_m(a)\)，一致于上述窗口和两个切片，有
\[
\sum_{\substack{m\le Z\\m\in\mathcal D}}
\sum_{\substack{a\bmod m\\(a,m)=1}}
\left|\left\langle R/L^{3/2},e(an/m)\right\rangle_{I_r}
-c_m(a)\right|^2
\ll_{A,B} L^{-1}+\frac{Z^2(\log L)^2}{L^2}.
\tag{1}
\]
对 \(R_H\)，右侧再加 \(O_A((\log L)^{-1/2})\)。两式均为 \(o(1)\)。

### 真实两平方在移动进程中的端点

设 \(Q=216m\)，考虑剩余 \(v>0\) 的字面剩余类 \(b\bmod Q\)。本问题中 \(v\) 为奇数。对每个惯性 \(p^k\parallel Q\)，作以下精确归约。

- 若 \(v_p(b)<k\) 且为奇数，该类没有两平方整数。
- 若 \(v_p(b)=j<k\) 且为偶数，除以 \(p^j\)，保留模 \(p^{k-j}\) 的单位类。
- 若 \(b=0\bmod p^k\)，除以 \(p^{2\lceil k/2\rceil}\)，商在该素数处无需再读。

这些除数合成一个平方 \(g\le Q^2\)。若剩余未被这个平方整除，它自动失败；对其余剩余，原问题等价于在模 \(Q'\mid Q\) 的一个单位类上计数，并将**两个实际端点**都除以 \(g\)。模 \(8\) 条件保留，因为 \(g\equiv1\bmod8\)。

对单位类使用特征正交。设 \(b_2(v)\) 为真实两平方指示。主特征和提升后的 \(\chi_4\) 在允许的奇数单位类上贡献相同。主特征的级数由固定 \(b_2\) 级数乘
\[
(1-2^{-s})\prod_{\substack{p\mid Q'\\p\ {\rm odd}}}(1-p^{-2s})
\]
得到。这个有限乘积的卷积系数在任意固定 \(\sigma>1/2\) 上有统一的绝对加权和，因此可以直接卷积固定 Selberg–Delange 展开。对两个端点相减后，首项以外的相对误差为 \(O_B((1+\log g)/L)\)，另有任意逆对数阶的绝对余项。这里可先将卷积变量截在 \(X^{1/4}\)，再对保留的展开项求导。比较 \((\log(v/gd))^{-1/2}\) 与 \(L^{-1/2}\) 时，\(\log d\) 由同一绝对收敛卷积支付。[Tenenbaum，§II.5 Selberg–Delange 方法](https://doi.org/10.1090/gsm/163)

其余特征可直接作统一的 Perron 移线。扭曲级数为
\[
L(s,\chi)^{1/2}L(s,\chi\chi_4)^{1/2}G_\chi(s),
\]
其中 \(G_\chi\) 在 \(\Re s\ge3/4\) 一致有界，而两个 \(L\) 函数都非主。取高度 \(\exp(\sqrt L)\)。经典零点自由区和 Siegel 下界允许移到 \(1-c/\sqrt L\)。具体地，对可能的实零点取 \(\varepsilon<1/(2(B+1))\)，则 \(Q'\ll L^B\) 下的间隙 \(\gg_\varepsilon (Q')^{-\varepsilon}\) 大于移动宽度。矩形内以特征部分和的周期界截取 \(L\) 级数，可得 \(L(s,\chi)\ll\sqrt L\)。对半整数端点使用截断 Perron，移线与截断误差合计为 \(O_D(XL^{-D})\)，任意固定 \(D\) 均可。此处的阈值含 Siegel 下界带来的非有效性。[Siegel 原文](https://geodesic.mathdoc.fr/articles/10.4064/aa-1-1-83-86/)，[Tenenbaum，§II.8](https://doi.org/10.1090/gsm/163)

因此，原剩余类若允许，实际区间计数的主项为
\[
\frac{K|I|}{Q\sqrt L}\,f_Q(b)
\left(1+O_B\!\left(\frac{\log L}{L}\right)\right)
+O_{B,D}(XL^{-D}),
\]
其中 \(f_Q(b)\) 是上轮固定谱所用的同一个局部密度积。归约为零的类精确无解。

### 标签周期和二次求和

只保留 \(3^c,5^d\le X/8\)、\(c\ge4\) 的标签。奇 \(c\) 对 \(R\) 无贡献。其他被移除的标签只有 \(O(L)\) 条，所以其归一化计数的平方范数为 \(O(L^{-1})\)。

对保留标签，在每个本原频率对所有进程类相加。各类主项非负，局部密度在目标余数上平均为 \(1\)，所以逐频解析误差为 \(O_{A,B}(\log L/L)\)，另有可任意压低的端点余项。主项的本原局部系数绝对值恰为 \(1/m\)。

有限指数矩形与完整共享周期的差异至多为 \(O(m/L)\)。两轴周期分别不超过 \(m,18m\)，切成完整周期矩形后，仅剩两条边；权有界，并保留同一个 \((c,d)\) 的全部读值。乘上本原系数 \(1/m\)，这项逐频误差为 \(O(1/L)\)。因此，对 \(O(Z^2)\) 个频率求平方和，得到 (1) 的第二项。

边界标签和 \(R_H-R\) 使用实际窗的频率框架界，统一支付一次。由上一轮的 \(\|G-I\|_{\rm op}\ll Z^2\log(2Z)/T\)，归一化边界标签的全部系数平方和为 \(O(L^{-1})\)。同理，已证的真实短窗截断界
\[
\|R_H-R\|_2^2/L^3\ll(\log L)^{-1/2}
\]
直接给出 \(R_H\) 的附加项，无需按频率数重复付账。

## 原生非单位类复验

Replay: `python3 -I -B verify.py`. A standalone implementation verifies the local residue reduction on all 539 classes and three literal representatives per class in each slice. This only tests the local change of variables; the analytic uniformity comes from the written proof.
