# Prove square-root growth of actual frozen H91 squareclass rank

A multishift integer-trace gap excludes square products of k distinct Pell values when n≥8kD+2k+1. In the frozen orbit it gives floor(√H/4) independent squareclasses in [0,H), not just distinct kernels. Root strict repeated-shift countercontrol and literal rank-four fixture passed. No tenth positive; independent proof queued.

**冻结 H91 的 \([0,H)\) 内，平方类秩至少为 \(\lfloor\sqrt H/4\rfloor\)（\(H\ge16\)）。** 这一下界由一段连续的真实参数达到。在这段内，任意非空子集的 \(W\) 值乘积都不是平方。因此结论排除任意长度的乘积关系，强于逐对异核，而且不依赖素数面板。

我还直接复验了四个冻结参数 \(18207168,18396826,18586484,18776142\)。它们具有完全相同的旧二进深度和奇相位标签，但原 \(W\) 的四个素数行给出秩 **4**。九个受保护整数正项、全部 47 个负门和 \(e=73\) 原否决均已重跑。第十个受保护整数正项仍未知。

### 多点整数障碍

记 \(\gamma=39480499+2496966\sqrt{250}\)，\(\gamma^n=X_n+Z_n\sqrt{250}\)，\(W_n=100Z_n^4+36Z_n^2+5\)。对任意 \(k\ge1\) 和两两不同的整数 \(d_j\in[0,D]\)，有
\[
\boxed{\quad n\ge 8kD+2k+1
\quad\Longrightarrow\quad
\prod_{j=1}^k W_{n+d_j}\text{ 不是平方。}\quad}
\]

设 \(w=\gamma^{-2n}\)、\(\alpha_j=\gamma^{2d_j}\)、\(\alpha=\prod_j\alpha_j\)，并定义
\[
f(z)=\sqrt{(1+178z+z^2)^2+17600z^2},\qquad f(0)=1.
\]
令 \(a=1+178z+z^2\)，写 \(f=a+2z^2g\)，则 \(g(a+z^2g)=4400\)。逐阶求解可见 \(f\in\mathbf Z[[z]]\)。由 \(625W_n=(X_n^2+44)^2+1100\)，得
\[
100^k\sqrt{\prod_j W_{n+d_j}}=w^{-k}\sum_{m\ge0}B_m w^m,\qquad
\sum_{m\ge0}B_m w^m=\alpha\prod_j f(w/\alpha_j).
\]
所有 \(B_m\in\mathbf Z[\sqrt{250}]\)。把正幂部分换成整数迹
\[
I=\sum_{m<k}\operatorname{Tr}\bigl(B_m\gamma^{2n(k-m)}\bigr).
\]
则左端与 \(I+B_k\) 的差恰是 \(w^{-k}R(w)\)，其中
\[
R(w)=\alpha\prod_j f(w/\alpha_j)
     -\sum_{m=0}^{k}B_m w^m-\sum_{m<k}B_m' w^{2k-m}.
\]

**余项的首个非零阶在 \(k+1,\ldots,4k\)。** \(f^2\) 的四个根简单，满足 \(z+z^{-1}=-178\pm40\sqrt{-11}\)，所以模长处于 \([1/223,223]\)。不同 \(d_j\) 对应的根环带互不相交，因为 \(\gamma^2>2^{50}>223^2\)。因此平方根内的乘积有简单根，不能是多项式平方。把 \(R\) 乘以两部分之和，得到次数至多 \(4k\) 的非零多项式，且所乘因子的常数项为 \(2\alpha\ne0\)。这给出首阶上界。

**真实余项非零，且小于所需的整数间隙。** 在 \(|z|\le1/1024\) 上，\(|f^2-1|<1/2\)，故 \(|f|<2\)。令 \(G=\gamma^{2D}\)、\(B_*=(2^{41}G^4)^k\)。Cauchy 系数界给出 \(m\le4k\) 时 \(|B_m|,|B'_m|\le B_*\)。首个非零余项系数的另一嵌入至多 \(2B_*\)，所以由整数范数，其绝对值至少 \(1/(2B_*)\)。全部高项满足
\[
|[w^m]R|\le 2B_*\,1024^{\max(m-4k,0)}.
\]
给定的 \(n\) 保证 \(w<1/(2^{15}B_*^2)\)。代入几何级数，首项后的尾部除去首幂后小于 \(2/(31B_*)\)，而 \(|w^{-k}R(w)|\) 也小于 \(2/(31B_*)\)。前者保证余项非零。若 \(B_k\) 为整数，非零小余项已排除整数值；若 \(B_k\) 不是整数，对最近整数应用同一整数范数，距离至少 \(1/(2B_*+1)\)，仍大于该余项。定理得证。

在冻结轨道 \(n=E+St\) 中，取从 \(t_0=\lfloor H/2\rfloor\) 开始的 \(d=\lfloor\sqrt H/4\rfloor\) 个连续参数。任意非空子集有 \(k\le d\)、指数跨度 \(D\le S(d-1)\)，且 \(E+St_0\ge8dS(d-1)+2d+1\)。因此这 \(d\) 个平方类线性独立，它们的 \(2^d\) 个子集乘积给出 \(2^d\) 个不同平方类。这个结论仍允许其中某个单独的 \(W\) 是非平方的两平方和。

### 离线复验

保存此前完整的标准库复验为 `h91_crossphase.py`，下方保存为 `highrank.py`，运行 `python3 highrank.py h91_crossphase.py`。入口重跑原 9/47/e73，再做两类独立控制：

- 偏移 \((0,1,2,3)\) 的原系数余项从第五阶进入。重复偏移 \((0,0)\) 则余项恒零，正好对应真实平方 \(W_n^2\)。
- 四个冻结参数的原 \(W\) 模 \(3,313,337,797\) 的单位字符矩阵秩为四，无须构造巨大整数。

Run `python3 -I -B highrank.py h91_crossphase.py`. The second file is the pinned protected fixture input.
