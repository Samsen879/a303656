# CM binomial inert-prime support and the cofactor tail

A complementary arithmetic tool after #906. The valuation equalities do not require factoring the whole integer; applying a tail correction at a specified prime does require its full prime power. The replay uses only small controls and verifies the literal cofactor identity, not its exact huge-index coefficients. Run `python3 -I -S -B verify.py`.

**Rank-seven \(C\) remains UNKNOWN.** A CM elliptic coefficient gives a guaranteed hit at every Gaussian-inert prime dividing \(C\), independently of the ternary witnesses. I proved why saturating those hits cannot produce the needed \(3\bmod4\) block. A two-scale version recovers **exact odd-inert parity** after a local tail correction, but that correction needs the prime and its full power.

### A CM coefficient that detects every inert prime

For the curve \(y^2=x^3+x\), the coefficient of \(x^{n-1}\) in \((x^3+x)^{(n-1)/2}\), for \(n\equiv1\bmod4\), is
\[
F(n)=\binom{(n-1)/2}{(n-1)/4}.
\]
Extend the definition to all odd \(n\) by \(F(n)=\lfloor n/2\rfloor!/\lfloor n/4\rfloor!^2\). If \(n=p^a q\), where \(p\nmid q\), the factorial valuation formula gives
\[
v_p(F(n))-v_p(F(q))
=\sum_{j=1}^{a}\mathbf 1_{\,n/p^j\equiv3\pmod4}.
\]
The terms beyond \(a\) are exactly the valuation of \(F(q)\). For \(n\equiv1\bmod4\), the displayed sum is \(\lceil a/2\rceil\) at an inert prime and zero at a split prime.

Consequently, for **every** \(r\ge1\), the saturated gcd of \(C\) with \(F(C^r)\) contains all inert prime powers of \(C\). For \(r\ge2\), those full powers are already present before saturation. Any Boolean combination of these saturated gcd blocks keeps all inert primes in the same block or excludes them all. Since \(C\equiv1\bmod4\), every such block is \(1\bmod4\). The guaranteed hits therefore cannot isolate an odd-inert block.

Nearby coefficients do not fix this. For \(k=(C^r-1)/4\) and \(|i|,|j|\le H\), the factorial ratio
\[
\binom{2k+i}{k+j}\big/\binom{2k}{k}
\]
is a unit at any divisor prime \(p>8H+1\). Its factors reduce, after clearing 2 or 4, to nonzero integers of absolute value at most \(8H+1\). On literal \(C\) this covers the entire \(H=1\) band, since \(\gcd(C,2\cdot3\cdot5\cdot7)=1\).

### Exact parity after correcting the tail

Define \(R_p(n)=v_p(F(n))-v_p(F(3n))\). As \(3\nmid C\), the same floor calculation gives, with \(p^a\parallel C\) and \(q=C/p^a\),
\[
\boxed{R_p(C)-R_p(q)=
\begin{cases}
a\bmod2,&p\equiv3\bmod4,\\
-a,&p\equiv1\bmod4.
\end{cases}}
\]
At an inert prime, multiplication by 3 switches the forced contributions from odd to even positions. At a split prime, it switches them from no positions to every position. The corrected value is positive exactly at an odd-valuation inert prime. It is computable by integer division without constructing any factorial **once \(p^a\) is supplied**. The correction also vanishes if \(p>3q/2\).

Both errors from dropping the correction occur on small exact controls:

| Integer \(n\) | Prime \(p\) | Raw \(R_p(n)\) | Tail \(R_p(n/p)\) | Corrected |
|---:|---:|---:|---:|---:|
| \(9385=13^2+96^2\) | \(5\) | \(2\) | \(3\) | \(-1\), split |
| \(273\) | \(7\) | \(0\) | \(-1\) | \(1\), inert with \(v_7(n)=1\) |

Thus the raw ratio both reports a positive value on a two-square norm and misses an actual odd inert valuation. No tail correction for an unidentified factor of literal \(C\) was inferred.

