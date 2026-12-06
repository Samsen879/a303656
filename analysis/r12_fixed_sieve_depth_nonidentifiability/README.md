# Fixed-power valuation support and true fixed-cell first moments do not identify actual covariance

现有上筛有一个可证明的识别障碍。对任意固定 \(1/3<\alpha<1/2\)，可以在**同一实际整数窗、同一原生标签族**上构造另一个 \(0/1\) 指示。它通过 \(X^\alpha\) 以下的全部惯性偶赋值检验，并与真两平方指示有相同的固定 CRT 首矩，但它的标签二阶矩严格超过条件首矩核。因而，这些上筛输入与固定模首矩合用，仍不足以推出所缺的二阶矩等式。

先校准上一轮的结论：固定类上的条件方差下界只在 \(\mu_{\mathcal C}>0\) 时严格为正。对真实计数，条件期望投影仍无条件给出
\[
\liminf_X\mathbb E_{\mathcal C}U_X^2\ge
\mathbb E_{\mathcal C}F_\infty^2 .
\]
原生标签的对角贡献为 \(O((\log X)^{-1/2})\)，所以这也是异值双标签总和的下界。尚缺的是排除这个下界以上的真实二阶质量。

### 同首矩的有限筛指示

记 \(b(m)\) 为真两平方指示，\(g_X(m)\) 为在正奇数 \(m\equiv1\bmod4\) 上通过所有 \(p\le X^\alpha,\ p\equiv3\bmod4\) 偶赋值检验的指示。对 \(m\le CX\)，有精确分解
\[
g_X(m)-b(m)=1
\quad\Longleftrightarrow\quad
m=a q r,\quad b(a)=1,\quad X^\alpha<q<r,\quad q,r\equiv3\bmod4 .
\tag{1}
\]
右侧的 \(q,r\) 为素数。因为 \(3\alpha>1\)，遗漏的大惯性素因子只能出现两枚，且分解唯一。

对每个固定 \(4\mid K\)、奇数类 \(v\equiv1\bmod4\)，以及固定 \(0<A<B\)，(1) 给出
\[
\sum_{\substack{AX<m\le BX\\m\equiv v\ (K)}}g_X(m)
=
(1+\kappa_\alpha)
\sum_{\substack{AX<m\le BX\\m\equiv v\ (K)}}b(m)
+o_K(X/\sqrt{\log X}),
\]
其中
\[
\kappa_\alpha=\frac14
\iint_{\alpha<u<w,\ u+w<1}
\frac{du\,dw}{uw\sqrt{1-u-w}}>0.
\tag{2}
\]

这里的 \(1/4\) 及非单位类可以直接核对。固定 \(a\) 后，在真实区域
\[
X^\alpha<q<r,\qquad AX<a q r\le BX
\]
用固定模素数定理把两素数和换成积分。对第二次替换，将 \(q\) 分二进段。在 \(q\asymp H\) 时，内层积分的大小及总变差为 \(O(X/(aH))\)，故两个素数替换的总误差经 \(a\) 求和仍为 \(X(\log X)^{O(1)}e^{-c\sqrt{\log X}}\)。交换积分与 \(a\) 和之后，剩余类是 \(a\equiv v(qr)^{-1}\bmod K\)。\(qr\) 是 \(1\bmod4\) 的单位，乘以其逆元保持真 Boolean 首矩系数，包括 \(v\) 非单位的情形。模 \(K\) 的单位中恰半数是 \(3\bmod4\)，两枚素数给 \(1/4\)。 [固定模素数定理](https://doi.org/10.1007/BF01218882) · [两平方指示的扭曲 Euler 积](https://arxiv.org/pdf/2111.12662#page=5)

在 \(qr\le X^{1-\epsilon}\) 上，\(a\) 的固定模首矩给出 (2) 的被积函数。靠近 \(qr=X\) 的剩余区用 \(\sum_{a\le T}b(a)\ll T/\sqrt{\log(2T)}\)，其归一化贡献为 \(O(\sqrt\epsilon)+o(1)\)。所以可以先令 \(X\to\infty\)，再令 \(\epsilon\downarrow0\)。这一计算只用单变量素数定理与单变量两平方首矩。 [Landau 计数公式](https://arxiv.org/abs/1003.1094)

### 实际窗上的二阶反控

令 \(\theta=(1+\kappa_\alpha)^{-1}\)。把实际余量范围分成 \(H_X\) 个等长块，每块只保留前 \(\theta\) 比例，记保留集为 \(A_X\)。在奇数余量上定义
\[
\widetilde b_X(m)=\mathbf1_{A_X}(m)g_X(m).
\]
可取 \(H_X\to\infty\) 足够慢，使 (2) 在每个固定 CRT 模数上的累计首矩误差仍为 \(o(X/\sqrt{\log X})\)。具体地，固定模的归一化累积计数一致趋于连续线性函数，按有限模数逐段选择 \(H_X\) 即可。同时取 \(H_X\le\log X\)。于是 \(\widetilde b_X\) 与 \(b\) 在**每个固定 CRT 类和每个固定宏观子窗**上有相同首项。

对两族原生标签 \(s=3^c+5^d=O(\sqrt X)\)，除 \(O(H_X\sqrt X)\) 个靠近块端点的目标外，全部 \((n-s)/9\) 的块保留状态都等于 \(n/9\) 的保留状态。这个误差即使乘上归一化计数的平方上限 \(O(\log X)\)，仍趋零。因此替代计数 \(\widetilde U_X\) 的首矩几乎全落在比例为 \(\theta+o(1)\) 的同一批实际目标上，并且每个固定 CRT 类都如此。

现在对任一固定精化类 \(\mathcal C\)，再按鞅的第 \(j\) 级固定模分格。在每格对保留目标用 Cauchy–Schwarz，求和得到
\[
\liminf_X\mathbb E_{\mathcal C}\widetilde U_X^2
\ge \theta^{-1}\mathbb E_{\mathcal C} F_j^2.
\]
令 \(j\to\infty\)，右边变为
\[
\boxed{(1+\kappa_\alpha)\mathbb E_{\mathcal C}F_\infty^2.}
\]
在 \(\mu_{\mathcal C}>0\) 的类上，这是严格超额，而且替代计数的对角贡献仍为 \(o(1)\)。因此超额确实发生在双标签项。

该反控的范围是**固定幂截断**下的偶赋值支持，加固定 CRT 单标签首矩。它没有判定真实二阶矩是否等于鞅核，也不排除使用大素数尾或更强的带符号信息关闭差额。当 \(\alpha\uparrow1/2\) 时，\(\kappa_\alpha\to0\)。

### 短原生复验

下面是 (1) 的实际长余量控制，含非平凡两平方辅因子 \(a=5\)。它落在原模 \(216\) 相位及模 \(7\) 第 \(5\) 子单元。

Replay with `python3 -I -S -B verify.py`.

输出为 `17913971 3206 1990085 619 643`。该实际候选通过 \(X^{3/8}\) 以下的全部惯性行，但 \(q,r\) 的奇赋值严格否决其两平方性。

The alternate indicators are not assumed to dominate pointwise or to coincide with Boolean norms. Uniformity at the shifted endpoints follows by taking the fixed-window cumulative limits on a compact positive interval and using monotonicity against their continuous limiting distributions, before choosing the slowly increasing block count. Bounding the number of boundary-affected targets by O(H_X√X), even with trivial O(log X) squared normalized size, is sufficient. This only exhibits nonidentifiability from the stated information; it neither refutes nor proves an actual Boolean covariance equality.
