**The accepted \(D=13\) target is the only target on its slope that keeps the five physical rows and uses only the known outgoing primes.** Every nonidentity ordinary-height exchange retaining those rows needs an incoming prime and an outgoing prime, each greater than **3,104,876**.

I also verified three distinct \(D=13\) companion slopes at ordinary height. Each has both exact integer norm coordinates, the original two heads, and all six inert tests. Their physical row sets are different.

| \(U\bmod 2^{32}\) | Physical Fano rows |
|---:|---|
| 1411479835 | 73, 29, 53 |
| 2492174555 | 73, 1181, 29 |
| 518975259 | 1181, 29, 53 |

The accepted five-row target remains \(U\equiv174009051\bmod2^{32}\). The companions use different slopes. Fixed \(\Xi\) is outside both results, and no sixth row was verified.

### The height-derived support obstruction

Orient the accepted trace pair \(XY=M\) with \(X\equiv1\pmod3\). An exchange \(a/b\) in lowest terms must satisfy \(a\mid Y,\ b\mid X,\ 3\nmid ab\). Put \(V=\lfloor\sqrt{2B^2+25}\rfloor\) and \(L,H=V\mp\lfloor\sqrt{V^2-M}\rfloor\). Ordinary height requires \(L\le Xa/b\le H\).

Put \(P=5\cdot13\cdot41\cdot8017\cdot92737=1981354289785\). The largest possible numerator for \(b\mid P\) is \(\lfloor PH/X\rfloor=9640257718011\). Its integer square root is \(R=3104876\). This is the bound relevant to whether that numerator can have two prime factors, counted with multiplicity.

The exact gcd certificate gives
\[
\gcd(Y/3^{43318},R!)=1,\qquad
\text{the full prime-power part of \(X\) supported at primes \(\le R\)}=P.
\]
For the second read, start with the gcd of \(X\) and the primorial and repeatedly square and take the gcd with \(X\). Each selected valuation doubles up to its actual depth. In particular, a nontrivial numerator is prime if \(b\mid P\). More generally, \(a>1\) forces \(b\ge638143\), and a composite \(a\) forces \(b\ge1981355002379>P\). These follow by substituting \(a\ge R+1\) and \(a\ge(R+1)^2\) into the upper height inequality. An exchange with just one outgoing prime at or below \(R\) fails even before the Fano tests, since its full available depth is one and the largest such prime is 92737.

For the five-row uniqueness check, each accepted row gives four roots for \(r=a/b\bmod p\) from \(Xr+Y/r=\pm2\). Combine those roots with the original heads. For each \(b\mid P,\ b>1\), the exact numerator interval is below the joint modulus, so each address gives at most one numerator, \(a=br\bmod N\). This checks the entire known-support family without a rational-reconstruction bound. There are **228** primitive base candidates and **172** pass all five physical prime-square tests. Every one of the 228 numerators is coprime to \(Y\). Adding either missing row leaves **zero** candidates already at base depth. The height inequalities also exclude \(b=1<a\) and \(a=1<b\), so the identity is the sole known-support survivor.

### Exact replay

Save as `replay.py` and run with Python 3.10 or later. With no argument the support certificate uses an ordinary factorial and is slower. The optional GMP helper below reproduces the faster run. The three companion addresses decode directly into actual divisors, so replay does not repeat the discovery search.

Root exact controls and companion replay passed; independent audit pending.
