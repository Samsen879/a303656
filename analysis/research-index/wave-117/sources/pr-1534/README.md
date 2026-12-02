**71/179 的有限窗转移现在有一个完全显式的停机门。** 我把 #376 的遗漏能量尾与 #380 的分裂核逆矩放进同一个预算，证明两项合起来随截点下降，并给出了足以保住当前上界相对于 #1520 优势的整数参数。**仍缺真实 Gaussian 原始二阶矩的数值上误差，因此没有无条件的数值 \(X_0\)。**

比较使用的是统一逐切片上界。#1520 为 **226.891950647694 ppm**，全地址投影为 **226.886965867679 ppm**，后者的最坏格是 71、179。可用的有限窗损失为
\[
\delta=\frac{4984780015}{10^{18}}.
\]
全窗渐近上界仍为 **224.202027299178 ppm**。本轮没有重跑地址或改动这两个渐近上界。[#1520 冻结基线](https://github.com/Samsen879/a303656/pull/1520)

### 1. 显式控制分裂核与遗漏能量的乘积

取 \(q=\operatorname{lcm}(1,\ldots,T)\)，\(T\ge35801\)。记 \(C_{\rm sp}\) 为 #380 有限窗转移中使用的分裂损失因子。取逆矩阶 \(h=2\)，则
\[
C_{\rm sp}^2\le4A_2(q)\le64(1+\log T)^{5/8}.
\]

证明只用 Euler 乘积。取 \(s=1+1/\log T\)。在 \(\zeta(s)L(s,\chi_4)\) 的对数 Euler 展开中，所有项非负，分裂素数的一阶项出现两次。又 \(0<L(s,\chi_4)\le1\)，故
\[
\sum_{\substack{p\le T\\p\equiv1(4)}}\frac1p
\le \tfrac12\log(1+\log T)+2.
\]
这里用 \(\sum_{p\le T}\log(p)/p\le2\log T\) 将 \(p^{-s}\) 换回 \(p^{-1}\)。#380 的二次逆矩因子满足
\[
\log\frac{1-3/(4p)}{(1-1/p)^2}
\le\frac{5}{4p}+\frac1{p(p-1)}.
\]
对 \(p\ge5\) 求和，余项至多 \(1/4\)，给出 \(A_2(q)\le e^{11/4}(1+\log T)^{5/8}\)。

令 \(n\) 为 8 的倍数，取 \(T=3^{\,2^{n+1}}\)。代入 #376 的显式 \(R_3^*(T)\) 后得到一个**纯有理数**停机式：
\[
4R_3^*(T)C_{\rm sp}^2
\le45360(n+6)\,2^{-3n/8}.
\]
右端趋零。因此在固定 \(q\) 之前就能预算掉遗漏能量，分裂因子的增长不会抵消这个衰减。[#376 显式遗漏能量](https://github.com/Samsen879/a303656/tree/df3852b31db99d9a601c8759fdbfc0919dbe5885) · [#380 有限窗立方根转移](https://github.com/Samsen879/a303656/tree/f8485e63239610e94efaef24d263f73537dad0f9)

### 2. 接到 71/179 的冻结上界

沿用 #380 的 \(\kappa=1/216\)。全地址证书的逆矩输入可用旧统一容量界控制，给出
\[
\mathcal J_r\le
\frac{K_7(1+926977884/10^{12})}
     {(1095/1575)/(2268000/3220063)}
=1.048238070882\ldots<11/10 .
\]
因此无需为 71/179 再扫种子。令 \(\widetilde D_X(q)=X^{-1}\sum_{X<m\le2X}|V_X(m)-\pi H_q(m)|^2\)。当 \(X\ge47088\) 时，每个实际切片的均方误差至多是 \(\widetilde D_X(q)\) 的 217 倍。假如有一个可核验的有限窗上界
\[
\widetilde D_X(q)/\pi^2\le 4R_3^*(T)+\eta_X,
\]
则下列条件足以使该有限窗的 71、179 两格均**严格优于 #1520 的统一逐格上界**：
\[
\begin{gathered}
n=376,\qquad T=3^{\,2^{377}},\qquad q=\operatorname{lcm}(1,\ldots,T),\\
X\ge\max\{47088,\ 216+q/(2\delta)\},\\
\eta_X\le
\eta_*=\frac{\delta^3}
 {432\cdot217\cdot((11/10)216)^2\cdot144\cdot2^{235}}
\in(2.943,2.944)\cdot10^{-108}.
\end{gathered}
\]
这里给总变差留 \(\delta/2\)，给立方根项留 \(\delta/2\)；立方根预算中遗漏能量和实际误差各占一半。376 是用上述保守不等式认证的第一个 8 的倍数。它是一个形式上的有限截点，计算规模远超可运行范围。

这个桥本身还有一个严格的规模障碍。即使不加上述巨大截断，#374/#380 要求 \(q\) 含 \(64\cdot27\) 及全部 1913 个截点惯性素数，其强制因子已经有 **7771 位十进制数字**。若实际切片只有 \(N_r<q/216\) 个点，模 \(q\) 总变差恰为 \(1-216 N_r/q\)。因而在这个桥内，想把总变差压至 \(\delta/2\)，窗口尺度必须接近完整 \(q\)。这项障碍与三行或七行分数的精度无关。[#374 固定切片有限桥](https://github.com/Samsen879/a303656/tree/a0247aca327a327150169d6fefac1d7e8fad4c0a)

### 3. 仍需认证的真实整数输入

可以把有限均方误差的其余部分缩到一个明确的原始二阶矩接口。令 \(\Lambda_X\) 是原带重数标签集，
\[
L_s=(2X-s)_+-(X-s)_+,\qquad
J_{X,q}=\frac1{XM_X}\sum_{s\in\Lambda_X}L_s\,\nu_q(\,\cdot-s\,).
\]
记归一化模 \(q\) 内积为 \(\langle\cdot,\cdot\rangle_q\)，\(P_q^*=\|H_q\|_q^2\)。对真实 Gaussian \(V_X\)，逐格圆盘平铺给出
\[
\left|\frac1X\sum_{X<m\le2X}V_X(m)H_q(m)
-\pi\langle J_{X,q},H_q\rangle_q\right|
\le
E_{\rm lat}:=
\frac{q(10\sqrt{2X}+4q)}{XM_X}
\sum_{s\in\Lambda_X}\langle H_q,\nu_q(\cdot-s)\rangle_q .
\]
每个固定 \((x,y)\bmod q\) 的盘内计数误差至多 \(5R/q+2\)：以边长 \(q\) 的格方块向内和向外夹住半径 \(R\) 的圆盘。两个端点相减后按范数余类求和，故保留真实半开窗口、负余量为空和原点重数。

若真实原始二阶矩满足
\[
\frac1{\pi^2X}\sum_{X<m\le2X}V_X(m)^2
\le L/\pi^2+\eta_{\rm raw}(X),
\]
则可取
\[
\eta_X=
\eta_{\rm raw}(X)+2|\langle J_{X,q},H_q\rangle_q-P_q^*|
+\frac{2E_{\rm lat}}{\pi}+\frac{qP_q^*}{X}.
\]
后面三项都有显式有限表达式。**剩余的有效性输入是 \(\eta_{\rm raw}(X)\) 的统一数值上界**。冻结 #197 的实际移位相关估计中，Chamizo 项仍以未指定乘数的大 \(O\) 使用。本轮没有给该乘数赋数值，也不把 Haar 能量尾当作真实二阶矩的误差。[#197 实际 Gaussian 二阶矩](https://github.com/Samsen879/a303656/blob/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md) · [#208 实际 \(L^2\) 转移](https://github.com/Samsen879/a303656/tree/44bbb5b97bad5ff75649cb48895be9ed92d0f390) · [#212 整数零事件转移](https://github.com/Samsen879/a303656/tree/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60)

### 独立复验

以下标准库代码精确重放停机预算、强制模数位数和一个真实窗口的格点交叉项。小窗控制取 \(X=128,q=24,M_X=1\)，用于核对线性归一化、原点和双端点；\(q=24\) 不满足完整惯性截点。

See `verify.py`.

实跑输出：

```text
threshold 996956003/200000000000000000 376 eta range 2943 2944 -111
mandatory q floor 1913 7771 155167493
real control 22 155/144 15613/768 99355/1536 20075/18432 3344/3
```



The baseline for the all-address score is #1529. Root checked the original #374, #376 and #380 dependency formulas, exact rational budgets and literal lattice control. This is a conditional finite-window stopping test, not an unconditional Finiteness or X0 result.
