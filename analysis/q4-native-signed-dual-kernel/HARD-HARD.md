# Q4 d=65: literal hard × hard in the inner low tag band

## Native scope

Use the original same-q progression, phases 73 and 181 modulo 216, the original hard physical q prefix q_j≤u and literal physical endpoints Z and Z+H. Keep 53/77 on the original shift r. On a synchronous dyadic sign block |r|≍T, X^(3/4+δ)≤T≤cX, put U=X^(1/4)T, N=sqrt X, W=U/N and K=X^(1/5). The actual signed residual moduli Q_i(r) have |Q_i|≍U. The old full shared powers remain in each Q_i; their gcd is unrestricted.

For a fixed physical row, nonzero h' and physical angular pair, freeze the original x set, its M-class and angular ray over r as in HARD-SMOOTH.md. The shifted unit condition is in the Kloosterman sum. Each n-leg cut is a literal integer interval (or a bounded union) in its actual representative period. Fix the two leg cuts before imposing J=n_++n_-. They can depend on j,r,h' but not on the summation label. This is the rectangular cut used here. A genuinely joint J-dependent leg mask still needs a separate decomposition.

Let D_i≳W bound the two actual leg scales, with D=max(D_+,D_-)≲U. Keep the actual hard integer label interval I and a cardinality upper bound L_J; the interval may vary with the fixed parameters. Do not replace I by a different filter after splitting its tag frequency. We estimate an inner band ||θ||≤a≪1/D of the surviving low tag term. The original gluing cutoff is identically one there in the native setting. The exact Poisson × Poisson component is used; earlier projection deductions and physical endpoint atoms are separate.

## Hard alias profiles with the original signed phases

Represent each actual grid by a balanced, single-period set of integer k. Put P_0=X^(3/16) sqrt T. For each leg use the exact interpolation formula

    S_hard(θ;r,h') = sum_k c_k F_k(r,h'),
    c_k = |Q_i|^(-1) sum_{n=A}^B e(n(θ-k/Q_i)),

with the actual integer endpoints A,B. Both signed endpoint numerators of c_k are kept. Write the RMS norm with normalization (KT)^(-1) over the actual r,h' block. The proof in HARD-SMOOTH.md yields the following **scale-resolved** estimates, uniformly in ||θ||≤a:

- |k|≤C N has RMS bound X^ε X^(1/4) sqrt(1+X/T).
- On any dyadic distant block |k|≍P≫N, even after restricting to a subinterval of that block, the RMS bound is

      Oε(X^ε min(N^(1/2) P/sqrt T, N sqrt U/P))
        = Oε(X^(7/16+ε) min(P/P_0,P_0/P)).

The first distant bound comes from the exact h'-averaged completed r-correlation of the grid-translated short residue set. For the second, sum each hard endpoint term over k first, with x frozen, and complete in y=x-Mk on the true shifted modulus. This is a signed inverse Kloosterman completion with the original real endpoint slope. It is uniform in the retained hard angle gates and does not use a smooth n replacement. Both bounds use the original nonzero h' band; the h' count in the gcd divisor sum is a count of nonzero multiples. The 53/77 phase is not used as a replacement for these cancellations.

## Hard × hard result

On the same true theta for both legs, apply Cauchy in the actual (r,h') pair. Summing both alias profiles gives an RMS X^(7/16+ε) for each hard leg. With the actual outer r weight O(1/T), original X^(-1) angular normalization, endpoint amplitude O(ω_j²), and the hard label multiplier bounded by L_J, the full literal hard × hard term on ||θ||≤a is

    Oε( X^(-3/10+ε) X^(3/8) L_J a · sum_{q_j≤u, retained} ω_j² ).

The original complex phases remain in the product. In particular this pays all hard × hard aliases at baseline when a≲X^(-3/8)/L_J and a≪1/D. When the actual interval has L_J≲D X^(-3/8), it pays the whole native inner scale a≍1/D. No such cardinality restriction is applied silently to a long interval.

There is a wider exact spectral component for a general original tag interval. Fix 0<η<1/16 and set

    balance window = { k : P_0 X^(-η) ≤ |k| ≤ P_0 X^η }.

In the exact two-grid product, partition into (off × all), (balance × off), (balance × balance). The first two terms are disjoint as ordered grid domains, and preserve the original hard n sum. At least one of their legs has RMS Oε(X^(7/16-η+ε)): sum the scale-resolved bounds outside the balance window. The small aliases satisfy the same bound because T≥X^(3/4+δ). The off-balance part is therefore

    Oε( X^(-3/10+ε) X^(3/8-η) L_J a · sum_{q_j≤u, retained} ω_j² ).

This pays a proportionally wider inner band. The portion where at least one grid is actually small, |k|≤C N, has the hard/smooth size with one small-alias hard leg and the other full hard leg:

    Oε( X^(-3/10+ε) X^(3/16) sqrt(1+X/T) L_J a
                  · sum_{q_j≤u, retained} ω_j² ).

These are exact alias restrictions inside the original hard × hard contribution, not smooth approximations. They do not transfer estimates from one label to another. Beyond the narrow whole-hard core the balance × balance aliases still need a signed two-leg estimate. The rest of the original low tag band beyond ||θ||≪1/D also remains open. The hard q prefix, physical atoms and projection deductions retain their own original accounting.

## Replay

Run python3 -IB check_hard_hard.py. It runs the pinned native grid and hard-alias controls and checks the two fixed hard rectangles at two distinct real tag labels. It checks the two-leg Abel boundary signs, genuine unequal shared layers (2,1) and (3,2), and one native grid pair for each of the small, balanced and off-balance regimes. The original seed routines check both physical endpoints, original hard q prefix and 53/77. The algebraic replay is finite; the alias estimates above are analytic.
