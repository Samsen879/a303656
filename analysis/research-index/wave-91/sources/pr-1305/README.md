# Real Boolean hits at positive proportion with a bounded-second-moment soft weight

可以换成一个**没有硬支撑、平方矩有界的软权**。在原生两族 \(d=5,23\) 上，每个模 \(7\) 子单元都有正比例的实际目标，同时满足两件事：联合根数处于普通波动范围，且有 \(\gg\sqrt{\log X}\) 个真两平方标签。新权在这批目标上也有正比例的归一化质量。

### 实际窗口与软权

固定 \(a\bmod7\)，在 \(X<n\le2X,\ n\equiv11\bmod216,\ n\equiv a\bmod7\) 上取均匀平均。两族用 \(d=5,23\)，各取 \(J\asymp\log X\) 个 \(c=c_0+6i\)，选 \(c_0\in\{4,6,8\}\) 使标签 \(s=3^c+5^d\not\equiv a\bmod7\)，并限制 \(3^c\ll\sqrt X\)。记总标签数为 \(k=2J\)，\(L=\log X\)。所有实际商 \(m=(n-s)/9\) 均为长余量，且 \(m\equiv5\bmod24\)、\(7\nmid m\)。

取 \(L^4<p\le e^{L^{1/4}}\) 的惯性素数，只排除标签读数发生碰撞的 \(p\)。对余下素数，\(I_p(n)\) 表示目标命中任一联合根，\(g_p=k/p\)。令
\[
N=\sum_p I_p,\qquad \lambda=\sum_p g_p,\qquad
\eta=\lambda^{-1/2},\qquad w=(1-\eta)^N.
\]
标签差乘积的对数为 \(O(L^3)\)，故被排除的 \(p>L^4\) 的倒数和为 \(o(1)\)。固定模素数定理给 \(\lambda\sim \tfrac18 k\log L\)。

在完整 CRT 周期，软权的精确边际为
\[
\mathbb P_w(I_p=1)=\frac{(1-\eta)g_p}{1-\eta g_p}.
\]
在**实际整数窗**内，右侧仍成立到一致相对误差 \(o(\eta)\)，而且
\[
\boxed{\frac{\mathbb E w^2}{(\mathbb E w)^2}\longrightarrow e.}
\]
复核误差的方法是把 \(w=\prod_p(1-\eta I_p)\) 作交替 Bonferroni 截断，次数取足够大的固定倍数 \(\sqrt\lambda\)。同样处理 \(w^2\) 和钉住一枚素数的 \(I_pw\)。每项都按真实联合根的 CRT 地址计数，地址总数及所用模数均为 \(X^{o(1)}\)，故实际端点总误差为 \(X^{-1+o(1)}\)。乘积测度下，截断余项由下一项的 \((2\sqrt\lambda)^r/r!\) 控制。于是两矩可用 \(\prod_p(1-\eta g_p)\) 和 \(\prod_p(1-(2\eta-\eta^2)g_p)\) 计算；其比率的对数为 \(\eta^2\lambda+o(1)=1+o(1)\)。钉住一枚素数时同一计算保留其 \(g_p\) 因子。

### 普通根数区域内的真命中

令 \(T(n)\) 为上述两族的真两平方 Boolean 计数。直接在实际窗有
\[
\mathbb E T\gg k/\sqrt L,\qquad
\mathbb E T^2\ll k/\sqrt L+k^2/L.
\tag{1}
\]
第一项可只数 \(m=uP\)，其中 \(u\le X^{1/3}\) 全由分裂素数组成，\(P\) 是分裂素数。对每个标签、每个 \(u\)，原目标窗给 \(P\) 一个模 \(168\) 的单位进程，两个端点的差为 \(X/(9u)\)。固定模素数定理统一给 \(\gg X/(uL)\) 个 \(P\)。分解唯一，且这批 \(u\) 的倒数和 \(\gg\sqrt L\)。

第二项可用实际 \(p^2\) 偶赋值上筛。对不同标签的商差 \(h\ne0\)，每个不整除 \(h\) 的惯性 \(p\) 在模 \(p^2\) 中排除 \(2(p-1)\) 个地址，即任一轴赋值恰为 \(1\) 的地址。对平方自由筛除子 \(d\)，物理模数为 \(d^2\)，实际端点误差至多 \(O(d^2)\)。取 Selberg 支撑 \(X^{1/100}\)，平方权展开总误差为 \(o(X/L)\)，筛分母至少为
\[
\gg L\bigg/\prod_{\substack{p\mid h\\p\equiv3(4)}}(1+4/p).
\]
两族的标签差对这个乘子有有界平均。展开 \(p\le L^2\) 的除子并固定另一指数，用 \(\operatorname{ord}_d(3^6)\) 数解即可。按阶分组时，阶至多 \(2^b\) 的除子所用素数都整除 \(\prod_{i\le2^b}(3^{6i}-1)\)，其 Euler 权总和为 \(O((b+1)^4)\)，故除以阶后可求和。较大素因子只给有界乘子。两族没有数值相同的标签：跨族等值会要求 \(v_3(5^{23}-5^5)\ge4\)，而该赋值为 \(3\)。这就给出 (1)。

由 (1)，有固定正比例的目标满足 \(T\ge c\sqrt L\)。另一方面，真实窗的二阶 CRT 计算给出 \(\mathbb E N=\lambda+o(1)\)、\(\operatorname{Var}N=(1+o(1))\lambda\)。取足够大的固定 \(A\)，Chebyshev 排除的 \(|N-\lambda|>A\sqrt\lambda\) 目标比例小于上述真命中比例的一半。因此
\[
\boxed{\mathbb P\bigl(T\ge c\sqrt L,\ |N-\lambda|\le A\sqrt\lambda\bigr)\ge c'>0.}
\]
在这个交集上，\(w/\mathbb Ew\) 有固定正下界，所以同一结论在新权下也有正质量。该交集远离 \(N=o(\lambda)\) 的低根区。这里得到的是**正比例**，尚未证明比例趋一。

### 原生正反控

下面直接枚举模 \(19\cdot47\) 的原生两族地址，核对软权边际与平方矩。另一个实际目标被模 \(47\) 联合硬门拒绝，但仍同时具有 \(d=5,23\) 的两个真标签。

Replay these finite controls with `python3 -I -S -B verify.py`.

复验值为 `6643/7144 9/73 89715245/88258898 4145178291538367459`。软权消除了这一路线中的稀疏承载要求，但整体 Boolean 零事件仍需新的下尾估计。

## Detailed certificate for the second moment

Use inert \(p\notin\{3,7\}\) and set \(g(p)=2(p-1)/p^2\) when \(p\nmid h\), zero otherwise; this is a count of forbidden valuation-one classes on the literal \(j\) line. Let \(R=X^{1/100}\), \(H(d)=\prod_{p\mid d}g(p)/(1-g(p))\) for squarefree \(d\), and \(G(R)=\sum_{d<R}H(d)\). The usual diagonalization of the Selberg quadratic form gives a square majorant of the count that avoids all these classes, with weights \(\lambda_1=1\), \(|\lambda_d|\le1\), and main term \(O(X/G(R))\). For instance \(|\lambda_d|\le1\) follows by lower bounding \(G(R)\) with \(\prod_{p\mid d}(1+H(p))\) times the restricted sum up to \(R/d\) coprime to \(d\). Pairwise expansion gives a total endpoint error at most \(O(R^6)\): each physical modulus is \([d,e]^2\le R^4\) and there are at most \(R^2\) pairs.

For a lower bound on \(G(R)\), independently choose the squarefree prime factors from inert \(p\le R^\epsilon\) with \(p\nmid h\), with Bernoulli probability \(g(p)\). The expected log of their product is \(O(\epsilon\log R)\). Markov's inequality, with a fixed sufficiently small \(\epsilon>0\), leaves a fixed positive portion of the Euler product below \(R\). Its uncut product without the primes dividing \(h\) removed is \(\asymp \log R\), by the prime reciprocal asymptotic in the fixed inert class. For the removed primes \((1-g(p))^{-1}\le1+4/p\). This proves the displayed lower bound for \(G\), with constants independent of \(h\).

For its mean over distinct pairs, write \(b=3^6\). Primes \(p>L^2\) contribute only a bounded (indeed \(1+o(1)\)) factor, since \(\log|h|=O(L)\). Expand the remaining Euler multiplier into weights \(4^{\omega(d)}/d\) for squarefree \(d\). Within either family, fixing the other index gives at most one residue class modulo \(\operatorname{ord}_d(b)\), or no solution, including cross-family pairs. The fraction is consequently at most \(O(1/\operatorname{ord}_d(b)+1/J)\). The aggregate \(1/J\) term is \(O((\log L)^4/J)=o(1)\). For the first term, in the order block \(2^{s-1}<\operatorname{ord}_d(b)\le2^s\), all primes of \(d\) divide \(\prod_{j\le 2^s}(b^j-1)\), which has logarithm \(O(2^{2s})\). For any integer of logarithm at most \(M\), the sum of reciprocals of its prime divisors is at most \(\log\log(M+2)+O(1)\): split at \(M\), use Mertens below, and the trivial log budget above. The total divisor weight in this order block is therefore \(O((s+1)^4)\), and division by \(2^{s-1}\) makes the series summable. The diagonal part is at most \(k=O(k^2/L)\), so no independent upper bound for the first moment is required for Paley–Zygmund.

This proves a positive proportion in each stated cell and a bounded-second-moment soft weight there. No effective numerical density or density-one/zero-event statement is claimed.
