# Cassels–Tate obstruction and rank one on the H91 d=10 Prym factor

Scope: the actual Prym quotient identified in [#3302](https://github.com/Samsen879/a303656/pull/3302), building on the complete first descent in [#3305](https://github.com/Samsen879/a303656/pull/3305). This is a number-field rank theorem, not an original frozen solution.

**The \(d=10\) Prym factor has rank exactly \(1\) over \(\mathbb Q(\sqrt{-11})\).** An explicit Cassels–Tate pairing is nonzero on the two-dimensional quotient left by the first descent. The represented squareclasses on the original curve are exactly \(1\) and the torsion class \([b]\).

### The obstruction

Use \(\omega=(1+\sqrt{-11})/2\), and write \((a,c)=a+c\omega\). For \(b=(1236000,-8000)\), choose the two original Selmer classes
\[
D=(-5,1),\qquad S=(-14,6).
\]
They are independent modulo \([b]\). At the places above \(2\), \(3\) with \(\omega=0\), and \(23\) with \(\omega=5\), the valuation parities of \((D,S,b)\) are respectively \((0,1,1),(0,0,1),(1,0,1)\).

Put \(F=(20,-60)\), \(G=(18,8)\), and \(J=(4,1)\). The exact identities \(b=DF^2G\) and \(J^2=D+G\) give the conic point \((1:1/F:J)\) for the covering
\[
Z^2=DU^4+F^2GV^4.
\]
The tangent at that conic point gives the pushout function
\[
f=\frac{JZ-DU^2-FGV^2}{V^2}.
\]
Its divisor is twice the class of the nonzero rational 2-torsion point on the companion Jacobian. Indeed, the tangent cuts twice the conic point. Pulling back and subtracting the fibre at \(V=0\) gives, over the algebraic closure, the difference of the two ramification points above infinity. Thus the pairing is the product of \((f(P_v),S)_v\) on the local covering points. At the displayed finite-place controls with \(V=0\), evaluate the numerator instead of the quotient: its nonzero squareclass is unchanged on a sufficiently small neighborhood, and smooth local variation of \(V\) is permitted by the strict Hensel margin in the replay. For a nearby nonzero \(V\), division by \(V^2\) does not change the squareclass. Multiplying the pushout by a fixed ground-field scalar likewise does not change the global pairing by Hilbert reciprocity. This is the pushout formula of [Fisher’s *Higher descents on an elliptic curve with a rational 2-torsion point*, §3 and Theorem 2.1](https://arxiv.org/pdf/1509.03234).

| Place | \(2\) | \(3,\omega=0\) | \(3,\omega=1\) | \(5,\omega=4\) | \(5,\omega=2\) | \(11\) | \(23,\omega=5\) | \(23,\omega=19\) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Hilbert symbol | \(-1\) | \(+1\) | \(+1\) | \(-1\) | \(-1\) | \(+1\) | \(+1\) | \(+1\) |

For completeness, if \(n_\pm=JZ\pm(DU^2+FGV^2)\), then
\[
n_-n_+=DG(U^2-FV^2)^2.
\]
Outside the displayed primes, \(2,D,G,F,J,S\) are units. With \(U,V\) primitive, \(n_-,n_+\) cannot both vanish modulo the place: the identity would give \(U^2=FV^2\), and their difference would then force \(J^2U^2=0\). Thus \(v(n_-)\) is even, giving symbol \(+1\) against the unit \(S\). The complex symbol is trivial.

The product is \(-1\). Alternation makes the pairing nondegenerate on the two-dimensional quotient by \([b]\). Every represented class lies in the radical, so the original image has size \(2\). The already certified companion image has size \(4\), giving rank \(\log_2(2\cdot4)-2=1\). No finiteness assumption on the Tate–Shafarevich group is used. This settles the Prym rank, with no new frozen integer witness.

### Replay

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B verify.py | cmp ROOT_REPLAY.txt -

The exact replay verifies the conic identities, independence modulo the torsion class, Hensel bounds and all eight finite Hilbert symbols. The short proof treats the remaining places and ties the pushout divisor to the actual 2-isogeny.
