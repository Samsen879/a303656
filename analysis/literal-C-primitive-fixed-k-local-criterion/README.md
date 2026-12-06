The literal N3 bridge has an **exact local criterion for each fixed positive integer multiplier \(k\)**. It identifies every place that can obstruct a primitive local solution of the two norm equations. It does not produce a global bridge point. **Literal \(C\) remains UNKNOWN.**

Write \(L=n+r=a^2+b^2\) and use the signed bridge in its equivalent form
\[
U^2+V^2=nk,\qquad W^2-U^2=rk.
\]
For the literal coefficients, this system has a primitive solution over \(\mathbb Z_p\) at every finite prime \(p\), and a real solution, **if and only if**:

1. Every prime divisor of \(k\) is \(1\bmod4\), and \(k\equiv1\bmod8\).
2. For every prime \(p\equiv3\bmod4\) dividing \(n\), the exponent \(v_p(n)\) is even and \(\left(\frac{rk}{p}\right)=1\).

Here primitive over \(\mathbb Z_p\) means at least one of \(U,V,W\) is a unit. The second condition retains the unknown inert support of \(C\).

### Consequences for the literal bridge

At 7, \(v_7(n)=2\) and \(r\equiv3\), so the exact condition is \(\left(\frac{k}{7}\right)=-1\). Combined with the dyadic condition, this forces
\[
\left(\frac{14}{k}\right)=-1.
\]
Thus **some prime divisor \(\ell\) of \(k\) must occur to odd exponent and satisfy \(\left(\frac{14}{\ell}\right)=-1\)**. This excludes every \(k\) supported on split primes with \(\left(\frac{14}{\ell}\right)=1\), as well as every \(k=5^j\). For \(k=\ell^j\) with \(\ell\) prime, the tests at 2 and 7 together are equivalent to \(j\) odd and \(\ell\equiv17,33,41\pmod{56}\).

These tests give actual local points. For example, \(k=17\) has the following primitive lifts:

- Over \(\mathbb Z_2\), take \(U=0,\ V=8\sqrt{(n/64)17},\ W=\sqrt{17r}\). Both radicands after extracting \(8\) are \(1\bmod8\).
- Over \(\mathbb Z_7\), take \(U=14,\ V=7\sqrt{(n/49)17-4},\ W=\sqrt{17r+196}\). The two radicands reduce to nonzero squares modulo 7.

In contrast, \(k=5\) passes at 7 and fails at 2, while \(k=113\) passes at 2 and fails at 7. The \(k=17\) controls make no assertion about the other inert primes dividing \(n\).

### Why the criterion is complete

At an inert prime dividing \(k\), reduction forces all three coordinates to vanish, contradicting primitivity. At 2, even \(k\) would force all three coordinates odd, contradicting \(4\mid nk\). For odd \(k\), \(v_2(nk)=6\) forces \(8\mid U,V\), so \(rk\equiv1\bmod8\). The checked residues \(r\equiv n/64\equiv1\bmod8\) give the converse by the square-root construction above.

At an inert prime \(p\mid n\), anisotropy forces \(v_p(n)=2m\) and \(p^m\mid U,V\). Then \(W\) is a unit, giving the character condition. Conversely, the unit \(nk/p^{2m}\) is a sum of two squares over \(\mathbb Z_p\). This follows from the surjective residue-field norm and Hensel lifting. After scaling those coordinates by \(p^m\), \(U^2+rk\) is a square unit and supplies \(W\).

At a split prime dividing \(k\), \(U=1\) gives the two unit radicands \(nk-1\) and \(1+rk\). At an odd prime dividing \(nLr\) with \(k\) a unit, the remaining cases reduce to a sum or difference of two squares over the residue field. For \(p\ge7\), a nonzero target has \(p\pm1\) such representations and at most four on the axes. One can choose the required coordinates nonzero and lift. The cases at 3 and 5 follow directly from the literal residues: \(n\equiv1,r\equiv0\bmod3\), and \(n/5^{10}\equiv1,r\equiv4\bmod5\). An inert prime cannot divide \(L\), since \(L=a^2+b^2\) with \(\gcd(a,b)=1\).

Finally, at a good odd prime let \(\chi\) denote the quadratic character. Counting via \(x=U^2\) gives the number of affine solutions as
\[
p-1-2\chi(-1)+\sum_{x\in\mathbb F_p}\chi\!\left(x(nk-x)(x+rk)\right).
\]
The cubic has three distinct roots, so Hasse bounds the last sum by \(2\sqrt p\) in absolute value. The lower bound is positive at every good inert prime and every good split prime, the latter starting at 13 here. No affine solution has two zero coordinates, so the Jacobian has rank two and the point lifts. Over \(\mathbb R\), take \(U=0\). [Hasse bound, with formal proof](https://cbirkbeck.github.io/AINTLIB-blueprints/hasseweil/The-Hasse-bound/)

I independently checked the literal inputs \(\gcd(a,b)=\gcd(n,r)=1\), \(n/64\equiv1\bmod8\), \(n/49\equiv2\bmod7\), and the residues at 3 and 5 used above. The criterion leaves the global realization of an admissible \(k\) open.

The standalone `verify.py` checks exact literal n, r, L, the full residual Jacobian test for p=3,5 and both signs at 2,7. For the other bad split primes, use reduction to sum or difference of squares with unit target; their p>=13 gives enough nonaxis choices. No global inference from local consistency.
