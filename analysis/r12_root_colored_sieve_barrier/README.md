# A level barrier for root-colored square-sum upper sieves

**得到一个不改进定理。** 在固定惯性平方截断之后，允许区分两根、允许两轴任意分配权重、允许按低模纤维选权的 **Selberg 平方和上筛**，即使只限制实际相容项的最小公倍数，也无法在通常的 \(X^{1+o(1)}\) 层级把主项常数降到 \(\pi/2\) 以下。这个障碍对所有 \(1\le h\le2X\) 一致。它限制的是一种真实 \(0/1\) 上界证明的主项，未判定真实相关本身能否取得更小的常数。

### 权重类与结论

固定 \(H\) 和 \(Y\ge\max(H,7)\)。先在固定低模数上预筛两平方所需的二进条件、小惯性素数偶赋值条件，以及规范惯性平方部分 \(\le H\) 的条件。设预筛保留的纤维比例为 \(\alpha\)。对 \(p>Y,\ p\equiv3\bmod4\)，一旦两个真实截断指示 \(b_H(n),b_H(n+h)\) 都为一，就有 \(p\nmid n(n+h)\)。

在每条保留纤维上，允许使用任意平方和 \(\sum_j F_j^2\)。每个 \(F_j\) 是根命中指示的实系数多项式，单项式的模数是它使用的素数之积。两个根 \(0,-h\bmod p\) 可以分别加权，合根时按一个根处理。要求：

- 在所有大素数均未命中的状态，\(\sum_jF_j(0)^2\ge1\)。
- 在**同一个平方**里，只有能同时发生的单项式对才需要满足 \([d,e]\le D_X\)。互斥项可以有更大的最小公倍数。

记 \(\mathcal M_X\) 为用 CRT 密度代替实际余类计数后得到的筛主项。若 \(\log D_X\le(\theta+o(1))\log X\)，其中 \(\theta>0\) 固定，则
\[
\frac{\mathcal M_X}{G(h)X/\log X}
\ \ge\
\frac{\pi}{2\theta}
\left(1-O(Y^{-1})-O(\eta(H))-o(1)\right),
\qquad
\eta(H)=\sum_{m>H}\frac{2^{\omega(m)}}{m^2}.
\tag{1}
\]
这里先固定低预筛并取 \(X\to\infty\)，误差对 \(h\) 和权重一致。随后才增大 \(Y,H\)。因此，在这一类中，若用可忽略的余项去掉截断，\(\theta=1\) 的主项底线是 \(\pi/2\)。要单靠提高该类权重的层级达到 \(\sqrt2\)，至少需要 \(\theta\ge\pi/(2\sqrt2)>1.11\)。经典平方权重和两轴平方权重的形式可对照已有文献。 [Selberg 二次型](https://kskedlaya.org/ant/chap-selberg.html) · [两平方问题中的多维平方权重](https://doi.org/10.1017/S1474748025000131)

### 证明

**先固定根的颜色。** 在 CRT 主项中，对各素数独立生成命中位，概率为 \(g_p=2/p\) 或 \(1/p\)。若有两个根，再独立公平地选命中哪个根。固定后一组颜色后，每个单项式要么恒为零，要么只依赖命中位。所有留下的单项式彼此相容，所以其模数两两满足最小公倍数限制。取模数集合的因子闭包 \(\mathcal D\) 后，该限制仍成立。

令 \(w_h(p)=g_p/(1-g_p)\)，在平方自由整数上乘法延拓。对独立命中位使用中心化的单位方差基，再取张量积。指标为 \(d\) 的基函数在全未命中点的平方值恰为 \(w_h(d)\)。所以评价泛函的 Cauchy–Schwarz 界给出
\[
\mathbb E F^2\ge \frac{F(0)^2}{\sum_{d\in\mathcal D}w_h(d)}.
\tag{2}
\]
先对平方求和，再对颜色平均即可。这个步骤保留了互斥项的好处。直接对原权重做颜色对称化，反而可能引入原来没有的大模数交叉项。若完整支持就是 \(d\le R\)，式 (2) 可由普通 Selberg 权重取等号，区分两根在该支持上连有限主项都无法改善。

**大于平方根的模数装不出更大的主阶分母。** 记 \(V_h(t)=\sum_{d\le t}w_h(d)\)，其中只用 \(p>Y\) 的惯性素数。若
\[
d,e>\sqrt{D_X}(\log X)^2,\qquad [d,e]\le D_X,
\]
则 \((d,e)>(\log X)^4\)。按公共因子 \(k\) 估计高段的质量 \(S\)，得到
\[
S^2\le V_h(D_X)^2\sum_{k>(\log X)^4}w_h(k)^2
     \ll V_h(D_X)^2/(\log X)^2.
\]
最后一步来自 \(\sum_k k^{1/2}w_0(k)^2<\infty\)，其中 \(w_0(p)=2/(p-2)\) 是全双根权重。因而任一允许支持的分母至多为
\[
V_h\!\left(\sqrt{D_X}(\log X)^2\right)+O(1).
\tag{3}
\]
这里没有要求每个单项式的模数都小于平方根。

**合根归一化对移动 \(h\) 一致。** 对 \(p\mid h,\ p>Y\) 的惯性素数，置
\[
v_p=\frac2{p-2}-\frac1{p-1},\qquad
B(h)=\prod_p(1+v_p).
\]
在局部形式变量 \(z\) 中，写 \(w_1=1/(p-1),\ w_2=2/(p-2)\)。非负逐系数比较为
\[
1+w_2z\ \preceq\ (1+w_1z)(1+v_pz)\
 \preceq\ (1+w_2z)(1+w_1v_pz^2).
\]
第二个比较的额外 Euler 乘积为 \(1+O(1/Y)\)。把 \(1+v_pz\) 归一化为随机平方自由因子 \(k\) 后，
\[
\mathbb E\log k\ll 1+(\log\log X)^2
\]
对 \(|h|\le2X\) 一致。为此，将 \(\sum_{p\mid h}\log p/p\) 在 \(\log X\) 处分开即可。于是 \(k\le\exp(\sqrt{\log X})\) 保留 \(1-o(1)\) 的质量。结合上面的正卷积比较，以及全双根分母 \(V_0(t)\sim A_Y\log t\)，对 \(t=X^{c+o(1)}\)、任一固定 \(c>0\)，有
\[
V_h(t)\le (1+O(1/Y)+o(1))\,A_Y\log t/B(h),
\]
其中
\[
A_Y=\frac{4K^2}{\pi}
 \prod_{p\equiv3(4)}\frac{(p-1)^2}{p(p-2)}
 \prod_{\substack{p\le Y\\p\equiv3(4)}}(1-2/p).
\]
这个对数渐近由全双根 Euler 乘积和非负 Tauberian 定理得到。 [Nowak 的非负 Tauberian 输入](https://emis.de/ft/23138)

最后，未加 \(H\) 截断的低模密度为 \(\alpha_Y=\delta_2(h)\prod_{p\le Y,\ p\equiv3(4)}\delta_p(h)\)，其中
\[
\delta_p(h)=\frac{p-1}{p+1}\sum_{j=0}^{v_p(h)}p^{-j}.
\]
偶赋值条件下，任一余量被 \(m^2\) 整除的概率至多 \(2^{\omega(m)}/m^2\)，因为每个奇惯性局部允许比例至少 \(1/2\)。故规范平方截断只损失至多 \(2\eta(H)\) 的相对低模质量。Euler 因子相消给出
\[
\frac{2\alpha_Y B(h)}{A_Y G(h)}
=\frac{\pi}{2}\left(1+O(1/Y)\right).
\]
代入 (2)、(3) 即得 (1)。普通平方根支持达到同一首项。这与之前用规范惯性平方截断去掉真实丢失项的路径一致。 [#215](https://github.com/Samsen879/a303656/pull/215)

### 原生精确反控

Run `python3 -B verify.py` for the two native 3/5 and 7/13 controls and a rational reproducing-kernel equality calculation. In the controls, two moduli individually exceed the square-root cutoff and exceed the allowed lcm together, but are incompatible at their shared prime and their cross-term vanishes. This shows why one must condition on colors instead of first symmetrizing the support.

突破口由此收窄：需要超出该层级的有效余项控制、利用展开后的大模数消去，或使用超出这类归一化平方和的上界权重。单独调整两轴权重、阶段顺序或相容项支持，在主项层面都不够。当前只读工作区内执行了上述精确复验，证明和代码在此内嵌。

### Uniformity and normalization details

The upper comparison for the harmonic denominator can be read without an appeal to a uniform Tauberian theorem with varying \(h\). With \(b\) the nonnegative divisor distribution before normalizing by \(B(h)\), coefficient comparison gives \(V_0(t)\le (w_h*b)([1,t])\le B(h)V_h(t)\). In the other direction, if \(K_X=\exp(\sqrt{\log X})\), then \(V_h(t)\sum_{k\le K_X}b(k)\) is at most \((w_h*b)([1,tK_X])\). The second coefficient comparison bounds the latter by \((1+O(1/Y))V_0(tK_X)\). Only the unvarying \(V_0\) uses the Tauberian theorem. The Markov bound for the omitted mass follows by splitting the prime factors at \(\log X\): below this use even the sum over all integers of \(\log n/n\); above this use \(\sum_{p\mid h}\log p\le\log(2X)\).

For the local normalization, take \(K^2=\frac12\prod_{p\equiv3(4)}(1-p^{-2})^{-1}\) (Landau's constant squared) and
\[
G(h)=2\delta_2(h)\prod_{p\equiv3(4)}\sum_{j=0}^{v_p(h)}p^{-j}.
\]
The dyadic pair density is \(1/4\) at odd \(h\), \(1/8\) when \(v_2(h)=1\), and obeys \(\delta_2(h)=1/4+\delta_2(h/2)/2\) when \(4\mid h\), by splitting \(n\) into odd and even parts. For \(p\le Y\) the factor ratio is exactly \(\delta_p(h)/(1-1/p)^2=(1-p^{-2})^{-1}\sum_{j\le v_p(h)}p^{-j}\). For \(p>Y\) the ratio of the merge correction \(1+v_p\) (the symbol in the preceding local polynomial comparison) to that sum is \(1+O(p^{-2})\) on the primes dividing \(h\), uniformly in the valuation. The Euler product of these errors is \(1+O(1/Y)\).

This obstruction bounds the CRT **main term of this class**. It does not exclude a gain from signed cancellation with the actual remainder, a different majorant class, or a stronger true correlation theorem.

At the dyadic prime and the fixed low inert primes the exact conditions can be obtained as limits of fixed residue depths, with uniform error at most a sum of 2 p^(-k) if a valuation at precision p^k is unresolved. Take this fixed low precision as large as needed before the X-limit. For the lower bound on the main term it suffices that the finite low filter contains the true local compatibility set. If the sieve level is smaller, use the same bounds with the X^(theta/2+o(1)) upper envelope for the cutoff; its denominator cannot be larger.
