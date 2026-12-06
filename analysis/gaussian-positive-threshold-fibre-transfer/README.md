**得到了增长 \(Q_X\) 的真实低均值纤维与终端 Gaussian 轮廓之间的双向定量比较。** 比较保留同一个模 \(216\) 切片、整模共享指数相位和实际纤维大小。误差有明确的渐近量级，阈值处无需假定分布连续。本轮没有得到新的总体例外常数。

我核对了两份 PR 的证明文件。[#197 的冻结证明](https://github.com/Samsen879/a303656/blob/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md)给出全窗 Gaussian 二阶矩与阶数尾。[#367](https://github.com/Samsen879/a303656/pull/367)通过实际选相、五行方差及条件逆矩给出的渐近例外上界是总体 \(224885250841757/10^{18}\)，每个固定模 \(216\) 切片 \(227577731963248/10^{18}\)。这些是零事件的上界，不能直接用作正阈值的低轮廓上界。

## 严格匹配引理

沿用完整 3/5 标签族、实际窗口 \(X<n\le2X\) 和
\[
L=\log X,\qquad M=\frac{L^2}{\log3\log5},\qquad
G(n)=\frac1M\sum_{\lambda} R(n-h_\lambda),
\]
其中 \(R(m)=r_2(m)/4\) 对 \(m>0\) 成立，其他处取零。令
\[
U_X=\frac4\pi G,\qquad \mu_X=P_{Q_X}U_X.
\]
\(Q_X\) 是上轮的显式增长模数，满足 \(Q_X\le X^{1/4}\)。以均匀目标为基准，令 \(H_q\) 为**整模最终周期标签律**与模 \(q\) Gaussian 核的卷积，归一到均值 \(1\)。令 \(H_\infty\) 为其 Haar 终端极限，并写
\[
F_r(a)=\Pr_{\rm Haar}(H_\infty\le a\mid N\equiv r\bmod216),
\qquad
\mathcal E_X=\frac{\log\log(3L)}{\log(2L)}.
\]

对每个固定 \(r\bmod216\)，充分大的 \(X\)，所有 \(a\in\mathbb R\)、\(s>0\)，以及 \(Z_X=\mu_X\) 或 \(U_X\)，都有
\[
\boxed{
F_r(a-s)-O\!\left(\frac{\mathcal E_X}{s^2}+\frac{Q_X}{X}\right)
\le \Pr_{X,r}(Z_X\le a)
\le F_r(a+s)+O\!\left(\frac{\mathcal E_X}{s^2}+\frac{Q_X}{X}\right).
}
\tag{1}
\]
常数可对全部 216 个切片统一选取。式 (1) 将低均值事件定位在一个阈值带内，也保留了窄带内可能存在的质量。

### 为什么大模数仍能匹配

先定义真实活动标签的有限轮廓
\[
A_{X,q}(b)=\frac1M\sum_\lambda \ell_\lambda\,\rho_q(b-h_\lambda),
\qquad \ell_\lambda=\frac{(2X-\max(X,h_\lambda))_+}{X},
\]
其中 \(\rho_q(b)=q^{-1}\#\{(x,y)\bmod q:x^2+y^2=b\}\)。实际纤维格点计数给
\[
\|P_qU_X-A_{X,q}\|_{2,\mathrm{unif}}
\ll \frac{q\sqrt X+q^2}{X}\sqrt{1+\log\log(3q)} .
\tag{2}
\]
这里 \(P_q\) 使用真实纤维大小，范数在模 \(q\) 均匀平均。因为所有纤维大小为 \(X/q+O(1)\)，切回真实平均只需相应的权重误差。

关键是**逐导子匹配**，无需假定长度 \(O(L)\) 的指数区间已经遍历了整个 \(Q_X\) 的周期。对导子 \(d\le T\)，实际标签律与最终周期律的字符系数相差 \(O(d/L)\)。两轴各用整模 \(d\) 的实际前周期及周期，长度都至多 \(d\)。内矩形以外只有 \(O(L)\) 个标签，活动长度也只影响这部分。乘入 Gaussian 核的系数界 \(2/d\)，再对所有 \(d\le T\) 的本原字符求平方，得到 \(O(T^2/L^2)\)。

对 \(d>T\)，用
\[
|c_d(h)|\le \sum_{j\mid d,\ j\mid h}j
\]
重排。对 \(j\le\sqrt T\)，剩余倍数和付 \(O(T^{-1/2})\) 乘以完整阶数和；对 \(j>\sqrt T\)，直接付 #197 的阶数尾
\[
\mathcal R_3(\sqrt T)
=\sum_{j>\sqrt T}\frac1{j\,\operatorname{ord}_{j_0}(3)},
\qquad j_0=j/3^{v_3(j)}.
\]
有限标签的指数端点另付 \(O(L^{-1}\sum_{j\mid Q_X}j^{-1})=O(\log(2L)/L)\)。这个计数允许同值标签，不拆解合数模上的指数相位。Haar 标签律使用同一个阶数上界，且没有有限指数端点误差。于是
\[
\|A_{X,Q_X}-H_{Q_X}\|_{2,\mathrm{unif}}^2
\ll \frac{T^2}{L^2}+T^{-1/2}
+\mathcal R_3(\sqrt T)+\frac{\log(2L)}L .
\tag{3}
\]
取 \(T=\lfloor\sqrt L\rfloor\) 即得 \(O(\mathcal E_X)\)。这里使用的是 [#197 的阶数尾](https://github.com/Samsen879/a303656/pull/197)及其 [#376 的显式版本](https://github.com/Samsen879/a303656/pull/376)。与 [#208 的定性匹配](https://github.com/Samsen879/a303656/pull/208)相比，(3) 直接匹配本轮的多项式大小 \(Q_X\)。

最后，\(Q_X\) 包含所有 \(d\le Y\)，其中 \(Y\asymp L\)，所以 \(\|H_{Q_X}-H_\infty\|_2^2\ll\mathcal R_3(Y)\)。对 \(U_X\) 再加上轮已证的实际投影剩余 \(O(L^{-1/2})\)。固定模 \(216\) 切片后，平方误差至多放大 \(216+o(1)\) 倍。真实余类分布与均匀余类的总变差为 \(O(Q_X/X)\)。在同一模 \(Q_X\) 地址上耦合，再用平方误差支付阈值移动，便得到 (1)。

## 对真布尔下尾的接口

令 \(B\) 为完整原生标签上的真实两平方指示之和，包含零残量。对固定 \(\beta>\log2\)，取 \(t>0\) 使 \(\delta=t\beta-(2^t-1)>0\)。上一轮的硬截断与 (1) 给出
\[
\boxed{
\Pr_{X,r}\!\left(B\le \frac{\pi u M}{4L^\beta}\right)
\le F_r(u+2s)
+O_\beta\!\left(
 \frac{\mathcal E_X}{s^2}+\frac{L^{-\delta}}s+\frac{Q_X}{X}
\right),\qquad u\ge0.
}
\tag{4}
\]
例如取 \(s=\mathcal E_X^{1/3}\)，显式阈值外误差为 \(O_\beta(\mathcal E_X^{1/3})\)。剩下的输入恰是终端轮廓在对应**正阈值**以内的质量。#367 的已核验常数只支付 \(F_r(0)\)。[#380](https://github.com/Samsen879/a303656/pull/380) 的有限切片路线另有正阈值输入和完整截点要求，本轮未重配该证书的全部常数。

## 原生固定切片复验

取 \(X=2^{16}\)、\(r=11\bmod216\)，比较 \(216\mid1512=216\cdot7\)。粗 Haar 均值是 \(5/6\)，而细化后的七个均值里恰有一个低于 \(4/5\)。这给出一个实际整模周期的控制，说明粗均值高于阈值时，细化纤维仍可能越过阈值。真实窗口内七个纤维的总变差恰为 \(10/2121\)。

Run `python3 -I -S -B verify.py`.

实跑输出

```text
87 303 [43, 43, 43, 44, 44, 43, 43] 10/2121
5/6 ['311/378', '152/189', '166/189', '166/189', '113/126', '152/189', '283/378']
424284650980703/22816234275540300
```