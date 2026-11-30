# True logarithmic scale and the positive local reference for two-prime fibers

**复核通过。** 在 #1393 的固定干净子盒中，真实二素数加权总计数无条件为 \(O(X\log X)\)。奇异级数参考和则有严格正的 \(X\log X\) 首项，下面给出其系数。两者量级匹配；真实计数的主项和正下界仍未证明。[#1393，固定版本 `d284f3e`](https://github.com/Samsen879/a303656/pull/1393/files)

### 标签、单位与窗口

固定目标单元 \(n\equiv11\bmod216,\ n\equiv a\bmod7\)。源轴 \(s\) 和目标轴 \(t\) 都取同一个原标签并集
\[
\mathcal T_X=\{3^{c_0+6i}+5^d:0\le i<J,\ d\in\{5,23\}\},
\qquad J=\left\lfloor\frac{\log X}{12\log3}\right\rfloor .
\]
每条 \(d\) 族恰有 \(J\) 条标签。跨族也无数值碰撞，因为 \(v_3(5^{23}-5^5)=3\)，而两项 \(3\) 的幂均被 \(3^4\) 整除。故每轴有 \(2J\) 条，异值有序对恰为 \(2J(2J-1)\)。模 \(7\) 下，\(c_0=4,6,8\) 分别给标签余数 \(0,4,5\)，两条 \(d\) 族相同。可统一取 \(c_0=4\) 当 \(a\ne0\)，而 \(a=0\) 取 \(c_0=6\)。标签高度为 \(O(\sqrt X)\)。[原标签定义 #1315](https://github.com/Samsen879/a303656/pull/1315/files) · [显式指数矩形 #1327](https://github.com/Samsen879/a303656/pull/1327/files)

对两轴分别有 \(m_s,m_t\equiv5\bmod24\) 且 \(7\nmid m_s m_t\)。令 \(C=Aq,\ R=Sr_1,\ h=(s-t)/9\)。#1393 子盒中 \(C,R\) 均为模 \(168\) 单位，且均为 \(3\bmod4\)。故
\[
p_\star\equiv C^{-1}m_s\pmod{168},\qquad
r_{2\star}\equiv R^{-1}m_t\pmod{168}
\]
都是单位，且为 \(3\bmod4\)。在 \((C,R)=(CR,h)=1\) 下，\(Rr_{20}\equiv h+Cp_\star\bmod168C\) 有唯一地址。原 \(n\) 步长为 \(1512CR\)，实际 \(j\) 区间长度为 \(X/(1512CR)\)。目标点数是 \(N_X=X/1512+O(1)\)。

写 \(x_1,x_2,x_3,x_4\) 为 \(A,q,S,r_1\) 的对数指数。核对后的尺度为
\[
\begin{array}{c|c}
C & X^{[.185,.195]}\\
R & X^{[.55,.57]}\\
p & X^{[.805,.815]+O(1/L)}\\
r_2 & X^{[.43,.45]+O(1/L)}\\
|J_X| & X^{[.235,.265]+O(1/L)}
\end{array}
\qquad(L=\log X).
\]
原正区及粗核门都有固定裕量。筛水平 \(X^{.05}\) 的平方远小于最短 \(j\) 窗，故二根 Selberg 上界统一给每纤维 \(O(X\Gamma(CRh)/(CRL^2))\)。两条分裂商各提供 \(O(\sqrt L)\) 的加权调和和，两条素数轴各提供 \(O(1)\)，实际标签差的 \(\Gamma(h)\) 平均有界。乘上 \(\Theta(L^2)\) 个标签对，得 \(O(XL)\)。原分母 \(\sqrt2 L N_X\) 下为 \(O(1)\)。[Nowak，Selberg 筛](https://arxiv.org/abs/math/0410010)

### 参考首项的系数

设 \(c_{\rm sp}\) 是**仅含 \(1\bmod4\) 素因子**整数的计数常数，即其计数渐近为 \(c_{\rm sp}x/\sqrt{\log x}\)。设 \(\mathcal B\) 为 #1393 的四维指数盒。以 \(\mathfrak R_X\) 记干净分支中奇异级数积分的原权总和，权为 \(2\log q/L\)。则
\[
\boxed{\displaystyle
\frac{\mathfrak R_X}{XL}\longrightarrow
\frac{c_{\rm sp}^2\,\Sigma_a}{1512(6\log3)^2}
\int_{\mathcal B}
\frac{dx_1\,dx_2\,dx_3\,dx_4}
 {2x_4\sqrt{x_1x_3}(1-x_1-x_2)(1-x_3-x_4)}.}
\]
其中
\[
\Sigma_a=
\left(\frac{168}{\varphi(168)}\right)^2
\prod_{\substack{\ell\ge11\\\ell\equiv3(4)}}
  \frac{1-2/\ell}{(1-1/\ell)^2}\;
\mathbb E_{\rm labels}
\left[
 \prod_{\substack{\ell\mid h\\\ell\equiv1(4)}}(1-1/\ell)
 \prod_{\substack{\ell\mid h\\\ell\ge11,\ \ell\equiv3(4)}}
       \frac{\ell-1}{\ell-2}
\right].
\]
期望按两个原指数和两个 \(d\) 选择的共同周期极限定义。各素数共用原指数，因此不能把这个期望拆成逐素数期望。上式有限且严格正。

系数可逐项核对。固定有限素数集时，在宏观调和窗内，分裂素数 \(\ell\) 整除 \(A\) 或 \(S\) 的各自概率都是 \(1/\ell\)，由固定删素渐近及除去 \(\ell\) 后的同一渐近得到。对分裂 \(\ell\)，若 \(\ell\nmid h\)，允许零个或一个商被它整除，平均局部因子为 \(1\)。若 \(\ell\mid h\)，干净门要求两个商均为单位，平均因子为 \(1-1/\ell\)。固定惰性素数只读取 \(h\) 的共根。移动的 \(q,r_1\) 碰撞为低阶，它们的单素数局部修正趋于 \(1\)。

扩展有限素数集时，高位共因子的概率由 \(\sum_{\ell>W}\ell^{-2}\) 和真实标签平均 \(\mathbb E\sum_{\ell>W,\ell\mid h}\ell^{-1}\ll1/\log W+o(1)\) 控制。后一项由实际指数阶数计数给出。\(\Gamma(CRh)\) 的二阶调和平均有界，故 Cauchy–Schwarz 可用于支付这些尾部。分裂商的两条密度是 \(c_{\rm sp}\,dx_i/\sqrt{x_i}\)，惰性素数的两条密度是 \(dx_i/(2x_i)\)。乘原权 \(2x_2\) 即留下 \(1/(2x_4)\)。最后两条素数对数分别为 \((1-x_1-x_2)L+O(1)\) 和 \((1-x_3-x_4)L+O(1)\)。[固定删素的 Selberg–Delange 输入](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/200/4/114347/remarks-on-the-selberg-delange-method) · [原生标签阶数求和 #1329](https://github.com/Samsen879/a303656/pull/1329/files)

### 几乎素数结果的适用范围

Motohashi 的几乎素数进程结果估计一条读数的分布。此处 \(r_2\) 模数 \(168C\) 的最高指数是 \(.195\)，低于其尺度的一半 \(.215\)；\(p\) 模数 \(168R\) 的最低指数是 \(.55\)，已高于其尺度的一半 \(.4075\)。即使分别补齐两轴的边际，还需要同一 \(j\) 上的双素数计数。[Motohashi，几乎素数进程](https://doi.org/10.2969/jmsj/02820363)

若把 \(r_2\) 放宽成奇半素数，\(r_2\equiv3\bmod4\) 确实强制一枚分裂因子和一枚惰性因子。可尝试把前者吸收进 \(S\)，但保持原 \([.22,.23]\) 商窗要求该因子至多 \(X^{.01}\)，随后仍须核对惰性因子的顺序和粗核门。一般几乎素数结论不给这些限制，也未在本审计中证明可覆盖移动纤维的联合陈型下界。

固定模有限复验覆盖了全部七个 \(a\)。按 \(a=0,\ldots,6\)，可用的 \(c_0\) 为 `6,4,4,4,4,4,4`，目标地址模 \(1512\) 为 `875,659,443,227,11,1307,1091`，两条 \(d\) 族在每格均给 \(m\equiv5\bmod24\) 且 \((m,168)=1\)。全程只读。

`verify.py` independently checks all original CRT cells and cross-family noncollision. The local singular-factor average is not a positive lower bound on the actual prime-pair count.
