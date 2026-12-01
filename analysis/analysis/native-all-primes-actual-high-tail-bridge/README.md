**可以一次控制所有惯性素数的深位截断误差。** 在真实 \(71/179\bmod216\) 目标窗内，对完整 \(3^c+5^d\) 标签保留重数，存在一个逐素数选深度的规则，使所有省略的高奇赋值合计仍为 \(o((\log X)^3)\) 平均二阶误差。这个预算可以直接用于真实两平方计数。它仍要求保留各素数的一阶拒绝。

## 全素数预算

令 \(\mathcal I_X=\{X/2<n\le X:n\equiv r\bmod216\}\)，\(r=71\) 或 \(179\)，记 \(T=|\mathcal I_X|\)、\(L=\log X\)。取全部 \(s=3^c+5^d<X\)，\(c,d\ge0\)，按指数对计重。对参数 \(H\ge8\)，令 \(e_p\) 为满足 \(p^{e_p}\ge H\) 的最小奇数 \(e_p\ge3\)。定义
\[
E_p(n)=\#\{s<n:v_p(n-s)\ge e_p,\ v_p(n-s)\text{ 为奇数}\},
\qquad
W(n)=\sum_{\substack{p\ge7\\p\equiv3\bmod4}} E_p(n).
\]
则一致于 \(H\) 和两个切片，
\[
\frac1T\sum_{n\in\mathcal I_X} W(n)^2
\ll
L^3 H^{-2/3}
+\frac{L^4 H^{-5/6}}{\sqrt{\log H}}
+L^4 H^{-4/3}
+L^4X^{-1/3}.
\tag{1}
\]
特别取 \(H=L^{6/5}\)，右侧为 \(O(L^3/\sqrt{\log L})\)。

**对角项。** 记 \(M\ll L^2\) 为窗内可能启用的标签数，\(\beta_p=p^{-e_p}\)。固定 \(5\) 轴指数后，命中指定模 \(p^{e_p}\) 余数的 \(3\) 轴指数至多落在一个阶同余类。故最大同余类重数
\[
K_p\ll L+\frac{L^2}{\operatorname{ord}_p(3)},
\qquad K_p\le M.
\]
逐标签的实际启用窗中，整除命中数至多 \(T\beta_p+1\)，因此
\[
T^{-1}\sum_n E_p(n)^2\le M K_p(\beta_p+T^{-1}).
\]

这里不必统一控制各素数的 Wieferich 保阶长度。对 \(Y\le p<2Y\)，若 \(\operatorname{ord}_p(3)\le R\)，则 \(p\) 整除 \(\prod_{1\le j\le R}(3^j-1)\)。取对数得候选数 \(\ll R^2/\log Y\)。按阶分段，阶不超过 \(R\) 的倒数和至多 \(O(R/\log Y)\)，其余至多 \(O(Y/R)\)。取 \(R=\sqrt{Y\log Y}\)，得到
\[
\sum_{Y\le p<2Y}\frac1{\operatorname{ord}_p(3)}
\ll\sqrt{\frac{Y}{\log Y}}.
\]
现在 \(\beta_p\le\min(H^{-1},p^{-3})\)。在 \(Y\asymp H^{1/3}\) 分界求和，得到
\[
\sum_p\beta_p\ll H^{-2/3},
\qquad
\sum_p\frac{\beta_p}{\operatorname{ord}_p(3)}
\ll \frac{H^{-5/6}}{\sqrt{\log H}}.
\]
这给出 (1) 前两项。只有 \(p^3\le X\) 的门可能贡献，故对角端点误差至多 \(O(L^4X^{-2/3})\)。

**跨素数项。** 对 \(p\ne q\)，每个有序标签对 \(s,t\) 使用实际窗口 \(n>\max(s,t)\)。指定两个奇赋值后，展开成四项带符号的 CRT 整除交集，每项端点误差至多 \(1\)。令 \(h_p=\#\{d\ge e_p:d\text{ 奇},\ p^d\le X\}\)，则
\[
\sum_n E_p(n)E_q(n)
=\alpha_p\alpha_q\sum_n M(n)^2+O(M^2h_ph_q),
\quad
\alpha_p=\sum_{\substack{d\ge e_p,\ d\ {\rm odd}\\p^d\le X}}(1-1/p)p^{-d}\le\beta_p,
\]
其中 \(M(n)\) 是目标 \(n\) 的实际已启用标签数。主项求和给 \(O(TL^4H^{-4/3})\)。全部端点误差可一起支付，因为
\[
\sum_p h_p
\le X^{1/3}+X^{1/5}\log_7 X
\ll X^{1/3}.
\]
这给出 (1) 最后一项。证明保留了全部有序标签对和真实端点，没有使用素数门独立性。

## 接到真实两平方计数

令 \(R(n)\) 为真实两平方标签计数。令 \(R_H(n)\) 对 \(p=3\) 保留精确奇偶，对每个惯性 \(p\ge7\) 只拒绝低于 \(e_p\) 的奇赋值。任一被 \(R_H\) 误收的标签，必在同一剩余上被至少一个 \(E_p\) 计入，所以逐目标有
\[
0\le R_H(n)-R(n)\le W(n).
\]
因此对任意固定 \(\tau>0\)，取 \(H=L^{6/5}\) 后，
\[
\frac{\#\{n\in\mathcal I_X:R(n)=0,\ R_H(n)\ge\tau L^{3/2}\}}{T}
\ll \frac1{\tau^2\sqrt{\log L}}.
\]
这给 \(R_H\) 到真实零事件一个全素数深位过桥。尚缺的是 \(R_H\) 本身的低尾，尤其是保留所有一阶惯性拒绝后的联合生存。单门的未屏蔽必要阈值也没有被用于推断真实两平方必要性。

## 实际整数复验

取 \(X=2^{17}\)、\(H=500\)。可能贡献高阶误差的素数为 \(7,11,19,23,31,43,47\)，其中 \(e_7=5\)，其余为 3。对每个实际正剩余分解并检验全部惯性素数，包括精确的 \(3\) 门。两个切片各有 303 个目标。

| 切片 | \(\sum W^2\) | \(\sum(R_H-R)^2\) |
|---|---:|---:|
| 71 | 25 | 5 |
| 179 | 41 | 13 |

Replay: `python3 -I -B verify.py`. This bridges jointly truncated high-valuation tails to the true count, without a low-tail estimate for the retained first-order sieve.
