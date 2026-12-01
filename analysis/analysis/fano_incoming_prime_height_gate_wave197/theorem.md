**On the accepted \(D=13\) slope, every nonidentity ordinary-height exchange preserving the 3-head requires an incoming prime greater than \(518577\).** An exact smooth-part certificate also rules out every rational \(e\)-th-power exchange with \(e\ge4096\) on that slope and, separately, between any two ordinary-height targets with the 3-head on fixed \(\Xi\). No sixth row was found.

### Height and divisor certificate

For either slope \((m,n)\), put \(s=S/m,\ t=A/n\) and \(M=(m^2+n^2)(s^2+t^2)\). A positive odd factor pair \(XY=M\) gives \(U=(X+Y)/2\), with explicit norm coordinates for the two literal labels:
\[
\left(\frac{X-Y}{2},ns-mt\right),\qquad
\left(\frac{X-Y}{2},ns+mt\right).
\]
The corresponding norms are \(U^2-B^2\) and \(U^2-C^2\). Orient \(X\) as the 3-adic unit when \(U\equiv2\pmod3\). Writing a second pair as \(Xa/b,Yb/a\) in lowest terms forces \(a\mid Y,\ b\mid X,\ 3\nmid ab\).

Let \(V=\lfloor\sqrt{2B^2+25}\rfloor\) and \(L,H=V\mp\lfloor\sqrt{V^2-M}\rfloor\). Both trace factors lie in \([L,H]\). Every prime of \(M\) other than 3 is split, since \(M\) is odd, \((m,n)=1\), and any inert prime dividing \(s^2+t^2\) divides \(\gcd(S,A)=C\). Thus any nonunit \(a\) or \(b\) is at least 5. The verified height inequalities \(X<5L,\ H<5X\) for the accepted reference and \(H<5L\) on fixed \(\Xi\) force **both** \(a,b>1\) for a nonidentity exchange.

For \(a/b=(r/t)^e\) in lowest terms, \(r^e\mid Y\). If \(e\ge4096\), then \(r\) is bounded by the integer \(4096\)th root of an upper bound on \(Y/3^{v_3(M)}\). To extract all possible prime support below that root bound \(R\), start with \(G=\gcd(N,R!)\) and iterate \(G\gets\gcd(N,G^2)\) to stability. Each valuation doubles up to its exact valuation in \(N\), so the limit is the complete prime-power part of \(N\) supported on primes at most \(R\).

| Chart and scope | \(N\) in the gcd | \(R\) | Saturated gcd |
|---|---|---:|---:|
| Accepted reference to any target with the 3-head | \(Y/3^{43318}\) | 518577 | \(1\) |
| Fixed \(\Xi\), any two targets with the 3-head | \(M/3^{45216}\) | 311702 | \(5^2\,37^2\,353\,1093\,3557\) |

The accepted gcd gives the incoming-prime obstruction for **every** exchange, regardless of exponent. The fixed-\(\Xi\) gcd uses \(H/3^{45216}\) to bound the root. Every available valuation in its saturated gcd is far below 4096.

### Common-row relation and exact controls

Write the two factor pairs as \((bg,ah)\) and \((ag,bh)\), where \(g=X/b,\ h=Y/a\). Then
\[
4(U_2^2-U_1^2)=(a^2-b^2)(g^2-h^2),\qquad
4\max(U_1,U_2)=(a+b)(g+h)+|(a-b)(g-h)|.
\]
At a common row prime \(p\nmid 2M(1-M)\), exactly one of the two squared differences vanishes modulo \(p\). If both vanished, \(U_1^2\equiv1\) would force \(U_1^2\equiv M\). Thus the full valuation of \(U_2^2-U_1^2\) is carried by one of the two factors. On the accepted geometry, there are genuine ordinary-height controls for both cases. The exchange \(81/65\) shares the physical row \(73\) through \(a^2-b^2\), and \(81/41\) shares row \(29\) through \(g^2-h^2\). The new targets in these controls fail the 3-head.

The missing-row power tests on the accepted slope also give exact local exclusions modulo \(p^2\). A rational \(e\)-th-power ratio is excluded at \(956353\) exactly when \(32\mid e\) or \(293\mid e\), and at \(5301533\) exactly when \(19\mid e,\ 79\mid e\), or \(883\mid e\). These are **local** tests. Each row has four base roots of the trace equation. A root of order \(o\) lies in the power image precisely when \(o\mid(p-1)/\gcd(e,p-1)\). All four multiplicative lifts \(r^p\bmod p^2\) pass their physical rows, so the base criterion is sufficient for a unit residue modulo \(p^2\).

Fixed \(\Xi\) has a separate genuine square-exchange control. The ratio \((37/27)^2\) takes one native odd trace pair to another. Both targets have exact integer coordinates, ordinary height and \(U\equiv27\bmod64\). Both have \(U\equiv0\bmod3\).

### Standalone replay

Run `python3 -I -B check.py`. Root exact controls passed; proof audit pending. Local exponent-image exclusions are not global divisor existence. Accepted and fixed Xi are distinct.
