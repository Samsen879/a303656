**全 \(3\) 进过滤的局部能量可以统一求和。** 加上任意支撑、任意深度的惯性导子后，第 \(j\) 个本原 \(3\) 进位的总能量为 \(O(3^{-5j/2})\)。这条尾界可以转到原 \(71/179\bmod216\) 短窗中随 \(X\) 增长的投影。对应的实际扣量有逐异值对的有符号公式。

## 全深度的几何衰减

写目标为 \(n=r+216u\)，\(L=\log X\)。第 \(j\) 位指目标索引的本原导子 \(3^j\)，即在原模 \(27\) 上读取到模 \(3^{j+3}\)。令 \(m\) 为任意惯性导子，\(h_m=\operatorname{ord}_m(9)\)，约定 \(h_1=1\)。

只有 \(d\equiv3\bmod18\) 的核心标签能贡献这些新位。对这族标签，固定 \(j,m\) 后，可略去 \(c<j+3\) 的低指数边缘。于是取 \(d=3+18v\)，标签的两个联合地址是
\[
\left(
8^{-1}\frac{5^d-r}{27}\bmod3^j,\quad
9^{c/2}+5^d\bmod m
\right).
\]
记完整共享周期上的联合分布为 \(\rho_{j,m}\)。由于 \(v_3(5^{18}-1)=3\)，第一个地址随 \(v\bmod3^j\) 双射。固定 \(d\) 后，第二个地址又至多命中一个模 \(h_m\) 的半指数类。因此
\[
\max_{a,b}\rho_{j,m}(a,b)\le \frac1{3^j h_m}.
\tag{1}
\]

记 \(\mu_H=K/(54\log3\log5)\) 为这族标签的归一化均值。对 \(27\mid n-s\) 的标签，写 \(n-s=27\cdot8(u-w_s)\) 于 \(3\) 进坐标中。真实局部密度为 \((4/3)\mathbf1_{v_3(u-w_s)\text{ 奇}}\)，其均值为 \(1/3\)，故相对本原系数的绝对值为 \(3/3^j\)。惯性本原系数的绝对值为 \(1/m\)。Parseval 和 (1) 给出第 \((j,m)\) 块的极限能量
\[
E_{j,m}
=\frac{9\mu_H^2}{3^{2j}m^2}
  \sum_{\substack{a\bmod3^j,\ 3\nmid a\\b\bmod m,\ (b,m)=1}}
  |\widehat\rho_{j,m}(a,b)|^2
\le \frac{9\mu_H^2}{3^{2j}m h_m}.
\tag{2}
\]

还有一个精确的共享周期门。令 \(b=v_3(\operatorname{ord}_m(5))\)。给定第一个地址后，\(5^d\bmod m\) 的条件分布只读取 \(v\bmod3^{\min(j,\max(b-2,0))}\)。所以 **\(b<j+2\) 时，本原 \(3^j\) 块精确为零**。若该块非零，则 \(m\) 必有某个底素数 \(p\equiv1\bmod3^{j+2}\)。用此前按最大底素数的全支撑尾界 \(\sum_{P^+(m)>Y}(m h_m)^{-1}\ll Y^{-1/2}\)，得到
\[
\sum_m E_{j,m}\ll\mu_H^2\,3^{-5j/2},
\qquad
\sum_{j>J_0}\sum_m E_{j,m}\ll\mu_H^2\,3^{-5J_0/2}.
\tag{3}
\]

## 可增长的实际窗投影与有符号扣量

令 \(P_{J,Z}\) 为实际窗上由 \(3^jm\) 的联合本原频率张成的投影，其中 \(0\le j\le J\)、惯性导子 \(m\le Z\)。对任意固定 \(A,B,C>0\)，允许
\[
|I|\ge X/L^A,\qquad Z\le L^B,\qquad 3^J\le L^C,\qquad 0\le J_0\le J.
\]
一致于这些选择，
\[
L^{-3}\|(P_{J,Z}-P_{J_0,Z})R\|_2^2
=\sum_{J_0<j\le J,\ m\le Z}E_{j,m}+o(1).
\tag{4}
\]
特别是 \(J_0\to\infty\) 时，新增位在真实短窗中的扣量为 \(o(L^3)\)。

以下是移动端点需要的额外核对。将剩余的各个模 \(3^{j+3}\) 类先在主特征本原频率上合并，模 \(3^j\) 的 Ramanujan 和消去所有较低赋值类。保留的 \(3\) 进因子为
\[
C_j(s)=
\begin{cases}
3^{-(j+3)s},&j\ \text{奇},\\
3^{-(j+4)s}-\tfrac12\,3^{-(j+2)s}(1-3^{-2s}),&j\ \text{偶}.
\end{cases}
\]
它在 \(s=1\) 的绝对系数和为 \(O(3^{-j})\)。与上轮的惯性主因子合并后，逐标签解析误差保留 \(1/(3^jm)\)，两个实际端点都按同一个强制平方归约。其余特征仍适用上轮统一 Perron，因为总导子只增加一个固定对数幂。

为同时处理所有移动层，去掉 \(c<J+3\) 及原高度边缘只损失 \(O((1+J)L)\) 条标签。在有限矩形内，实际联合占用至多
\[
(3^{-j}+O(L^{-1}))(h_m^{-1}+O(L^{-1})).
\]
对 \(3^jm\le L^{1/2}\)，直接用完整共享周期近似。对更大的导子，用此占用界和 Parseval。将占用主项的尾分为 \(3^j>L^{1/4}\) 与 \(m>L^{1/4}\)，分别由几何和及已证乘积尾支付。额外的 \(L^{-1}\) 项求和为 \(O((1+\log Z)/L)\)。实际 Gram 误差 \(O((3^JZ)^2\log(2\cdot3^JZ)/T)\) 也趋零。这证明了 (4)，无需在每个增长层重新取一个固定模极限。

这笔扣量可以写回**大间距异值对**。在任意允许的有限面板上，式 (5) 的核应为 $K_Z$。下列采用完整核 $K_\infty$ 的版本还要求 $Z=Z(X)\to\infty$；固定 $Z$ 时不能换成完整核。令 \(\mathcal H\) 为核心中 \(d\equiv3\bmod18\) 的标签，\(\gamma_H=2K/3\)。对任意 \(\log D=o(L)\)，有
\[
\|(P_{J,Z}-P_{J_0,Z})R\|_2^2
=
\frac{\gamma_H^2}{L}
\sum_{\substack{s,t\in\mathcal H\\|s-t|>D}}
K_\infty(s-t)\,
9\sum_{J_0<j\le J}
\frac{c_{3^j}((s-t)/27)}{3^{2j}}
+o(L^3).
\tag{5}
\]
这里保留指数对重数。逐标签主系数相乘给出 Ramanujan 核，分母中的 \(8\) 是单位，不改变它。内层核一致有界，因此此前的小间距界对有限面板一致适用；仅当 $Z\to\infty$ 时，才可用惯性核的绝对尾界把 $K_Z$ 替换成 $K_\infty$。同值对由单标签短窗上筛支付，边界标签由投影收缩支付。\(J_0=0,J=1\) 时，3 进核正好是 \(3\mathbf1_{81\mid s-t}-1\)，回到已证模 \(81\) 扣量。


## Reproduce

Run `python3 -I -B verify.py` for exact first/second-depth controls: 163 has a nonzero first layer and exactly zero second; 811 has nonzero second. These are exact controls, not a replacement for the analytic proof of full support, moving endpoints, or tail. Dependencies: #1765, #1771, #1774, #1778. A signed bound on the remaining nonlocal variance and the actual zero rate remain open.
