# Q4 d=65: the innermost common tag-frequency band

## Scope and cut audit

Use the original determinant-four same-q family, phases 73 and 181 modulo 216, the original fixed d=65 Brun factor, and the original shift r in a dyadic sign block |r| ≍ T with X^(3/4+δ) ≤ T ≤ cX. Keep the physical q_j and its literal hard prefix q_j ≤ u, both physical endpoints Z and Z+H, the original h' and angular gates, and the actual 53/77 twist. Write Q_i(r)=m_i+V_i r, q_i=|Q_i| ≍ U=X^(1/4)T, W=T X^(-1/4), and K=X^(1/5). Keep full unequal prime powers on both sides. In the signed modulus convention e_Q(z)=e(z/Q), both signs of Q_i are allowed.

At fixed (j,r,h', original angular pair), take one native integer period of each n_i and the original two leg restrictions. The dual-near cuts are separate cuts about the two native centres ξ_i=ell_i Q_i/m_i. A mixed cut has one such near restriction and one actual far shell about the other native centre. For these rectangular pieces, the centres, leg bounds, residues and angular choices are functions of (j,r,h') and the original angular pair, not of the sum label J. The hard tag test is imposed only after the two legs have been fixed. Thus the common-θ product is exact on these pieces. The finite replay checks the same two intervals for two different true J values. A separate original selector depending jointly on J and the two n_i is outside the assertion and still needs a decomposition.

Use one smooth subweight ψ_i((n-c_i)/D_i) supported inside each of these exact leg restrictions and in one actual representative period. The shapes have uniformly bounded smooth seminorms and compact support of bounded size. Centres c_i may depend arbitrarily on the fixed parameters above, but not on J. On a dyadic scale take D_i ≍ W for the near leg and D_i ≍ R for a mixed far leg, where W ≤ R ≲ U. This is an exact decomposition of the hard leg indicator as ψ_i plus (indicator minus ψ_i). The two smooth legs are the component proved below. Terms with at least one hard remainder remain separate. There is no smoothing of physical Z, Z+H, the hard tag indicator, the hard q prefix or the original h' selection.

Let D=max(D_+,D_-), up to the fixed comparability constants for the block. Keep the actual hard integer tag interval I_j,r,h and its Fourier transform, without replacing it by an intersection after the tag-frequency split. Use a uniform upper bound L_J for its cardinality. The useful regime is L_J ≲ D. The low cutoff χ_B is the one used for exact interval gluing. We work only on its sub-band ||θ||≤a with 0<a≪1/D, which lies on its plateau for the native short-label scales. The already paid high component is unused.

## The actual grid character after shifting the original residue

For a fixed side, fix j,h',ell,M and suppress i. Put Q=Q_i(r), m=m_i. The full-period Poisson coefficient A(n)=P(n)Kl_Q(inv(M)n,-4h'inv(M)) has the same original x set (|x|≪sqrt X and (x,M)=1). The x set, original angular frequency ell and frozen prefactor are fixed with respect to r on the dyadic block. In the native order, the original angles at (q_j,h') are selected before the auxiliary r expansion. A family which reselects angles for each r must be charged pair by pair; the bound does not give that family for free. An additional r-dependent x-sieve would need separate treatment. The shifted unit condition (x,Q)=1 belongs to the completed Kloosterman factor.

At the exact grid frequency k/Q, orthogonality in n selects the Kloosterman variable y=x-Mk. Since x is a unit modulo M, y is nonzero and also a unit modulo M. In the signed denominator convention the exact formula is

    S_full(k/Q;r,h') =
        sum_x η_j(x)
         e[4h'/(MQ) (1/x-1/y)]
         1_{(y,Q)=1} e_y(4h' inv(M) inv(Q)),     y=x-Mk,

where η_j(x) is the original reciprocal prefactor frozen at j. Indeed the Poisson coefficient before the n-transform has the factor

    e_Q(inv(M) ell x)
    e[(ell x-4h'/x)(1/m-1/Q)/M]
    e_M[(4h'inv(x)-ell x)(inv(m)-inv(Q))].

On transforming in n, apply reciprocity to e_Q(-4h' inv(My)). The dynamical M-phase cancels exactly because y=x mod M; this is not a projection onto an auxiliary approximate phase. The remaining real factor differs from 1 by O(K/U) uniformly, including negative y. Removing just this factor in a mean-square upper bound costs at most O(sqrt X K/U) in each r. We retain all outer physical phases in the exact identity.

## Actual r mean square and interpolation

For completeness, for fixed coefficients of modulus at most 1 on signed |y|≲Y, (y,M)=1, the merged r-spectrum of

    sum_y c_y 1_{(y,m+Vr)=1} e_y(4h' inv(M) inv(m+Vr))

has squared coefficient sum Oε(Y X^ε), for Y of polynomial size in X. To see this, separate y (in absolute value) into its V-prime-supported part a and its coprime part u. The a-period is a/(a,V), with each normalized local coefficient of modulus at most 1. If a reduced frequency has denominator b=b_s b_u in the two parts, write u=b_u d w with d supported on the primes of b_u, (w,b_u d)=1. A complete Kloosterman in the b_u d part has linear coefficient with gcd at most d; after normalization the bound is b_u^(-1/2) X^ε. The w part contributes |c_w(4h')|/w. Sum this last ratio over w using divisors of the original nonzero h'. The possible a,d with their stated prime support and polynomial sizes contribute X^ε (Rankin's argument). Thus the merged coefficient at a fixed reduced numerator of denominator b is Oε(b_u^(-1/2) X^ε). For fixed b_s, summing its squares over the allowed numerators and b_u≤O(Y/b_s) costs Oε(Y X^ε). The possible b_s supported on V again contribute X^ε. Signs of y are covered by two such sums.

The resulting reduced fractions have separation ≫Y^(-2). The discrete large sieve (or summing the row bounds of the geometric kernel) gives, uniformly in the actual h' and grid index k,

    sum_{r in block} |S_full(k/Q_i(r);r,h')|²
       ≪ε X^ε (T+Y_k²)Y_k,     Y_k=const·(sqrt X+|k|).

The small reciprocal-prefactor error above is absorbed. The support constraints (Q_i(r),M)=1 and (m_i,V_i)=1 are native; no condition on the common divisor of Q_+ and Q_- is imposed.

For a smooth n-leg S_i^ψ(θ), use exact finite Fourier interpolation on the actual period. Its coefficient at k is

    q_i^(-1) sum_n ψ_i((n-c_i)/D_i) e(n(θ-k/Q_i)).

For ||θ||≤a≪1/D, the native Poisson bound has a uniform envelope of size O_A(Y_i^(-1)(1+|k|/Y_i)^(-A)), where Y_i=U/D_i≲sqrt X. Here signed k range over a single balanced grid; extend by zero for a missing k at a given r. On bounded multiples of Y_i the envelope is simply O(1/Y_i). Translation of the smooth cutoff changes no modulus bound. Minkowski with the genuine r mean square yields

    sum_{r in block} |S_i^ψ(θ;r,h')|²
         ≪ε X^ε (T+X) sqrt X,

uniformly in this θ band and the original h'. No interpolation is asserted for the hard remainder; its Fourier coefficients do not have the displayed rapid tail.

## Charged part and exact remainder

Apply Cauchy in r to the two smooth legs at the same true θ. Keep the original Fourier weight O(1/T) and the 53/77 factor on the actual r's. The estimate exploits signed arithmetic oscillation in r through the two mean squares; it does not assert additional cancellation from the outer twist. Sum the original nonzero h' band and retain the physical two-endpoint multiplier, using its amplitude bound O(ω_j²) only after the signed estimate. Integrating the exact hard tag multiplier on ||θ||≤a costs at most O(L_J a). With X^(-1) angular normalization the bound is

    Oε(X^(-3/10+ε) (1+X/T) L_J a
               sum_{q_j≤u, retained} ω_j²).

For the actual cap L_J≲D, take a a small constant times T/(XD). This pays an innermost portion of the surviving low tag band at baseline, uniformly in the original hard q prefix. When T≍X it covers a fixed-width multiple of the natural first-lobe scale 1/D. A smaller a gives the proportional saving. Both original phases and both physical endpoints are preserved.

Still pending are the rest of the old low band, every product with a hard n remainder, any genuinely joint label-dependent leg selector, independent projection corrections and the separately assigned physical endpoint atoms. The theorem is for the actual inner-band smooth-leg component. There is no transfer to the whole hard low band.

## Portable exact replay

Run python3 -IB check_low_core.py. The three pinned seed files are bundled unchanged. The replay checks the exact grid-translation identity for positive and negative y and nonzero k on actual shifted moduli, and uses the two native phases and 59-adic layers (2,1) and (3,2). It checks the same fixed leg boxes against multiple real labels, verifies the physical hard prefix and original endpoints through the source controls, and recomputes 53/77.
