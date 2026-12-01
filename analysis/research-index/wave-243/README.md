# A303656 independent audit, Wave 243

## #2106 — finite whole-window onset

The independent proof check and both exact numerical replays pass at head `47331566e98efb4252ef3dbb841166d9720f6055`. The claims concern absence of an actual integer representation on `X < n <= 2X`, for every real X at or beyond the stated threshold.

| Onset X | Head | Payment at scale 10⁻¹⁸ | Signed component on the same grid | Strict whole-window cap (ppm) |
|---|---|---:|---:|---:|
| 2^(2^100) | #2060 joint 43/127 | 865252873 | 238480660 | 224.202358531333 |
| 2^(2^101) | original #2057 | 542079665 | 169507304 | 224.202369163740 |

The s=100 row already beats the original-head s=101 row. At s=108, #2094 gives a tighter applicable ceiling of 224.202202345969 ppm. At s=178 the separate #2057 ceiling of 224.202168635953 ppm applies. The #2060 whole-window asymptotic ceiling remains 224.201493278458 ppm. Wave 243 does not publish these records.

- **Stepanov.** For each selected difference coset, scale by its representative. Then X and X−1 belong to the same inverse coset, the point sets are disjoint, and neither 0 nor 1 is a root. Clearing the r-th derivative gives a polynomial of degree at most A−1+r after fixing the two coset constants. Summing its coefficient conditions costs at most Dj(A+D). Since U≥1000, V≥100 and jU=V², the coefficient budget is strictly larger. The first nonzero block in powers of (X−1)^n has at most AB≤n terms with distinct exponents below p. Falling-factorial Vandermonde at 1 forbids vanishing to order n. Higher blocks hence cannot cancel it. The degree divided by D gives the stated top-j bound. Weak majorization by increments of the capped power and Cauchy on each unit interval give the constant (4/3)(7/2)^(3/2) on the squared coset counts. Adding the diagonal gives E⁺(G)<9n^(5/2) in the stated range.
- **Whole marked tail.** At P=(9H)^(4/7), low primes and the union of the two low-order sets cost at most 1.87P using #2091. In the complementary range both groups meet the threshold or use the 2/p large-group bound. Cauchy on the common additive frequencies forces p≤P. The full cofactor is bounded before summing over marks. With a=6/5 and b=8/5, differentiation of the majorant (a log(h)/log Z − a + b/log Z)/h and integration against 7h^(4/7) gives the constant b−a+7a/3=16/5. Discarding the lower boundary increases the upper bound. At the gate M=(x/28)^(7/4), the selected primes cost x/4 in log mass. The deep terms 5/W and 5/(4Z) cover powers absent from the LCM factors, including powers of the extra primes. The inherited binary/ternary term 3936/(25Z), prefix factor and smooth/rough and diagonal allowances all remain in the payment.
- **Physical transfer.** The split-Euler gate still allows max(128, log Z). The full-divisor bound uses actual log Z, and the period error uses the exact #2057 coefficients 25/3 and 1475/216. The signed term pays the Cauchy upper bound with the full-window 225 ppm test norm, together with the endpoint allowances. The soft threshold hypothesis at t=75/2^24 is checked separately, so the linear head charge is zero. The lattice log bound is fixed for each onset row. Both weighted endpoints and the real integer denominator are covered by the margins, uniformly for larger real X because C increases and the fixed-Q endpoint errors decrease. The 2 extra score ticks are retained.
- **Independent arithmetic.** The local independent verifier uses Newton integer roots and exact squared comparisons against the two neighboring ticks. It imports neither the original gate nor its source replacements.

## #2105 — raw primitive square-root truncation

Verified on the named fixed unit fiber and short interval with the inherited bounded shared-order average, with the projection conclusion following for any sub-sigma-field of that physical probability space. For moderate d the two valuation-one forbidden sets are disjoint away from MdΔ, and the elementary Selberg floor bound is O((X^(1/40))^10) per d. Summing these errors and the large-d plain progression error is negligible uniformly for logarithmic T. The primitive decomposition preserves the raw Boolean indicator. The CRT determinant is −M(t−s)/gcd(d,e)^2. The one-point family with two distinct inert factors at the main scale validates the need for the large-factor correction. The averaged signed primitive pair asymptotic and any resulting zero-rate improvement remain open.

## #2101 — asymptotic marked tail

The two branches of Shkredov Theorem 8, equation (16), after division by n^4, yield the stated normalized energy bound across the square-root transition. The large-group Gauss bound covers n>p^(2/3). Shared-frequency Cauchy and the two elementary small-order products give marked log mass O(H^(13/23) log(2H)^(41/115)). The full cofactor price and Abel summation yield O(B^(−10/13) log(2B)^(41/65)); the finite signed mixed term remains a separate charge. The implied constant is asymptotic. [Shkredov, Theorem 8](https://arxiv.org/pdf/1311.5726)

## Replays and dependencies

Run `python3 -I -B check.py --full` in this directory. It checks every manifest entry, all Git blob hashes and the four byte-identical transcripts. The proof dependencies are scope edges rather than claims about Git ancestry. Inherited evidence includes #2057 §§3–6, #2081/#2094's soft certificate, #2091's order and prefix constants and #2060's selected head. #367, #356, #693 and #765–774 retain their earlier audited scopes. Literal C/T, the H91 tenth witness and the global zero-rate question remain open.
