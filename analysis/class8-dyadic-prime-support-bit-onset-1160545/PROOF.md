# Dyadic prime-support pricing for the class-8 onset

Use the frozen score, original labels \((c,d)\) of shifts \(3^c+5^d\),
and the two physical cuts \((0,\lfloor X\rfloor]\) and
\((\lfloor X\rfloor,\lfloor2X\rfloor]\) of the
[pinned bit-onset proof](sources/BIT_ONSET21_PROOF.md).
Each cut has its own upper endpoint \(U\), integer width \(W\), and
\(B=\lfloor\log_2 U\rfloor\). The new reciprocal-divisor split applies
to \(2^{20}\le B<2^{21}\). Larger \(B\) use the carried certificate.
The prefix energy, phase weights, label counts, original tags and
physical comparator are the same as in the pinned endpoint ledger.

## 1. A reusable prime-support bit budget

Let \(0<h<2^M\) be an integer and let \(j(p)=\lfloor\log_2 p\rfloor\).
For distinct primes dividing \(h\),
\[
 \sum_{\substack{p\mid h\\p\ge7}} j(p)
 \le \left\lfloor\log_2 h\right\rfloor \le M-1,
\]
because \(2^{\sum j(p)}\) is no greater than the product of those
distinct primes. This only uses the product constraint on their
support. Multiplicities may be arbitrarily high.

Suppose the bin \(j=2,\dots,J-1\) contains at most \(c_j\) primes
\(p\ge7\) in \([2^j,2^{j+1})\). Let \(0<\rho<1\) be such that the
score of each prime in the bin is at most \(\rho^j\), and give it a
cost of \(j\) bits. All bins at or above \(J\) may be replaced by one
unlimited bin with cost \(J\) and value \(\rho^J\). This enlarges the
feasible upper bound since \(j\ge J\) and \(\rho^j\le\rho^J\).
Relax the per-bin counts to nonnegative reals. The maximum score in
this relaxation is found by filling bins in increasing order \(j\),
since their values per bit \(\rho^j/j\) strictly decrease. One proof
moves cost from any later populated bin to any earlier unsaturated bin.
It also follows from the bit-price inequality, valid for any
\(\lambda\ge\rho^J/J\),
\[
 \sum_{p\mid h,\;p\ge7}\rho^{j(p)}
 \le (M-1)\lambda
       +\sum_{j=2}^{J-1} c_j(\rho^j-j\lambda)_+ .
\]
Indeed subtract \(j(p)\lambda\) from each score, charge the
common bit allowance once, and sum only positive residuals.
The price matching the fractional pivot bin gives equality in the
relaxation. This formulation works for smaller bit budgets, partial
bins, and other decreasing bin score densities.

For block \(q=20\), take \(M=2^{21}\) since
\(h\le U<2^{B+1}\le 2^{2^{21}}\).
The exact integers \(c_j\) for \(2\le j<20\) are computed by an
elementary sieve on integers below \(2^{20}\), and have total bit
volume \(1{,}465{,}580\). Thus all bounded bins fit in the relaxed
budget. Take \(J=20\) and \(\lambda=\rho^{20}/20\).
The upper value is
\[
 S=\sum_{j=2}^{19}c_j\rho^j+
       \frac{2^{21}-1-1{,}465{,}580}{20}\rho^{20}.
\]
In particular the large-prime part uses only the bit budget remaining
after the bounded bins in the relaxation. Skipping any earlier
bounded bin frees bits but cannot enlarge this optimum.
The verifier independently trial-divides the small bins and checks
the complete bin count vector. This is a prime sieve independent
of \(X\) and the native gaps. It needs no exponent-label panel.

## 2. A shorter Rankin split at \(q=20\)

Use Rankin exponent \(\alpha=1/5\). With
\(\rho=23/40\), the integer check \((2\rho)^5>2\) gives
\(p^{-4/5}<\rho^{j(p)}\). For \(p\ge7\), set \(x=p^{-4/5}<1/4\).
Since the terms of order two and above in \(-\ln(1-x)\) are
bounded by \(x^2/[2(1-x)]\) and \(\ln2>2/3\),
\[
 -\log_2(1-x)
 \le \frac{x}{\ln2}\left(1+\frac{x}{2(1-x)}\right)
 <\frac74 x .
\]
The head primes 2, 3 and 5 use respective upper reciprocals
\(5/2,20/11,10/7\). Their product is less than \(2^3\);
the individual inequalities follow by taking fifth powers
in \(2^{-4/5}<3/5\), \(3^{-4/5}<9/20\) and \(5^{-4/5}<3/10\).
Head bit usage can safely be dropped from the bit constraint.
By exact rational calculation \(3+(7/4)S<24\).
Therefore Rankin gives, at \(T=2^{255}\),
\[
 \sum_{\substack{r\mid h\\r>T}}\frac1r
 \le T^{-1/5}\prod_{p\mid h}(1-p^{-4/5})^{-1}
 \le 2^{24-255/5}=2^{-27}.
\]
Rankin's inequality here is the positive inequality
\(r^{-1}\le T^{-1/5}r^{-4/5}\) for \(r>T\), followed by the
geometric prime-power sums.

The carried cutoff was \(2^{560}\) with far bound \(2^{-28}\).
Use the new exponent 255 in the typed near sum \(4096<r\le T\)
and the new far bound in the disjoint range \(r>T\).
For each fixed signed score, the far allowance grows by
\((3/4)\max|S_{xy}|\,(2^{-27}-2^{-28})\).
The near saving is exactly the difference of the two directed
allowances. The typed harmonic discrepancy intercept cancels
in this difference. Its remaining coefficients are nonnegative
multiples of \(B^{-1}\) and \(B^{-2}\); thus its minimum across
the block is at \(B=2^{21}-1\). The exact replay checks that this
minimum exceeds the extra far cost for all three original scores.
The phasewise order allowance is the same because its original
summation still dominates the restricted near interval.

## 3. Literal cuts and adjacent threshold

The retained-mass prefix and every other estimate in the pinned
integer endpoint proof remain in use. The exact pair multiplier at
\(t=\max(s,s')\) is the integer length
\((U-t+1)_+-(L-t+1)_+\) divided by \(W\) on unequal shifts.
Repeated equal shifts retain their separate physical term, including
both original tags 28 and 52 for numeric shift 28. The transient
records keep the actual marks, including shift 6 with original tag 86.
We use the original three-score finite comparator
\[
 D_{\rm lo}>
 Z_{\rm hi}\max\bigl(0,1-(m_v^-/m_0^+)^2\bigr)
\]
and the original literal within-class denominator bound.
No weighting or availability convention changes with the cutoff.

The new split is fixed throughout \(q=20\). Thus the monotone
endpoint proof applies directly in this block, with nonnegative
inverse-bit-length coefficients and fixed far allowance.
The replay finds adjacent failing and passing integers and checks
the positive finite comparison at the passing one. The latter
remains positive throughout the block by the same monotonicity.
For \(q=21\) the exact carried certificate is replayed at its
block floor. The stronger pinned \(q\ge22\) bounds bridge the
remaining real half-line. Each physical cut uses its own \(B\).
Immediately below \(X=2^{B_*}\) the initial cut has \(B=B_*-1\).
Its negative ledger margin shows where this fixed envelope stops
certifying the two-cut half-line.

The small bin checks exercise exact half-open endpoints, partially
filled bins, and a nonzero last-bin charge. The native negative control
uses \((1,2),(1,24)\) with both actual marks 28 and positive class-8
kernel. Their gap has prime \(12207031>2^{20}\), so truncating the
support at the sieve cutoff would omit a positive reciprocal term.
The replay also checks both physical floor jumps, availability at
one integer endpoint, separately marked equal shifts, and the
nonnegative-prefix controls on the literal windows \((0,180]\) and
\((180,361]\).

## 4. Directed replay results

The bit-priced upper logarithm lies in
\([23.486151259094868029,23.486151259094868030]\).
After including the extra far cost, the new split saves at least
\(4.51385118357\cdot10^{-7}\) in weighted second-moment allowance
throughout \(q=20\).

| \(B\) | Directed room at 86.8% | Within-class support certificate |
|---:|---:|---:|
| 1048576 | \([-4.70455128122,-4.70455128121]\,10^{-7}\) | \([0.867819905000021105,0.867819905000021106]\) |
| 1160544 | \([-7.57678,-7.57677]\,10^{-13}\) | \([0.867999999709894263,0.867999999709894264]\) |
| 1160545 | \([2.884207,2.884208]\,10^{-12}\) | \([0.868000001104328354,0.868000001104328355]\) |

At \(B=1160545\) the old split has a deficit exceeding
\(8.20860926033\cdot10^{-7}\). The new finite weighted comparison
has positive directed margin at least \(0.000010903226869152\).
The old and new tail charges at this integer are as follows,
rounded upwards.

| Allowance | Old split | New split |
|---|---:|---:|
| Weighted typed near harmonic | \(1.486578053489\cdot10^{-6}\) | \(6.59332945003\cdot10^{-7}\) |
| Weighted far reciprocal | \(6.381298246\cdot10^{-9}\) | \(1.2762596491\cdot10^{-8}\) |

The weighted prefix remains bounded by
\(1.759157166238\cdot10^{-6}\), of which raw rectangle excess
uses \(1.741780485179\cdot10^{-6}\).
The smaller tail leaves the prefix as the largest allowance.
The new split alone still leaves a \(4.70455128121\cdot10^{-7}\)
deficit at the very start of \(q=20\).

The replay also recovers the old adjacent bit threshold
\(1{,}402{,}085/1{,}402{,}086\) and the carried \(q=21\) bridge.
Combining the blocks proves strictly over **86.8% witness support
within \(8\bmod60\)** on both original integer cuts for every real
\[
 X\ge 2^{1160545}.
\]
Their actual finite weighted quotients strictly exceed their
unweighted quotients throughout this range. This is the first start
certified by the stated fixed split and ledger. The adjacent failure
is an envelope bound, with no claim about the actual support below it.

