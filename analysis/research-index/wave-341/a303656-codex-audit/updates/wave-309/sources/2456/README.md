# Coverage limits of native D=13 rational-center gaps

Depends on the strict rational-center lemma in #2453. The missed band intersects no window that satisfies its hypotheses; #2452 covers a much smaller exact window within it by a different method.

For the fixed native \(D=13\) stock, the rational-center gaps at distinct reduced ratios are **pairwise disjoint**. The 13-unit subfamily excludes both signs on a fraction of the physical integer magnitudes between
\[
\frac{1}{3822C}\quad\text{and}\quad \frac{1}{6C},
\qquad C=3^{22610},
\]
with a strict upper bound. The entire admissible rational-center family also misses an explicit band of **\(28C^2\) consecutive physical magnitudes** containing the earlier gcd-certified window.

### Signed coverage and separation

Write \(B=3^{92378}\), \(A=(B-C)/2\), \(S=(B+C)/2\), and \(Q=169AS\). Let \(H\) be the exact native magnitude cap. The replay verifies \(12B<H\le13B\).

For a reduced ratio \(u/v\ge1\), the center and admissibility condition are
\[
c(u/v)=\frac{13B}{2}\left(\frac uv-\frac vu\right),\qquad
uv\bigl(4(w+1)^2+169C^2\bigr)<13B.
\]
The rational-center reduction gives \(X=13(u/v)A\) or \(13(u/v)S\) on the positive sign. On the negative sign, it replaces \(u/v\) by \(v/u\) while keeping \(X\) as the oriented coordinate. When \(13\nmid uv\), every integral exceptional \(X\) has 13-order 1 or 2. The original orientation requires 13-order 3, so both signs are excluded.

For distinct reduced ratios with denominators \(v,v'\), the center separation exceeds \(13B/(2vv')\). Admissibility gives \(v<\sqrt{B/(13C^2)}\) and \(w<\sqrt{13B}/(2v)\). The sum of two radii is therefore less than \(2/(13C)\) times the center separation.

A window touching \([1,H]\) must have \(u/v<5/2\), since \(H\le13B\), \(w<2\sqrt B\), and \(c(5/2)=273B/20\). For each denominator there are at most \(2v\) numerators, and each window contains fewer than \(\sqrt{13B}/v\) integers. Summing over denominators gives **fewer than \(2B/C\)** covered magnitudes, even before the 13-unit restriction.

For a lower bound, put \(N=3^{23579}\) and \(M=\lfloor N/13\rfloor\). Use
\[
2M\le v<3M,\qquad 3M\le u<4M,\qquad
\gcd(u,v)=1,\qquad 13\nmid uv.
\]
Radius \(w=C\) is admissible throughout this rectangle, and all its windows lie strictly inside native height. A union bound over common prime divisors, using \(\sum_p p^{-2}<1/2\), and over the two failures of the 13-unit condition leaves at least \(M^2/3\) pairs. The exact error check is \(78(2\,\mathrm{bitlength}(4M)+6)\le M\). Each disjoint window contributes at least \(2C\) integers, giving coverage at least \(2CM^2/3\ge B/(294C)\).

### A physical band the whole method misses

Take \(c_*=65B/8\). For every reduced rational center,
\[
|c(u/v)-c_*|
=\frac{13B}{8uv}|4u^2-5uv-4v^2|
>\frac{169C^2}{8}.
\]
The integer in absolute values is nonzero because its discriminant is 89. The radius is less than \(4/(13C)\) times this distance. Thus **every admissible window misses radius \(14C^2\) around \(c_*\)**. Exact endpoint checks put all \(28C^2\) integer magnitudes inside the physical range and put the entire earlier gcd-certified window inside this band. Its exclusion remains independently certified by the gcd method.

### Exact controls

At ratio \(3/2\), the integral pair \((39A/2,26S/3)\) has product \(Q\) and lies inside the admissible gap centered at \(65B/12\) with radius \(\lfloor3^{46189}/2\rfloor\). Its dyadic orders are \(3,1\), and its ternary orders are \(K+1,K-1\). Its 13-orders are \(2,1\), so either orientation fails the native 13-cube condition. Separately, the unchanged full verifier accepted the genuine positive tag `1694572635`.

## Counting details and replay

For a prime p ≤ 4M, common divisibility removes at most (M/p+1)² pairs. The sum of inverse squares over primes is bounded above by 1/4 plus the sum over odd integers ≥ 3, i.e. π²/8−3/4 < 1/2. The sum of 1/p over primes 2 to 4M is at most log(4M), by all integers in that range. The two individual failures at 13 remove at most 2M(M/13+1) pairs. Combining gives a total of at most (1/2+2/13)M² + [2log(4M)+6]M, at most 2M²/3 by the stated integer guard. The endpoints of the lower-bound rectangle lie inside height because its minimum ratio is 3M/(3M−1), its maximum is less than 2, and its radius is C. Each closed window contains at least 2C integers. Thus the density bounds concern integer magnitudes, not real interval measures.

The disjointness estimate uses |u/v−u'/v'| ≥ 1/(vv') for distinct reduced ratios, and the center map has derivative > 13B/2. The bound on each radius follows from dropping the positive C² term in admissibility and using uv ≥ v²; the bound on each denominator follows by dropping the radius term. These same inequalities show the strict upper count before the 13-unit restriction.

Run `python3 -I -B verify.py` to independently check the exact guard, signed product-pair obstruction, the interior missed band and its inclusion of the aggregate-gcd interval. No quantitative result here decides the existence of a native solution in the complement.
