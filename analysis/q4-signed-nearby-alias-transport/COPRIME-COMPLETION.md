# Q4 d=65. Incomplete completion for coprime balanced aliases

## Scope and estimate

Keep phases 73 and 181 modulo 216, fixed d=65, the original same-q angular selector, the literal physical endpoints Z and Z+H with H=C X^(2/3), and every original hard prefix q_j≤u. Use the nonzero h' selection |h'|≪K=X^(1/5). On one sign block |r|≍T, with X^(3/4+δ)≤T≤cX, put N=sqrt X, U=X^(1/4)T, W=U/N and P=X^(3/16)sqrt T. The true signed moduli are Q_i=m_i+V_i r with |Q_i|≍U, |V_i|≪X^(1/4), (m_i,V_i)=1, and the native condition (Q_i,M)=1. No coprimality of Q_+ and Q_- is required.

At fixed j,h' and original angular pair, keep each original x set and M-class frozen in r, with |x|≪N and (x,M)=1. Restrict each k to a fixed constant-factor dyadic band |k|≍P inside the native grid. Put y_i=x_i-Mk_i and n_i=|y_i|. This theorem restricts the *pair* to (n_+,n_-)=1; n_i≍P since P/N grows by a power. The literal two hard n-leg intervals (or bounded unions) are fixed before the auxiliary tag J. Each integer end is within a fixed O(1) of its real affine end λ_i Q_i(r)+b_i, where λ_i=O(1) and b_i=O(W) are fixed in r at j,h'. The two endpoints may have different parameters. In particular the native near cuts and bounded mixed shells with these offsets qualify. Each interval stays in its actual representative period. Work on |θ|≤a≪1/D, D≥W, where the native gluing cutoff is one. The actual tag interval must either be fixed in r at j,h' or have rounded affine ends in r, with cardinality ≤L_J. The latter assertion applies on intervals on which the tag is in this form and nonempty. A joint J-dependent leg cut or an arbitrary r-reselected mask requires a separate decomposition. The hard r interval can be intersected with an original fixed residue condition as below.

With the same angular normalization and endpoint weights as HARD-HARD.md, the signed coprime sublayer is
\[
 O_\epsilon\!\left(X^{-3/10+\epsilon} X^{17/32}T^{-1/4}
       L_J a \sum_{q_j\le u,\ {\rm retained}}\omega_j^2\right).
\]
For rounded affine tag ends add the separate debit O(K a(1+aL_J) ∑ω_j²). The displayed term gains at least X^(-1/32-δ/4) over the previous factor X^(3/8) for this sublayer. It pays at baseline when L_J a≪X^(-17/32)T^(1/4). The low integral outside this range, balanced pairs with noncoprime n_i outside previously treated sublayers, general joint tag masks, independent projection deductions (including zero frequency), and endpoint atoms retain their own accounting. The two physical endpoint factors are fixed in r and left literal through the r completion. The proof uses signed r cancellation uniformly at the actual h', and a divisor average of the remaining bound over h'.

## The arithmetic completion

Write e_m(z)=e^(2πiz/m), including negative m. In the exact native grid formula the arithmetic term at each x,k is
\[
 f_i(r,h')=1_{(rV_i+m_i,n_i)=1}\,e_{y_i}(4h'\overline M\,\overline{Q_i}).
\]
The other factors are the frozen phase of x at j and the exact phase e(4h'(1/x_i-1/y_i)/(M Q_i)), as in LOW-TAG-CORE.md. For the product f_+ conjugate(f_-), write A_i for the unit coefficient of h' in e_(n_i), absorbing sgn(y_i) and the conjugation on the minus side.

When both slopes are units modulo n_i, use CRT to choose b≡m_i/V_i modulo n_i and A≡(n_+n_-/n_i) A_i/V_i modulo n_i. Then on the actual integer r,
\[
 f_+\overline{f_-}=1_{(r+b,n_+n_-)=1}\,
             e_{n_+n_-}(h'A\overline{r+b}).
\]
Every complete additive r-twist with frequency t is e_(n_+n_-)(−tb) times a Kloosterman sum with coefficients t,h'A. The complete sum is only an intermediate transform.

For nonunit slopes set d_i=(V_i,n_i), s_i=n_i/d_i. On r modulo s_i the value z=Q_i(r) traverses z≡m_i mod d_i exactly once. If w is the inverse of V_i/d_i modulo s_i, the time character e_(s_i)(tr) equals e_(n_i)(tw(z−m_i)). For s_i=1 take w=0. With K_n(a,b)=∑_(z mod n)^* e_n(az+b/z), the exact complete transform is
\[
 \frac1{d_i}\sum_{v\bmod d_i}e_{n_i}(-(tw+v s_i)m_i)
                    K_{n_i}(tw+v s_i,h'A_i).
\]
This identity follows by inserting the additive filter for z≡m_i mod d_i in the complete sum. The classical general-modulus Kloosterman bound gives Oε(X^ε sqrt(n_i(h',n_i))) uniformly in t. CRT on coprime s_+,s_- gives a uniform complete bound
\[
 B(h')\ll_\epsilon X^\epsilon P\sqrt{(h',n_+)(h',n_-)}
\]
on the joint period S=s_+s_-. This uses all powers in n_i and all original shifted unit tests.

For S≥T a hard interval of length O(T) costs O(log(2S)) in normalized Fourier ℓ¹, uniformly after an arbitrary real e(νr) modulation. Indeed on a piece of length at most S its completed coefficient at t is bounded by S^(-1) min(length, O(1/||ν−t/S||)). Sum by distance from ν. A fixed congruence in r costs at most one in normalized Fourier ℓ¹ by expanding its exact projector, with no coprimality hypothesis on its modulus. This keeps every imposed 59-adic power in either unequal layer (2,1) or (3,2), by fixing its original class, or by taking bounded unions of their fixed classes for p=59. It also keeps the native fixed (Q_i,M)=1 gate, by finitely many fixed classes, as M is fixed here. If an exact shifted common gcd g is required, nonzero determinant Δ=m_+V_−−m_−V_+ implies g|Δ, and (m_i,V_i)=1 makes any common divisibility by a given k|Δ either empty or one r class mod k. The exact-gcd projector by Möbius inversion then costs at most τ(|Δ|). This optional restriction is separate from the unrestricted Q_i result.

## Retaining the two hard differences

Each exact hard grid coefficient has its integer endpoint numerator e((θ_i−k_i/Q_i)A_i)−e((θ_i−k_i/Q_i)(B_i+1)) and denominator |Q_i|(1−e(θ_i−k_i/Q_i)). Here θ_+=θ and θ_−=−θ, with the minus leg conjugated. The denominator is ≍P since |Q_iθ_i|≪N≪P. Replacing an integer end *inside its exponential* by its associated affine real end incurs relative error O(P/U). The hard masks and their endpoint inclusivity are recovered with this error.

Split the actual outer hard difference arc with real endpoints a_0,b_0 using its exact Fourier coefficient (e(−a_0r)−e(−b_0r))/(2πir). Retain its true smooth factor hat φ(r/X) when present. For each choice of ends the phase is
\[
 \left(53/77-a_*+\theta(\lambda_+V_++\lambda_-V_-)\right)r
        +\beta_+/Q_+(r)+\beta_-/Q_-(r)+\text{constant},
 \qquad a_*\in\{a_0,b_0\},\quad |\beta_i|\ll PW.
\]
The plus sign in the θ slope comes from conjugating at −θ. The β_i are the corresponding signed products of k_i and b_i. The small grid reciprocity corrections are still included. With s=r/T, the normalized amplitude after extracting P^(-2)T^(-1) has supremum and s derivative O(1). This follows from |Q_i|≍U, |T V_i|≪U, |θ_i−k_i/Q_i|≍P/U and the original fixed smooth outer factor. Both grid reciprocity corrections have bounded derivative since |h'|≪K, x_i≠0 and U≫K.

To treat the reciprocal endpoint phases, extend the scaled amplitude smoothly over a slightly larger real interval inside |Q_i|≍U and |r|≍T. This extension is only a Fourier representation on the actual hard block. Multiplication by e(β_+/Q_++β_-/Q_−) gives a function g with ||g||₂≪1 and ||g'||₂≪1+PW/U. Splitting its real Fourier integral at 1+PW/U and using Cauchy–Schwarz and Plancherel gives ||hat g||₁≪(1+P/N)^(1/2). Inserting this transform changes only the real frequency ν in the incomplete bound, so the unweighted r cost per pair is
\[
 O_\epsilon\!\left(X^\epsilon P(1+P/N)^{1/2}
                   \sqrt{(h',n_+)(h',n_-)}\right).
\]
The factor (1+P/N)^(1/2) charges the actual endpoint curvature. When both ends in a split term are proportional, it can be removed for that term.

If the tag interval varies with r with rounded affine ends, write its exact integer ends as L and R+1 and put ℓ=R+1−L. Its exact Fourier factor is
\[
 \frac{2\pi i\theta}{1-e(-\theta)}\,\ell
   \int_0^1 e\!\left(-\theta[(1-v)L+v(R+1)]\right)dv.
\]
At θ=0 use the continuous value. Replace the two integer ends in this identity by their real affine bounds. The error is O(1+|θ|L_J)=O(1) when |θ|L_J≪1. The new length is affine in r with supremum and scaled variation ≪L_J+1. For each v the new phase is linear in r, so it costs only another real modulation. When the actual tag is fixed in r, keep its exact Fourier multiplier bounded by L_J and skip this step.

## Summing the native blocks

For each x,k pair keep only the original nonzero h' selection and use
\[
 \sum_{0<|h'|\ll K}\sqrt{(h',n_+)(h',n_-)}
    \ll_\epsilon K X^\epsilon.
\]
Indeed expand by divisors of n_i. The number of nonzero multiples of lcm(d,e) contributes O(K/lcm(d,e)), and coprimality gives sqrt(de)/lcm(d,e)≤1. This also bounds any subset of the original h' band, with its physical endpoint amplitude bounded by O(ω_j²) after the signed r operation. Any frozen x or angular restrictions at h' can be kept using the same majorization over their containing x,k set.

There are O(XP²) pairs of x,k. With P^(-2)T^(-1) restored, the unnormalized bound over r,h' (before the label factor and physical endpoints) is
\[
 K X^{1+\epsilon}\frac{P(1+P/N)^{1/2}}T
       \ll K X^{33/32+\epsilon}T^{-1/4}.
\]
For S<T the product d_+d_-≫P²/T=X^(3/8). The d_i divide the actual nonzero V_i, and there are O(P/d_i) n_i in the dyadic bands. The number of such y pairs is Oε(P² X^(-3/8+ε)). For each y pair there are at most O(X) x pairs, with k determined by x,y. The trivial r bound on this part is Oε(K X^(5/8+ε)) after the two leg denominators and outer r weight. This portion therefore does not need an incomplete-period estimate. Recovering the literal grid ends costs O(K X P/U) before the same label factor, and is also smaller. For an affine tag, its rounding error costs O(K X a(1+aL_J)) after θ integration but before angular normalization, using the trivial r bound. After angular normalization this is O(K a(1+aL_J) ∑ω_j²). In the newly paid range aL_J≪X^(-17/32)T^(1/4) it costs at most K/W≪X^(-3/10-δ) times the endpoint sum, because a≪1/D and D≥W. For a tag fixed in r there is no such debit.

Finally multiply by the original X^(-1) and sum the exact physical endpoint weights over the true hard q prefix. The factor X^(33/32)T^(-1/4) is at most X^(27/32−δ/4), compared with the previous unnormalized X^(7/8). No r average is used to infer a bound at an unspecified physical start.

## Wider dyadic aliases and endpoint offsets

For balanced pairs in distinct dyadic bands P_+,P_- with N≪P_i≪U, use per-leg denominators P_i. If the corresponding affine offsets have size at most B_i, the identical completion gives the raw long-period bound
\[
 K X^{1+\epsilon}\frac{\sqrt{P_+P_-}}{T}
   \left(1+\frac{P_+B_++P_-B_-}{U}\right)^{1/2}.
\]
The short-period bound is Oε(K X^{1+ε} T/(P_+P_-)) and the grid-end rounding bound is O(KX(P_++P_-)/U). These follow from the same divisor count and separate grid denominators. The displayed estimate does not require either alias window or offset to have positive coefficients. In particular, if P_i lies between P X^(−η) and P X^η, and B_i≪W X^ρ, then, up to logs, the main term costs an additional X^(3η/2+ρ/2) over the constant-factor estimate. It still improves the old X^(7/8+ε) raw bound (after dividing out K) if 3η/2+ρ/2 < 1/32+δ/4 and η,ρ≥0. In that range the two debits are smaller, so this also handles bounded-offset mixed shells slightly beyond W when their actual endpoints have this form.

## Replay

Run python3 -IB check_coprime.py from this directory. The pinned native replay checks the original phases, physical q prefix, endpoints and 53/77 before the new checks. The new checks compare rational phases exactly for coprime translated residues with period exceeding the r block, including the sign in the complete additive twist. They also exercise the full nonunit-slope coset identity at an actual slope prime square. The analytic Kloosterman bound and Fourier completion are proved or stated above and are separate from the finite replay.
