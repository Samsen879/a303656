**原 Pell 序列的第 \(8\) 项有一个真整数两平方证书，并能直接重构成平衡的 \(\mathbb Z[\omega]\) 相对范数坐标。** 它不属于冻结指数类，故不计作第十项。对冻结目标，我证明了另一条限制：允许参数随目标增长时，任何以 \(1,Z,U\) 为基底的有理仿射构造，其系数预算仍至少要达到 \(Z^{1/4}\) 量级。

### 原 Pell 序列上的整数正控

取
\[
U+Z\sqrt{250}=(39480499+2496966\sqrt{250})^8.
\]
所得
\[
Z=47786038700138422628905727220717423160362577278223758223408272.
\]
下面的离线复验直接检查两条原整数方程。写 \(u=a+b\omega,\ v=c+d\omega\)，所得四元组满足
\[
u^2+v^2=-(4Z^2+2)+(6Z^2+1)\omega.
\]
行范数 \(b^2+d^2\) 位于上一轮的平衡区间内，且 \(\lfloor(b^2+d^2)/Z^2\rfloor=15\)。取高斯相对范数得到实际整数坐标，再乘 \(1+2i\) 即给出原 \(+25\) 的整数坐标。验证只用整数等式，无需假设 \(W\) 为素数。

冻结指数全为 \(0\bmod64\)，而这个正控的指数为 \(8\)。它的 \(e=73\) 保护读数也为 \(14116711\bmod4259^2\)，与冻结读数 \(4259\cdot4017\) 不同。

### 对实际冻结整数的系数下界

令 \(U^2-250Z^2=1\)，\(X=U+5\sqrt{10}Z>1\)。考虑以下构造类：
\[
u=\frac{u_0+u_ZZ+u_UU}{D},\qquad
v=\frac{v_0+v_ZZ+v_UU}{D},
\]
六个分子系数属于 \(\mathbb Z[\omega]\)。设 \(1\le D\le H\)，它们在基 \(1,\omega\) 下的所有整数坐标绝对值均不超过 \(H\)。**系数允许按目标重新选择。** 若此构造满足相对范数等式，则
\[
\boxed{\quad X\le 1+(600000H^2)^2.\quad}
\]
因此 \(H\gg Z^{1/4}\)。对实际冻结指数 \(e=2(R+M(K+Tt))\)，这还给出明确排除 \(H\le2^{6e}\)，因为 \(X=(39480499+2496966\sqrt{250})^e>2^{25e}\)，而冻结起始指数已经大于 \(40\)。

证明分两步。设 \(r=\sqrt{-11}\)，\(\beta_0=-2+\omega,\ \beta_2=-4+6\omega\)。代入 \(U=(X+X^{-1})/2\) 与 \(Z=\sqrt{10}(X-X^{-1})/100\)，得到
\[
10000X^2\beta_Z
=10\beta_2\bigl[X^4+(178+40r)X^2+1\bigr].
\]
这个四次式在 \(\mathbb Q(r,\sqrt{10},i)\) 上不可约。对偶四次式 \(X^4+AX^2+1\) 若可约，则 \(2-A,-2-A,A^2-4\) 至少一个是平方，可直接比较两个二次因子的系数。这里前三项在 \(\mathbb Q(r)\) 中的有理范数分别为 \(48576,50000,48576\cdot50000\)，均非平方。在加入 \(\sqrt{10},i\) 的双二次扩张中，\(\mathbb Q(r)\) 元素若变成平方，其原平方类只能是 \(1,10,-1,-10\) 之一，因而有理范数必为平方。三项都不满足。

再将原方程乘 \(10000D^2X^2\)。所得残差是次数至多四的代数整数系数多项式。它非零，因为左边是两个次数至多二的多项式之平方和，不能等于上述不可约四次式的非零倍数。令 \(M=600000H^2\)。直接从代入式估计，残差各系数在每个嵌入中的绝对值都不超过 \(M\)。首个非零最高次系数 \(b\) 位于 \(\mathbb Q(r,\sqrt{10})\)，故其绝对范数为 \(|b|^2|\sigma b|^2\)，是非零整数。于是 \(|b|\ge M^{-1}\)，Cauchy 根界即给出 \(X\le1+M^2\)。

这个下界限制的是**仿射构造系数**，与上一轮对实际坐标的 \(O(Z)\) 平衡界相容。更大的系数预算、非仿射构造和冻结正项本身仍开放。


## Reproduce

Run `python3 -I -B verify.py` from this directory. It verifies the actual coordinate identities, the off-class protection reading, and the frozen exponent congruence. The full pre-existing frozen certificate and 47 negative blocks remain in #1717 and were replayed separately. The coefficient bound is proved above; the script verifies the exact positive control and arithmetic inputs, not a uniform finite search.

Dependencies: #1717 fixed orbit and nine positive / 47 negative certificate, #1751 normalization, #1767 relative norm reconstruction. No tenth positive, no changed record.
