# Effective height and exact periods for a growing inert-mask panel

**可证的显式增长率**是
\[
r(X)=\left\lfloor\sqrt{\frac{\log\log X}{40\log\log\log X}}\right\rfloor .
\]
当右侧至少为 \(32\) 时，每个区间 \((X,2X)\) 内都有实际整数 \(n\)，同时拥有两条真平方和锚点和 \(2^{r(X)}\) 条测试标签。对每个选定惰性素数子集，恰有对应测试行在子集内取精确奇赋值，在选定的其余素数处为单位。全部残余严格为正。空子集行的结论是局部单位，两个锚点另有真实平方坐标。

### 缩短周期并保留全部模式

选 \(r\) 个素数 \(\ell_i\equiv3\pmod4\) 于 \((U,2U]\)。从 \((3^{\ell_i}+1)/4\equiv3\pmod4\) 取惰性素数 \(p_i\)，使 \(w_i=v_{p_i}(3^{\ell_i}+1)\) 为奇数。其 \(3\) 阶恰为 \(2\ell_i\)，因此 \(p_i>2U\)，各 \(p_i\) 互异，也不会等于任何辅助素数 \(\ell_j\)。

这个分离允许把上一轮的平方乘积换成 \(E_J=2\prod_{i\in J}\ell_i\)，同时把锚点深度降到 \(m_i=w_i+1\)。设 \(M=\prod_i p_i^{m_i}\)，采用共同基指数 \(t\) 和标签
\[
A=3^{t+3}+5^t,\qquad B=3^{t+1}+5^{t+2},\qquad
S_J=3^{t+3+E_J}+5^{t+j_J}.
\]
由于 \(B-A=24(5^t-3^t)\)，共同基指数的**精确**周期是
\[
L_0=\operatorname{ord}_{M}(3/5).
\]
第五轴则可逐行缩短。令 \(D_J\) 为 \(5\) 在入选素数的 \(p_i^{m_i}\) 和其余素数的 \(p_i\) 上的阶的最小公倍数。取互异正倍数 \(j_J\) 的方法是按 \(D_J\) 递减处理，每次选最小未占用倍数。因此
\[
\max_J j_J\le 2^r L_5,\qquad L_5=\operatorname{ord}_M(5).
\]
对 \(n\equiv A\pmod M\)，未入选位置只需第五轴模 \(p_i\) 中和，此时 \(2\ell_i\nmid E_J\)，残余是单位。入选位置用深度 \(m_i\) 中和，再由提升指数得到 \(v_{p_i}(n-S_J)=w_i\)。其中 \(p_i>2U\) 保证乘积 \(E_J/(2\ell_i)\) 没有额外的 \(p_i\) 因子。

### 从周期到实际高度

取
\[
H=\max\!\left(L_0,\ 3+2\prod_i\ell_i,\ \max_J j_J,\
                    \left\lceil\log_5(16M)\right\rceil\right).
\]
对每个 \(X\ge5^{4H}\)，取 \(t=L_0\lfloor\log_5 X/(4L_0)\rfloor\)。全部标签小于 \(2\sqrt X\)。令 \(K=1+(B-A)/(2M)\)，并取整数 \(u,v\) 满足 \(u+v=K\)。两个实际坐标来自恒等式
\[
n=A+M(u^2+v^2)=B+M\big((u-1)^2+(v-1)^2\big).
\]
\(M\) 是平方，因此两式都给出整数平方坐标。每个 \(p_i\) 至多删去一个 \(u\bmod p_i\)，就能让两个未缩放平方和都是单位。二次函数的最小值小于 \(X\)，因为 \(K<2\sqrt X/M\)。从上升支的实根 \(n(u_0)=X\) 起，长度 \(\sqrt{X/M}/8\) 的区间全部落在 \(X<n<2X\)，其增量上界为 \((\sqrt2/4+1/32)X\)。该区间包含一个完整的 \(\prod_i p_i\) 周期，故实际 \(n\) 存在，且两个锚点的赋值恰为 \(m_i\)。

显式常数来自 Bennett–Martin–O’Bryant–Rechnitzer 的 Corollary 1.7。对 \(x\ge1000\)，模 \(4\) 的 \(3\) 类满足 \(|\theta(x;4,3)-x/2|<0.40x/\log x\)，因此 \((U,2U]\) 内至少有 \(U/(4\log(2U))\) 个可选素数。取 \(U=16r\log r\)、\(r\ge32\)，就有足够的辅助素数。再用 \((w_i+1)\log p_i<2\ell_i\log3\)，得 \(\log M<71r^2\log r\)，以及 \(\log H\le72r^2\log r\)。所以 \(\log\log X\ge73r^2\log r\) 已足够，代入开头的 \(r(X)\) 即得结论。[原论文，Corollary 1.7](https://arxiv.org/pdf/1802.00085#page=7)

### 这条构造的高度障碍

固定一组选定素数，保留共同正基指数 \(t\)、两个深锚点和第五轴中和条件。设
\[
C=\max\!\left(L_0,L_5,2\prod_i\ell_i\right).
\]
在这个构造内，最小可实现目标 \(n_{\min}\) 满足
\[
\log\log n_{\min}=\log C+O(r),
\]
其中常数绝对。下界来自三条整除门：\(L_0\mid t\)，全集行的正第五轴偏移被 \(L_5\) 整除，而其正第三轴偏移被 \(2\prod_i\ell_i\) 整除。上界来自上述实际坐标构造，因 \(H=O(2^r C)\)。于是，即使周期缩短，这条路线仍要求 \(\log\log n\ge r\log r-O(r)\)。

一个足以匹配该障碍的算术输入是：对每个充分大的 \(U\)，在 \((U,2U]\) 内有 \(\gg U/\log U\) 个辅助素数能选到 \(p_i^{w_i}\le\ell_i^a\)，其中 \(a\) 固定。该输入会把 \(\log M\) 降到 \(O(r\log r)\)，从而实现 \(r\asymp\log\log X/\log\log\log X\)。本轮没有证明这种小奇赋值因子的供给。

### 实际整数复验

取 \((\ell_i,p_i)=(3,7),(11,67)\)。同一深度下，旧欧拉周期为 \(30954\)，精确共同基指数周期为 \(2211\)。四条第五轴偏移仅需 \(66,462,4422,30954\)。取 \(t=2211\) 和 \(X=5^{66330}\)，下面直接构造实际坐标，并检查全部四种模式。反控 \(t=33\) 通过模 \(7,67\) 的相位，但在 \(67^2\) 上失败。


Run `python3 -B verify.py` for the actual four-mask witness and exact order/period checks. The small example shares the required prime/order separation directly and is not presented as a literal instance of the interval selection used for \(r\ge32\).

For the explicit window bound, the primary estimate gives
\(\vartheta(2U;4,3)-\vartheta(U;4,3)>U/4\) for \(U\ge1000\), since the two errors total at most \(1.2 U/\log U\). Divide by \(\log(2U)\). For \(U=16 r\log r\), it is enough that \(r^3\ge32\log r\), which holds for \(r\ge32\) and strengthens as \(r\) grows. The product bound follows from \(p_i^{w_i}<(3^{\ell_i})\) and \(w_i+1\le2w_i\). Also \(L_0,L_5\le M\), the row-period bound is \(2^rM\), and \(3+2\prod_i\ell_i\le5(2U)^r\). These imply the stated \(\log H\) ceiling. Inverting it uses \(r^2\le\log\log X/(40\log\log\log X)\) and \(\log r\le\frac12\log\log\log X\). No bound on small cyclotomic factors is assumed.

For the minimum-height comparison, \(\log M=O(\sum_i\ell_i)\le O(rC)\) in this window construction. Thus the additional \(\lceil\log_5(16M)\rceil\) entry in \(H\) is also \(O(2^r C)\), not an unaccounted height cost. The lower comparison concerns this specified construction with a positive common base exponent and enforced axis neutralizations; it is not a general lower bound for all same-target mask constructions.
