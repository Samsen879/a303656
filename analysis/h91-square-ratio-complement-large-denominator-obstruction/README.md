# Exact square-ratio obstruction in the frozen H91 cofactor chart

**Reusing the cofactor’s Gaussian factor up to a rational scale cannot produce a centered root anywhere on the fixed frozen progression.** More generally, if \(K/U=(a/b)^2\) in lowest terms, then a centered hit requires \(b>10^9\) on that progression, with a lower bound that grows as \(U^{1/3}\). On a further literal frozen subprogression, the entire primitive part of this square-ratio family is excluded, regardless of \(b\). No tenth protected witness was found.

### Exact reduction to divisors of \(C^2\)

Keep \(t=957018684+3030034285770047j\), \(j\ge0\), and
\[
D=1439^2\cdot2017,\qquad W=DU,\qquad 25DU=C^2+44.
\]
For a centered hit \(r^2=11+hU\), \(0<2r<U\), put \(K=25D+4h\). The complementary factorization gives \(C^2+4r^2=UK\).

Suppose \(K/U=(a/b)^2\) with \(a,b>0\) coprime. Then \(b^2\mid U\), and \(T=aU/b\) is an integer with \(T^2=C^2+4r^2\). Setting \(s=T-2r\) gives
\[
s(T+2r)=C^2,\qquad
\frac Ub(2as-25Db)=s^2-44.
\]
The first identity also gives \(0<s<25Db/a\). Since \(U\) and \(K\) are odd, \(a,b\) are odd, so \(2as-25Db\) is nonzero. On the frozen progression \(U/b\ge\sqrt U>44\). The second identity therefore gives \(s^2\ge44+U/b\), and hence
\[
\boxed{\ b^3>\frac{a^2U}{(25D)^2}\ }.
\]

The literal \(Z_2=197162927332068\) already gives \(\lfloor W(Z_2)/D\rfloor>(25D)^2\,10^{27}\), so every such \(b\) exceeds \(10^9\). In particular, the square-ratio branch is empty whenever \(U\) is squarefree. If a primitive Gaussian factor of norm \(U\) is reused up to a unit and rational scalar, integrality forces that scalar to have denominator one. That construction is excluded at every height in the fixed progression.

The identities also give a finite reconstruction for the remaining square-ratio branch. Given any certified upper bound \(B\) on \(b\), enumerate divisors \(s\mid C^2\) in the interval
\[
\sqrt{44+U/B}\le s<25DB.
\]
For \(s'=C^2/s\), set \(r=(s'-s)/4\) and test \(0<2r<U\) and \(r^2\equiv11\pmod U\). Every accepted divisor gives an exact centered root with \(UK=((s+s')/2)^2\), and this enumerates every hit with \(b\le B\). The unresolved cost is obtaining eligible divisors of \(C^2\) at a literal frozen height.

### A quartic obstruction on a literal subprogression

Write \(s'=T+2r\) and \(g=\gcd(s,s')\). Then \(g=\gcd(C,r)\), \(g\mid a\), and \(s=gx^2,\ s'=gy^2\) with coprime \(x,y\). This follows from \(ss'=C^2\), since the two factors divided by \(g\) are coprime. Thus
\[
g^2x^4\equiv44\pmod{U/b}.
\]
Every prime of \(U\) still divides \(U/b\), because \(b^2\mid U\).

On the subprogression
\[
t=793868983828770998+14199925406524176330377\,j,\qquad j\ge0,
\]
the original Pell evaluation gives \(W\equiv1303\cdot3061\bmod3061^2\), while retaining the exact \(1439\) and \(2017\) valuations. In particular \(3061\mid U\). Since
\[
44^{765}\equiv-1\pmod{3061},
\]
the quartic congruence forces \((g/3061)=-1\). This excludes **every primitive product \(C+2ri\)** in the square-ratio family on this whole subprogression, even with an arbitrarily large denominator. It also excludes common content supported only at \(3\), since \((3/3061)=1\). A surviving allocation would need a prime in the common content with negative character and odd exponent.

### Offline controls

The pinned replay passed the nine positives, 47 negatives, and literal \(e=73\) gate. The auxiliary \(Z=22\) gives an exact centered Gaussian construction outside the square-ratio branch. A separate auxiliary \(Z=30\) satisfies the square-ratio identities but fails centering. The latter checks why the reconstruction must retain the centered-root test.


Run `python3 -I -B verify.py` for a standalone exact independent modular Pell replay from the literal constants, without running earlier source. The construction excludes the stated primitive and small-square-denominator families, not all possible complementary factors; the actual tenth remains open.