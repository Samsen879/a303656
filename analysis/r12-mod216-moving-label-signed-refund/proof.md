**#661 的选定块可以在正比例的移动 \(h\) 标签对上作多素数带符号配对。** 在原模 \(216\) 的真实归一化下，加入受限的平方自由扩展后，这一族余项为
\[
-\Theta\!\left(\frac{(\log\log X)^2}{(\log X)^2}\right).
\]
未退款的基块是 \(-\Theta(1/\log X)\)。坏素数造成的乘积损失在实际标签对上的均值有界。另可独立控制真实 \(0/1\) 指示的截断损失。**我没有得到完整 Boolean 上界的改进**，因为其余模数的联合带符号上界仍缺失。 [#661 的标签族与基块](https://github.com/Samsen879/a303656/pull/661/files) · [#647 的二阶退款](https://github.com/Samsen879/a303656/pull/647/files)

### 精确范围和结论

沿用 #661 在 \(3/5\) 和 \(7/13\) 下的两个指数矩形及模 \(20\) 相位。标签按指数对计数。设 \(L=\log X\)、\(M_X=L^2/(\log A\log B)\)，\(N_{216}\) 统计 \((X,2X]\) 中 \(n\equiv4\bmod216\) 的目标，\(N_*\) 统计其中 \(n\equiv220\bmod432\) 的目标。对所选标签对，另一个低模单元 \(4\bmod432\) 的两个布尔指示恒为零。始终用 \(N_{216}\) 归一化。

固定筛下限 \(W\ge5\) 和硬截止 \(Z=X^{3/5}\)。核心为 #661 的好素数对 \(p,q\equiv7\bmod12\)，满足
\[
X^{.45}<p\le X^{.46},\qquad X<pq\le2X,\qquad (pq,432h)=1,\quad h=(t-s)/4 .
\]
取
\[
Y=\exp\!\left(\frac{L}{(\log L)^2}\right),\qquad
E_h=\prod_{\substack{W<\ell\le Y,\ \ell\equiv3(4)\\(\ell,432h)=1}}\ell,
\qquad \mathcal C_h=\{c\mid E_h:c\le X^{1/200}\}.
\]
在每个 \(cpq\) 上用原 \(\lambda_d\) 和全部根分配，在同一实际窗口求带符号余项 \(R_h\)。令
\[
B_h=N_*\sum_{p,q}\frac{W_h(pq)}{pq},\qquad
P_h=\prod_{\ell\mid E_h}(1-2/\ell),\qquad
S_h=\sum_{\ell\mid E_h}\frac{2((1-2/\ell)\log\ell)^2}{\ell-2}.
\]
则对所有这些实际标签对一致有
\[
\boxed{
R_h=-2P_h\left(B_h+
        2N_*\kappa_h^2 S_h\sum_{p,q}\frac1{pq}\right)
     +O_A(XL^{-A}+X^{1-1/400}),
}
\]
对每个固定 \(A>0\) 成立。这里 \(\kappa_h\asymp L^{-1}\)，\(B_h\asymp X/L\)。二阶项相对于 \(B_h\) 为 \(O((\log Y/L)^2)\)。

### 移动 \(h\) 的两项核查

**原权重的一致展开。** 以不删除 \(h\) 的固定筛和 \(V_0\) 为基线。#647 的固定模解析输入给出 \(V_0(y)=a_0\log y+d_0+O_A((1+\log y)^{-A})\)，其中 \(a_0>0\)。令 \(U_h\) 为对真正整除 \(h\)、不超过 \(Y\) 的基线好素数乘上 \(1-2/\ell\) 得到的乘积。大于 \(Y\) 的被删素数满足 \(\sum_{\ell\mid h,\ell>Y}g(\ell)\ll L/Y\)，故在任何相关正除子和中的总改动为 \(O(L^2/Y)\)。这个误差仍小于任意固定对数幂的倒数。 [#647 的解析输入](https://github.com/Samsen879/a303656/pull/647/files) · [固定模的 Selberg–Delange 输入](https://arxiv.org/pdf/1908.00035)

对小被删素数和 \(\lambda_{du}\) 自身的排除集合，使用精确局部逆因子 \(\sum_{j\ge0}(-g(\ell))^jS_\ell^j\)，其中 \(S_\ell F(y)=F(y/\ell)\)。取绝对矩指数 \(1/\log Y\)，全体小素数的 Euler 界只支付 \(L^{O(1)}\)，核心 \(p,q\) 的两个逆因子有界。由于 \(d=p\) 或 \(q\)、\(u\le X^{1/200}\)，\(Z/(du)\) 有固定幂次余量，卷积尾为 \(L^{O(1)}e^{-cL/\log Y}\)。因此可一致代入固定 \(V_0\) 的展开。令 \(\kappa_h=a_0U_h/V_h(Z)\)，得到
\[
\lambda_{du}
=\mu(du)\left(T_d-\kappa_h\sum_{\ell\mid u}(1-2/\ell)\log\ell\right)
+O_A(L^{-A}).
\]
其中 \(T_d\) 包含同一个坏素数对数矩。该矩至多 \(O(\log Y)=o(L)\)，且 \(U_h^{-1}\ll\log L\)，所以 \(\kappa_h\asymp L^{-1}\) 对移动 \(h\) 一致。

核心支持恰有 \((p,q),(q,p)\) 两项，辅因子分配保留原硬截止。每个辅素数的三种带符号放置消去一阶项，留下 #647 的同素数二阶项。将**主项模型**延到全部 \(c\mid E_h\) 的 Rankin 尾为 \(L^{O(1)}\exp(-cL/\log Y)\)。纯核心无实际命中，因它要求 \(4pq\) 整除一侧余量。这给出公式中的负主项和二阶项。

混合核心的实际命中仍只在 \(c\le X^{1/200}\) 统计。固定 \(p\) 变化 \(q\)，有 \(q/p\gg X^{.08}\)。#631/#634 的长轴估计在乘法特征扭曲后仍有相对节省 \(X^{-1/60+o(1)}\)：移动低模在 Type I 中支付 \(c\)，Type II 的长轴特征在 Cauchy 前吸入系数。真实端点在相对宽度 \(\Delta\) 的箱内漂移 \(O(\Delta/c)\)。低模特征支付 \(\sqrt c\)，取 \(\Delta=X^{-1/120}c^{3/4}\)，每个 \(c\) 的相对成本为 \(X^{-1/120+o(1)}c^{-1/4}\)，另有 \(O(1/p)\) 网格项。求和给出显示的幂次节省。此处 \(q^2>Z\)，用原截止系数直接分部求和即可。 [#631 长轴](https://github.com/Samsen879/a303656/pull/631/files) · [#634 移动低模](https://github.com/Samsen879/a303656/pull/634/files)

**坏素数损失的实际平均。** 写 \(P_h=P_0(Y)\mathcal B_Y(h)\)，其中 \(P_0(Y)\asymp1/\log Y\) 是未按 \(h\) 删除的乘积。要证的是
\[
1\le \mathbb E_{s,t}\mathcal B_Y(h)\ll1
\]
对两个底数组均成立，平均保留所有指数标签。用全坏素数乘积的正除子展开上界 \(\mathcal B_Y(h)\)。对与底数 \(A\) 互素的平方自由除子 \(d\)，固定三个指数，令第四个指数沿其模 \(20\) 相位变化。条件 \(d\mid h\) 至多选中一个模 \(\operatorname{ord}_d(A^{20})\) 的指数类，所以其实际比例为
\[
O\!\left(\frac1{\operatorname{ord}_d(A^{20})}+\frac1L\right).
\]
对 \(A=7\) 单独支付素数 \(7\) 的固定因子。误差项可求和，因为 \(\sum_{d\le X}g(d)\ll L\)。对阶数项，阶数至多 \(T\) 的除子的所有素因子均整除 \(\prod_{j\le T}(A^{20j}-1)\)，其对数为 \(O(T^2)\)。在 \((2+T)^2\) 以下用 Mertens，在以上用这个乘积的大小限制素因子数，得 \(\sum_{\operatorname{ord}_d\le T}g(d)\ll1+\log T\)。按阶数二进分组即收敛。这个平均没有采用素数行独立假设。 [Mertens 与固定模素数计数](https://doi.org/10.1016/j.jnt.2006.12.015)

由此，在 \(N_{216}M_X^2\) 归一化下，完整所选退款块为 \(-\Theta(1/(L\log Y))\)，即开头的量级。

### 真实 \(0/1\) 尾与剩余缺口

对正整数 \(v\)，令 \(b(v)\) 为真实两平方布尔指示，\(b_H(v)=b(v)\mathbf1_{m_3(v)\le H}\)。固定 \(W\ge\max(5,H)\)。若 \(b_H(n-s)b_H(n-t)=1\)，则没有大于 \(W\) 的惯性素数整除任一余量。因此上述原 Selberg 平方在该目标恰为 \(1\)，给出逐点上界。

恢复 \(b\) 的误差也可单独控制。若第一轴的规范惯性平方根为 \(k>H\)，写 \(n-s=k^2u\)。对 \(k\le X^{1/4}\)，在 \(U=2X/k^2\) 内筛 \(b(u)b(k^2u+s-t)\)。对惯性素数 \(\ell\nmid k(s-t)\)，模 \(\ell^2\) 有 \(2(\ell-1)\) 个赋值恰为一的禁类。用平方自由筛级 \(R=U^{1/10}\)，原 Selberg 二次型的取整误差至多 \(R^{4+o(1)}\)，因为每个 lcm \(d\) 支付不超过 \(2^{\omega(d)}d\) 个禁类。基线筛分母为 \(\gg\log R\)，由同一个正 Euler 乘积及对数矩论证得到；删去 \(\ell\mid k(s-t)\) 至多支付 \(\mathcal B_3(k)\mathcal B_3(s-t)\)，其中
\[
\mathcal B_3(v)=\prod_{\ell\mid v,\ \ell\equiv3(4)}(1-2/\ell)^{-1}.
\]
故每个 \(k\) 的实际对计数为 \(\ll (X/(k^2L))\mathcal B_3(k)\mathcal B_3(s-t)\)。较大的 \(k\) 只数 \(k^2\) 的倍数，总计 \(O(X^{3/4})\)。另一轴相同。套用上面的真实标签平均，得到
\[
\frac{1}{N_{216}M_X^2}
\sum_{s,t}\sum_{\substack{X<n\le2X\\n\equiv4(216)}}
\bigl[b(n-s)b(n-t)-b_H(n-s)b_H(n-t)\bigr]
\ll \frac1L\sum_{k>H}\frac{\mathcal B_3(k)}{k^2}+X^{-1/4}.
\]
级数收敛，故先取 \(X\to\infty\)、再取 \(H\to\infty\) 即可恢复真实指示。这一尾界与退款抵消分开成立。尚缺的是**其余高 lcm 块在同一布尔上界中的联合带符号控制**。

### 同窗双底数复验

对照沿用 #661 的有限窗口，新增 \(c\le300\) 的多素数退款。两组实际坏素数不同，且都存在非零的二素数扩展权重。程序计算原权重和真实整数命中；有限总余项的大小受个别混合命中影响。

Run `python replay.py` for the exact original controls.
