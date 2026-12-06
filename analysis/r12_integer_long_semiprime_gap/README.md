# Compute the exact semiprime discrepancy of the actual long-remainder Boolean sieve

在实际长余量上，可以把有限惯性面板的误收**精确归结为两个大惯性素数，并求出全部原生标签的条件平均**。取截止 \(Y=\sqrt X/4\)，在 \(X<n\le2X,\ n\equiv11\bmod216\) 上，有限面板比真正的两平方 Boolean 计数平均多出
\[
\boxed{\displaystyle
C=\frac{\log(64/9)-1}{12\log3\,\log5}
=0.04532324028\ldots}
\]
个标签。再条件化到模 \(7\) 时，七个单元的极限并不相同。

### 精确误收项

取全部真实标签 \(s=3^c+5^d<2X\)，其中 \(c\ge4\) 为偶数、\(d\equiv5\bmod18\)，保留指数对重数。对 \(s<n\)，有 \(m=(n-s)/9\equiv5\bmod24\)。令 \(S_X(n)\) 计数通过所有 \(p\le Y,\ p\equiv3\bmod4\) 偶赋值检查的标签，令 \(T_X(n)\) 用真实的两平方 Boolean 值计数同一批标签。

对充分大的 \(X\)，逐标签有精确等式
\[
S_X(n)-T_X(n)
=\#\{(c,d):n-s=9qr,\ Y<q<r,\ q\equiv r\equiv3\bmod4,\ q,r\text{ 为素数}\}.
\tag{1}
\]
证明是，\(m\equiv1\bmod4\)，所以误收必须至少含两个不同的 \(Y\) 以上奇赋值惯性素数。写 \(m=qra\)，则 \(a<2X/(9Y^2)=32/9\)。因 \((m,6)=1\)，只能有 \(a=1\)。反向由两平方定理立即成立。每个误收余量都大于 \(9X/16\)，确实在长余量区。相同分解也适用于任一固定 \(\sqrt{2/45}<Y/\sqrt X<\sqrt{2/9}\)。

### 带实际标签的条件平均

写 \(L=\log X\)。全部标签有 \((1+o(1))L^2/(36\log3\log5)\) 个，其中 \(s>X/L\) 的只有 \(O(L\log L)\) 个。每个标签的候选素数对都在固定倍数的 \(\sqrt X\) 区间，故非主体标签合计只贡献 \(o(X)\) 个误收标签–目标对。

对主体 \(s\le X/L\)，把 \(q,r\) 除以 \(\sqrt X\)。实际上下端点收敛到区域
\[
\tfrac14<x<y,\qquad 1/9<xy\le2/9.
\]
其面积为 \(A=(\log(64/9)-1)/18\)。模 \(24\) 上，四种惯性素数单位类各配唯一一个同为惯性的单位类，使 \(qr\equiv5\bmod24\)。因此，每个主体标签的计数是 \((A/4+o(1))X/L^2\)。这里用固定模素数定理对缩放区域作矩形逼近，两个双曲线边界面积为零，且 \(s/X\le1/L\) 给出统一夹逼。再除以实际目标数 \(X/216+O(1)\)，即得 \(C\)。 [Walfisz 的素数算术级数定理](https://doi.org/10.1007/BF01218882)

进一步固定 \(n\equiv a\bmod7\)。原生标签 \(s\bmod7\) 在 \(0,4,5\) 上各占 \(1/3+o(1)\)，因为 \(5^d\equiv3\bmod7\)，而 \(3^c\) 循环于 \(1,2,4\)。若 \(s\equiv a\)，(1) 的 \(qr\) 必须被 \(7\) 整除，因而该标签贡献为零。其余标签的 \(qr\bmod7\) 是指定非零值，固定模 \(168\) 的素数对计数多出一个 \(1/6\) 因子，目标窗大小则缩为原来的 \(1/7\)。故
\[
\boxed{\displaystyle
\lim_{X\to\infty}\mathbb E[S_X-T_X\mid n\equiv11\bmod216,\ n\equiv a\bmod7]
=C\begin{cases}
7/9,&a\in\{0,4,5\},\\
7/6,&a\in\{1,2,3,6\}.
\end{cases}}
\]
这一步使用实际指数相位的周期，没有假设不同标签的误收独立。

在这八种固定条件下，对任意 \(K_X\to\infty\)，Markov 给出
\[
\mathbb P(S_X\ge K_X,\ T_X=0)\le (C_{\rm cell}+o(1))/K_X .
\]
因此只要另证有限面板在所选单元的大多数目标上留下趋于无穷的标签，就可过桥到真实 Boolean 非零。**尚缺的是有限面板自身的下尾控制**，特别是只剩有界个标签的目标。

### 精确复验

以下用 \(X=2^{18}\)、\(Y=128\)，逐个实际整数、逐个实际标签比较有限偶赋值门、直接两平方布尔表和 (1) 的素数对表。



Replay: `python3 -I -S -B verify.py`. Label multiplicity means actual exponent pair multiplicity, never Gaussian representation multiplicity.
