# Signed CRT remainder cancellation above the usual level

**在一族真正超过 \(X\) 的 CRT 模数上，证明了实际整数余项的消去。** 可取两轴惯性素数 \(d\asymp X^{1/3}\)、\(e\asymp X^{4/5}\)，因此每个 \(de>X^{17/15}\) 的量级都超出上一轮平方和障碍的通常层级。逐项余差的绝对值之和仍与主项同阶，但带符号的总余差是 \(O_A(X/(\log X)^A)\)，对每个固定 \(A>0\) 成立。结论对 \(1\le h\le2X\) 一致，因而覆盖 3/5 和 7/13 的原生移位。

### 实际整数估计

固定
\[
0<\alpha<\beta/2,\qquad \alpha+\beta>1,\qquad \beta<1.
\]
令 \(D=X^\alpha,\ E=X^\beta\)，并令 \(\mathcal D,\mathcal E\) 分别为 \((D,2D]\)、\((E,2E]\) 内的 \(3\bmod4\) 素数。固定 \(B_0\ge0\)，允许 \(1\le Q\le(\log X)^{B_0}\)。定义
\[
N_{d,e}=\#\{X<n\le2X:n\equiv r\bmod Q,\ d\mid n,\ e\mid n+h\}.
\]
取任意实系数 \(|a_d|\le1\)，并取 \([E,2E]\) 上一致有界且总变差一致有界的实函数 \(w\)。系数和函数都可随 \(X,h,Q,r\) 变化。则对每个固定 \(A>0\)，
\[
\boxed{\displaystyle
\sum_{d\in\mathcal D,\ e\in\mathcal E}
 a_dw(e)\left(N_{d,e}-\frac{X}{Qde}\right)
 \ll_A \frac{X}{(\log X)^A}.}
\tag{1}
\]
隐含常数可依赖上述固定参数和变差上界。所有足够大的 \(X\) 上，每个 \(N_{d,e}\) 都是 \(0\) 或 \(1\)。

对于全一权重，设 \(M=\sum_{d,e}X/(Qde)\)。素数定理给出
\[
M\sim \frac{(\log2)^2}{4\alpha\beta}\frac{X}{Q(\log X)^2}.
\]
令 \(\delta_{d,e}=X/(Qde)\)。由于 \(\max\delta_{d,e}=o(1)\)，逐对使用
\[
|N_{d,e}-\delta_{d,e}|
=N_{d,e}+\delta_{d,e}-2N_{d,e}\delta_{d,e}
\]
可得 \(\sum_{d,e}|N_{d,e}-\delta_{d,e}|\sim 2M\)。因此 (1) 确实检出了余项消去。

**证明。** 换元 \(n+h=ke\)。在实际窗口内 \(k\le4X/E<d\)，后一不等式来自 \(\alpha+\beta>1\)。当 \(d\nmid h\) 时，\(e\equiv h\bar k\bmod d\) 是约化类。当 \(d\mid h\) 时该行的实际计数为零，因为 \(k<d<e\)。这类 \(d\) 只有 \(O_\alpha(1)\) 个，其 CRT 项合计为 \(O(X/(QD\log X))\)。

置 \(Q'=\operatorname{lcm}(4,Q)\)。固定 \(k\) 和 \(e\bmod Q'\) 的约化类 \(u\equiv3\bmod4\)，若 \(ku\equiv r+h\bmod Q\)，则 \(e\) 落在模 \(Q'd\) 的一个约化类中，区间是 \((E,2E]\cap((X+h)/k,(2X+h)/k]\)。用带最大端点和最大约化类的 Bombieri–Vinogradov，再对 \(w\) 分部求和。因为 \(Q'd\ll(\log X)^{B_0}X^\alpha\) 严格低于 \(E^{1/2}\)，对 \(d\) 求和后，每个 \(k,u\) 的误差为 \(O_A(E/(\log X)^A)\)。加总 \(O(X/E)\) 个 \(k\) 和至多 \(Q'\) 个 \(u\)，预先多取若干对数幂即可。 [Bombieri 原文](https://doi.org/10.1112/S0025579300005313)

交换主项的积分与 \(k\) 求和。对每个实数 \(t\in(E,2E]\) 和每个 \(u\)，\(k\) 在长度 \(X/t\) 的区间中取一个模 \(Q\) 类，因此个数为 \(X/(Qt)+O(1)\)，端点与 \(h,r\) 无关地受控。恰有 \(\varphi(Q')/2\) 个 \(u\)。主项遂为
\[
\sum_{d\nmid h}\frac{a_d}{2(d-1)}
       \int_E^{2E}\frac{w(t)}{\log t}\frac{X}{Qt}\,dt
+O\!\left(\frac{E}{(\log X)^2}\right).
\]
用模 \(4\) 素数定理把积分换回 \(\sum_e w(e)/e\)，再把 \(d-1\) 换成 \(d\)。这两步与坏行一并给出
\[
O_A\!\left(\frac{X}{(\log X)^A}
           +\frac{E}{(\log X)^2}
           +\frac{X}{QD\log X}\right).
\]
后两项有固定幂节省，得到 (1)。

### 可放大的范围与反控

将估计在有固定指数余量的二进块上相加，可直接取
\[
X^{1/3}<d\le X^{3/8},\qquad X^{4/5}<e\le X^{9/10}.
\]
仅有 \(O((\log X)^2)\) 个块，包括端点截短块，因此仍有任意对数幂节省。全一权重下，这个矩形的实际计数主项为
\[
\frac{X}{4Q}\bigl(\log(9/8)\bigr)^2.
\]
这给出了常数尺度的可用计数族。

**商只剩 \(1\) 时，结论失效。** 保持 \(d\asymp X^\alpha\)、\(0<\alpha<1/2\)，改取 \(X+h<e\le2X+h\)，并令 \(Q=1\)。此时 \(k=1\) 恰好是唯一可能。相同的素数 AP 估计给出
\[
\sum_{d,e}\left(N_{d,e}-\frac X{de}\right)
=
\frac{X\log2}{4\alpha(\log X)^2}
\left(1-\log\frac{2+h/X}{1+h/X}+o(1)\right).
\]
例如原生固定移位 \(h=6,42\) 的括号都趋于 \(1-\log2>0\)。因而有效机制是**许多商 \(k\) 的端点平均**。单有 \(de>X\) 和素数 AP 分布仍可能留下正的主阶余差。

### 最小复验

程序对原生标签差分别用 CRT 首项公式和直接遍历 \(n=ke-h\) 计数，检查无符号与带符号结果完全相同。四个主体例子包含 \(Q=12,r=6\) 和 \(d\mid h\) 的坏行。输出最后一项是 CRT 密度主项乘 \(10^6\) 后向下取整。


Run `python3 -B verify.py` for independent CRT and direct integer counts in the native 3/5 and 7/13 examples and additional endpoint, composite low-modulus and bad-prime controls. The mathematical assertion is a signed average for a specified prime rectangle (slowly varying weights on the long-prime axis), not arbitrary two-axis weights and not an improvement to the full unweighted correlation constant.

Bounded variation is used only in partial summation through Bombieri–Vinogradov and the AP prime number theorem, with the same endpoint-maximal bound. For any fixed $k$, primes in the long interval exceed $Q'$ and the short prime $d$ when $X$ is sufficiently large. All reduced local classes used by the argument are therefore valid; if a prime dividing $Q$ is the source of a non-coprime $k$, this is already handled by the congruence $ku=r+h$, without ever inverting $k$ modulo $Q$. Only $k$ modulo the separate short prime $d$ is inverted.
