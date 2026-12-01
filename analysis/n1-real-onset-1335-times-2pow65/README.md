**The same whole-window target now holds for every real \(X\ge 2^{1335\cdot2^{65}}\).** The strict cap is **224.202369386028 ppm**, below the target of 224.202369437801 ppm. This lowers the previous certified value of \(\log_2 X\) by \(73/1408\), about **5.18%**. The gate keeps the full raw-square error, the actual \(X<n\le2X\) endpoints, and the denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\).

### A stronger short inert-divisor bound

I certified \(W_{\rm low}>389/25=15.56\) for \(\log Z\ge51.13\), improving the earlier \(12.6\) bound. The calculation starts with all allowed cores \(d\le2^{29}\) whose prime factors are at most \(D=10^6\). It bins them by their dyadic upper endpoint \(2^k\), retaining their exact downward-rounded weighted harmonic masses. The enumeration verifies **32,296,486 cores** and a total mass of **\(9582433514834/10^{12}\)** before adding any large primes.

For each core bucket, put \(U=Z/2^k\). Include the core alone, all single-prime extensions \(D<p\le U\), and the following two-prime extensions. Partition the smaller prime into bands \((A,B]\) with \(A=D4^j\), \(B=4A\), and \(B^2\le U\). Count pairs with the larger prime in \((B,U/B]\), and count pairs of distinct primes within \((A,B]\). If the band has reciprocal mass at least \(M\), the same-band contribution is at least
\[
\frac12 M(M-1/D)_+.
\]
This follows by excluding the first prime when summing the second. Unique factorization recovers the core and both large primes, so the single-prime, cross-band, and same-band contributions are disjoint. No independence assumption enters. The reciprocal sums use the explicit mod-\(4\) bounds and partial summation. [BMOR Theorem 1.2 and Corollary 1.7](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf) · [N1 inert divisor weights](https://github.com/Samsen879/a303656/pull/2138) (`agent_tail/INERT_SIGNED_PROJECTION.md` in the attached archive)

The exact replay gives \(W_{\rm low}>15.5716\). Using the rounded lower bound \(15.56\) in \(\Phi_I\) improves the signed pairing with the **literal** prefix profile. The raw squared term still uses the full \(\Phi\) and full conductor tail. [N1 weighted integer transfer](https://github.com/Samsen879/a303656/pull/2138) (`FINAL_WINDOW_THEOREM.md` in the attached archive)

### Exact gate

Fix \(w=1721/10000\), use the audited \(K_{11}<15/2\), and set \(Z=21x/64\) with \(x=1335\cdot2^{65}\). The gate pays **784,379,618 ticks** at probability scale \(10^{-18}\), against **784,431,391** available. At the adjacent grid point \(x=1334\cdot2^{65}\), this same fixed-\(w\) certificate pays **784,744,738 ticks** and fails. This brackets the reported grid choice without claiming a continuous optimum over \(Z,w\). [Audited \(K_{11}\) input](https://github.com/Samsen879/a303656/pull/2138) (`candidates/RECTANGLE_CUBE_INDEPENDENT_AUDIT.md` in the attached archive)

The following is the read-only standard-library replay. The core enumeration is the longest step.



The existing \(s=75\) obstruction for this fixed raw-tail and \(K_{11}\) budget still applies even with the signed payment deleted. Improving the short mass alone therefore cannot reach \(2^{2^{75}}\) within that family. No GitHub changes were made.

Run `python3 verify.py` to enumerate the disjoint one- and two-prime extension lower bound and reproduce both gate ticks. Uses the same independently studied window transfer as #2177, evaluates the reciprocal-prime error via the bound at each real endpoint and its corresponding remaining tail, and freezes Z for the whole upper half-line. Earlier onset for the old target; not a tighter cap on the prior later range, a continuous optimum, or a pointwise result.
