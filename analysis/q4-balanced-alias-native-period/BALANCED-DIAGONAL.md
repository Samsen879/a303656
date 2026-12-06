# Q4 d=65: common translated periods in the balanced hard aliases

This is an exact signed sublayer of balanced × balanced. It does not reprove the two marginal hard RMS bounds or pay the remaining mixed alias correlation.

## Native terms and hypotheses

Keep the original physical row j, phases 73 and 181 modulo 216, q_j≤u, the original nonzero h' band and both literal physical endpoints. Keep the outer 53/77 twist and the actual hard difference arc I with endpoint representatives a_0,b_0 satisfying |a_0|+|b_0|≪X^(-1/40). Use the exact Fourier coefficients of this arc on the r side, including the existing factor hat φ(r/X) where used. On |r|≍T, X^(3/4+δ)≤T≤cX, write U=X^(1/4)T, W=U/sqrt X, and P=X^(3/16) sqrt T. Work on two fixed constant-factor dyadic alias bands |k_i|≍P. Keep the original x sets, classes and angular pairs fixed over r, as in HARD-HARD.md.

At fixed j,h' the leg intervals are the actual rounded affine intervals in Q_i(r) with real endpoints λ_i Q_i(r)+b_i, where λ_i=O(1) and |b_i|≪W, with parameters fixed over the r block. This includes literal centre cuts with a fixed O(W) offset or proportional widths. The two legs are fixed before the tag J. Original integer endpoint conventions are used. An arbitrary r-reselected hard leg need not have this profile and is not included. The r interval can be intersected with a fixed congruence class mod d with (d,77)=1, including the classes imposing either of the actual unequal 59-adic layers. Further r masks are not inserted in the signed estimate.

Use the exact transformed residues y_i=x_i-Mk_i and actual factors

    f_i(r;y_i,h') = 1_{(y_i,Q_i(r))=1} e_{y_i}(4h' inv(M) inv(Q_i(r))).

The signed convention e_y(z)=e(z/y) also covers negative y. The original phase frozen at j and the small reciprocal correction are retained. Consider the actual sublayer

    y_+=±g u,  y_-=±g v,    (u,v)=1,

where u,v are fixed positive bounded cofactors, g≍P (constants may depend on M,u,v), and (g u v,M)=1. This includes equal and opposite translated residues. The actual product f_+ conjugate(f_-) is periodic modulo L_g=g u v, regardless of the common factors of the shifted Q_i.

## Signed diagonal/cofactor bound

At common tag frequency θ use the original two hard grid coefficients, each as the difference of the exponentials at the two actual integer ends divided by Q_i[1-e(θ-k_i/Q_i)] in the positive modulus convention (the signed convention is equivalent). Use ||θ||≲X^(-3/8+η)/D, D≥W, 0≤η<1/16. On the balanced bands each denominator is ≍P. Replacing a rounded end by its affine real endpoint inside the exponent incurs a uniform error O(P/U) relative to the coefficient size. This recovers the actual hard n mask with that error, and never moves either physical endpoint.

After splitting both hard n endpoint differences and the actual outer hard difference-arc endpoint difference, the r-dependent phase for fixed x_i,k_i,h',θ has the form

    ζ r + β_+/Q_+(r)+β_-/Q_-(r) + constant,
    ζ = 53/77 - a + θ(λ_+V_++λ_-V_-),    a ∈ {a_0,b_0},
    β_i = O(PW).

The plus sign in the theta term comes from the conjugate of the minus leg evaluated at -θ, as required by the literal sum label. The residual amplitude on the hard r block has total variation plus supremum O(1/(P²T)). This includes the true 1/r multiplier, hat φ(r/X) where used, the two hard grid denominators, and the small reciprocal correction from the original y translation. The physical endpoint multiplier is fixed in r and is left in the signed sum.

Split the actual r progression into progressions of step d L_g. On each, f_+ conjugate(f_-) is constant. As a function of the new progression index, the derivative of the phase differs from d L_g ζ by O(P²/(T sqrt X))=O(X^(-1/8)). It has a bounded number of monotonicity intervals: the derivative correction is a sum of two reciprocal squares of affine functions. The first derivative bound therefore applies outside distance O(X^(-1/8)) from integers. With Δ_g=||d L_g ζ||, the unweighted periodic sum on the real block is bounded by O(P min(T/P,1/Δ_g)) outside this distance, and by O(T) inside it (constants depend on d,u,v). This uses the actual real endpoints of the difference arc, not a formal complete-period approximation to them.

The base frequency d u v(53/77) has denominator 77, and g is a unit there. Its perturbation in d u v ζ is O(X^(-1/40)), since the theta correction is smaller. On g≍P the count with Δ_g≤t is therefore O(P t + P X^(-1/40)+1). Indeed, on each class modulo 77 the real perturbation is monotone in g. If its total variation is less than half the original denominator gap there are no near integers; otherwise the elementary progression count gives the bound. Summing the preceding first-derivative estimates over g costs a factor

    X^ε (P/T+X^(-1/40)+X^(-1/8)+1/P)

relative to counting all g. For fixed g the original pair of x's has O(X) choices, and then k_+,k_- are fixed by y_i=x_i-Mk_i. After partial summation of the amplitude, the total raw r-weighted sublayer size, per original h', is consequently

    Oε( X^(1+ε)/P · X^(-1/40) ).

The rounding recovery costs O(X/U) and is smaller. This is a genuine extra signed r saving for this sublayer, not a lower bound obtained by selecting signs. Retain the exact physical endpoint factors and take their amplitude bound O(ω_j²) afterwards. Sum the actual h' band and multiply by X^(-1). Thus the sublayer costs K/P · X^(-1/40+ε) times the original sum of ω_j². In a tag-frequency integral one also multiplies by the true bound O(L_J a_theta) for the hard label interval on a theta-band of halfwidth a_theta.

## Exact missing mixed estimate and native long-period control

After these cofactors are removed, the missing signed estimate concerns the same frozen x,k,r,h' expression with unbounded reduced cofactors. In particular native balanced pairs with coprime |y_+|,|y_-| have joint periods ≍P², whereas the actual r block is of length ≍T and P²/T=X^(3/8). Full-period orthogonality of the 53/77 twist cannot be transferred to that incomplete block.

There are actual such pairs, not just a model spacing objection: take y_-=y_++M with y_+=1 mod M and both near M P. Avoid the primes in the actual V_i,h',Q_i at the checked row by the congruence sieve (at most two forbidden residues per prime outside M). The corresponding actual x_i in the same class fix the integer balanced aliases. With (y_i,V_i h'M)=1, each individual f_i has minimal period |y_i|: for any nonzero translated residue choose a row at which both shifted values are units and apply injectivity of inversion. Their coprime-period product then has period the product, by CRT (a possible proportional translation on each side would have constants of coprime orders, hence both 1). This is a quantitative obstruction to using the shared-period argument for the entire balanced product, not a lower bound on that product.

The physical hard endpoints, actual q prefix, original h' selection, zero-frequency and other independent projection corrections remain under their original accounting.

## Exact replay

Run python3 -IB check_balanced_diagonal.py. The native checks use both phases and the actual (2,1) and (3,2) shared layers. They identify a nonzero common-period alias pair and a coprime long-period pair at the same physical endpoint tests. They also check a complete 77-orbit with the common translated period, and recompute the original 53/77.
