# Q4 d=65: an original hard leg paired with one smooth leg

## Scope and stability

Use the original same-q d=65 family, phases 73 and 181 modulo 216. Preserve the literal hard q prefix, 53/77 twist, original nonzero h' selection and both physical endpoints. Use a synchronous dyadic sign block |r| ≍ T with X^(3/4+δ) ≤ T ≤ cX. Put N=sqrt X, U=X^(1/4)T, W=U/N and K=X^(1/5). The actual signed moduli Q_i(r)=m_i+V_i r have |Q_i|≍U and (Q_i,M)=1, (m_i,V_i)=1. No restriction on their common factors is imposed. In particular retain both full unequal powers.

At fixed (physical row j, original h', original angular pair), the original x interval and unit class modulo M are fixed over r. The coefficients frozen at j may depend on x and h', but not r. The angular pair is the physical one chosen before r. A procedure that reselects x or the angular pair for each r requires additional accounting. The actual shifted unit gate remains in the complete Kloosterman sum.

Each n-leg cut is fixed before imposing the literal sum label J. In this note a hard leg may be a bounded union of actual integer intervals, with total length O(D_h), where W≲D_h≲U. A smooth leg is a bounded sum of admissible smooth subweights, on scale D_s≳W, of the type specified in LOW-TAG-CORE.md. Any subtraction of a smooth subweight from its original hard leg is exact. No replacement of a joint label-dependent cut is made. Set D=max(D_h,D_s) up to bounded comparability on the block. Keep the true hard label interval and a cardinality upper bound L_J.

We use only the inner surviving low tag frequencies ||θ||≤a≪1/D. The previously paid high label-frequency component is separate. There is no change to the physical Z,Z+H or to their signed endpoint multiplier. We prove an operator bound on the actual hard leg, rather than a transfer from equally sized smooth pieces.

## New restricted-support averaged energy for the translated grids

Write F_k(r,h')=S_full(k/Q_i(r);r,h') with a concrete integer k. By the exact grid identity in LOW-TAG-CORE.md, set y=x-Mk. The mod-M dynamical factor cancels because y=x mod M. The phase remaining apart from the frozen original prefactor and the inverse phase at residue y is e[4h'/(M Q_i(r))(1/x-1/y)]. It differs from 1 by O(K/U), uniformly, since neither x nor y is zero. Discarding this one factor in a norm estimate costs O(NK/U) pointwise. For |k|≫N, all y have the same sign, |y|≍P=|k|, and span an interval of length O(N). The x-to-y map is injective and the weight is fixed over r.

For a fixed k on this range, write |y|=a u with a supported on the primes of V, (u,V)=1. There are X^ε admissible a, by Rankin counting in polynomial-size ranges. Split the r-spectrum by a and use Cauchy across these pieces. For two residues in the same a-piece, let u=d u_0, u'=d u_1, with (u_0,u_1)=1. Their a-parts have absolute correlation at most 1. The complete r-correlation of the u-parts is a Ramanujan sum divided by [u,u']: on that modulus m+Vr runs bijectively, and the inverse coefficient is ±4h' inv(Ma)(u_1-u_0). The sign is common to this piece. Since (u_1-u_0,u_0 u_1)=1, the absolute value is at most

    (4h',u_0 u_1)/(u_0 u_1).

For each fixed pair sum over the original nonzero h' band. The bound is Oε(K X^ε d²/(P/a)²); this uses only the count of nonzero multiples. For distinct u,u' their gcd is ≪N/a, and the sum of its square over u,u' in the short interval is O((N/a)^3), by counting common multiples. This off-diagonal contributes Oε(K X^ε (N/a)^3/(P/a)²)≪K X^ε N/a. The diagonal contributes O(K(N/a+1)). This argument permits arbitrary original x-subsets and weights independent of r, since the upper bound uses the absolute complete correlations only after the exact spectrum norm square. It does not require y or V to be coprime.

Consequently the sum over h' of squared merged spectral coefficients is Oε(K N X^ε), even though the denominators have size P. Their spacing is ≫P^(-2). The discrete large sieve gives

    sum_{r,h'} |F_k(r,h')|² ≪ε K N (T+P²) X^ε,     |k|≍P≫N.

The small frozen-phase error is absorbed. For |k|≪N the older grid-energy estimate already gives the same bound with P replaced by N. All h' sums here allow the original mask, through domination by the full nonzero band.

## A genuine hard-mask operator bound

For every hard integer leg interval [A,B] take exact finite Fourier interpolation on the native period. Its coefficient is

    c_k(θ) = q_i^(-1) sum_{A≤n≤B} e((θ-k/Q_i)n).

On ||θ||≤a≪1/D, the aliases |k|≪N cost only a logarithm using the uniform envelope min(D_h/q_i,1/(1+|k|)) outside a constant multiple of q_i/D_h, and D_h/q_i inside. The original endpoints A,B are integers encoding the native inclusion convention. No smoothing is used for that leg.

For a dyadic distant alias block |k|≍P≫N, signed k in one original grid period, there are two bounds:

1. The coefficient |c_k|≪1/P and Minkowski with the new averaged grid estimate give RMS Oε(X^ε N^(1/2) P/sqrt T), normalized by KT.
2. Write c_k as its exact two endpoint terms divided by q_i[1-e(θ-k/Q_i)]. Fix the original x before summing k and retain the original Kloosterman phase e_Q(-4h' inv(M(x-Mk))). The k sum is now an incomplete Kloosterman sum in y=x-Mk on a progression of unit step modulo q_i, with the real linear phase furnished by the chosen endpoint. The denominator has total variation plus supremum O(1/P). This gives Oε(X^ε sqrt(q_i) sqrt((h',q_i))/P) per x. Sum the O(N) original x, and use the standard sum_{h'}(h',q_i)≪ε K X^ε when taking RMS in (r,h'). The RMS is Oε(X^ε N sqrt(U)/P).

Both bounds concern the same actual hard endpoint terms, including nonzero grid k and either sign. Balance at P_0=X^(3/16) sqrt T, which lies between N and U in the stipulated T range. Summing the blocks (the two bounds decrease geometrically away from their crossing) gives

    ( (KT)^(-1) sum_{r,h'} |S_hard(θ;r,h')|² )^(1/2)
        ≪ε X^(7/16+ε),     ||θ||≤a≪1/D.

The |k|≪N contribution is Oε(X^(1/4+ε) sqrt(1+X/T)), which is smaller here. This is a full operator bound for one literal hard n interval, or a bounded union; it gains X^(1/16) over the previous sqrt X modulation bound. The same estimate applies to its exact remainder after subtracting an admissible smooth subweight. The subtraction follows after bounding the hard leg and the smooth leg separately.

## Charged contribution and remaining budget

The other, smooth leg has RMS Oε(X^(1/4+ε) sqrt(1+X/T)) by LOW-TAG-CORE.md. Cauchy over the actual (r,h') pair on the common theta band therefore bounds the original hard-leg remainder times one smooth leg by

    Oε(X^(-3/10+ε) X^(3/16) sqrt(1+X/T) L_J a
                  sum_{q_j≤u, retained} ω_j²)

on ||θ||≤a≪1/D. Here L_J is an upper bound for the cardinality of the actual hard tag interval; its Fourier mask is used without replacement. This uses the original O(1/T) weight on r, X^(-1) normalization, K=X^(1/5), and the amplitude bound for the literal two-endpoint multiplier only after the signed estimates. The actual 53/77 phase and each physical prefix are retained. No extra cancellation from their outer factors is asserted.

In particular for L_J≲D, the scale a≲X^(-3/16)/(D sqrt(1+X/T)) reaches baseline for one true hard remainder paired with one smooth leg. At T≍X this is a fixed factor times X^(-3/16)/D. This increment does not pay the rest of the low band or the hard×hard product. The already paid smooth×smooth part, independent projection deductions and genuine physical endpoint atoms are separate.

## Exact replay

Run python3 -IB check_hard_smooth.py. It reuses the pinned native replay bundled in this directory. In addition, it checks the exact two hard endpoint alias phases at a nonzero k of the balance scale, with the x-y shift in the actual residue class. It checks the signed complete r-correlation formula for two distinct grid-translated original residues. It does not attempt to enumerate an asymptotic r block.
