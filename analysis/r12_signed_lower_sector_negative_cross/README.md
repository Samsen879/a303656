# Force a negative cross term from the full smaller-inert-prime signed sector

**已证完整 \(p\le\sqrt X\) 侧必须提供主阶负补偿。** 具体地，从这一侧扣除一个明确的内部双惰性素数正区后，剩余全部有符号项与一个实际窗上非负的检验函数，有严格负的二阶交叉上界。超平方根侧只用到一个固定的内部区域。这个结论没有求出该内部正区自身与完整低侧的协方差。

### 实际窗上的负交叉项

沿用 \(X<n\le2X\)、\(n\equiv11\bmod216,\ n\equiv a\bmod7\) 的实际均匀平均及完整两组原生标签。记 \(L=\log X\)，\(V_X\) 为除以 \(\sqrt L\) 的真布尔计数，\(Z_X\) 为前轮除以 \(\sqrt{2L}\) 的平方根对数除数和。令 \(F_\infty\) 为该目标单元的终端布尔首矩轮廓，\(E=\|F_\infty\|_2^2>0\)。

记 \(W_X\) 为 \(Z_X\) 的所有非范数项，\(P_{>,X}\) 为含惰性素数 \(p>\sqrt X\) 的全部项，\(R_{\le,X}=W_X-P_{>,X}\)。取非负检验函数
\[
Y_X=\max(Z_X,0)
\]
在**整条标签和**上裁剪。由已证的固定 CRT 投影逼近及 \(F_q\ge0\)，有 \(\|Y_X-Z_X\|_2=o(1)\)。

本轮选取两块真实余量 \(m=Aqp\)，\(b(A)=1\)，其中 \(q<p\) 为惰性素数。写 \(u=\log q/L,\ v=\log p/L,\ \sigma=u+v\)。商 \(A\) 的完整惰性部分限制为 \(I(A)\le X^{1/2000}\)。两块都保留原对数权，归一化为 \(1/\sqrt{2L}\)。

- \(P_X\) 取 \( .501\le v\le .990,\quad .001\le u\le1-v-.00001\)。权精确为 \(2u\)，所以 \(0\le P_X\le P_{>,X}\)。
- \(Q_X\) 取 \( .510\le\sigma\le .998,\quad \sigma-.499\le u<\sigma/2\)。两素数各乘 \(I(A)\) 仍低于 \(\sqrt X\)，而其积高于 \(\sqrt X\)。因此权精确为 \(2\sigma-1+\log I(A)/L>0\)。

则有
\[
\boxed{\displaystyle
\limsup_{X\to\infty}
   \mathbb E\bigl[Y_X(R_{\le,X}-Q_X)\bigr]\le -\frac{E}{120}.}
\]
这里 \(R_{\le,X}-Q_X\) 包括低侧的所有遗漏盒、偶赋值分支和其余符号。没有用独立性来估计它们。

### 证明

设 \(u,v\) 在上述固定区域。给定字面标签 \(s\) 和两枚实际素数 \(q,p\)，商的两端点为 \((X-s)/(9pq)\) 和 \((2X-s)/(9pq)\)。两块均有固定正的商高度裕量。给定任意固定惰性素数幂 CRT 纤维，\(pq\) 在其上是单位，保留商条件中的惰性赋值。又因 \(pq\equiv1\bmod4\)，商的奇单位二进类型仍在 \(1\bmod4\) 的两类中。于是固定模真两平方计数给出的纤维轮廓与 \(V_X\) 相同，只乘上指数积分。限制 \(I(A)\le X^{1/2000}\) 的损失低阶，因为真范数的惰性部分为平方，可直接数大平方因子的倍数。对 \(\log I(A)/L\) 项再于 \(I(A)=e^{\sqrt L}\) 切分，小侧权 \(O(L^{-1/2})\)，大侧仍用平方倍数界。[Balog–Wooley，固定进程中的两平方计数](https://doi.org/10.4153/CJM-2000-029-6)

因此对每个固定 CRT 投影 \(P_q\)，实际纤维均值分别收敛到 \(\alpha F_q,\beta F_q\)，其中
\[
\begin{aligned}
4\sqrt2\,\alpha
 &=4\int_{.501}^{.990}\frac{\sqrt{1-v-.001}-\sqrt{.00001}}v\,dv,\\
4\sqrt2\,\beta
 &=\int_{.510}^{.998}
 \frac{2\sigma-1}{\sigma\sqrt{1-\sigma}}
 \log\frac{.499}{\sigma-.499}\,d\sigma .
\end{aligned}
\]
因子 \(1/4\) 来自两枚实际惰性素数的调和计数，\(1/\sqrt2\) 来自原归一化。第二式先对 \(u\) 积分。

两块的实际 \(L^2\) 范数都一致有界。在每条余量上标记较小的惰性素数 \(q\le X^{.499}\)；任意两条余量的强制模至多 \(X^{.998}\)。在这个真实进程上用赋值 \(1\) 双根上界筛，避开标记素数和整除标签差的坏素数。底层调和预算为 \(\sum_{X^{.001}\le q\le X^{.499}}1/q=O(1)\)。重复标记用模 \(q\) 的共同根兼容门，同标签用一行筛。带坏素数因子的原生标签平均由先前的阶数界控制。因此可先用固定 CRT 投影与 \(Z_X\) 配对，再去掉 \(Z_X\) 的正交部分，得到真实混合矩
\[
\mathbb E(Y_XP_X)\longrightarrow\alpha E,\qquad
\mathbb E(Y_XQ_X)\longrightarrow\beta E.
\]
这里使用了实际窗的 \(L^2\) 上界和 \(Z_X\) 的投影集中性。[Nowak，素数幂 Selberg 筛](https://arxiv.org/abs/math/0410010)

由 \(W_X=Z_X-2^{-1/2}V_X+o_{L^2}(1)\) 及已证混合矩，
\[
\mathbb E(Y_XW_X)\longrightarrow(1-2^{-1/2})E.
\]
逐点 \(Y_X\ge0\) 且 \(P_{>,X}\ge P_X\)，故
\[
\limsup_X\mathbb E[Y_X(R_{\le,X}-Q_X)]
\le (1-2^{-1/2}-\alpha-\beta)E.
\]
下面的有理证书给 \(4\sqrt2(\alpha+\beta)>1.71\)。而 \(4(\sqrt2-1)<1.66\)，余量超过 \(4\sqrt2/120\)，即得所报负交叉上界。

### 精确复验

脚本先验证两个实际内部余量，再用向下舍入验证积分下界。第二个积分用 \(y=\sqrt{1-\sigma}\) 换元，舍去 \(y<.045\) 的正段。每小格对两个单调因子分别取下界，并以正项级数截断对数。

Replay exact exponent and integral controls with `python3 -I -S -B verify.py`.

输出为 `480764180700155 53418242299661`、`290450880777395 32272320086021` 和 `137144028542 34960874852`。

剩余的核心输入是实际内部正区的正交部分与低侧余项的交叉矩。上面的检验函数读到了必须存在的负补偿，但这条交叉上界不能代替 \(\mathbb E[P_XR_{\le,X}]\)，也不能决定全局布尔残差。全程只读。

This negative mixed term is measured against the nonnegative conditional-energy test. It includes unavoidable cancellation but does not evaluate the orthogonal true Boolean residual or the complete two-sector covariance.
