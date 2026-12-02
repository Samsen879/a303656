# Wave 181 independent audit

| Draft | Verified scope |
| --- | --- |
| #1854 | Entire 4,928-column Chebyshev family, 767 active split primes through 578692, fixed mask, first incompatible row, exact rank minor, and literal addresses. |
| #1853 | Genuine false/false mass on the actual window at the reduced cutoff. The needed signed endpoint bound at the original cutoff remains open. |

## #1854. Independent active enumeration and full matrix

The original \(W\) satisfies \(25W=(50Z^2+9)^2+44\), and the Pell coordinates satisfy \(U^2-250Z^2=1\). Eliminating \(Z^2\) gives
\[
625W=(U^2+44)^2+1100,\qquad
U^2=-44\pm10\sqrt{-11}\pmod p.
\]
The independent scan starts with this equation for the **unsquared** Pell coordinate \(U\). It uses Cipolla square roots and then \(Z^2=(U^2-1)/250\), so it is separate from the original direct check in \(Z^2\) and the wider check's doubled-step trace method. Each candidate is tested again in the original polynomial and norm equation. For each split prime \(p\equiv1\bmod4\), \(p\ne5\), the \(p-(10/p)\) norm-one group size gives a candidate order. Exact prime-factor stripping and a minimality check give the order of the literal step \(\gamma^S\). Baby-step giant-step then finds the discrete logarithms in the literal coset \(\gamma^E\langle\gamma^S\rangle\). This enumerates the actual addresses rather than using terminal power membership. The scan covers every split prime through and including 578693.

For the matrix, a binary ladder builds all 672 Pell points \(j\mid\gcd(E,S)=600836544\), and the centered Chebyshev recurrence gives both required factors for each permitted \(qj\). The independent matrix uses 616 little-endian bytes per row. It also projects exactly to the published instance of the older 1,456-column matrix through 563357. Verified values follow.

| Quantity | Result |
| --- | --- |
| Wider columns | 4928 |
| Active rows through 578692, excluding the separate row at 5 | 767 |
| Compatible prefix coefficient and augmented rank | 767 / 767 |
| Last compatible active prime | 578581 |
| First incompatible prime, coefficient and augmented rank | 578693, 767 / 768 |
| Fixed mask selected columns | 380 |
| First compatible dependency, row and weight | 578581, 408 |
| First incompatible dependency weight | 378 |
| Selected \(767\times767\) minor determinant over \(\mathbb F_2\) | 1 |
| Original smaller family repair at \(q=11,j=19\) | Rank rises from 748 to 749 at 563357 |

- Matrix, including the first conflict row: `9653e413692dcb0cca4c0f88b4f8344a9385f60d86d516ba4781c172c62169e0`
- Full literal address ledger: `82b5d2231a02d812b4d1e38b4d87a68bb81d5107df562ebacc231ce5345e24ee`
- Independent pivot minor: `584ee80ed8ff27c567a66da73dc62cf8aa87e8bd881025d5dffa140499fed380`

The full unsquared orbit was also walked at the three boundary primes. The older conflict 563357 has period 140839, with addresses \(57014,76583\). At 578581 the period is 289291, with addresses \(942,37978,225236,262272\). The wider first conflict 578693 has period 144673, with addresses
\[
44417\mapsto(434687,216816),\qquad
109817\mapsto(434687,361877).
\]
Combining the older and wider conflict-prime addresses gives exactly \(686083783,2804885268,9420636885,14445932813\bmod20375600647\). The verifier evaluates the original \(W\) at both primes on each reconstructed CRT address. This checks simultaneous divisibility only. The support argument needs individual activity and does not assume that all active primes divide \(W\) on one phase.

**Support implication.** The identity \(U_k^2-U_{k-1}^2=U_{2k}\) follows from the second-kind recurrence or the sine form. For \(q=2k+1\), both factors divide \(Z_{qj}\), hence every frozen \(Z\) if \(qj\mid\gcd(E,S)\). The difference and sum are positive for the actual \(X_j>1\). Successive \(U\)'s have opposite parity, and evaluation at \(X_j=\pm1\bmod5\) gives one signed unit and one signed \(q\), so both factors are odd and coprime to 5. The stripped original columns have the same divisibility and coprimality. For any column \(D\), \(W\equiv5\bmod D\). If \(W=h g^2\) has a two-square representation, its squarefree \(h\) has only split prime factors, with 5 absent because \(W\equiv4\bmod5\). Quadratic reciprocity gives \(\prod_{p\mid h}(D/p)=(D/5)\). Multiplying across the fixed mask is valid even when columns share factors. Since every active row through 578692 has positive mask sign and the sign at 5 is negative, no such \(h\) can be supported entirely at primes \(\le578692\). Therefore **if frozen \(W\) is a sum of two squares, its squarefree kernel contains a split prime \(>578692\)**. The incompatible row at 578693 limits this particular column family, and leaves other generators and the existence of a representation open. This is a support bound conditional on a norm. #1847's distinct unconditional result bounds the total kernel \(h>10^{203}\), without a single prime of that size. [Pinned total-kernel audit input](sources/1847/README.md)

## #1853. Signed physical endpoints at the reduced cutoff

In the complete CRT average the centered prime factors have mean zero and squared norm \(w_\ell\). Their squarefree products are orthogonal. On the two addressed roots \(J_{pq}=1\), the \(p\) and \(q\) factors both equal \(-1\). Grouping the truncated squarefree sum by its component \(a\) coprime to \(pq\) yields coefficients \(1-{\bf1}_{a\le D/p}-{\bf1}_{a\le D/q}+{\bf1}_{a\le D/(pq)}\) for \(a\le D\). For \(p<q\), this is \(-1\) on the signed band and \(+1\) on the disjoint band above \(D/p\). Therefore the CRT inner product \(\mathbb E\Lambda H\) equals \(\mathbb E H^2\), with the literal cross-address factor \(1/(pq)\). Each addressed remainder has an inert divisor and fails true \(\kappa\), including if the inert valuation happens to be even. On the physical marked triples, the multiplicity is at most \(K=\lfloor1/a\rfloor\lfloor1/c\rfloor\) from the two distinct-prime product caps. Cauchy–Schwarz yields the stated signed lower bound without discarding the sign of the mixed endpoint error.

For the actual endpoints, the divisor coefficients of the normalized polynomial at any cutoff \(B\le D\) are at most 1 in absolute value. Indeed, their numerator is \(\prod_{\ell\mid v}(1+w_\ell)G_v(B/v)\), and the expanded product restricts distinct terms of \(G(B)\). The band's difference has coefficients bounded by 2. Each CRT address on the progression contributes the difference of the two literal floors, with error less than 1 from its proportional mass. There is one imposed root at each of \(p,q\) and at most \(2^{\omega(u)+\omega(v)}\) extra roots from the two divisors, also when a divisor contains an imposed prime. The support products \(D^2/q\) for the mixed test and \(D^2/q^2\) for the norm yield the two quoted errors \(O(D^2 X^b L^2)\), \(O(D^2 X^{b-c}L^2)\). Summing the first over the opposite mark uses its bounded harmonic mass. The result uses \(X^b\), independently of the larger endpoint \(X^e\).

The uniform logarithmic denominator can also be obtained directly from the audited moving-shift Laplace argument of #1827. Positive coefficients and truncation of that normalized measure give \(G(U)=A_{h,M}(\log U+o(L))\) uniformly at the fixed-power arguments. Excluding the two marked primes contributes at most an \(O(w_p+w_q)\) relative term by positive multiplicative convolution, negligible uniformly. Thus the band difference has leading logarithm \(\log p\). Inert prime harmonic sums give \((b-a)\log(e/c)/4\); removing primes dividing \(h\) is negligible since only a bounded number of them can be in fixed positive exponent bands. The old constant \(A_{h,M}^{-1}=\pi\mathcal C_{h,M}/4\) fixes the normalization. With \(2d+b<1\), both errors are negligible relative to the main physical scale. For the original cutoff, only the norm error is negligible under these bounds. A one-sided estimate for the mixed signed endpoint discrepancy remains the needed input. No bound at that original cutoff or improvement to the true zero rate follows. [Pinned moving-shift denominator and normalization](sources/1827/README.md)

Independent centered-basis evaluation starts directly on the cross-root CRT progression and reproduces both physical rows. The example coefficient with \(d=.49\) is rigorously \(>2.8\cdot10^{-6}\) by the rational logarithm enclosure. Its reduced initial sieve coefficient \(\pi/(4d)\) is larger than \(\pi/2\), so the example remains a reduced-cutoff result.

## Reproduction

Run `python3 -I -B check.py --full`. It validates seven pinned blobs, six Git comparisons, and all five regenerated receipts, including the complete independent wide matrix and the frozen wide replay. #1839, #1830 and #1826 remain backlog. Historical priority scopes, #1529/#1629, literal C/T UNKNOWN, and H91 9/47/e73 are preserved. The true global zero rate remains unresolved.
