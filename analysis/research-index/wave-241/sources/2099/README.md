# Quantitative positivity of the native Euler profile on the nonflat-prime subset

**The Euler martingale restricted to good primes is almost surely positive, with a quantitative lower-tail bound.** Here a good prime is an omitted inert prime with a private index digit and at least one nonflat base, as in the preceding result. The three special clocks \(43,59,127\) are included in the initial projection. Unknown jointly flat primes are excluded. The argument needs no posterior collision-decay estimate.

Write \(H_\infty^{\rm good}\) for this limit. For sufficiently small \(u>0\),
\[
\boxed{\displaystyle
\Pr(H_\infty^{\rm good}\le u)
\ll \exp\!\left[
-c\left(\frac{\log\log(1/u)}{\log\log\log(1/u)}\right)^{2/3}
\right].}
\]
The constants may depend on the native chart and visible address. If all remaining omitted primes are good, this is also a bound for the full \(H_\infty\).

### Empty blocks control the small-mean bottleneck

The initial projection has a uniform positive floor. On the native chart, the five-row lift fixes a surviving pair modulo \(9\), and the three special-clock repairs give a cylinder modulo \(q^2\) in the indices at each \(q=43,59,127\). On that cylinder the corresponding physical valuations are exactly \(0\) or \(2\). Its Haar mass gives one fixed positive lower bound for the initial mean.

At each later good prime, the private-digit update is \(F_p=H_p/H_{p-}=1+1/p-m_p(t)\), with \(t=n_p\bmod p\) uniform given the preceding physical reads. Call a step **large** if \(m_p(t)>1/2\). Since \(m_p\) is a probability distribution, at most one \(t\) produces a large step. Thus the conditional probability is at most \(1/p\), and its negative log increment is at most \(\log p\). On all other steps, the positive part of \(-\log F_p\) is at most \(2m_p(t)\) and at most \(\log2\).

Let \(S(Z)\) be the sum of \(\log p\) over the large steps through \(Z\), and \(G(Z)\) the sum of the positive log losses on the other steps. The conditional bounds, iterated without assuming independence of the large-step events, give
\[
\mathbb E e^{S(Z)/\log Z}\ll1,\qquad
\mathbb E e^{G(Z)}\ll(\log Z)^C.
\]
For the first inequality, use \(e^v-1\le(e-1)v\) on \([0,1]\) and \(\sum_{p\le Z}\log p/p\ll\log Z\). For the second, each bounded increment has conditional mean at most \(2/p\).

Take \(m\) blocks with endpoints \(Z_i=e^{h_i}\), where \(h_0=m\), \(h_i=h_{i-1}R\), and \(R=m^{2/3}\). Given the history at the start of a block, its chance of having **no large step** is at least
\[
\prod_{\substack{Z_{i-1}<p\le Z_i\\p\equiv3(4)}}(1-1/p)
\gg R^{-1/2}.
\]
This uses the Mertens product in the inert class. Omitting primes only increases the lower bound. The chance that all \(m\) blocks fail is therefore \(\ll e^{-c m^{2/3}}\). [Williams, Mertens’ theorem for arithmetic progressions](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf)

For each block, the probability that \(S(Z_{i-1})>h_i/16\) is \(\ll e^{-R/16}\), by the first exponential-moment bound. The probability that \(G(Z_i)>h_i/16\) is \(\ll h_i^C e^{-h_i/16}\). Outside those two events an empty block gives \(H_{Z_i}\ge c_0Z_i^{-1/8}\), with \(c_0>0\) from the initial projection. Apply the established squared \(L^2\) tail to the good-prime subset, which only restricts the divisor sum in its proof:
\[
\Pr\bigl(|H_\infty^{\rm good}-H_{Z_i}|> Z_i^{-3/16}\bigr)
\ll \sqrt{h_i}\,e^{-h_i/8}.
\]
Taking the union of these errors over the \(m\) blocks still costs \(\ll e^{-c' m^{2/3}}\). Thus a successful block gives \(H_\infty^{\rm good}\gg Z_i^{-1/8}\). Choose the largest \(m\) with \(h_m=m^{1+2m/3}\le\log(1/u)\). Then every such success puts the limit above \(u\), and \(m\asymp\log\log(1/u)/\log\log\log(1/u)\).

### Native digit control

At the fresh prime \(23\), with \(y=0\), the index step below holds the visible reads and the three special clocks through their tested depths. The target \(s_0+23\bmod23^3\) kills the unshifted label at valuation one. The first private digit \(k=9\) matches modulo \(23^2\), and exactly one of the 23 next digits fails to give exact valuation two.

Run `python3 -I -B verify.py` for the exact literal private-digit control at 23.

This is a lower-tail theorem for the conditional-mean profile. It leaves two separate questions open for raw Boolean counts on physical intervals: the contribution of any omitted jointly flat primes to the full profile, and the excess true-pair moment above a growing physical projection.

The positive initial projection and all stochastic bounds concern exact linked Euler conditional means, not individual weighted representations. Unknown jointly flat omitted primes are expressly left outside the positivity theorem. True physical zero-rate decay also still requires the actual pair excess, not only this first-moment lower-tail bound.