# A303656 independent audit · Wave 208

| PR | Verified result | Scope |
|---|---|---|
| [#1995](https://github.com/Samsen879/a303656/pull/1995) | Two fresh C++ bucket rebuilds reproduce 107 distinct exact four-row targets. The lift-failure control loses row 73 at \(73^2\). | Maximum four in the two fixed-plus-divisor, 48-factor families, retaining the specified anchor pair. |
| [#1992](https://github.com/Samsen879/a303656/pull/1992) | Same-kernel spacing past \(3n\), including the cubic tie and endpoint. | Positive exponents of the original H91 Pell sequence. |
| [#1998](https://github.com/Samsen879/a303656/pull/1998) | Same-kernel spacing past \(4n\), including the residual intervals \((8,9)\) and \((-9,-8)\). | Positive exponents of the same sequence; on the frozen orbit \(t'>4t+3E/S\). |
| [#1994](https://github.com/Samsen879/a303656/pull/1994) | Positive scalar norm and full sextic word are separated by literal local controls. | The squarefree mixed \(3+1^4\) residual partition with a local ordinate at 7. |
| [#1997](https://github.com/Samsen879/a303656/pull/1997) | Automatic even valuation at the simple branch and an exact three-character criterion. All four pairs of the two \(G\) signs occur in the supplied mixed controls. | Squarefree septic reduction coprime to \(q\), with an actual local ordinate at 7. |

## #1995 · Both searches rebuilt

Each search compiled the pinned C++ source in a fresh local temporary directory. Each run’s stdout matched its pinned receipt byte for byte. Stderr was captured separately. The raw search wall times were 34.835 seconds for 5301533 and 167.003 seconds for 956353.

| Retained pair | Projected addresses | At least four prime-level rows | At least four physical rows retaining the pair | Final exact targets |
|---|---:|---:|---:|---:|
| 53, 5301533 | 5,897 | 54 | 43 | 7 |
| 29, 956353 | 118,098 | 614 | 477 | 100 |

The two sides enumerate 16,777,216 and 25,165,824 assignments for each search. The anchor quadratic follows by substituting \(a^2=K^2w\), multiplying the prime-level equation by the unit \(w\), and using \(U=\pm1\bmod p\). The dyadic restriction uses \(v_2(s)=3\), hence \(s^2\equiv64\bmod128\). The mod-3 head follows from the checked divisibilities. The two root intervals for upper height are equivalent to the integer divisor window in the code. Its logarithmic projection is outward by the positive atanh remainder, and the bucket lower-bound search subtracts the total right-half interval width before pruning. The remaining prime and prime-square filters use both complementary products, so a 73 factor on either side creates no inverse in the 73 read. Thus the maximum follows in the specified anchor-retaining families from the complete reconstructed cut counts. The prior \(D=13\) five-row target is in a separate chart.

The independent mixed-radix decoder reconstructs every accepted address and every printed lift-failure address. For each, it checks full integer divisibility, the original height and both heads, both Gaussian norm coordinates, all 49 physical reads and all 42 inert checks. The 107 accepted integers and their printed tags are distinct. Their profile counts are \(6,1,81,9,10\) in the pinned report order. The receipt contains the SHA-256 of the sorted hexadecimal full \(U\) values, not merely the tags.

At address \((6000998,12846925)\) in the 5301533 family, the true \(U\) has tag 1774105371 and \(U\equiv1678\bmod73^2\). The residue \(1678^2-3^{15708}\) vanishes modulo \(73^2\); row 73 therefore fails its exact valuation-one test. The complete profile is \(29,53,5301533\).

## #1992 / #1998 · Analytic enclosures

With \(Q(u)=1+178u+u^2\), the original quantities are \(A=Q(u)/(4u)\) and \(B=Q(uh)/(4uh)\). Rationalizing gives \(B\sqrt U-A\sqrt V=550s(B/A-A/B)\), while \(250Z_{2\ell}^2=(h^{-1}-h)^2/4\). Substitution gives the claimed \(F\). The independent series derives \(f=F(u,0)\) from \(1-4/(Q+\sqrt{Q^2+17600u^2})^2\), differentiates to \(g=-356u(1-f)\), and separately computes the \(h=u^2\) endpoint coefficients. The exact complex-disc bounds follow from the triangle bounds on \(Q,a\) and the lower bound \(\operatorname{Re}\sqrt{1+a}\ge\sqrt{1-|a|}\) for the principal root. Cauchy's coefficient bound on radius \(10^{-3}\) gives the geometric tails. The bivariate remainder after subtracting \(f+hg\) starts at \(u^2h^2\) except for \(-356uh^4+356uh^5\), and \(h\le u^2\) controls the exceptions.

For #1992, the first interior residual has form \(M q^{-(2n-\ell)}-D q^{-(2\ell-3n)}\) with error below one percent of the \(M\)-term. The two exponents and \(D>2M\) give the stated signs, including the negative tie \(3\ell=5n\). At \(\ell=2n\), the exact univariate expansion gives the positive coefficient 55296092596800000 after restoring the trace conjugates. For \(n\ge2\) the residual is strictly between zero and one; the \(n=1\) norm product is directly nonsquare.

For #1998, below \(\ell=5n/2\), put \(a=5n-2\ell\), \(b=\ell-2n\). The pure tail is bounded by \(5\cdot10^{18}u q^{-a}\); the mixed tail, traces and bidisk error are bounded by \(7\cdot10^{12}q^{-b-1}\). Above the midpoint, \(d=3n-\ell\) and \(e=2\ell-5n\) give pure, mixed and remaining trace bounds \(5\cdot10^{18}q^{-2d}\), \(5\cdot10^{12}q^{-n-d}\), \(4\cdot10^9q^{-e-1}\). These, with the bidisk error, fit the stated one-percent envelopes. The integer signs at midpoint and final endpoint follow from their one-variable leading coefficients and smaller remainders. For \(a=1\) or \(e=1\), the exact adjacent-integer enclosure for \(q\) puts \(\sigma f_5/q\) in \((8.8,8.9)\); the combined secondary term and error are strictly below \(0.1\). The resulting intervals are \((8,9)\) and \((-9,-8)\). For larger quintic exponent magnitudes the residual magnitude is below one. Independent square-root floors confirm 68 finite intervals across four gaps and both \(n=1\) nonsquare products. The protected 9/47/e73 input is byte-identical in both PRs and was fully replayed.

## #1994 / #1997 · Local word classification

For #1994, the four distinct linear residues must be \(1,2,3,4\) under the actual ordinate condition. The quadratic factor \(q=X^2+2X+2\) provides the nontrivial unit character over \(\mathbb F_{49}\); the four linear factors contribute positive total sign. The other sextic components have a rational root at depth 8 and a totally ramified cubic at depth \(8/3\). Adjoining \(i\) makes their original units squares, so their remaining tests are valuation parities. At the rational tie \(n=8\), the ordinate forces the distance to the branch root even, because \(G\) has valuation 2 and the three cubic roots of \(J\) contribute total valuation 8. This proves the equivalence, including the negative-sign cubic veto.

For #1997, at depth one the normalized ordinate at the simple branch is the nonsquare \(-25\bmod7\); at depths 3 through 7 it has unit \(3\) times a square. Beyond depth 8 the valuation is \(n+18\), hence \(n\) must be even. The possible exceptional depths 2 and 8 are even. This absorbs the parity condition before applying the component tests. At the \(G\)-root tie of depth 2, the ordinate enforces the distance parity since \(J\) has valuation 8. At an odd-degree component away from \(t\), the unit part becomes square upon adjoining \(i\) and a simple collision has even valuation from the ordinate. The even \(G\)-factors have degrees 2 and 20, and the latter cannot divide a septic. For a collision with \(g_2\), regularizing the difference of the branch root and support root by the ordinate introduces \(H'(\beta)^{-1}\), while evaluating the rest of the support factor contributes the derivative of the lifted branch factor. The derivatives cancel to give exactly the table's quotient. Both sets of controls were recomputed by polynomial resultants instead of quotient-ring Euler powers. The controls verify all four \(G\) sign combinations with a positive sextic sign. Original \(T\) and \(C\) remain open.

## Replay and scope

    python3 -I -B check.py
    python3 -I -B check.py --fixtures
    python3 -I -B check.py --full

The default command verifies every sealed receipt, both byte-identical upstream search outputs and all input pins. The fixtures option reruns the seven non-search receipts. The full option additionally rebuilds and reruns both searches sequentially. The sealed search receipts already come from the two fresh complete rebuilds above. The toolchain was Python 3.12.14, SymPy 1.14.0 and g++ Debian 14.2.0-19. Factoring fixtures require SymPy and the full search requires C++17. Raw streams are preserved. No dictionary or stream normalization is needed for this toolchain.

Historical #367, #356, #693 and #765–774 scopes and #1529/#1629 records carry forward. H91 remains at its protected 9/47/e73 count, and the #1966 gap-tail and endpoint estimates remain pending.
