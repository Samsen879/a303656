# A strict ceiling for common-subweight first-moment certificates

Follows [#825](https://github.com/Samsen879/a303656/pull/825) and [#828](https://github.com/Samsen879/a303656/pull/828). This limits only the stated first-moment fixed-projection proof class. It does not upper-bound the actual occupied-line coefficient or settle the full signed shortline contribution.

在 #553 切片 \(4\bmod216\) 的原短线矩形上，我得到一个更强的有符号下界，也证明了共同子权法的一条限制：**即使允许任意常数互逆缩放，并用尽固定同余投影，其一阶矩平方证书仍不足精确空线参考项的 \(2/3\)**。这个限制针对证书，实际占线项的符号比较仍然开放。 [#553 的实际窗口与投影归一化](https://github.com/Samsen879/a303656/pull/553/files)

### 实际占线项的下界

保留原窗口 \(X<n\le2X\)、原标签重数、同模 \(16\) 支撑、\(g=(k,m)=1\) 和两轴真实两平方指示 \(b\)。记 \(L=\log X\)，两条分裂素数轴为
\[
\mathcal B=\{(\alpha,\beta):2/3<\alpha\le7/10,\quad1/10<\beta\le1/5\}.
\]
令 \(A_H(u)\) 和 \(A_L(u)\) 分别为 \(b(u)\) 乘上对应带内**不同**素因子的 \(\log p/L\) 之和。取
\[
F(u)=\sqrt2\,A_L(u)\mathbf1_{\{A_H(u)>0\}}.
\]
对 \(0<u\le X/2\)，高带素因子唯一。一旦 \(A_H(u)>0\)，低带素因子的乘积整除去掉该高素因子的商，故
\[
A_L(u)\le1-\alpha\le\alpha/2,\qquad
F\le A_H/\sqrt2,\qquad F\le\sqrt2 A_L,\qquad F^2\le2/9.
\]
因此对实际定向的两个余量 \(u,v\)，有 \(F(u)F(v)\le A_H(u)A_L(v)\)。这个比较逐整数成立，也保留了实际窗口两端。

用上一轮的归一化记 \(E_X\) 为真占线等式项，\(B_*\) 为精确空线参考常数。对每个先固定的 \(W\ge7\)，
\[
\boxed{\displaystyle
\liminf_X(E_X-B_*)\ge
-B_*+\frac{2K^2}{9}\,U_W^2J_{\min}^2-\frac{2C}{9}W^{-1/4}},
\]
其中 \(K\) 是 Landau–Ramanujan 常数，\(C\) 是未加权共同大素因子尾界的绝对常数，而
\[
\begin{aligned}
U_W&=\prod_{\substack{5\le p\le W\\p\equiv1(4)}}(1-p^{-1})
     \prod_{\substack{7\le p\le W\\p\equiv3(4)}}(1-p^{-2}),\\
J_{\min}&=\frac14\iint_{\mathcal B}
             \frac{d\alpha\,d\beta}{\alpha\sqrt{1-\alpha-\beta}} .
\end{aligned}
\]
这里先把 \(F\) 限制到 \(u\) 与 \(W\) 以下素数互素，再对同支撑族求共同子权平方。固定进程的一阶矩来自 \(b(pqz)=b(z)\)，且 \(pq\le X^{9/10}\)，所以换元后的两个真实端点仍可使用固定模计数。高轴去掉 \(\log p/L\) 后留下积分中的 \(1/\alpha\)，低轴保留原权。比较共同子权平方时，可限制标签 \(s,t\le X/L^3\) 及目标 \(n>X+X/L^3\)，其余正贡献舍弃。共享指数和同值对按 #553 删除。 [固定模两平方计数](https://www.math.purdue.edu/~twooley/publ/2000SUM2S.pdf)

共同素因子 \(\ell>W\) 的扣除可乘 \(2/9\)，因为每对新子权至多为 \(2/9\)。具体地，对 \(\ell\le X^{1/8}\)，写一个余量为 \(\ell z\)，惯性素数时写为 \(\ell^2z\)，再用粗两点筛。只有 \(\ell\mid h\) 的对进入扣除。Cauchy–Schwarz 和 #553 同一共享阶数论证给出 \(\ell^{-1}O((\operatorname{ord}_\ell9^{-1}+L^{-1})^{1/2})\) 的归一化上界。对 \(\ell\asymp V\)，阶数至多 \(T\) 的素数有 \(O(T^2/\log V)\) 个，因为它们整除 \(\prod_{j\le T}(9^j-1)\)。按阶数二分至 \(\sqrt V\)，其余用阶数下界，得到 \(O(V^{-1/4}/\log V)\)。\(\ell>X^{1/8}\) 时，每个非零 \(h\) 只有有界个这样的素因子，直接数倍数即可。故按固定 \(W\)、再令 \(X\to\infty\) 的顺序，得到所写的尾项。与上一轮的 \(b\,w_Hw_L\) 相比，正项系数至少乘 \(200/49\)，同一个未加权尾预算乘 \(2/9\)。

### 与精确空线参考比较

采用上一轮空线参考恒等式
\[
B_*=\frac{\mathcal C}{16}J_HJ_L,\qquad
J_H=\sqrt{1/3}-\sqrt{3/10},\qquad
J_L=\sqrt{9/10}-\sqrt{4/5},
\]
其中 \(\mathcal C\) 是原共同支撑标签相位下
\[
\prod_{\substack{\ell\mid h,\ \ell\ge7\\ \ell\equiv3(4)}}(1+1/\ell)
\prod_{\substack{\ell\mid h\\ \ell\equiv1(4)}}(1-1/\ell)
\]
的均值。

考虑任意共同子权 \(f\ge0\) 满足 \(f\le\lambda A_H,\ f\le\lambda^{-1}A_L\)，其中 \(\lambda>0\) 是常数。它逐点受 \(\sqrt{A_HA_L}\) 支配，进而受
\[
b(u)\sum_{\substack{p\mid u,\ p\in H\\q\mid u,\ q\in L}}
                   \sqrt{\frac{\log p\log q}{L^2}}
\]
支配。对这个上包络做同一固定模一阶计数，相对于 #553 布尔投影的振幅乘数为
\[
J_{\rm geo}=\frac14\iint_{\mathcal B}
\frac{d\alpha\,d\beta}{\sqrt{\alpha\beta(1-\alpha-\beta)}}.
\]
条件期望保序，所以取平方、求和，再取 #553 的逐层固定模极限，任何此类投影证书至多给出 \((\mathcal H/16)J_{\rm geo}^2\)。这里 \(\mathcal H=\sum_d\rho(d)/d\) 是 #553 共享阶数级数。额外固定分裂素数坐标的布尔首项均匀，额外的固定二进和三进坐标在本活跃支撑上也不改变布尔首项。这个上界针对**保留固定同余投影并舍去剩余方差**的步骤，实际共同子权二阶矩仍可更大。

以下粗界已足够：
\[
\mathcal H<9/2,\qquad \mathcal C>1/4,\qquad
\frac{J_{\rm geo}^2}{J_HJ_L}\le\frac{\sqrt{3/10}}{16}.
\]
第三个界直接来自矩形上的 \(\alpha\beta(1-\alpha-\beta)\ge1/75\) 和 \(J_HJ_L\ge1/(1200\sqrt{3/10})\)。为核对第一个界，令 \(D(s)=\prod_{\ell\ge7,\ell\equiv3(4)}(1-\ell^{-s})^{-1}\)。由 \(\rho(d)\le\log9/\log d\)，有 \(\mathcal H\le1+\log9\int_0^\infty(D(1+t)-1)\,dt\)。Euler 恒等式给出 \(D(1+t)^2\le(21/20)(1+1/t)\) 对 \(0<t\le1\) 成立，使用 \(L(s,\chi_4)\ge2/3\) 及 \(\prod_{n\ge7}(1-n^{-2})^{-1}=7/6\)。\(t\ge1\) 的积分小于 \(1/9\)。

为核对 \(\mathcal C\)，删去大于等于 \(1\) 的惯性因子，再用 Jensen。**对分裂素数保留同支撑的奇偶约束**，用 \(\Pr(\ell\mid h)\le\min(1,2/\operatorname{ord}_\ell9)\)。这个因子 \(2\) 来自在固定其余三个指数以后，第四个半指数只走一种奇偶类。到 \(1000\) 的对数损失由下方程序证明小于 \(3/8\)。之后用 \(\operatorname{ord}_\ell9\ge\log\ell/\log9\) 和分部求和，总对数损失小于 \(4/3<\log4\)。 [Rosser–Schoenfeld 素数计数上界，Corollary 1](https://doi.org/10.1215/ijm/1255631807)

所以证书与参考量的比严格小于
\[
18\,\frac{\sqrt{3/10}}{16}<\frac23.
\]
单靠优化这类共同子权及其互素扣除，无法完成补偿。剩下可明确测量的是实际窗口内、固定同余投影以外的占线贡献。

### 精确算术复验

```python
from fractions import Fraction as F
from math import isqrt

def order9(p):
    a, j = 9 % p, 1
    while a != 1:
        a, j = 9*a % p, j+1
    return j

small = sum(min(F(1), F(2, order9(p))) / (p-1)
            for p in range(5, 1001, 4)
            if all(p % d for d in range(2, isqrt(p)+1)))
H = 1 + F(11,5)*(F(21,20)*F(7,3)-1+F(1,9))
S = F(3,8) + 2*F(11,5)*F(1001,1000)*F(13,10)*(F(4,27)+F(8,729))
ratio2 = F(18,16)**2 * F(3,10)
assert small < F(3,8) and H < F(9,2) and S < F(4,3)
assert ratio2 < F(2,3)**2
print(small.numerator*10**6//small.denominator, H, S, ratio2)
```

实跑输出 `365923 3991/900 23438963/18225000 243/640`。本轮复验了比较所用的有理常数，空线极限恒等式沿用上一轮。实际矩形净符号、全局 \(\pi/2\) 系数及例外比例均未获得新结论。
