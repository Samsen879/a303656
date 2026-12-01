# A303656 independent audit · Wave 211

| PR | Audit result | Scope |
|---|---|---|
| [#2014](https://github.com/Samsen879/a303656/pull/2014) | All 125 bands and all low-slice decisions passed the independent audit. | \(4n<\ell\le129n\) for \(n\ge256\). With the previous bands this gives factor 130 on the entire frozen orbit. |
| [#2012](https://github.com/Samsen879/a303656/pull/2012) | All three full search modes rebuilt from pinned C++ and Python and matched their receipts. | Four fixed minus divisors or two fixed plus divisors, with the specified factor menus. |
| [#2015](https://github.com/Samsen879/a303656/pull/2015) | Exact independent exhaustion recovers all 70 signed quintic reductions and verifies the depth controls. | Local integral-quintic part at 7. |
| [#2013](https://github.com/Samsen879/a303656/pull/2013) | Weighted multiplicity and truncation bounds pass. The unmarked conclusion needs a scope qualification. | Conditional transfer from a sufficient first moment on the actual packet rows. |

## #2014 · Exact low slices through slope 129

The pinned verifier and an instrumented independent pass both loaded the entire 125-band ledger, totaling 1,500 accepted cells. The counts by accepted threshold \(N=64,128,256\) are \(58,61,6\). The final ledger row is \((129,256,12,39,152,76,0)\), and the digest before that row is:

    1409d07c1b83c1138bb351bf5a1ebf25d85d31b02d7d3d7f613ecf2f71091bf8

The truncation degrees force each omitted exponent after division to be at least \(2n\) on its band. The retained affine exponents have slopes 1 or 2, up to sign, so the cut coordinates have denominators at most four. An independent partition construction checked every loaded band and retry against all such cuts. Trace subtraction and aggregation at exact cuts preserve the signed residual. A surviving leading exponent below rate 2 leaves the Taylor error after the leading group.

The sign proof uses either uniform leading dominance or its exhaustive exceptions. When the coarse envelope fails, the alternative threshold \(D\) makes the whole secondary sum strictly smaller than the lead if every gap is at least \(D\). The code therefore solves every smaller possible gap as an exact integer slice. Overlap is harmless because each slice proves the sign of the entire residual after normalization. Unit-interval checks similarly exhaust all possible least exponents below \(K\); larger exponents use the uniform magnitude bound together with the sign proof.

The independent slice solver intersects an open interval in \(1/n\) and solves the congruence by modular inversion after dividing out the gcd. It agrees on 40,321 window calls, including 21,441 empty and 18,880 feasible windows across loaded bands and retries. For a finite slice, its first and last feasible indices give the extrema of every changing exponent. For an unbounded slice, decreasing exponents are impossible under the validated domain. Large positive exponents can be enlarged safely in absolute value by capping the exponent. Negative exponents in normalized error terms are bounded using \(q<T\). Independently, every successful gap or sign was checked by reducing terms to \(a+bz\) and comparing against the exact rational boundary via integer squared-sign tests.

Exact integer recentring correctly gives opposite sides of 23 for the two synthetic controls. If the fixed sum is an integer, it removes identically vanishing quadratic-ring groups and checks the first surviving rate. The normalized Taylor error is allowed only when its rate is at least that surviving rate. No genuine successful slice through slope 129 needed recentring. The smaller-threshold unresolved slices are handled by the later accepted thresholds. The protected 9/47/e73 replay and frozen modular control passed. Together with the preceding bands, the result is \(t'>130t+129E/S\) for equal kernels on the frozen orbit. The new-band cases with \(n<256\) and slopes above 129 remain open.

## #2012 · Three complete fixed-axis searches

Each mode was started from a fresh temporary C++17 build. The three stdout streams match the pinned receipts byte for byte. Stderr and wall times are sealed separately.

- With the minus divisor fixed, the 606,168 projected plus records give anchor counts \(26,8,8,8\). For each of the four minus divisors, exactly the original plus divisor and its reciprocal preserve the five rows at prime level. Both give the same \(U\).
- For 5501 with the plus divisor fixed, the eight chambers give \(312,300,280,288,355,343,314,297\), or 2,489 projected pairs. Each loses at least one of the existing five rows already at prime level.
- For 5301533, the corresponding chamber counts are \(0,1,0,0,1,1,0,0\). All three controls are genuine integer targets retaining both physical large rows and passing every inert test. Their full independently reconstructed profiles are \((956353,5301533)\), \((956353,5301533)\), and \((29,956353,5301533)\).

The dyadic CRT condition and both anchor quadratics supply necessary base classes. When the relevant anchor prime divides \(A\) exactly once, the same polynomial reduces to the one-unit-factor case. Nonzero-square membership gives the allowed half-residue classes, and outward log bounds can only enlarge the exact height window. The C++ lower-bound cut subtracts the largest total right endpoint width, so it does not discard a compatible pair with an overlap. The control decoder reconstructs the actual factors and both norm identities separately and recomputes the forbidden \(p^2\) values for both missing rows. The exclusion is for the two specified fixed-axis families; a simultaneous change of both axes remains open.

## #2015 · The 70 signed quintic reductions

The independent enumerator generates each \(U\) by its unique multiset of irreducible factors, using residue-field norms by resultants for the local signs. This differs from factoring every candidate quintic and taking powers in each quotient. The five stage-count rows match exactly. All 70 survivors have simple \(X-2\), with 35 requesting each sign of \(B(t)\). Their factor types are 45 irreducible quartics, 17 of type \(1+3\), six of type \(1+1+2\), and two of type \(2+2\).

Odd residual multiplicity at a nonsquare unit component fails the ordinate condition, since at least one local constituent has odd relative degree. The corrected simple-branch signs handle the branch collisions; the enumeration leaves every \(U\) squarefree. Each survivor can therefore lift its ordinary factors with square units and its simple branch factors by solving \(H(X)=49\). The depth-two root \(t+49u\), \(u=3\) or 4, selects either required normalized denominator sign and gives the negative \(G\)-ratio. An even \(n>8\) forces the unit of \(d/7^n\) to be nonsquare from the ordinate; then the near-\(t\) \(G\)-ratio has the wrong positive sign. The intervening depths fail the known ordinate tests. At depth eight, the cubic small sextic depth has square unit class from its cubed normalized residue, and the rational sextic tie has corrected negative sign by the ordinate. Thus the two odd sextic signs agree, positive at depth two and negative for a passing depth-eight lift. Both passing controls and the same-reduction word failure were checked literally. Original \(T,C\) remain open.

## #2013 · Weighted multiplicity and the unmarked qualification

For fixed labels and physical target, a Gaussian quotient exponent \(j\) contributes total local allocation weight at most \((1-\ell^{-2})^{-1}\) below the cutoff. Above it, \(j+1\le2^j\) bounds the unsieved allocations. Inert and ramified prime allocations are forced, and the two unit choices contribute a factor 16. At most three packet-size prime factors can divide \(m\ll X\), **counting multiplicity**, since four would exceed \(X^{1.08}\). Even if roots are selected dynamically, the number of oriented cross-band packets is at most the product of the total valuations in the two bands, hence at most two. The full weighted cap is \(32(5/4)^2=50\) by the telescoping product. The cutoff version has exactly the two large-factor exponents stated. The finite-depth local identity and product telescoping give \(0\le W_{z,K}-W_z\le12\,5^{-2K}W_0\), for \(K\ge1\). The exponent-792 native fixture passed.

**Scope correction.** The supplied bound \(m/(pq)\ll X^{.45}\), together with the packet bands, certifies that the **left** norm is unmarked. The multiplicity proof supplies true Boolean pairs with that left-side property. If “unmarked pairs” is used for both sides, the weighted first moment must already be restricted to right-unmarked rows, or the right-marked contribution needs a separate estimate. This extra step is absent from the displayed transfer. The weighted first-moment lower bound itself remains open.

## Sealed replay

    python3 -I -B check.py
    python3 -I -B check.py --full

The default verifies all source blobs and raw receipts, including exact equality of the three fresh search outputs to the pinned originals. The full option repeats the commands, with the large C++ searches run sequentially. The factor-130 ledger already ran twice, once directly and once with the independent slice checks. The sources for the structural fixed-factor theorem are deferred to a later wave. Historical #367, #356, #693 and #765–774 scopes and #1529/#1629 records carry forward. The earlier #1966 analytical items remain pending.
