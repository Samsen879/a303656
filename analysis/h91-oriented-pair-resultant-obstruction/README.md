# Same-root oriented pair compression and short-relation catalogue barrier

I found an exact compression for two relations at the **same native root**, and a height lower bound for a universal catalogue of short relations. The compression can narrow the possible orders of a common prime. It does not yield a sublinear first-hit bound at \(T_p\asymp H,\ p\asymp H^\kappa\) for fixed \(\kappa>1\).

### Two relations at one root

Keep the frozen \(\beta,R,M\) and \(E=\beta^{2M}\). Write \(x_k=\beta^{2R}E^k\), \(y_k=x_k^2\), and \(t_p=\operatorname{ord}_p(E^2)=T_p/\gcd(T_p,2)\). The squared trace \(w_k=y_k+y_k^{-1}\) satisfies
\[
Q(w_k)=10000W(z_k),\qquad Q(w)=w^2+356w+49284.
\]
Thus a relation \(ak\equiv b\bmod t_p\) gives the degree-two resultant
\[
F_{a,b}=\operatorname{Res}_w
 \left(Q(w),\ \eta+\eta^{-1}-C_a(w)\right),
\qquad
\eta=\beta^{4(Ra+Mb)},
\]
where \(C_a(y+y^{-1})=y^a+y^{-a}\). For \(p\ne2,5\), an actual hit with this relation forces \(p\mid F_{a,b}\). The projected order is sufficient for this divisibility test. The actual order and original valuation still determine the exclusion. [Frozen Pell evaluator](https://github.com/Samsen879/a303656/tree/4de20d15c9c4c9dfbfbff4ab8b3d969a84da50e3/analysis/h91-split-nonsplit-weighted-window)

Suppose \((a,b)\) and \((c,d)\) are independent relations at the **same** \(y=y_k\bmod p\). Set \(g=\gcd(a,c)\), choose \(ra+sc=g\), and put
\[
B=rb+sd,\qquad n=(ad-bc)/g.
\]
Then their two oriented power equations are equivalent to
\[
y^g=\beta^{4(Rg+MB)},\qquad (E^2)^n=1.
\]
The row transformation with rows \((r,s)\) and \((-c/g,a/g)\) has determinant one, so the implication works in both directions. In particular, a prime supporting the pair must have \(t_p\mid n\) and divide \(F_{g,B}\). If \(1\le a,c\le L\sqrt H\) and \(|b|,|d|\le L\sqrt H\), a projected order in \((H,2H]\) must be \(|n|/j\) for an integer \(1\le j\le2L^2\). This gives a finite common-factor test for a specified pair. Two separate trace-resultant divisibilities may come from different roots or opposite orientations, so they do not imply this test.

### Where the height argument stops

There are two distinct limitations.

- **A second square-root-length relation need not exist.** At the native address \(k=2\), prime \(5483\) has \(T_p=t_p=2741\). Every relation with \(\max(|a|,|b|)\le913\) has \(b=2a\), because \(|2a-b|\le2739<2741\). The vector \((914,-913)\) is independent of \((1,2)\), so the exact second minimum in the sup norm is **914**. This occurs at a genuine odd-valuation first address.
- **Even choosing the cheapest short relations leaves a height barrier.** Fix a prime *formal order* \(t\in(H,2H]\). Consider any catalogue with \(1\le a\le A=o(H)\) that guarantees a relation for every address \(k\in[0,H)\), before using information about which addresses are native roots. Each pair covers at most one address, since \(a\) is invertible modulo \(t\). At least \(H\) pairs are required.

For the second point, the total log height of those pairs is \(\Omega(H^{3/2})\), even for the degree-two \(F_{a,b}\). Here is the lower-bound argument. The two roots of \(Q\) are conjugate. Their corresponding \(y,y^{-1}\) have moduli \(\rho,\rho^{-1}\) with the same \(\rho>221\), so
\[
\tfrac12\rho^a\le |C_a(w)|\le2\rho^a.
\]
Put \(U=4|Ra+Mb|\log\beta\). Outside the band \(|U-a\log\rho|<\log8\), each resultant factor has modulus at least \(\frac14\exp(\max(U,a\log\rho))\). Consequently,
\[
\log|F_{a,b}|\ge2\max(U,a\log\rho)-2\log4.
\]
For each \(a\), the exceptional band permits at most two integers \(b\), because the spacing in \(Ra+Mb\) is \(M\). Outside that band, \(\log|F_{a,b}|\le X\) forces \(a=O(X+1)\) and \(|b|=O(X+1)\). There are therefore at most \(2A+O((X+1)^2)\) cheap pairs. Taking \(X\) to be a sufficiently small fixed multiple of \(\sqrt H\) leaves a positive fraction of the required \(H\) pairs costing at least \(X\) each.

This lower bound concerns the method that charges the height of one resultant per relation and then divides by \(\log p\). At polynomial \(p\), that budget cannot produce \(o(H)\). It leaves open a saving from a small **common prime factor** of independent relations, or from restricting the catalogue to actual native addresses. I found no uniform bound of either kind. In the genuinely near-linear range \(p\le H(\log H)^{1-\epsilon}\), the elementary prime-count bound and the eight-address limit already give \(o(H)\) for \(T_p>H\).

### Native parity replay

I checked two literal packets. The displayed resultants are residues modulo \(p^2\). In both cases, the two indices satisfy the same relation pair, but the original valuations differ.

| \(p\) | \(T_p\) | Relation pair | \(F_{a,b},F_{c,d}\bmod p^2\) | Original indices and valuations |
|---:|---:|---|---|---|
| 5483 | 2741 | \((1,2),(914,-913)\) | \(25315011,6892131\) | \(v_p(W(z_2))=1,\ v_p(W(z_{4541839}))=2\) |
| 823 | 103 | \((4,-1),(19,21)\) | \(383518,292165\) | \(v_p(W(z_{77}))=1,\ v_p(W(z_{31389}))=2\) |

For 823 the determinant is \(103\), and the Bézout reduction gives \(g=1,\ B=-26\equiv77\bmod103\). The replay below uses the frozen `verify.py`. The quotient-ring determinant computes each resultant directly.


Run `python -I -B pair.py` beside the frozen evaluator. Root reproduced both actual parity packets. The universal catalogue lower bound is restricted to the declared method; no general first-hit impossibility.
