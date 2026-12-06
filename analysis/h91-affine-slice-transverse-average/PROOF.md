**The eight-prime grid density does not transfer to a single affine slice, even when every required slope is a unit.** It does transfer by averaging the slice densities over \(b\bmod L\cdot199\) for any slope satisfying the conditions below.

The two native slices \(j=n-175\) and \(j=n-175+26L\), with \(L=42333984\), have exact veto densities **17.57089391%** and **17.57152512%**, respectively. Both differ from the full-grid **37.88570290%**.

### Transfer condition

Write \(p=199,\ q=6367\). For \(j=an+b\), the following exclusions are sufficient for the one-digit lift rule at every gate. They follow from the coefficients of \(A^t\) and \(B^t\) modulo the square of the physical prime.

| Read | Slope that must be nonzero | Excluded \(a\) |
|---|---:|---:|
| \(47\) lift | \(2a+11\bmod47\) | \(18\bmod47\) |
| \(199\) lift | \(45a+16\bmod199\) | \(150\bmod199\) |
| \(6367\) root label | \(549a+1\bmod199\) | \(170\bmod199\) |
| \(6367\) lift | \(2296a+1307\bmod6367\) | \(4783\bmod6367\) |
| \(223\) lift | \(150a+222\bmod223\) | \(168\bmod223\) |
| \(331\) lift | \(139a+171\bmod331\) | \(275\bmod331\) |
| \(367\) lift | \(12a+107\bmod367\) | \(144\bmod367\) |

Fix \(n_0,b_0\bmod L\), write \(n=n_0+Lt\) and \(b=b_0+Lk\), and consider a base cell where both \(199\) and \(6367\) are eligible. In the two grid digits \((r,s)\), let the target equations be
\[
17r+37s=c_p,\qquad 549r+s=c_q\pmod p.
\]
On the slice these become \(ut=c_p-17k\) and \(vt=c_q-549k\), where \(u=17a+37\) and \(v=549a+1\). **The required digits coincide iff**
\[
2k\equiv v c_p-u c_q\pmod p.
\]
The coefficient \(2\) is the original grid determinant. This gives a reusable test for two affine lift reads: an invertible grid determinant and nonzero slopes along the slice give exactly one coincident intercept digit in a transverse family.

On a doubly eligible cell, the joint survival fraction is \(1/(p+1)\) when the digits differ and \(1/[(p+1)(q+1)]\) when they coincide. In the first case every \(q\)-hit lies among the points already vetoed at \(p\). In the second case the higher \(p\)-digits and the \(q\)-digits separate by CRT. The unit slopes give geometric tails at all the lifted primes.

Averaging over \(k\bmod p\) therefore gives the grid weight \((1-q/[p(q+1)])/(p+1)\) on every doubly eligible cell. Averaging also over \(b_0\bmod L\) makes \(j_0=an_0+b_0\bmod L\) uniform at each \(n_0\), restoring the **joint** base-clock distribution. This proves the full-grid average over \(b\bmod Lp\).

### Native controls and exact replay

At the base \((3,178)\), the equations on the slope-one slices are \(150+81k+70t=0\) and \(549k+550t=45\bmod199\). For \(k=0\) their digits are \(140\) and \(143\), and at \(t=140\) the actual valuations are \((2,0)\). For \(k=26\) they coincide at \(36\), where the actual valuations are \((2,1)\).

The replay also counts the entire slices. It uses \(M=3168=\operatorname{lcm}(99,32)\) for the old base tests. Refining a cell by a multiple of \(M\) translates both required digits by the same amount. At an added prime with order \(t_\ell\) and \(A=B^{e_\ell}\), its refinements cover one label class modulo \(g=\gcd(t_\ell,M(e_\ell a+1))\) uniformly. The remaining refinement moduli divide \(7,83,23\), respectively, so their weights separate by CRT.

For fixed lift depth the slice tests are periodic in \(n\), and the geometric tail gives the natural density as \(n\to\infty\). The full-grid result instead takes both rectangle sides to infinity. A physical window requires its own residue weights and size bounds. The exponent intercept \(b\) is separate from any fixed rational offset in the original problem.

Run `python3 -B verify.py`. Antecedent: [eight-prime full-grid sieve #2892](https://github.com/Samsen879/a303656/pull/2892).
