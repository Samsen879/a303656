**The literal N3 bridge has no all-four solution with the four prime powers on the same side of \(W\pm U\). It also has none in the entire mixed-assignment region \(\max(a,b,c)\le2f\)**, where
\[
k=37^a41^b67362697^cP^f,\qquad
P=114399845016951322909879911366867541743002035181.
\]
The proof uses an exact signed size inequality followed by **1,922 integer square tests**. It uses no enlarged exponent period. **Literal \(C\) remains UNKNOWN.**

### Signed size bound

Put \(X=W-U,\ Y=W+U\) and choose \(W>0\). Coprimality assigns the full prime powers to \(X\) or \(Y\), including each prime’s copy in the squarefree \(r\). From the two bridge equations,
\[
XY=rk,\qquad (X-Y)^2+4V^2=4nk.
\]
Consequently,
\[
X^2+Y^2\le Hk,\qquad H=4n+2r.
\]
If \(X=d k_X,\ Y=e k_Y\), with \(de=r\) and \(k_Xk_Y=k\), this gives the exact restriction
\[
d^2\frac{k_X}{k_Y}+e^2\frac{k_Y}{k_X}\le H.
\]

Let \(S=37\cdot41\cdot67362697\). In a same-side assignment, take \(X=d k\). The residual coefficient \(d\) contains all four primes, so \(k\le H/(SP)^2\). The literal inequality \(SP^3>H/(SP)^2\) then forces \(f\le2\).

For the mixed region, orient \(X\) to contain \(P\). Then \(d\ge P,\ k_X\ge P^f\), and \(\max(a,b,c)\le2f\) implies \(k_Y\le S^{2f}\). Hence
\[
P^2(P/S^2)^f\le H.
\]
The exact comparisons \(P>S^2\) and \(P^9>HS^{14}\) force \(f\le6\). This bounds the specified exponent region at **every** height.

| Region | After the necessary \(k\bmod8,7\) tests | After \(X\equiv Y\bmod112\) | Nonnegative radicands | Squares |
|---|---:|---:|---:|---:|
| Same side | 7,887 assignments | 1,303 | 1,303 | 0 |
| Mixed, \(\max(a,b,c)\le2f\) | 882 exponent tuples | 4,118 assignments | 619 | 0 |

Both rows test the integer radicand \(nk-((X-Y)/2)^2\). They include the \(3/1627\) allocations and make no assumption about inert factors of \(C\).

The remaining region has mixed signs and \(\max(a,b,c)>2f\). A bound on the real ratio \(X/Y\) alone cannot bound those exponents. Within any fixed residue class, varying two exponents on opposite sides changes \(\log(X/Y)\) by \(M(i\log p-j\log q)\). Since distinct primes have irrational log ratio, arbitrarily large positive lifts can put \(X/Y\) in any open interval around 1, where the real radicand is positive. An integer square condition is still needed there.



Run `python3 verify.py`. This exact finite certificate follows from a signed size constraint on the literal bridge, and is distinct from the modular witnesses in #2172. It leaves mixed assignments with max(a,b,c)>2f and the literal C decision open.
