**At the original \(P^2,Q^2\) precision, the full ordinary-height search on the native prime support through \(65536\) excludes either large row.** This uses the same middle Aurifeuillean source pair, fixed \(d\), and fixed valuations at \(2,3,13,73,P,Q\), where \(P=956353\) and \(Q=5301533\). I allowed every available exponent on the other 46 native primes through \(65536\), with no bound on the number of transferred factors or on the reduced denominator beyond the original height constraint.

The certificate covers \(105{,}553{,}116{,}266{,}496\) divisor allocations. Of these, \(12{,}288{,}625\) have ordinary height, \(255{,}346\) also have the original orientation and both heads, and \(111{,}283\) pass all 42 inert conditions. Their exact row counts are:

| Exact rows | 0 | 1 | 2 | 3 | 4 | 5–7 |
|---|---:|---:|---:|---:|---:|---:|
| Integer points passing all inert conditions | 75276 | 32890 | 3042 | 74 | 1 | 0 |

The unique four-row point has tag \(U\bmod2^{32}=2954420571\) and exact rows \(73,1181,29,53\). Its reduced correction denominator is **\(355962773869465\)**, well beyond the earlier denominator cutoff. A separate literal control of ordinary height, tag `4172498363`, has integral Gaussian coordinates, the original orientation, exact row \(P\), and all 42 inert passes. Its head residues are \(59,2\), so the dyadic head excludes it.

### Exact divisor sieve

Let \(C_b\) and \(C_a\) be the largest divisors of the source \(b\) and \(a\) supported by the selected primes. Every allocation on this support has the unique form
\[
a'=\frac{aC_b}{D},\qquad b'=\frac{b}{C_b}D,\qquad D\mid C_aC_b .
\]
This follows prime by prime. If the source valuations are \(a_\ell,b_\ell\), the exponent of \(\ell\) in \(D\) ranges from \(0\) to \(a_\ell+b_\ell\). It specifies the two corrected valuations uniquely. In particular, this handles cancellation between the two arms and enforces integrality before any residue test.

Ordinary height is the single integer interval
\[
3773149429796914762913
\ \le D\le\
9958607932471301618447 .
\]
Splitting the prime powers into two lists and capping each list at the upper endpoint leaves \(341718\) and \(211148\) entries. For each left entry \(x\), bisection gives the exact interval of right entries \(y\) with \(xy\) in the height window. A residue requirement \(D\equiv z\bmod m\) then reads the bucket \(y\equiv zx^{-1}\bmod m\).

This gives 52 height-feasible \(P\)-base hits and 13 \(Q\)-base hits. Their intersection is empty even before applying the orientation and heads. The orientation leaves four and one, respectively, and the dyadic head removes all five. The remaining exact row and inert audit uses the original expression for \(26U\). At a prime dividing \(D\), it cancels the exact prime power from \(aC_b/D\) before modular inversion. This matters for the inert tests at 7 and 19.

Thus a genuine correction attaining either large row in these fixed marker placements must use a prime outside the selected support. The sieve also verifies that the next eligible native prime is \(68477\). Corrections using that prime or larger ones remain open.


### Independent replay and scope

Replay both files together with `python3 -B verify.py anchor.py`; `anchor.py` is the exact retained predecessor prefix. Independently executed in a fresh process. The 42 inert conditions are six primes by seven marked exponents. The seed and marker placements are fixed; scope does not extend to unrestricted D=13.
