# A polynomial-support mixed Selberg term above the CRT level

**实际混合项可以做到正幂 Selberg 支持 \(u\le X^{9/100}\)。** 大素数矩形给这个预筛层级的上界乘上严格小于一的因子。一个完整数值例子把系数从 \(8.726646260\) 降到 \(8.726482989\)，两者均以 \(G(h)X/\log X\) 为单位。较低预筛层级的代价远大于这一节省，所得系数仍高于 \(\pi/2\)。

### 混合项定理

设 \(D=X^\alpha,\ E=X^\beta,\ R=X^\gamma\)，固定指数满足
\[
\alpha+\beta>1,\qquad \gamma<\alpha,\qquad
\alpha+2\gamma<\beta/2,\qquad \beta+2\gamma<1.
\]
令 \(\mathcal D,\mathcal E\) 分别为 \((D,2D]\)、\((E,2E]\) 中的惯性素数，定义
\[
J(n)=\sum_{d\in\mathcal D,e\in\mathcal E}\mathbf1_{d\mid n,\ e\mid n+h},
\qquad
W(n)=\left(\sum_{u\le R}\lambda_u\mathbf1_{u\mid n(n+h)}\right)^2.
\]
旧除子 \(u\) 取平方自由惯性支撑，且与预筛模数 \(Q\) 互素。允许 \(|\lambda_u|\le C^{\omega(u)}\)，其中 \(C\) 固定。这涵盖标准最优 Selberg 系数。对每个固定 \(B,A>0\)，一致于 \(1\le h\le2X\)、\(Q\le(\log X)^B\) 及 \(r\bmod Q\)，有
\[
\boxed{\displaystyle
\sum_{\substack{X<n\le2X\\n\equiv r\bmod Q}} W(n)J(n)
=
\left(\sum_{d\in\mathcal D,e\in\mathcal E}\frac1{de}\right)
\sum_{\substack{X<n\le2X\\n\equiv r\bmod Q}} W(n)
+O_A\!\left(\frac X{(\log X)^A}\right).}
\tag{1}
\]
对固定指数区间也可用二进分块加总，端点块允许截短。低预筛保留多条纤维时，逐条加总即可。

**旧根换元。** 展开平方并合并 \(q=[u,v]\le Z=R^2\)。其系数满足 \(|b_q|\le(2C+C^2)^{\omega(q)}\)。每个旧素因子小于 \(d,e\)，所以三者之间的碰撞由支撑大小排除。每个 \(p\mid q\) 的旧根分配到两类：

- \(p\mid q_1\) 取 \(n=0\bmod p\)，且 \(p\nmid h\)。换元 \(n+h=ke\) 后，要求 \(k\) 在模 \(p\) 可逆并固定 \(e\) 的剩余类。
- \(p\mid q_2\) 取 \(n+h=0\bmod p\)。它只要求 \(p\mid k\)。若 \(p\mid h\)，两根合并，只分到这一类。

这里 \(q=q_1q_2\)。由于 \(k\le4X/E<d\)，若 \(d\mid h\)，实际行恒为零。这种坏 \(d\) 只有 \(O_\alpha(1)\) 个，其 CRT 主项乘上旧除子权重后仍为 \(O(XD^{-1}(\log X)^{O(1)})\)。

**AP 余项。** 固定 \(k\) 和 \(e\bmod Q'=\operatorname{lcm}(4,Q)\) 的约化类，\(e\) 的素数 AP 模数为 \(Q'dq_1\)。\(q_2\) 不进入该模数。由 \(\alpha+2\gamma<\beta/2\)，所有这些模数有固定余量地落在 \(E^{1/2}\) 以内。给定 \(q_2\) 时至多有 \(4X/(Eq_2)\) 个正商 \(k\)，所以加总 \(q_2\) 只付出除子权重的调和和。合并 \(dq_1=m\) 的重数也至多是固定次除子函数。带这种权重的最大端点 Bombieri–Vinogradov 由普通版本和 Cauchy–Schwarz 得到：另一因子用逐模粗界 \(O(E\tau(m)/m)\) 及除子调和和控制。取足够多的对数幂后，整个 AP 余项为 \(O_A(X/(\log X)^A)\)。 [Bombieri 原文](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346)

**主项与地板误差。** 对积分变量 \(t=e\) 和每个允许的 \(e\bmod Q'\) 类，商 \(k\) 在长度 \(X/t\) 的区间中满足一个模 \(Q\) 类、\(q_2\mid k\) 和 \((k,q_1)=1\)。个数为
\[
\frac{X}{Qq_2t}\frac{\varphi(q_1)}{q_1}+O(2^{\omega(q_1)}).
\]
其中 \(\varphi(q_1)\) 恰好消去 AP 分母中的同一因子。地板项对旧除子绝对求和是 \(O(EZ(\log X)^{O(1)})\)，由 \(\beta+2\gamma<1\) 得到固定幂节省。再将 \(d-1\) 换成 \(d\)，并用模 \(4\) 素数定理换回 \(e\) 的调和和。每个 \(q\) 有恰好 \(\nu_h(q)\) 种根分配，故主项为
\[
\frac XQ\left(\sum_q b_q\frac{\nu_h(q)}q\right)\sum_{d,e}\frac1{de}.
\]
纯 \(W\) 计数的 CRT 误差为 \(O(Z(\log X)^{O(1)})\)，这就证明了 (1)。

### 上界常数的实际变化

取
\[
\gamma=\frac9{100},\quad
(\alpha_0,\alpha_1)=\left(\frac{41}{200},\frac{21}{100}\right),\quad
(\beta_0,\beta_1)=\left(\frac45,\frac{81}{100}\right).
\]
在整个素数矩形 \(X^{\alpha_0}<d\le X^{\alpha_1}\)、\(X^{\beta_0}<e\le X^{\beta_1}\) 上，极端指数仍满足上述条件。素数调和和给出
\[
\nu=\lim_X\sum_{d,e}\frac1{de}
=\frac14\log(42/41)\log(81/80)
=0.00007483807910\ldots .
\]
每个 \(n+h\le4X\) 至多含一个这样的 \(e\)，每个 \(n\le2X\) 至多含四个这样的 \(d\)，所以 \(0\le J\le4\)。对固定的规范惯性平方截断 \(H\)，实际 \(b_H(n)b_H(n+h)=1\) 时 \(J=0\)。因此若 \(W_0\) 是低模预筛掩码乘最优 Selberg 平方，\(W_0(1-J/4)\) 仍是合法的非负上界。由 (1)，其主项乘上 \(1-\nu/4\)。 [规范惯性平方截断](https://github.com/Samsen879/a303656/pull/215)

普通 Selberg 分母在 \(R=X^\gamma\) 时以 \(\gamma\log X\) 为尺度。按低素数局部密度归一化，先固定低预筛再取 \(X\) 极限，随后提高低模精度与素数界，得到同层级的系数变化
\[
\frac{\pi}{4\gamma}
\quad\longmapsto\quad
\frac{\pi}{4\gamma}(1-\nu/4).
\]
严格节省来自 \(\nu>0\)，并非小数比较。对这套条件下的**单矩形修正**，还有一个直接的范围障碍。由
\(2\gamma<\min(3\beta_0/2-1,1-\beta_0)\) 得 \(\gamma<1/10\)。又由 \(\beta_1-\beta_0<\alpha_0\) 和 \(\alpha_1<\beta_0/2\) 得 \(\nu<1/8\)。即使将它全部用于削减，所得系数仍大于 \(35\pi/16\)。这给出了同层级的严格改进，也量化了它相对 \(\pi/2\) 的损失。 [Selberg 二次型与最优分母](https://kskedlaya.org/ant/chap-selberg.html)

### 原生对照与复验

**端点失败在乘上 Selberg 平方后仍存在。** 固定旧素数 \(7\)，取
\(W=(1-\mathbf1_{7\mid n(n+h)})^2\)，并将 \(e\) 改为 \(X+h<e\le2X+h\)。此时 \(k=1\)。对原生 \(h=6,42\)，旧 CRT 密度 \(g\) 分别为 \(5/7,6/7\)，而在 \(n+h=e\) 为素数的实际计数中，旧筛密度 \(g^*\) 分别为 \(5/6,1\)。素数 AP 估计给出混合余项的主阶系数
\[
\frac{\log2}{4\alpha}\bigl(g^*-\log2\,g\bigr)>0
\quad\text{（单位 \(X/(\log X)^2\)）}.
\]
这里 \(g^*/g=7/6\)。因此主体证明中的商平均不可省略。

以下标准库程序在主体用旧支持 \(\{1,7,11\}\) 的**最优**平方，实际展开含 \([7,11]=77\)。它用逐根 CRT 计数和 \(n=ke-h\) 直接计数互查。有限例核对代数与端点，渐近误差来自上面的证明。


Run `python3 -B verify.py` for the exact integer controls and comparison of coefficients. The upper-bound improvement is only relative to the same low sieve level. At \(X^{0.09}\) it is still much worse than \(\pi/2\). In the upper-bound application, support the preliminary sieve on inert primes above the fixed local cutoffs \(Y\ge H\); the mixed counting theorem itself allows any squarefree inert support coprime to \(Q\) in its stated range.

A detail of the weighted AP estimate: for a divisor-bounded fixed-multiplicity weight \(\tau(m)^K\) and modulus-maximal BV error \(E_m\), apply Cauchy–Schwarz to \(\sum \tau(m)^K E_m\). The first factor is the ordinary BV sum. The second is controlled by \(\sum \tau(m)^{2K}E_m\ll E\sum_{m\le E^{1/2}}\tau(m)^{2K+O(1)}/m\) using the trivial single AP count and its main term. The latter is \(E\) times a fixed power of \(\log X\), so an arbitrarily strong initial log saving absorbs it. In the quotient sum the number of positive multiples of \(q_2\) up to \(4X/E\) is at most \(4X/(Eq_2)\), with no added unit before summing over \(q_2\). The separate floor error in the main term is still paid absolutely across the old divisor support, as specified above.
