# Certified deep phase on the actual fixed-U D=13 bridge

Use the two frozen seven-row axes, and take \(U\) at tag 1694572635.
Set \(g=3^{22610}\), \(N_0=S/g\), \(\sigma=26(U-B)\).
The scope is the previous literal bridge, \(R>0\), high \(t\),
and signed \(L<0\). Write \(t=gk\). A native point requires
\(k\mid N_0\), \(d=N_0/k\). The original squares are
\(L^2=\sigma-R^2\), \(M^2=L^2+52A\) with \(R=t-13d\).
Our conclusion is complete exclusion for
\(r=\min(v_3(a),v_3(b))\ge10000\) on this entire bridge.
The shallower depths and other channels remain open.

## The exact coupled square condition

For 3-unit \(k\), put
\[
 F=\sigma k^2-(gk^2-13N_0)^2,\qquad G=F+52A k^2.
\]
On a literal divisor these are \((kL)^2,(kM)^2\).
Here \(m=v_3(52A)=22610\) is even and \(52A/3^m\equiv1\bmod3\).
The pair is square over \(\mathbb Z_3\) exactly when \(F\)
is square and either \(F=0\) or \(v_3(F)\ne m\).
Below the exceptional valuation, adding \(52Ak^2\) retains
the normalized valuation and unit. Above it or at zero,
the upper term has even valuation \(m\) and unit 1.
At valuation exactly \(m\), a square lower term has unit 1,
so the upper square has unit 2 and is impossible. For
units this square criterion follows from the simple
roots modulo 3.

The condition \(r\ge r_0\) is equivalent to both signed
readings \(L,M\) being multiples of \(3^{r_0}\), since 2
and 13 are units at 3. Put \(Q=3^{2r_0}\) with \(2r_0\le m\).
Because \(g\) and \(52A\) vanish modulo \(Q\), and the true
3-head gives \(\sigma\equiv1\bmod3\), the required residue
has precisely the two possible values
\[
       k\equiv\pm(13N_0)/\sqrt{\sigma}\pmod Q .
\]
These are the two unit roots at every precision, by simple
lifting. For our actual exclusion \(r_0=10000\).

## Extraction without tiling geometric centers

The real clock on this branch satisfies
\[
 t(L)=\{\sqrt{\sigma-L^2}+\sqrt{\sigma-L^2+52S}\}/2 .
\]
It is increasing with \(L<0\), so integer sqrt brackets
followed by exact rational sign and square comparisons
give the full closed integer interval \([l,h]\) for \(k\)
in the frozen bridge.

Write each residue lane as \(k=c+Qx\), \(|x|\le T\), with
\(c\) the progression's middle point. Because \(Q\) is
invertible modulo \(N_0\), set \(\theta=cQ^{-1}\bmod N_0\).
If \(k\mid N_0\), then \(x\equiv-\theta\bmod k\).
Any integer \(P\) with \(P(-\theta)=0\bmod N_0\) and
\[
                 \sum_i |P_i|T^i < \min_{\rm lane}k
\]
must therefore vanish at the offset of every literal
divisor in that lane.

To find \(P\), use the scaled coefficient basis
\(N_0,\theta+x,x(\theta+x),x^2(\theta+x)\), scaling degree
\(i\) by \(T^i\). The determinant is \(N_0T^6\).
The dimension-four LLL norm bound with \(\delta=3/4\),
followed by Cauchy-Schwarz, gives
\(\|b_1\|_1^4\le128N_0T^6\). The verifier checks that
this is less than the fourth power of the minimum factor
in each actual lane. It independently checks the supplied
polynomials by exact arithmetic, regardless of reduction.

The bridge has 37,369 bits of integer width, and each lane
has 5,670 bits of offsets with radius of bit length 5,669.
The first forced cubic, after content removal, has ascending
coefficients \((2,1,2,2)\) modulo 3 and values \((2,1,1)\).
The second has \((1,1,1,0)\) modulo 2 and values \((1,1)\).
Thus neither lane has an integer root. Independent optional
Sturm replay finds no real root on either lane in one count.
There are no literal candidates to test against the terminal
two-square and original-coordinate checks. The verifier
includes those checks for a generic supplied root list.

Tiling the same raw integer bridge by intervals with at
most \(2^{7627}+1\) values would take
\(\lceil(h-l+1)/(2^{7627}+1)\rceil\) intervals, an integer of
bit length 29,742. The two certificates replace this tiling
on the stated deep phase only. The worst-lane four-dimensional
norm inequality first holds at \(r_0=9743\), using the exact
uniform radius bound \(\lceil\lfloor(h-l)/3^{2r_0}\rfloor/2\rceil\).
This is a degree-three extraction guarantee at that depth,
not a claim of exclusion there.

## Literal bridge controls and original gates

The previous odd wheel counter \(K\) is unchanged. The exact
remainder is nonzero and \(v_3(F(K))=2\). In addition, two
different addresses near the bridge midpoint are selected by
prescribing \(F(k)\equiv3^e\bmod3^{e+1}\) at \(e=m,m+2\).
Since \(g^2\) vanishes modulo both moduli, the address is the
simple square root of
\[
    ((13N_0)^2+3^e)/(\sigma+26S)\pmod {3^{e+1}} .
\]
CRT preserves the older odd-prime wheel coordinates and the
true positive-axis residues modulo \(256\cdot13\).
Both addresses lie in the actual bridge, with difference
from \(K\) of bit length 37,368. The first passes the lower
3-adic square and fails the upper (unit 2 at \(m\)). The second
passes both 3-adic squares and has exact nonzero remainder in the divisor test \(N_0\bmod k\). Both pass
the earlier finite two-square wheel.

The replay reconstructs the two original seven-row points,
checks both signed Gaussian norm identities and their
difference, ordinary height, both heads, all 49 literal
valuations and all 42 inert conditions. The new deep phase
has no true candidate. No other branch is claimed.
