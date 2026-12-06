The frozen H91 orbit admits an unconditional two-label extension. For a fixed finite list of order ratios, ordinary inert rows may share either or both split-prime phase labels. Their corrected parity losses are summable, and every finite panel has a common positive lower bound for survival. The proof conditions on the shared phases and deletes the union of the tail hit sets. It allows unbounded graph degree.

### Theorem

Keep the literal \(E,S\) below and write
\[
\gamma^{E+St}=X(t)+Z(t)\sqrt{250},\qquad
\gamma=39480499+2496966\sqrt{250},\qquad
W(t)=100Z(t)^4+36Z(t)^2+5.
\]
Fix an anchor \(t\equiv b\pmod B\) carrying the reads to be preserved. Fix a finite list of triples \((m,g,\chi)\) with \(m,g>0\), \(g\mid B\), and \(\chi=\pm1\). Take all primes \(r\equiv3\pmod4\), \(r\nmid B\), for which
\[
\chi=(250/r),\qquad
d_r=\operatorname{ord}_r(\gamma^S)=g\ell_1^{k_1}\ell_2^{k_2},
\qquad r-\chi=m d_r,
\]
where \(k_i\ge1\) and \(\ell_1,\ell_2\) are distinct primes \(1\bmod4\) coprime to \(B\). Require ordinary depth one, meaning \(\gamma^{S d_r}\equiv1+r c_r\sqrt{250}\pmod{r^2}\) with \(r\nmid c_r\).

Let \(H_r\) be the set of shared phases where \(r\mid W\), and put \(\alpha_r=\Pr(H_r\mid b\bmod B)\). Let \(F_Y\) consist of the rows with \(\max_i\ell_i^{k_i}<Y\). Then
\[
T_Y=\sum_{r\notin F_Y}\alpha_r
\ll_{\text{fixed triples}}\frac{1+\log\log Y}{\log Y}.
\]
For **every** finite panel of these rows, its relative natural density of all-even valuations is at least
\[
\beta_Y=(1-T_Y)\prod_{r\in F_Y}\frac1{r+1}
\]
whenever \(T_Y<1\). In any enumeration, the actual conditional losses sum to at most \(-\log\beta_Y\).

### Proof

In an algebraic closure modulo \(r\), set \(U^2=250\) and \(T=X+UZ\). The norm-one identity gives \(T^{-1}=X-UZ\). Substituting \(Z=(T-T^{-1})/(2U)\) into \(10000T^4 W\) gives a monic polynomial of degree eight. Distinct phases modulo \(d_r\) give distinct \(T\), including in the split case. Thus \(\alpha_r\le 8/(\ell_1^{k_1}\ell_2^{k_2})\).

After fixing all split-prime label coordinates, the private \(r\)-adic coordinates are independent by CRT. At a hit, the lifting slope is a unit multiple of \((400Z^3+72Z)X\). Substitution of \(Z^2=-9/50\) or \(Z^2=-1/250\) shows that degeneracy at a hit can occur only at \(3,11,23\). All three see \(Z=0\) on the frozen orbit. Ordinary depth one gives one zero digit at each lift, so the even-valuation probability at a hit is \(1/(r+1)\). Off a hit it is one. Consequently, the exact finite-panel density is the shared-phase integral of
\[
\prod_r\left(1-\frac r{r+1}\mathbf1_{H_r}\right).
\]
Finite CRT digit truncations give the same ordinary natural density, since the omitted valuation tails are geometric. Deleting the union of the tail hit sets leaves shared-phase measure at least \(1-T_Y\). Every remaining factor in \(F_Y\) is at least \(1/(r+1)\). This proves the positive floor. The loss bound follows by taking logarithms of the exact successive survival factors.

The arithmetic step is uniformity in the coefficient of a prime-pair sieve. Write \(c=mg\), necessarily even, and \(a=c\ell^k\). The count of primes \(x\le X\) with \(ax+\chi\) also prime is \(O_c(X/\log^2(2X))\), uniformly in \(\ell,k\). To see this, sieve \(x(ax+\chi)\) at \(z=X^{1/10}\). The local root count \(\rho(p)\) is one for \(p\mid a\) and two otherwise. The progression remainder is at most \(\rho(d)\) for squarefree \(d\), and \(\rho(p)/p\le2/3\). The Selberg bound is \(X/G(z)+z^2/V(z)^3\). Comparing \(V(z)\) to the product of \(1-2/j\) over integers \(3\le j\le z\), with the factor \(1/2\) at 2, gives \(V(z)\ge z^{-2}\). For \(G(z)\), take two integers up to \(\sqrt z/2\) coprime to \(2c\cdot3\cdot5\cdot7\cdot\ell\), each with harmonic weight. Their harmonic sum is \(\gg_c\log z\) uniformly, since removing multiples of \(\ell\) costs at most \(1/\ell\) of the weight. At most \(3\sum_{j>10}j^{-2}\le3/10\) of the pair weight fails squarefreeness or coprimality. Each good pair contributes to \(G(z)\) through its squarefree product, whose local sieve weights are at least \(2/p\). Thus \(G(z)\gg_c\log^2z\). The sieve error and prime pairs with a prime at most \(z\) are absorbed. [Bordignon–Lee, Theorem 2.1](https://arxiv.org/pdf/2211.11012#page=4)

When both label exponents are at least two, the reciprocal weights sum geometrically with tail \(O(Y^{-1/2})\). With one exponent equal to one, the uniform sieve gives reciprocal tail \(O_c(1/\log Y)\) on the prime axis, which can be summed against the other prime-power weights. With both exponents one, order the labels \(x\le y\). The sieve gives \(O_c(1/\log\max(x,Y))\) for the reciprocal \(y\)-sum beyond \(\max(x,Y)\). Summing with weight \(1/x\) over prime \(x\) gives the stated \(T_Y\). The same argument proves summability for any fixed bound on the number of split labels. In a dyadic block \(2^j\le y<2^{j+1}\) for the largest exponent-one label, each additional exponent-one label costs \(O(1+\log j)\) in reciprocal weight, against the summable \(O(1/j^2)\) sieve weight.

### Actual joined-label controls

The anchor fixes \(W\equiv1224\cdot1621\pmod{1621^2}\) and \(W\equiv99101\cdot161263\pmod{161263^2}\). Two genuine rows form the path \(13\!-\!197\!-\!229\).

| Row | Exact order | All hit phases | Projection mod 197 |
|---|---:|---|---|
| 66587 | \(13\cdot197\) | 1725 | 149 |
| 90227 | \(197\cdot229\) | 22025, 39496 | 158, 96 |

Each row has an exact valuation-one hit on the anchor. The disjoint projections forbid a simultaneous hit. If \(a=66587/(2561\cdot66588)\) and \(b=2\cdot90227/(45113\cdot90228)\), joint survival is \(1-a-b\), and the corrected second loss is \(b/(1-a)>b\). Changing either phase label of the first row can turn its hit into a unit. A further control repairs it to **exact valuation two** while preserving the full \(90227^2\) reading.


Replay the exact original controls with `python3 -I -B check.py`. The positive limit is Haar measure and the limit of ordinary finite-panel densities, not an assertion about ordinary integer density of the infinite intersection. The concrete anchor already forces the negative at 161263, so it is not a tenth witness.
