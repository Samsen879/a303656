# Asymmetric root-colored mixed sieve and a true quotient-model obstruction

**有两项进展。** 按根分色后，可证明的正幂支持从对称的 \(\gamma_1=\gamma_2<1/10\) 扩到例如 \((\gamma_1,\gamma_2)=(0.133,0.074)\)。但在这一交换次序和避碰撞条件下，\(\gamma_1+\gamma_2<3/14\)，离完整的 \(1/2\) 仍远。另一方面，先直接在商 \(k=(n+h)/e\) 上求和，得到一个标准最优第二轴权重的**主阶反控**：在一组固定幂指数上，实际混合项至少为 CRT 模型的 \((2/\pi)\sqrt{14/5}=1.0652686\ldots\) 倍。这个偏差发生在 \(k\to\infty\) 的主体区间。

### 1. 分色后的正幂范围

取 \(d\asymp X^\alpha,\ e\asymp X^\beta\) 为两轴惯性素数。旧权重为
\[
W(n)=\left(
 \sum_{\substack{u\le X^{\gamma_1},\ v\le X^{\gamma_2}\\
                 u\mid n,\ v\mid n+h}}
 \lambda_{u,v}\right)^2 .
\]
旧除子平方自由，使用惯性素数，与低预筛模数 \(Q\) 互素。设 \((u,h)=1\)，即合根只放在第二轴。允许 \(|\lambda_{u,v}|\le C^{\omega(uv)}\)。令 \(J\) 是大素数矩形的命中计数。若
\[
\alpha+\beta>1,\quad
\max(\gamma_1,\gamma_2)<\alpha,\quad
\alpha+2\gamma_1<\beta/2,\quad
\beta+2\gamma_2<1,
\tag{1}
\]
则对每个固定 \(A,B>0\)，一致于 \(1\le h\le2X\)、\(Q\le(\log X)^B\) 和 \(r\bmod Q\)，有
\[
\sum_{\substack{X<n\le2X\\n\equiv r\ (Q)}}W(n)J(n)
=
\left(\sum_{d,e}\frac1{de}\right)
\sum_{\substack{X<n\le2X\\n\equiv r\ (Q)}}W(n)
+O_A\!\left(X(\log X)^{-A}\right).
\tag{2}
\]

展开平方后，令 \(q_1=[u,u']\)、\(q_2=[v,v']\)。交叉项中若 \((q_1,q_2)>1\)，则该项恒为零，因为第一轴的素因子与 \(h\) 互素。其余项的系数由固定次除子函数控制。换元 \(n+h=ke\) 后，\(q_2\mid k\)，而 \(q_1\) 只进入 \(e\) 的 AP。没有 \(d,e\) 与旧除子的碰撞，因为 \(\max(\gamma_1,\gamma_2)<\alpha\)。若 \(d\mid h\)，实际行恒为零，因为 \(k<d<e\)。这类 \(d\) 只有 \(O_\alpha(1)\) 个，CRT 项有固定幂节省。

对每个 \(q_2\)，至多 \(4X/(Eq_2)\) 个 \(k\) 进入 AP 误差。先在这一层求和，把 \(q_2\) 的权重变成除子调和和。AP 模数至多 \(\operatorname{lcm}(4,Q)dq_1\)，由 (1) 有固定余量地低于 \(E^{1/2}\)。用带最大端点的 Bombieri–Vinogradov，再用 Cauchy–Schwarz 吸收固定次除子权重。主项交换积分和商求和后，商数为
\[
\frac{X}{Qq_2t}\frac{\varphi(q_1)}{q_1}
+O(2^{\omega(q_1)}),\qquad t=e .
\]
地板误差现在只需对第二轴的 \(q_2\le X^{2\gamma_2}\) 作稠密计数。对第一轴保留 AP 分母 \(1/\varphi(q_1)\)，所以合计为 \(O(EX^{2\gamma_2}(\log X)^{O(1)})\)。这正是分色后取到的新范围。 [Bombieri 原文](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346)

例如 \((\alpha,\beta,\gamma_1,\gamma_2)=(0.155,0.85,0.133,0.074)\) 满足全部条件，总支持指数为 \(0.207\)。一般地，
\[
2(\gamma_1+\gamma_2)
<\min(2\alpha,\beta/2-\alpha)+1-\beta
\le
\begin{cases}
\beta/2,&\beta\le6/7,\\
1-2\beta/3,&\beta\ge6/7 .
\end{cases}
\]
故上限是 \(3/14\)，可从下方逼近。式 (2) 给出的同层级削减仍是合法的，但没有降低 \(\pi/2\) 上界。就单矩形修正而言，将两根合并后的 Selberg 主项底线按总支持指数计算，已至少是 \(\pi/[4(\gamma_1+\gamma_2)]>7\pi/6\)。矩形的素数调和质量小于 \(1/8\)，不足以补回这个差距。 [Selberg 二次型](https://kskedlaya.org/ant/chap-selberg.html)

### 2. 先求和于商，得到标准最优权重的反控

只在第二轴放旧权重。固定 \(Y\)，以 \(p>Y,\ p\equiv3\bmod4\) 为筛素数。令 \(W_R(k)\) 是标准最优的一维 Selberg 平方，支撑 \(v\le R=X^\gamma\)。设 \(1-\beta<\alpha<\beta/2\) 且 \(\gamma<\alpha\)。这里无需 \(\beta+2\gamma<1\)。

因为 \(e>R\)，实际 \(W_R(n+h)=W_R(k)\)。**在展开旧除子前**保留整个 \(W_R(k)\)，直接把它带入 BV。标准系数的除子上界给出
\(\sum_{k\le4X/E}W_R(k)\ll (X/E)(\log X)^{O(1)}\)。因此实际混合计数等于
\[
\frac12\sum_{d\nmid h}\frac1{d-1}
 \int_E^{2E}\frac1{\log t}
 \sum_{(X+h)/t<k\le(2X+h)/t}W_R(k)\,dt
+O_A\!\left(X(\log X)^{-A}\right).
\tag{3}
\]
这个公式完全保留了商上的真实密度。

令 \(f_Y(k)\) 指示 \(k\) 没有大于 \(Y\) 的惯性素因子。在这些 \(k\) 上，\(W_R(k)=1\)。用有限小素数因子及大惯性平方的 Möbius 剥离，从 Landau 渐近得到
\[
\sum_{k\le z} f_Y(k)\sim c_Y\,z/\sqrt{\log z}.
\]
具体地，先对能整除小惯性素数乘积的 \(s\) 求和，再对仅含大惯性素数的 \(m\) 用 \(\mu(m)\) 加权，计数 \(b(u)\) 满足 \(s m^2u\le z\) 的项。大 \(m\) 的尾部由 \(\sum m^{-2}\) 控制。另一方面，最优平方的 CRT 均值是 \(1/V_Y(R)\)，其中
\[
V_Y(R)=\sum_{\substack{v\le R\ {\rm 平方自由}\\
                 p\mid v\Rightarrow p>Y,\ p\equiv3(4)}}
                 \prod_{p\mid v}\frac1{p-1}
\sim \frac{2}{\pi c_Y}\sqrt{\log R}.
\]
最后的常数可直接核对：\(f_Y\) 在 \(1+s\) 的 Dirichlet 级数乘上 \(V_Y\) 权重在 \(s\) 的级数，再除以 \(\zeta(1+s)\)，其局部因子为 \(1+(p^{-s}-p^{-2s})/[p(p-1)]\)，乘积趋于 \(1\)。非负 Tauberian 定理给出 \(\Gamma(3/2)\)，与 \(f_Y\) 的 \(\Gamma(1/2)\) 合成 \(\pi/2\)。 [Landau 渐近](https://arxiv.org/pdf/2111.12662) · [非负 Tauberian 定理，Lemma 2](https://emis.de/ft/23138)

在 (3) 中只保留 \(f_Y=1\) 的商。积分所用商区间的两个端点都是 \(X/E\) 的有界正倍数，区间长度也与 \(X/E\) 同阶。于是实际混合项与其 CRT 主项之比的下极限至少为
\[
\boxed{\frac2\pi\sqrt{\frac{\gamma}{1-\beta}}.}
\]
取 \((\alpha,\beta,\gamma)=(3/10,9/10,7/25)\) 即得 \(1.0652686\ldots>1\)。该下界对 \(1\le h\le2X\) 一致。它证明了这一较深第二轴上**真实的主阶正余差**，但未判定绝对地板界刚失效后的中间范围。

### 3. 原生精确复验

以下用 \(3/5\) 的 \(3^2+1-(3+1)=6\) 和 \(7/13\) 的 \(7^2+1-(7+1)=42\)。前者在 \(7\) 读第一根，后者把合根 \(7\) 放到第二轴。用 CRT 和实际 \(ke-h\) 分别核对四个展开项，两例的交叉项均非零。商反控取 \(Y=17,R=31\) 的标准最优第二轴权重。此时每个出现的 \(k<19\)，权重都等于一，商偏差无需 AP 估计即可精确核对。


Run `python3 -B verify.py` for native colored CRT/quotient checks and exponent comparisons. The threshold counterexample compares the actual mixed term with the preliminary weight's **CRT model**, not the true full two-square correlation; it occurs with growing quotients, independently of the \(k=1\) endpoint failure.

For the coefficient of the denominator of the one-root sieve, the series of the prime-avoiding indicator and the positive harmonic sieve series have a product asymptotic to \(\zeta(1+s)\), as shown by the displayed local factors. Since their two indices are \(1/2\), their counting constants multiply to \(1/(\Gamma(1/2)\Gamma(3/2))=2/\pi\). The intervals for \(k\) have both endpoints comparable to \(X/E\) uniformly in the shift and in the outer \(e\) variable, and length comparable to that scale. This is enough to use the fixed-cutoff prime-avoiding asymptotic uniformly, without a growing-modulus claim.

For the exponent maximum, the broken line \(\min(2\alpha,\beta/2-\alpha)\) has its summit at \(\alpha=\beta/6\). Under \(\alpha>1-\beta\), with extra constraints only decreasing the maximum, its greatest permitted bound is on that summit when \(\beta\ge6/7\), and at the limiting left endpoint for \(\beta\le6/7\). This gives the stated strict \(3/14\) ceiling for the sufficient region, not an impossibility theorem for other orders of summation.
