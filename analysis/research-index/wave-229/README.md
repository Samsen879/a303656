# A303656 Wave 229 — rank-7 dyadic support audit

**The staged classifier and its degree-16 witness use the opposite twist from the requested literal polynomial.** Write d=X−t, F=G(X)J(d), H₊=dF and H₋=−dF. The first decisive mismatch is the multiplier [1,3] in the staged H construction. Since t≡1 mod 4, this is the coefficient vector of t−X, while X−t is [3,1]. The difference matters before any high-precision lifting.

## Exact literal sign control

The independent checker reconstructs all seven coefficients of J from #1699's literal identity U²+V²+d(W²+Z²), verifies its original SHA and square leading coefficient, and uses exactly t=5^10 and G=X^27−X^20+3^540−3^113+7986363. It also independently verifies the two simple rational J branches, d_near≡108 and 1/d_far≡112 modulo 128. For k=−F(t)/4, the near square normalization has k·d_near/4≡1 mod 8, while k·(1/d_far)/16≡5 mod 8.

The earlier exact S* representative from #1699, in the normalized d-coordinate, is recorded modulo 256 as
`(1,246,250,69,164,168,192,243,56,94,62,59,192,76,208,153,205)`.
Changing to X gives exactly the sole residue row accepted by the staged classifier. Its unramified quartic factor lifts modulo 4 to X^4+X^3+X²+X+1. In this quartic integer ring the two residues of H are

| Ordinate polynomial | Residue modulo 4 |
|---|---|
| H₊, requested sign | (0,3,2,3) |
| H₋, staged sign | (0,1,2,1) |

Every square modulo 4 is the square of a binary lift, since (a+2b)²≡a² mod 4. Exhausting the sixteen binary lifts gives a root (1,1,1,0) for H₋ and no root for H₊. The element is a unit, so a square root in the quartic field would be integral. This is an exact obstruction for every lift of S* in its earlier mod-16 ball.

The pinned #1699 Newton–Mumford replay was also run. Its full solution is on H₋. The initial relation P²+Q²+dD²=F, with ordinate i·dD on P+iQ=0, already gives ordinate square −dF. The code independently passes −F in the odd reciprocal model. The certified convergence, 32-to-16 reduction and separate degree-4 unramified and degree-12 Eisenstein factors prove genuine degree 16 on this twist. They do not supply an H₊ ordinate. [Pinned #1699](sources/1699/README.md)

## Gate assumptions and what survives the sign discrepancy

Use a monic squarefree support S of degree r in Q₂[X], coprime to H, with H a nonzero square in each field factor of Q₂[X]/S. Coprimality also makes all branch evaluations used in the square targets nonzero. Irreducible factors in characteristic zero are separable. Squarefreeness excludes repeated factors over Q₂ in this étale formulation. A repeated reduction modulo 2 is allowed and is precisely what the cluster tests handle. Allowing support on a branch point would require a different Kummer evaluation convention rather than substituting zero in an invertible square target.

Put P=2^h S primitive over Z₂, with h the least dyadic content correction. The finite G-image screen is conditional on the normalized branch target and on the primitive normalization. In the inherited reciprocal convention q(d)=P(t+d)/P(t) and w=1/d, the monic reciprocal support is w^r q(1/w). The branch word is k·d^(r+1)q(d) in the two G components and all J components. To use the staged primitive G screen and its rational-branch coefficient gates as written, impose P(t) square, or at minimum even valuation with normalized unit 1 mod 4 for the congruences used here. Merely imposing q(0)=1 does not establish that condition for P. Under these assumptions, k≡−1 mod 4, and the word on G reduces to −P for odd r or (1−X)P for even r. The independent G Frobenius inversion and square-image count recover all 1,193 nonzero images through degree 17. Modulo 2 the G factors are distinct irreducibles of degrees 8 and 19, so lifting squares modulo 4 in the unramified G algebra is valid. If a different Kummer target is meant for H₊, its primitive branch words must be separately supplied or derived.

Nonintegral monic coefficients do not invalidate the finite primitive reduction. Split S into an outer monic A with strictly negative-valuation roots and an integral monic B. Then A/A(0) is integral and has reduction 1, because its nonconstant coefficients are elementary symmetric sums of positive-valuation reciprocal roots. The primitive correction gives P=(unit)·B·(A/A(0)). Therefore the integral clusters can be split uniquely through mod 4 by Hensel lifting over the coprime residue factors, even when the top monic coefficient of P vanishes modulo 2 or 4. If the integral rank is zero, the mod-2 polynomial is constant and there are no integral cluster tests. Degree zero itself is excluded by the stipulated reciprocal far-branch square word, whose normalized unit is 5 mod 8.

The rational near-branch derivative tests follow from d_near≡12 mod 32 and the inherited branch target: P(t+d_near)/P(t) has square class d_near^r. For odd r a unit P(t) cannot work, and derivative 3 mod 4 with even P(t) gives valuation or unit of the wrong parity. For even r a unit P(t) and odd derivative give a nonsquare ratio modulo 8. The cluster norm also changes with the ordinate sign. If B₁ is the integral near cluster of degree m, then H±=±d(d−d_near)U(d), with U congruent to the staged near unit modulo 4. The product of the two linear norms contributes B₁(t)B₁(t+d_near) because their signs cancel. The other support factors contribute unit ratio 1 mod 4 at the two near points. Thus the unit norm condition is N(U)≡(−1)^r for H₊ and N(U)≡(−1)^(r+m) for H₋. The staged condition is the latter.

The zero-residue cluster gate uses H± modulo 2 as a square polynomial plus X^31(1+X²), with H±(0)≡2 mod 4. At any root α in an integral zero cluster of total degree m<31, v₂(α)≥1/m unless α=0, whose valuation is infinite. Subtract the lifted square. The difference has valuation one, since the degree-31 term has valuation greater than one and the even correction has unit constant after division by 2. If H±(α) were a square, both factors of its difference with the lifted square would have valuation 1/2: they differ by twice an element of positive valuation. Thus each corresponding field has even ramification index and even degree. Odd total cluster degree is impossible.

A simple residual factor gives an unramified ring and an exact mod-4 square test. For multiplicity two, write B=f_lift²+2R modulo 4. In the unramified field of a root β of f_lift, a nonzero R(β) modulo 2 forces an Eisenstein quadratic at that residue. With H' a unit, its uniformizer term in H cannot come from a square modulo the uniformizer squared. If R(β) vanishes and R'(β) does not, dividing the shifted roots by 2 yields two distinct residual values. Their H values differ in the mod-4 bits by the unit derivative, while their common mod-2 H value has a unique square lift modulo 4 in the unramified closure. At least one fails. If both R and R' vanish at β modulo 2, f² divides R, forcing R=0 by degree. This justifies the stated double-cluster gate. In the zero-residue Eisenstein case the root itself generates the integer ring; the low root bits are forced by squaring modulo X^m in characteristic two and the remaining bits are enumerated modulo 4. These gates must use the actual ordinate sign.

## Replays and verdict

The original classifier reproduces its staged receipt exactly, conditioned on its primitive normalization and H₋. The two-change diagnostic replaces its ordinate factor and near-norm sign while retaining its other assumptions. It leaves 63, 127 and 255 necessary types at even degrees 12, 14 and 16 respectively. This is a differential readout, with no existence claim for these candidate types. It reinforces that the staged negative-twist census cannot serve as a support-degree classifier for H₊. The first exact obstruction to the proposed H₊ degree-16 witness is the quartic square table above.

The historical priority scopes, #2057 effective record, H91 9/47/e73 and Wave 228 candidate status carry forward. Literal C/T remain UNKNOWN.

Run `python3 -I -B check.py --full` in this directory. The [independent literal receipt](receipts/independent.stdout), [negative-twist Newton receipt](receipts/root1699.stdout), [frozen classifier receipt](receipts/root_classifier.stdout), and [corrected-sign diagnostic](receipts/corrected_sign.stdout) are separate.
