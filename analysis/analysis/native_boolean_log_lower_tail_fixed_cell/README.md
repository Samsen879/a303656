**A positive fraction of the actual integers in each of the worst mod-216 slices have at least \(b\log X\) distinct true labels.** This holds inside every fixed five-row physical address of those slices, using only the frozen selector’s winning phase and live exponent classes. The proof gives the exact leading coefficient of the Gaussian diagonal and an unconditional positive-density lower tail for \(W\). It leaves the 224.202027299178 ppm bound unchanged.

## Fixed-cell theorem

Let \(P=\{7,19,31,11,71\}\), \(M=216\prod_{p\in P}p=695533608\), and fix \(n\equiv a\bmod M\) with \(a\bmod216\in\{71,179\}\). The same result applies to the published slice-11 control below. Use the frozen winner \((c_0,d_0)\bmod(2,18)\), retaining exponents whose literal shift differs from \(a\) at all five primes. Restrict to
\[
\sqrt X\le3^c\le X/4,\qquad 1<5^d\le X/4.
\]
Write \(N=N_a(X)\) for the number of retained labels, and set
\[
w_{c,d}(n)=\tfrac14 r_2(n-3^c-5^d),\qquad W=\sum w_{c,d},\qquad Q=\sum w_{c,d}^2.
\]
Here \(r_2\) counts signed ordered integer representations. Expectation is uniform on the **actual integers** \(X<n\le2X\) in the fixed cell.

The selector guarantees a nonempty periodic live set, so \(N\asymp_a(\log X)^2\). The exact moment statements are
\[
\frac{\mathbb E_a W}{N}=\pi\kappa+O_M(X^{-1/2}),\qquad
\frac{\mathbb E_a Q}{N}=\kappa\log X+O_M(1),\qquad
\mathbb E_a W^2\ll_a N^2,
\quad
\kappa=\frac23\prod_{p\in P}\frac{p+1}{p}
      =\frac{2949120}{3220063}.
\]
Consequently, for each such fixed cell there are \(\eta,b>0\) such that for all sufficiently large \(X\), a fraction at least \(\eta\) has both \(W\ge\pi\kappa N/2\) and \(B(n)\ge b\log X\). Here \(B(n)\) counts distinct true exponent labels. This is an asymptotic statement with no numerical starting threshold or useful ppm-scale value of \(\eta\).

The theorem also holds on a fixed refinement by finitely many additional inert primes if at least one live exponent class remains after requiring unit remainders at those primes. Include the additional primes in the product for \(\kappa\). This condition can be checked by a finite joint period test. The replay below tests actual refinements at \(43,127,271\), using the original winner. [Frozen winner and five-row eligibility, #367](https://github.com/Samsen879/a303656/pull/367/files) · [Physical-address aggregate, #1529](https://github.com/Samsen879/a303656/pull/1529)

## Proof

**The diagonal on one physical cell.** Put \(f(m)=r_2(m)/4\). For sufficiently large \(X\), the winning phase and \(a\bmod216\) fix \(v_3(n-3^c-5^d)\) at either 0 or 2. Also the remainder is odd and \(1\bmod4\). In the depth-two case divide the remainder by 9, which preserves \(f\), and use the reduced modulus \(M/9\). Thus the argument of \(f\) is a unit in a fixed progression modulo \(J=8\cdot3^e\prod_{p\in P}p\), with \(e=1\) or \(3\). This division applies to the integer remainder and both endpoints of its interval.

Let \(G\) be the subgroup of unit residues \(1\bmod4\) modulo \(J\). Each residue in \(G\) has the same number \(R\) of Gaussian coordinate pairs modulo \(J\). The local counts are 16 modulo 8, \(4\cdot3^{e-1}\) modulo \(3^e\), and \(p+1\) modulo each additional inert prime \(p\). For the inert counts, the finite-field norm is onto on units. Each solution lifts to exactly \(p\) solutions at the next depth because one of the two coordinate derivatives is a unit. For the dyadic count one can enumerate the 64 pairs directly. Counting lattice points in disks in the specified coordinate classes gives, for \(r\in G\),
\[
\sum_{\substack{m\le Y\\m\equiv r\ (J)}}f(m)=A_JY+O_J(\sqrt Y+1),
\qquad A_J=\frac{\pi R}{4J^2}.
\]
All other unit classes have zero mass.

On odd integers the Euler factors give the exact pointwise identity
\[
f(m)^2=\sum_{k^2\mid m}\mu(k)\,(f*f)(m/k^2).
\]
The hyperbola split at \(\sqrt Y\), using the lattice count in both factors, gives the coefficient \(|G|A_J^2\) of \(Y\log Y\) in a unit class \(r\in G\) for \(f*f\). Indeed each first-factor class in \(G\) has exactly one compatible second-factor class. Partial summation gives the logarithm and the lattice errors are \(O_J(Y)\) after the split. For \(f^2\), the coefficient is therefore
\[
|G|A_J^2\sum_{(k,J)=1}\frac{\mu(k)}{k^2}.
\]
Every \(k^2\) in this sum lies in \(G\), so the coefficient is independent of the particular unit class. Absolute summability with an extra \(\log k\) justifies the \(O_J(Y)\) error. Now \(JA_J=\pi\kappa\), and
\[
J|G|A_J^2\,\frac6{\pi^2}\prod_{p\mid J}(1-p^{-2})^{-1}=\kappa.
\]
Subtract the two actual window endpoints and divide by the cell count. After a possible division by 9, the window length and the modulus both shrink by 9. This gives the asserted coefficients uniformly over the retained shifts. In particular, \(\kappa\) is the leading coefficient of the actual diagonal, rather than a worst-case representation cap.

**A bounded second moment without residue independence.** For distinct shifts \(h,h'\le X/2\), set \(D=h-h'\neq0\). A representation pair in the second moment gives integer vectors \(u=z-z'\), \(v=z+z'\) with
\[
u\cdot v=D,\qquad \|u\|,\|v\|\le2\sqrt{2X}.
\]
Write \(u=g u_0\) with \(u_0\) primitive. Then \(g\mid D\). For fixed \(u_0\), the solutions for \(v\) lie on a line with spacing \(\|u_0\|\). Summing \(1+4\sqrt{2X}/\|u_0\|\) over \(\|u_0\|\le2\sqrt{2X}/g\) costs \(O(X/g)\), by counting integer vectors in unit-width shells. Dropping the parity and cell restrictions gives the uniform upper bound
\[
\sum_{X<n\le2X} f(n-h)f(n-h')\ll X\,\sigma_{-1}(|D|).
\]

The important step is that **\(\sigma_{-1}(|D|)\) has bounded average over the native shift pairs**. To see this, work first in the whole \(O(\log X)\)-by-\(O(\log X)\) exponent box. Remove powers of 3 in the divisor sum at cost at most \(3/2\). For \(m\) coprime to 3, freeze \(c',d,d'\). The congruence \(m\mid D\) restricts \(c\) to at most one class modulo \(\operatorname{ord}_m(3)\). Its proportion is bounded by \(1/\operatorname{ord}_m(3)+O(1/\log X)\).

- All \(m\) of order at most \(T\) divide \(\prod_{j\le T}(3^j-1)\). The sum of their reciprocals is \(O((1+\log T)^3)\). Indeed the product has log-size \(O(T^2)\), and for any integer \(L\) the elementary bound \(\sigma_{-1}(L)\ll(1+\log\log(3L))^3\) follows by splitting its prime factors at \(z=\max(2,\log L)\). Above \(z\), their reciprocal sum is bounded. Below \(z\), compare with the Euler product at \(1+1/\log z\). Dyadic summation over the order now pays the \(1/\operatorname{ord}_m(3)\) term.
- Every divisor of a nonzero difference divides the product of all nonzero differences in the box. Its log-size is \(O((\log X)^5)\), so the same reciprocal bound pays the \(O(1/\log X)\) term with \(o(1)\).

The retained periodic labels occupy a fixed positive fraction of the box, so the bound survives restriction of both labels. They have distinct shifts for large \(X\). An equality with \(c<c'\) would imply \(3^c\mid5^{|d-d'|}-1\), whereas its 3-adic valuation is zero for odd \(|d-d'|\) and \(1+v_3(|d-d'|)\) otherwise. This contradicts \(3^c\ge\sqrt X\). Combining the off-diagonal bound with the computed diagonal proves the claimed second moment, including after conditioning on the fixed cell.

Finally, Cauchy–Schwarz applied to the part with \(W\ge\pi\kappa N/2\) gives positive cell mass there. Markov on \(Q\) loses at most half that mass if the cutoff is a sufficiently large fixed multiple of \(N\log X\). On the intersection,
\[
B(n)\ \ge\ \left\lceil W(n)^2/Q(n)\right\rceil\ \gg_a\ N/\log X.
\]
This argument uses Gaussian mass only through the actual per-label weights and their diagonal.

## Exact controls and remaining gap

At \(X=M\), the following use physical address \((3,3,3,3,3)\) in the five primes, and the same exponent restrictions as the theorem. The frozen winner has 1,341 live pairs in the \(315\times5\) period in all three cases.

| Slice | Actual \(n\) | Winning phase | Weights in exponent order | \(W,Q\) | True hits among tested labels |
|---:|---:|---|---|---:|---:|
| 11 | 1262264699 | \((0,5)\) | \(12,4,4,2\) | \(22,180\) | 4 |
| 71 | 991779407 | \((0,8)\) | \(4,0,0,0\) | \(4,16\) | 1 |
| 179 | 1339546211 | \((0,8)\) | \(2,4,0,8\) | \(14,84\) | 3 |

The positive slice-71 remainder for \((10,8)\) is \(991329733=1313^2+31458^2\). The negative remainder for \((12,8)\) passes the five physical rows and the three extra unit reads, but \(v_{13291}(990857341)=1\). The slice-11 control has depth exactly two at 3. The included `replay.py` independently checks all twelve weights by factorization and direct Gaussian coordinates, recomputes the winning five-row phase in the three controls, and checks the exact diagonal constant.

The remaining issue is **mass on the actual residual event**. A fixed-cell first moment does not supply a first moment on an arbitrary exceptional subset of that cell. Even exact unconditional first and second moments \(\mu,m_2\) permit zero mass of probability \(1-\mu^2/m_2\), attained by a two-point law on \(0,m_2/\mu\). A valid next subtraction would require, for example, the corresponding positive first moment and second-moment domination on an explicitly identified residual set, with its original counting measure. I have no such estimate. The #238 and #1529 results remain exception-limsup bounds at their stated scopes. The soft orientation transfer, finite hard menu, and empty-direction calculation supply no residual lower moment used here. [#238](https://github.com/Samsen879/a303656/pull/238) · [#1529](https://github.com/Samsen879/a303656/pull/1529) · [#2013](https://github.com/Samsen879/a303656/pull/2013) · [#2017](https://github.com/Samsen879/a303656/pull/2017) · [#2023](https://github.com/Samsen879/a303656/pull/2023)

### Replay
Run `python3 -I -B replay.py`. The asymptotic theorem is proved analytically above; the short replay checks the literal controls and exact rational coefficient. No ppm claims.