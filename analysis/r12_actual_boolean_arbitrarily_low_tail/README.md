# Actual Boolean lower-tail mass at arbitrarily small natural-scale thresholds

**对原生两族的真实 Boolean 计数，任意小的正自然尺度门槛下，都有严格正密度的目标。** 更强的是，这在模 \(216\) 的第 \(11\) 单元、任一模 \(7\) 子单元，以及它们的任一固定同余细分内都成立。

具体地，令 \(T_X\) 计数 \(d=5,23\)、\(c=c_0+6i\) 两族的真两平方命中，沿用 \(3^c\ll\sqrt X\) 的 \(\asymp\log X\) 条标签，并选 \(c_0\) 避开所固定的模 \(7\) 目标。在任一上述固定细分 \(\mathcal C\) 内，对每个 \(\varepsilon>0\)，有
\[
\liminf_{X\to\infty}
\mathbb P_{\mathcal C}\bigl(T_X\le\varepsilon\sqrt{\log X}\bigr)>0.
\]
同样结论适用于这两族的 \(Y=\sqrt X/4\) 有限面板计数 \(S_X\)。这排除了在该两族上以概率 \(1-o(1)\) 保证某个固定正倍数的 \(\sqrt{\log X}\)。它仍允许 \(T_X\) 本身依概率发散。

### 逐模压低真实条件首矩

固定当前目标类 \(n\equiv r\bmod Q\)，其中 \(1512\mid Q\)。记
\[
\mu_Q(r)=\lim_{X\to\infty}
\frac{\mathbb E[T_X\mid n\equiv r\bmod Q]}{\sqrt{\log X}}.
\]
这个极限来自实际商 \(m=(n-s)/9\) 在固定模 \(Q/9\) 的 Boolean 首矩。所有标签 \(s=O(\sqrt X)\)，所以每个商窗保留实际两个端点，且固定模渐近在这些端点下一致。指数的读数最终周期化，按**同一对真实指数相位**平均即可。

对新惯性素数 \(p\nmid Q\)，加上目标余数 \(n\equiv t\bmod p\) 后，每条标签的首矩系数乘以
\[
1+\frac1p-\mathbf1_{\{s\equiv t\bmod p\}}.
\tag{1}
\]
这里使用的是实际两平方指示的首矩。固定模的单位类中，Euler 因子说明去掉 \(p\mid m\) 后保留 \(1-p^{-2}\) 的主项，分配到 \(p-1\) 个单位类，按目标纤维归一化得到 \(1+1/p\)。零类由平均系数为 \(1\) 得到 \(1/p\)。对原模数的非单位类，先剥出支撑于 \(Q/9\) 的素因子部分，再用单位类渐近。对固定剥出因子，上述新增 \(p\) 的乘数不变。大剥出因子的首矩误差由其可求和的倒数尾控制。单位类渐近可由 Boolean 指示的扭曲 Euler 积和固定模 Selberg–Delange 得到，只有主字符和模 \(4\) 字符产生首项。 [Gorodetsky 的扭曲 Euler 积，式 (2.5)](https://arxiv.org/pdf/2111.12662#page=5)

若 \(\mu_Q(r)>0\)，以各标签的**原首矩贡献**为权，令 \(\rho_p(t)\) 是读到 \(t\bmod p\) 的权重比例。由 (1)，
\[
\mu_{Qp}(r,t)=\mu_Q(r)\bigl(1+1/p-\rho_p(t)\bigr).
\]
这些权重允许已经受全部旧同余条件影响。无需把它们换回未条件化的指数分布。

由于 \(c\) 为偶数，两族的读数包含在非零平方集的两个平移中。对 \(p\equiv3\bmod4\)，两个不同平移的交大小为 \((p-3)/4\)。这由二次字符相关和 \(\sum_x\chi(x)\chi(x-a)=-1\) 得到。同一平移的并更小。因此整个联合支持至多有 \((3p-1)/4\) 个读数，必有一个 \(t\) 满足
\[
\rho_p(t)\ge\frac4{3p-1},
\qquad
\mu_{Qp}(r,t)\le\mu_Q(r)\left(1-\frac1{3p}\right).
\tag{2}
\]
若原首矩为零，任一细分首矩也为零。于是可以在每一步按真实加权读数重新选择目标余数，迭代 (2)。旧行共享指数周期不妨碍这一步。

### 正密度低尾，以及它没有推出的结论

使用 \(p\le y\) 的可用惯性素数后，(2) 把首矩压到 \(O_{\mathcal C}((\log y)^{-1/6})\)。给定 \(\varepsilon>0\)，先固定足够大的 \(y\)，使所选 CRT 类的首矩小于 \(\varepsilon/2\)，再令 \(X\to\infty\)。该类在 \(\mathcal C\) 内有固定相对密度 \(\prod p^{-1}\)，而类内 Markov 至少留下一半目标满足低尾。结合 \(\sum_{p\le y}\log p\ll y\)，可写成较粗的定量下界 \(\exp[-C_{\mathcal C}\exp(C_{\mathcal C}\varepsilon^{-6})]\)。

有限面板也适用这一步：每个误收商必须是两枚大于 \(\sqrt X/4\) 的惯性素数之积。对每个标签至多有 \(O(X/(\log X)^2)\) 个候选积。两族只有 \(O(\log X)\) 条标签，故在每个**固定**细分上 \(\mathbb E(S_X-T_X)=O_{\mathcal C}(1/\log X)\)。

这里独立的算术输入是可反复压低真实条件首矩的 (2)。Markov 随后才给低尾。仅有全窗的一、二阶矩无法决定零事件，例如等概率取 \(1,2\)，与以概率 \(1/10,9/10\) 取 \(0,5/3\)，有相同的一、二阶矩，但零概率不同。本结论也未证明真 Boolean 零事件具有正密度。

### 共享阶的原生复验

在 \(a=2,\ c_0=4\) 上，模 \(19,127\) 的实际 \(c\) 轴阶分别为 \(3,21\)，确实共享坐标。先选 \(n\equiv6\bmod19\)，再选 \(n\equiv10\bmod127\)。真实首矩相对原单元乘 \(34196/50673\)。若第二步误用未重加权的标签分布，模 \(127\) 命中质量会取成 \(1/21\)，而真实值是 \(20/287\)。

Run `python3 -I -S -B verify.py`.

复验值为 `20/287 34196/50673 3591443 3648456`。这一控制保留了跨模共享指数，验证的是两步真实首矩系数，而非用有限样本推断零密度。

Fix the family length by taking every \(c=c_0+6i\le(\log X)/(2\log 3)\); this guarantees a limiting coefficient rather than assuming one from an arbitrary \(\asymp\log X\) choice. The progression modulus \(Q\) is fixed, contains 1512, and may be any such refinement modulus. The proof uses only the unconditional Euler-factor identity of the cited paper, not its later GRH-dependent secondary-term estimates.

For the nonunit fixed-modulus factorization \(m=bm_1\), let \(b\) be the full part supported at primes dividing \(Q/9\) and \(m_1\) be coprime to them. Each fixed \(b\) leaves finitely many unit classes at a fixed modulus, also after the new \(p\) is imposed; \(p\nmid b\). Its contribution has the common factor \(1/b\), possible Boolean elimination of \(b\), and the same new-prime ratio (1). To justify summing the main terms, for \(D<b\le X^{1/2}\) use the unrestricted Landau upper bound \(O(X/(b\sqrt{\log X}))\); for \(b>X^{1/2}\), the trivial bound is \(O(X/b)\), and \(\sum_{b>X^{1/2}}1/b\ll_Q X^{-1/4}\) by convergence of the fixed-prime sum of \(b^{-1/2}\). Pass to the limit before \(D\to\infty\). These controls apply uniformly across the finitely many fixed classes and the actual shifted endpoints.

The panel statement uses the test that each inert prime at most \(\sqrt X/4\) has even valuation in the actual quotient. An ignored odd valuation must be paired with another distinct ignored odd valuation because the quotient is \(1\bmod4\); all remaining multiplicative factors together are bounded absolutely. This gives the stated semiprime upper bound even if the product carries a bounded cofactor.
