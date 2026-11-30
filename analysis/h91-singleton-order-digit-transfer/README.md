# Exact address information in fixed-order Pell singleton projections

The inverse-coset obstruction can select the orientation of a singleton root without locating its address. For the frozen factor \(13\), the distinction is exact: the order-13 test selects the orientation, and the order-169 test is the first one that can read \(k\bmod13\). I verified both behaviors on native singleton primes. The dyadic control at \(p=6163\) is in the orientation-only case.

### What a fixed-order projection can recover

Use \(B=\beta^4\), with \(\beta,R,M\) from the frozen Pell evaluator. The squared orbit is \(y_k=B^{R+Mk}\). Write
\[
n=\operatorname{ord}_p(B),\qquad t=\frac{n}{\gcd(n,M)}.
\]
For a prescribed oriented native root \(y\) and a divisor \(D\mid n\), the projected test is
\[
(yB^{-R})^{n/D}=(B^{Mn/D})^k.
\]
The right-hand generator has exact order \(D/\gcd(D,M)\). Thus the test either fails or specifies **exactly one residue modulo \(D/\gcd(D,M)\)**. When the native root is already known to occur, the latter holds. Several such tests give exactly one residue modulo the least common multiple of their effective moduli. [Frozen Pell evaluator](https://github.com/Samsen879/a303656/tree/4de20d15c9c4c9dfbfbff4ab8b3d969a84da50e3/analysis/h91-split-nonsplit-weighted-window)

Here \(v_{13}(M)=1\) and \(R\equiv2\bmod13\). If \(13\mid n\), then \(y_k^{n/13}=B^{Rn/13}\) for every \(k\). This value differs from its inverse, so the test distinguishes the two orientations of a trace root. **It gives no address digit.** If \(169\mid n\), then \(B^{Mn/169}\) has order 13, and the next test recovers exactly \(k\bmod13\). More generally, an order-\(13^j\) test with \(13^j\mid n\) recovers \(j-1\) base-13 digits of \(k\).

This gives a precise limit on the projection method. If the catalogue of quotient orders is fixed and has least common multiple \(L\), it leaves at least \(\lfloor H/L\rfloor\) candidates in a length-\(H\) window for every genuine surviving singleton. Root selection and these fixed projections alone cannot give a sublinear bound on the union of first-hit addresses. A growing effective modulus or a joint estimate across the primes is still needed.

### Native controls

| \(p\) | \(n\) | \(t=T_p\) | Sole native address | What the 13-power tests recover |
|---:|---:|---:|---:|---|
| 6163 | 1027 | 79 | 8 | Orientation only |
| 66587 | 33293 | 2561 | 294 | \(k\equiv8\bmod13\) |
| 699323 | 349661 | 26897 | 9146 | \(k\equiv7\bmod13\) |

For the dyadic control, \(H=64\) gives \(H^2\le6163<2H^2\) and \(H<T_p\le2H\). Its order-13 signature is \((463,5880)\) in the \((1,\sqrt{250})\) basis, constant over **all 79** addresses. The original quotient \(W(z_8)/6163\) is \(5130\bmod6163\), so this invisible address is a genuine odd hit. It can occur at every relative position of a length-64 offset window without changing the frozen orbit or the signature. Choose an absolute hit congruent to 8 modulo the period of \(E\) modulo \(6163^2\), and place the window start accordingly. The valuation stays one, and there is still at most one hit in that window.

The other two primes are additional singleton controls outside that dyadic example. They show that a visible digit need not be the same across primes. At \(p=66587\), the original lifts also distinguish \(k=294\), with valuation one, from \(k=71142313=294+27779\cdot2561\), with valuation two. Their finite-field root and address digit agree.

### Replay

Run with the frozen `verify.py`. The code checks both actual orders, all native addresses in each period, the projected digits, and the original valuations.


Run `python -I -B singleton.py` beside the exact pinned #1400 `verify.py`. Root reproduced three actual singleton orders, orientation/digit transitions and parity controls. No growing-window all-prime or singleton-tail claim.
