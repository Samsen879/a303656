# Exclude simultaneous six-outer-root septics at 31 and 47

**A septic realizing the designated word cannot have six nonintegral roots at both \(31\) and \(47\).** An integral linear part at \(31\) forces the sextic sign \(-1\), while an integral linear part at \(47\) forces \(+1\). Both local branches are realizable on their own. The obstruction comes from requiring a single sign in the irreducible sextic field.

At \(31\), the exact cubic census gives **18 reductions with positive sign and 41 with negative sign**. Both signs also occur with quintic integral parts. **The original \(T\) and \(C\) remain UNKNOWN.**

### Exact signed test and cubic classification

Let \(\sigma=+1\) mean that \(S(\beta)/S(t)\) is square in the sextic field, and \(\sigma=-1\) that it is negative square. The split-prime word forces one of these two possibilities. They are distinct since the literal sextic has a rational \(31\)-adic completion. The \(G\)-field sign remains negative, as forced by the global ordinate norm.

At \(p=31,47\), the literal \(H\) has squarefree reduction of degree 34. Remove the negative slopes and call the monic integral part \(B\). An outer component must have even residue degree for its ordinate, and it contributes only principal units to the branch ratios. For each simple residual branch factor \(b\), with \(m_b=v_b(\bar B)\), the corrected numerator sign is
\[
c_b=\chi_b\!\left((-1)^{m_b}
  \frac{\bar B/b^{m_b}}{(\bar H/b)^{m_b}}\right).
\]
The ordinate and the norm-derivative cancellation give even valuation at that branch, including at repeated support factors. The ratio sign is \(c_b c_{X-\bar t}^{\deg b}\). Require \((-1)^{\deg b}\) on \(G\) and \(\sigma^{\deg b}\) on \(J(X-t)\).

The enumeration is exact for **existence of a local lift**. A residual factor where \(H\) is a nonsquare unit requires even multiplicity. Each pair of copies can be lifted in the unramified quadratic extension of that residue field. Square-unit factors lift directly, and at a zero of \(H\) a simple branch lifts with an ordinate by solving \(H(X)=p^2u^2\) locally. Distinct choices give separable supports. The corrected words then hold at every such ordinate lift.

| Cubic reduction type at \(31\) | Ordinate-admissible reductions | \(\sigma=+1\) | \(\sigma=-1\) |
|---|---:|---:|---:|
| Irreducible cubic | 5,004 | 10 | 3 |
| Irreducible quadratic and linear | 3,568 | 8 | 6 |
| Three distinct linears | 560 | 0 | 1 |
| Double linear and a different linear | 480 | 0 | 30 |
| Triple linear | 16 | 0 | 1 |
| **Total** | **9,628** | **18** | **41** |

For quintics, both signs are attainable. Take a passing cubic of either sign and add two distinct integral roots reducing to \(4\bmod31\), where \(H(4)\) is a square unit. The repeated residue contributes the square of its word, so the sign is preserved. This proves the possible signs for quintics without a census of quintic reductions.

### Independent sign at \(47\)

The complete linear calculation gives:

| Prime | Only passing linear residue | Sextic ratio signs |
|---:|---:|---|
| \(31\) | \(20\) | \((-,-,+,+)\) in degrees \(1,1,2,2\) |
| \(47\) | \(37\) | \((+,+)\) in degrees \(1,5\) |

Thus six outer roots at \(31\) force depth \(8\) in the integral-quintic branch at \(7\), and six outer roots at \(47\) force depth \(2\) there. The two outer-degree-six conditions are incompatible even without imposing a condition at \(7\).

The replay constructs two irreducible rational septics with the same exact coefficient denominator \(31^{12}47^{12}\). Both pass the local ordinates and signed words at their respective primes. The first has six outer roots at both primes and fails the common-sign condition. The second has four outer roots at \(31\), six at \(47\), and consistent positive sign.


### Replay

Run `python3 -B replay.py` with SymPy and the included pinned input. Exact local signed census forces opposite common sextic signs for linear integral parts at 31 and 47. The 31 cubic census gives 18 positive and 41 negative reductions; exact rational same-denominator controls reproduce the local-versus-global sign mismatch. No global T or C resolution.
