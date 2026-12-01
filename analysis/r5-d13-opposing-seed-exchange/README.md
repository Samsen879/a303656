**The two large rows cannot be combined in three exact families built from the opposing witnesses.** The broadest result fixes only their common numerator factor \(c=\gcd(u_P,u_Q)\). It allows **every** eligible residual numerator divisor from the authentic \(b\), and every denominator divisor of \(a\) through the height-derived bound \(127595110\). None passes both large rows. This test uses the actual transferred numerator cap and places no cap on the available order stock.

The result does not exclude joint rows for numerators outside these families.

### The numerator-side test

Write \(u=cw\), \(r=v/u\), and \(K=B_{612}\). The witness overlap gives
\[
c=17311100994041379933593678112582449914552961480008701511094545420007,
\qquad
\lfloor K/c\rfloor=2341809409978236125576985.
\]
For a fixed denominator \(v\), ordinary height and the actual cap give the exact interval
\[
\left\lceil\frac{Lv}{ac}\right\rceil
\le w\le
\min\!\left(\lfloor K/c\rfloor,\left\lfloor\frac{Hv}{ac}\right\rfloor\right).
\]
The 64 joint base addresses from the original orientation, heads and large rows give \(r\equiv t\bmod M\), where \(M=13\cdot32\cdot PQ\). Thus \(w\equiv v(ct)^{-1}\bmod M\). Since the numerator orders are multiples of 19, \(w\equiv1\bmod19\). The combined modulus is \(19M\).

For every
\[
v\le \left\lceil\frac{ac\,19M}{H-L}\right\rceil-1=127595110,
\]
the height interval contains at most one \(w\) per address. The remaining numerator test is exact divisibility \(cw\mid b\), together with \(\gcd(cw,v)=1\) and the factorization-free order-support test. The denominator sieve found **1,151** eligible divisors of \(a\). The address test left **16,139** pairs, of which **13,822** were reduced. None had eligible numerator support. This eliminates the family before the square-level exclusions.

A literal point in this family confirms that its physical gates are attainable. It uses \(w=1105202519496833\) and \(v=5719049\), and has tag \(U\bmod2^{32}=2626667867\). It passes ordinary height, both heads, the original orientation, the Gaussian identities, all 42 inert checks, and exactly rows \(29,53\).

### Two further exchange obstructions

| Exact family | Coverage and result |
|---|---|
| Keep \(c\) and reassign any differing numerator factor of the two seeds. Allow **arbitrary** native denominators. | 277 numerators meet the cap, and 263 can reach height. Their joint address lists contain 2,263 candidate pairs. None is a reduced divisor exchange. |
| Keep \(c\), allow **arbitrary** residual numerator support in \(b\), and allow every capped denominator dividing \(\operatorname{lcm}(v_P,v_Q)\). Require the literal \(P^2\) reading of the first seed and the literal \(Q^2\) reading of the second. | All 921 denominators are covered. No height-feasible numerator has the required literal readings and head/orientation residues, even before numerator divisibility. |

For the last test, equality of the literal reading at \(p^2\) is equivalent to \(r\equiv\pm r_{\rm seed}\bmod p^2\). Indeed,
\[
26\bigl(U(r)-U(r_0)\bigr)
=(r^2-r_0^2)\left(b^2-\frac{169a^2}{r^2r_0^2}\right),
\]
and the second factor is a unit at the fixed marker. The 16 sign and head addresses, combined with \(w\equiv1\bmod19\), have modulus \(19\cdot13\cdot32\cdot P^2Q^2>\lfloor K/c\rfloor\). This makes the literal graft a short numerator test over the entire denominator exchange family. Its exclusion concerns the two **literal readings**. The other two exclusions cover arbitrary exact \(P^2,Q^2\) row lifts because even their necessary base addresses cannot survive integrality.


### Independent replay and scope

Run `python3 -B verify.py /path/to/stock13.py` with [the pinned source](https://github.com/Samsen879/a303656/blob/aa6ff97cfbcd38d69c8ccca520ca096c3e8cf1ad/analysis/r5-d13-forced-68477-sparse-rows/stock13.py). Replay additionally certifies every listed factor in the two exact factorizations. The general result fixes the actual seed gcd and denominator depth; the other two families retain their explicit seed restrictions. There is no global double-row exclusion.
