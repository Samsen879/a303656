# Uniform growing-window incidence from actual Pell orders

For the frozen Pell orbit, the actual order gives a uniform growing-window bound through the square-root scale. It also isolates the missing estimate for an all-prime result. Even if the sum of local root weights converges, primes whose actual order exceeds the window length can still contribute a positive fraction through the positions of their first hits.

### Unconditional bound using actual orders

Use the frozen \(R,M\), put \(\beta=39480499+2496966\sqrt{250}\), \(E=\beta^{2M}\), and write
\[
\beta^{2R}E^k=u_k+z_k\sqrt{250},\qquad W(z)=100z^4+36z^2+5.
\]
For a prime \(p\equiv3\bmod4\), let \(T_p\) be the actual order of \(E\bmod p\), and let \(S_p\subset[0,T_p)\) be the addresses with \(W(z_s)\equiv0\bmod p\). Write \(a_p=|S_p|/T_p\). The data are those of the [frozen Pell evaluator](https://github.com/Samsen879/a303656/tree/4de20d15c9c4c9dfbfbff4ab8b3d969a84da50e3/analysis/h91-split-nonsplit-weighted-window).

For \(t\ge3\), the actual-order class satisfies
\[
\#\{p:T_p=t\}\le
\frac{\varphi(t)\log E+C_E}{2\log(t-1)},\qquad
C_E=2\sum_{d\ge1}-\log(1-E^{-d}).
\]
Indeed \(T_p\mid p-\left(\frac{10}{p}\right)\), so \(p\ge t-1\). If \(T_p=t\), then \(\Phi_t(E)\equiv0\bmod p\) in the quadratic algebra. In the split case the two components are inverse elements of the same exact order. Hence \(p^2\) divides \(N(\Phi_t(E))\). Cyclotomic reciprocity and the product formula give
\[
\log |N(\Phi_t(E))|
=\varphi(t)\log E+2\sum_{d\mid t}\mu(t/d)\log(1-E^{-d}).
\]
This proves the bound. The orders \(1,2\) contribute only finitely many primes through \(N(E^t-1)\).

There are at most eight addresses per prime, because the quartic gives at most four \(z\)'s, and \(u^2=1+250z^2\) gives at most two \(u\)'s per \(z\). A residue class contributes \(H/T_p+O(1)\) hits to any integer window \(I=[A,A+H)\). It follows that, uniformly in \(A\ge0\),
\[
\boxed{\displaystyle
\sum_{T_p\le Y}\#\{k\in I:p\mid W(z_k)\}
=H\sum_{T_p\le Y}a_p+O_E(Y^2/\log Y).}
\]
Thus \(Y=\lfloor\sqrt H\rfloor\) gives an \(O_E(H/\log H)\) error for **incidences**. The implicit constant depends on the fixed Pell step. This estimate does not require transverse lifting or independence between primes.

### Conditional all-prime transfer and the missing estimate

Let \(\delta_D\) be the survivor density for the finite set of primes with \(T_p\le D\), using the actual odd-valuation exclusions. These finite densities exist even at nontransverse primes. For each base address, the map \(j\mapsto E^{T_pj}\) on \(\mathbb Z_p\) is continuous and injective in a local field component. Indeed the binomial expansion gives \(v_p(g^m-1)=v_p(g-1)+v_p(m)\) for \(g=E^{T_p}\in1+p\mathcal O\) and \(m>0\), and then extends by continuity. Each root of \(W(z)\) gives at most two values of \(u+z\sqrt{250}\), so the exact zero set has measure zero. Periodic truncations of the valuation therefore approximate each finite panel uniformly in the window offset. Put \(\delta=\lim_{D\to\infty}\delta_D\).

Assume
\[
\sum_p a_p<\infty.
\]
One sufficient order-distribution hypothesis is
\[
\sum_{T_p\le Y}|S_p|
=O\!\left(\frac{Y}{(\log Y)^{1+\eta}}\right)
\quad\text{for some }\eta>0.
\]
Partial summation then gives \(\sum_{T_p>D}a_p=O((\log D)^{-\eta})\).

Under summability, the sieve using **all \(T_p\le H\)** converges to \(\delta\), uniformly in the offset. For \(D<T_p\le H\), the excluded fraction is at most
\[
\sum_{D<T_p\le H}a_p+\frac1H\sum_{T_p\le H}|S_p|.
\]
The second term tends to zero. Split it at fixed \(L\), and bound the part above \(L\) by \(\sum_{T_p>L}a_p\).

Now let \(L_{\mathrm{new}}(H)\) count the distinct \(k\in[0,H)\) that survive every \(T_p\le H\) but have an odd valuation at some \(T_p>H\). Under the same summability hypothesis, the all-prime survivor density equals \(\delta\) **if and only if**
\[
L_{\mathrm{new}}(H)=o(H).
\]
For \(T_p>H\), only addresses \(s<H\) can hit this prefix, and each hits at most once. A sufficient estimate is therefore
\[
\sum_{T_p>H}|S_p\cap[0,H)|=o(H).
\]
The distinct-new-hit criterion is weaker because it allows overlaps, even valuations, and hits already removed by the short-order sieve. If it holds and some finite panel has \(\delta_D>\sum_{T_p>D}a_p\), the all-prime survivor density is positive.

There is an exact obstruction to deriving this last estimate from order weights alone. For each \(i\ge0\), choose a distinct prime \(p_i\equiv3\bmod4\) with \(p_i>2^{i+6}\), set \(t_i=(p_i-1)/2\), and give it the single base address \(i\bmod t_i\). Make the successive lifted residues in the coordinate \(j=(k-i)/t_i\) equal to \(j\equiv1\bmod p_i^\ell\) for \(\ell\ge1\). The total root weight is at most \(1/16\), and every finite panel has survivor density at least \(15/16\). Yet the infinite panel excludes every \(i\), since \(j=0\) has valuation exactly one at its assigned prime. This synthetic family has the same nested-cylinder structure and a dividing cyclic order. A proof for the fixed Pell orbit needs arithmetic information on the positions of its actual addresses.

### Independent native controls

I recomputed these orders by first return of the frozen orbit and the valuation data directly modulo \(p^2\).

| \(p\) | \(p-\left(\frac{10}{p}\right)\) | \(T_p\) | \(S_p\) | \(W(z_s)/p\bmod p\), in address order |
|---:|---:|---:|---|---|
| 823 | 824 | 103 | \(42,77\) | \(624,137\) |
| 5483 | 5482 | 2741 | \(2,2610\) | \(2907,3291\) |
| 65519 | 65518 | 41 | empty | — |

In \([0,100)\), both 823 and 5483 have order above the window length. The former excludes \(42,77\), and the latter excludes \(2\), all with valuation exactly one. The 65519 control has a much shorter actual order and contributes no root address. For a compact replay with the frozen `verify.py` in the current directory:


Run `python -I -B controls.py`. Root replay matched all actual-order and valuation controls. The all-prime tail remains conditional on both summability and new first-hit control; only the truncated incidence theorem is unconditional.
