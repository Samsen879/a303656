**可以用固定模定理构造一条可计算的增长支撑链，并对实际布尔首矩给出一致误差。** 这条链最终包含每个固定惯性素数。它在当前窗口用整数算术验收，不需要假定增长模数下的 Siegel–Walfisz 界。剩余异值对协方差也可以写成带两个真实端点的有限 CRT 和。

### 可验收的增长模数

设 \(b(m)\) 为真两平方指示，\(L=\log X\)，并令
\[
B_X=\sum_{X\le m\le2X}b(m),\qquad
A_Q(a)=\sum_{\substack{X\le m\le2X\\m\equiv a\ (Q)}}b(m).
\]
按递增顺序列出惯性素数 \(p_1=3,p_2=7,p_3=11,\ldots\)，取 \(Q_j=16\prod_{i\le j}p_i\)。固定模的归一化首项是
\[
\beta_{Q_j}(a)=\beta_{16}(a\bmod16)
   \prod_{i\le j}\bigl(1+1/p_i-\mathbf1_{p_i\mid a}\bigr),
\qquad
\beta_{16}=(1,2,2,0,2,2,0,0,1,2,2,0,0,2,0,0).
\]
惯性素数的零类首项来自 \(p^2\) 的精确除法。单位类的首项来自固定算术级数计数。定义全余类检验量
\[
\Delta_X(Q)=\max_{a\bmod Q}\left|\frac{Q A_Q(a)}{B_X}-\beta_Q(a)\right|.
\]
它可用一个真平方和布尔向量、余类直方图和整数乘法计算。固定 \(j\) 时，\(\Delta_X(Q_j)\to0\)。 [Balog–Wooley 的两平方级数计数](https://doi.org/10.4153/CJM-2000-029-6)

在当前 \(X\) 选择满足以下两条的最大 \(j\)：
\[
Q_j^3\le \lfloor\log_2 X\rfloor,\qquad
j\Delta_X(Q_j)\le1.
\tag{1}
\]
若暂时没有合格项，使用 \(Q_1\)。对每个固定 \(j\)，两条检验最终都持续成立。因此所选 \(j(X)\to\infty\)。这是逐窗口可计算的对角规则。它保证支撑最终包含任意固定惯性素数，但没有给出 \(j(X)\) 的先验增长速率。

### 真布尔中心项的统一控制

保留原核心 \(\mathcal H_X=\{(c,d):3^c+5^d\le X/2\}\) 的全部标签重数。以下 \(G\) 可以是完整核心，也可以是两条零漏筛切片各自的双支撑块。后者按 \(h\bmod16\) 选取，保留两条轴。令 \(R_G(n)=\sum_{\lambda\in G}b(n-h_\lambda)\)，\(M_X=L^2/(\log3\log5)\)。记 \(\nu_Q^G\) 为完整最终指数周期上对应的标签分布。若只取一个块，按全矩形归一化，因此它是次概率分布。 [原生核心与零漏筛背景](https://github.com/Samsen879/a303656/pull/1071)

对 \(r=10,14\bmod24\)，在原窗口的实际纤维上取 \(P_Q\)。当 \(Q=Q_j\le X/10\) 时，
\[
\boxed{\displaystyle
\left\|\frac{X\,P_QR_G}{M_X B_X}-\nu_Q^G*\beta_Q\right\|_\infty
\ll
\Delta_X(Q)+L^{-1/2}
+\frac{Q\|\beta_Q\|_\infty}{L}
+\frac{Q\sqrt L}{X}.}
\tag{2}
\]
这个估计对两切片同时有效。

- 对目标 \(n\equiv a\bmod Q\)，标签 \(h\) 实际读取 \([X-h,2X-h]\) 上的 \(m\equiv a-h\bmod Q\)。把两端移回共同窗的误差至多 \(2(h/Q+1)\)。核心内 \(\sum_h h=O(XL)\)。除以实际纤维大小 \(X/Q+O(1)\)，再归一化，得到 (2) 的第二项和末项。实际纤维分母的取整误差也由末项吸收。
- 共同窗内直接用 \(\Delta_X(Q)\) 逐类支付。这里没有对移动的 \(h\) 调用算术级数渐近。
- 核心与两个幂各不超过 \(X/2\) 的指数矩形只差 \(O(L)\) 条标签。理由是缺掉的标签至少一个幂超过 \(X/4\)。模 \(Q\) 的两个最终指数周期均不超过 \(Q\)，而 \(3\) 轴的暂态也可计入 \(O(Q/L)\) 的归一化计数误差。完整矩形按**共同模 \(Q\)** 周期计数，块的模 \(16\) 条件直接随标签读取。将实际标签分布替换为 \(\nu_Q^G\) 产生第三项。

由 (1) 和 \(\|\beta_Q\|_\infty\le2Q\)，(2) 的右端趋零。这里采用精确的 \(B_X\) 归一化，所以验收和转移都不用计算 Landau–Ramanujan 常数。若要让每个固定惯性素数的读数深度也趋于无穷，可改用 \(Q_j=16\prod_{i\le j}p_i^j\)，保持同一验收。只需将奇素数幂的局部权换为：非零类按赋值奇偶取 \(0\) 或 \(1+1/p\)，零类在深度为奇数时取 \(1/p\)，偶数时取 \(1\)。证明相同。

### 剩余项的精确算术形式

对实际纤维 \(I_a=[X,2X]\cap\{n\equiv a\bmod Q\}\)，写 \(m_a=|I_a|\)，并定义
\[
C_a(h)=\sum_{n\in I_a} b(n-h),\qquad
C_a(h,h')=\sum_{n\in I_a} b(n-h)b(n-h').
\]
真正需要估计的有序异值对余项是
\[
\boxed{\displaystyle
\mathcal R_{G,Q}(X)=
\frac1{|\Omega_{X,r}|}
 \sum_{\substack{a\bmod Q,\ a\equiv r\ (24)\\ m_a>0}}
 \sum_{\substack{\lambda,\lambda'\in G\\ h_\lambda\ne h_{\lambda'}}}
 \left(C_a(h_\lambda,h_{\lambda'})
 -\frac{C_a(h_\lambda)C_a(h_{\lambda'})}{m_a}\right).}
\tag{3}
\]
它也可转成完全有限的带符号 CRT 和。对正余量用精确恒等式
\[
b(m)=\sum_{\substack{d\mid m\\p\mid d\Rightarrow p\equiv3(4)}}(-1)^{\Omega(d)}.
\]
在 \(C_a(h,h')\) 中，展开后逐项数 \([X,2X]\) 内同时满足 \(n\equiv a\bmod Q,\ n\equiv h\bmod d,\ n\equiv h'\bmod e\) 的整数。CRT 不兼容时为零，兼容时用两个端点的地板差。对 \(C_a(h)C_a(h')\) 则分别数两个真实进程。该形式保留惯性赋值奇偶和原始标签重数。

等值对与对角项合计为 \(O(L^{5/2})\)，一致于 \(Q\)。给定 \(h,d\) 至多有一个 \(c\)，所以等值有序对至多 \(O(L^3)\) 个，每项由投影收缩和 Landau 上界支付 \(O(L^{-1/2})\)。因此 (3) 达到 \(o(L^3)\) 就足以控制该块的正交余项。(2) 只支付中心项，尚未给出这个有符号协方差估计。

### 内联复验

下面在 \(X=4096\) 独立回放三个支撑层。最后两列是两条切片双支撑块的真实剩余平方均值，两种计算方式逐项相等。这个小窗用来复验算术和纤维归一化，不用于宣称通过 (1)。


Run `python3 -I -S -B replay.py` for the exact fixed-window mass, defect and residual inversions at three successive supports.
