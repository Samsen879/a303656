# Q4 d=65. A localized second-moment obstruction on the true completion lattice

## Result and scope

At T≍X^(4/5) the required natural-width completed-coefficient RMS is X^(41/160), up to X^ε. The two original frequency neighborhoods instead admit a native localized RMS lower bound ≫X^(47/80)/log X, even with the exact Fourier weight of the two hard legs and central tag included in the moment. This uses private prime moduli and three even symmetric-power trace bounds. An elementary proof using prime-square aliases gives ≫X^(47/160)/log X. A fixed shared translated prime with unequal full powers (2,1) admits both arguments. This prevents the proposed unsigned local second-moment Cauchy estimate from reaching baseline. It supplies no lower bound for the signed r,h' sum.

Use the original setup of NATURAL-TAG.md at a fixed physical row retained by the actual prefix q_j≤u, both phase classes, the literal vertical endpoints, 53/77, and the full original nonzero h' gate. Use its true dual-near rectangular cuts and central hard tag, i.e. integer intersections of the given real affine intervals with n_++n_- imposed afterwards. There is no tag substitution or smoothing. Take the dyadic sign block r∈[T,2T] and a literal (2,1) or (3,2) 59-adic r-class with step d_r. A fixed allowed M-class can be included in d_r, or all original periodic M masks may be retained as one bounded CRT factor. No additional arbitrary r-dependent mask is imposed. The hard difference-arc edges a_0,b_0 are their original real values, with ||d_r(b_0−a_0)||/(A/T)→∞, where N=sqrt X, P=X^(3/16)sqrt T, A=P/N and W=X^(-1/4)T. The nondegenerate original widths ≍X^(-1/40) or ≍1/K, K=X^(1/5), meet this condition. The outer smooth factor is assumed nonzero on the block, as for a normalized outer kernel at T≍X^(4/5).

Write r=r_*+d_r u_r, Q_i=m_i+V_i r. Keep every shifted unit test, use θ_+=θ, θ_−=−θ and conjugate the minus leg. As in NATURAL-TAG.md, g_h(u_r) is the exact endpoint weight including the signed θ integral on |θ|≤c/W, multiplied by P²T and extended by zero off the hard r interval. Its physical vertical amplitude is V_h=|E_+\overline E_-| times the specified cutoff weight. The original physical end phases remain in g_h. Its normalized Fourier transform is on the actual completion lattice S for that alias pair. Define
\[
 {\cal C}_h(t)=\sum_{u_r\bmod S} f_h(u_r)e_S(tu_r),
 \qquad
 {\cal E}_{h,x,k}=\frac{S}{T V_h^2}
       \sum_{t\in{\cal B}}|\widehat g_h(t)|^2\,|{\cal C}_h(t)|^2
\]
for V_h≠0. Here f_h is the two actual signed inverse characters with their original gates and \cal B is the union of the two original neighborhoods. The result is pointwise in each retained h' before averaging over it. With V_h² retained in the average, the same lower bound holds after division by the sum of these weights. This permits the exact h' selection, including a fixed legal CRT class, and imposes no averaging of physical starts. On any original annular subband with a nonzero cutoff the literal sine factor is comparable to ω_j² by NATURAL-TAG.md.

## A trace calculation in genuinely incomplete frequency intervals

Fix the original x_i≡1 mod M, |x_i|≪N. Take n_i=y_i>0 given by
\[
 n_+=p_+^2,\qquad n_-=p_-^2,\qquad k_i=(x_i-y_i)/M,
\]
where p_i are distinct primes congruent to 1 modulo M. Put p_+² in a fixed sufficiently narrow interval just above MP and p_-² in the corresponding interval just above 2MP. These are actual centered balanced aliases with |k_- / V_-|/|k_+ / V_+| close to 2. There are ≫P/(log X)^2 such ordered pairs by the prime number theorem in fixed arithmetic progressions. The same count holds for every original x pair in the indicated class. Since p_i≍P^(1/2)=X^(47/160) and |V_i|≪X^(1/4), |h'|≪X^(1/5), the slopes and each nonzero h' are automatically units at the growing primes. The true joint available time period is S=p_+²p_-². Fixed original periodic gates can add only a bounded CRT component, handled below.

For coprime n_i, exact CRT and the affine change z=Q_i(r_*+d_r u_r) give, apart from unit phases, the two factors
\[
 K_{p_i^2}(\lambda_i t,\ \sigma_i 4h'\overline M),
 \qquad
 \lambda_i=\overline{(S/p_i^2)d_rV_i}\pmod{p_i^2},
 \quad \sigma_+=1,\quad\sigma_-=-1 .
\]
The omitted unit phases are exactly e_{p_i²}(−λ_i t Q_i(r_*)); they cancel in the second moment. They may not be dropped in a signed first moment. For a,b units, splitting z=z_0+pv gives the exact formula
\[
 K_{p^2}(a,b)=p\sum_{s\bmod p^2:\ s^2=ab}e_{p^2}(2s).
\]
The inner lift sum enforces a z_0²≡b mod p. The lift to the exact stationary root leaves the phase unchanged mod p². Thus the two stationary phases are of size p and combine with the literal cosine 2p cos(4πs/p²).

Let I be any consecutive interval of the true t-grid of cardinality J≍S A/T. At T≍X^(4/5), J≍X^(37/80), strictly below p_i² and above p_i^(3/2) by X^(7/320). Uniformly in the position of I and in every original nonzero h', the count of t for which both unit Legendre symbols of the radicands are +1 is (1/4+o(1))J. Expand the two indicators and use Pólya–Vinogradov for the primitive quadratic characters of moduli p_+,p_- and p_+p_-. Terms at multiples of either prime cost O(J/p_++J/p_-+1). The cross character error is O(sqrt(p_+p_-) log X)=o(J).

For one leg, discard those t for which a root of s²=α t mod p² is in the small-cosine set |cos(4πs/p²)|<c_1. The set of such roots in [0,p²) is a bounded union of intervals of total length O(c_1 p²+1). For a root interval B and a t interval I the exact count is ∑_{s∈B}1_I(α^(-1)s²). Expanding the two integer intervals in additive characters gives main |I||B|/p². For any nonzero t-Fourier mode the complete quadratic sum has modulus ≤p^(3/2). Indeed, squaring and differencing gives ≤p²(2k,p²) for quadratic coefficient k≠0 mod p². The two normalized interval Fourier ℓ¹ factors thus give error O(p^(3/2)log² X)=o(J). This also holds on t=t_0+Dv for any fixed D prime to p_+p_-, with v ranging over an interval. The squared equation becomes s²=α(t_0+Dv), and both the quadratic completion and character estimates still have unit slopes. Taking c_1 sufficiently small and subtracting both bad sets leaves ≫J modes where |{\cal C}_h(t)|≫p_+p_-≍P. This is a local nonzero second-moment contribution in the original incomplete interval, uniform in h'.

For the unequal shared translated case, take n_+=p_0²p_+² and n_-=p_0 p_-² for a fixed odd prime p_0≡1 mod M, coprime to d_r and distinct from the private primes. Rescale the two target prime-square intervals by the fixed powers of p_0 to retain the same actual k ratios and count. Retain the full CRT local inverse factors at p_0² and p_0 and the true time period S_0, as in SHARED-COMPLETION.md. The local function is nonzero on at least proportion 1−2/p_0 of its domain: a unit slope removes one class and a nonunit slope has unit constant term. Parseval gives at least one local Fourier mode of modulus ≥sqrt(S_0(1−2/p_0)). Thus restrict t to its associated single class mod the fixed S_0 in S=S_0p_+²p_-². The preceding incomplete-interval estimates apply on that class and prove the identical lower bound up to a fixed constant. When V_+ is a unit at p_0 the original completion uses the whole p_0² time lattice. An accidental smaller minimal period, for example when p_0 divides h', is already included by Parseval on that lattice. The fixed original M gate, when combined rather than imposed via d_r, is a nonempty bounded periodic factor coprime to these primes. Its zero local Fourier mode is positive, so a further fixed congruence in t retains it. Neither CRT operation substitutes the product of the two shared periods for their least common multiple.

## The same contribution survives the exact endpoint weights

In each neighborhood there is a consecutive subinterval I of the above cardinality on which
\[
 |\widehat g_h(t)|\gg V_h\,T/(S\sqrt A)
\]
uniformly in the native aliases just selected. Here is the check for the first edge; use the same argument for the second. The four reciprocal phases have leading coefficients proportional to −3,−1,1,3, up to a small fixed error. Specifically their real phases are β_+/Q_++β_-/Q_−, with β_+=−k_+b_+, β_-=k_-b_-, and b_i=±W/2, as in NATURAL-TAG.md. The leading form is B/r with B=β_+/V_++β_-/V_−. Choose the modes for which the demodulated derivative of the largest positive-B corner vanishes at r/T in a fixed small interval around sqrt(2). For example select its normalized slope strictly inside (1.4,1.6) in the units in which the positive B values are 1 and 3. This stays away from the entire derivative range of the other three corners on [T,2T]. On the true affine Q_i the relative derivative perturbation is O(N/U)=o(1). The other hard edge is separated by more than the neighborhood width. The lattice interval I has cardinality ≍S A/T, is strictly inside the original neighborhood, and its modes have one simple stationary point bounded away from both hard r ends.

For the selected corner the rounded-affine real substitution has the uniform normalized pointwise error O(P/U+1/W) proved in NATURAL-TAG.md. It contributes o(T/(S sqrt A)) to the Fourier coefficient. After substitution its signed θ-integrated amplitude has uniformly bounded fixed-order scaled derivatives and modulus bounded below: the central tag sinc is positive on |θ|≤c/W and both original grid denominators differ from their θ=0 values by relative O(N/P). Thus the single stationary point contributes a nonzero leading term of modulus ≍T/(S sqrt A), by one-dimensional stationary phase with error O(T/(S A)). For the hard ends use a smooth cutoff only to establish the stationary phase expansion and integrate the nonstationary tails with the same original endpoints. The actual discrete sum of the selected corner differs from its integral in the u_r variable by O(1+A) before division by S, by first-order Euler summation: after removal of the nearest integer linear frequency the total phase derivative is O(A/T). This is o(T/sqrt A). All other corners and both contributions from the other edge are nonstationary there, and the first derivative bound gives O(T/(S A)) (with a bounded number of monotonic pieces). This proves the displayed lower bound for the exact Fourier coefficient, with no alteration of either endpoint or the hard prefix.

Intersect I with the modes from the trace calculation. It follows that {\cal E}_{h,x,k}≫P² for every selected pair. The same lower bound holds for the unweighted mean of |{\cal C}_h|² on I. No decorrelation hypothesis between the endpoint and arithmetic factors is used.

## Prime private moduli. The full exponent obstruction

The thin prime-square family already exceeds the needed budget. One can obtain the full exponent using two single-prime local trace calculations, without completing a product of trace functions on the long joint modulus.

Choose n_+=p_+ and n_-=p_- with distinct primes 1 mod M in the same two fixed narrow intervals near MP and 2MP. There are ≫P²/(log X)² such pairs. The same exact CRT change of variables gives private factors K_(p_i)(λ_i t,σ_i 4h' inv(M)), with λ_i a unit as before. For a fixed shared prime p_0 take n_+=p_0²p_+ and n_-=p_0p_-, rescaling the prime intervals by the constant factors and retaining the same nonzero shared local mode. These private primes are even larger than those in the elementary proof, so every original nonzero h' and both slopes are units there. Each private factor equals K_p(1,c t) with c a unit. Its real normalized value is denoted z(t)=K_p(1,c t)/sqrt p, in [-2,2].

Use the classical uniform additive-twist estimate
\[
 \left|\sum_{t\bmod p,\ t\ne0}
 U_j(z(t)/2)e_p(vt)\right|\ll_j \sqrt p,\qquad j=2,4,6,
\]
where U_j(cos θ)=sin((j+1)θ)/sin θ. To recall its input, these are the even symmetric-power traces of the rank-two Kloosterman sheaf. Katz's geometric monodromy is SL₂, so each positive symmetric power is geometrically irreducible of rank j+1 and has no invariants after a rank-one additive twist. Scaling the argument by a unit preserves these facts. For the three fixed powers the conductors, also after additive twist, are bounded in terms of j. The trace formula and Deligne's weight bound give the displayed estimate, including v=0. For the symmetric-power Fourier estimate and conductor see §5 of [Masri and Tsai, Equidistribution of Fourier coefficients of integral weight Maass–Poincaré series](https://www.sciencedirect.com/science/article/pii/S0001870822004546), and [Katz, Gauss Sums, Kloosterman Sums, and Monodromy Groups, Ch. 11](https://www.jstor.org/stable/j.ctt1b7x80x.14).

Additive completion on the actual interval, or a fixed CRT class v_0+Dv inside it, costs O(log p). Here J≍X^(37/80)≫sqrt p log p and J<p for p≍P, so the local interval averages of z²,z⁴,z⁶ are respectively 1+o(1), 2+o(1), 5+o(1), by the three Chebyshev identities. The estimates are uniform in the location of the interval and the actual h', and the single nonunit argument can be discarded. An affine argument from a fixed CRT class changes only the unit slope and shifts the excluded point.

For y=z²∈[0,4] use the explicit polynomial
\[
 F(y)=y-y^2/4+y(y-2)^2/16
     =1-(1-y/2)^2(1-y/4).
\]
It lies in [0,1] and has mean 9/16+o(1). For y≤1/64, F(y)≤5/256. Therefore |z(t)|>1/8 holds on more than 17/32 of the interval for each leg. The intersection has relative size at least 1/16 by the union bound. This is why a single-prime calculation is enough: it imposes no independence assumption between the two CRT images of the actual t interval.

On this intersection |{\cal C}_h(t)|≫sqrt(p_+p_-)≍P including the retained shared local factor if present. The exact stationary endpoint lower in the preceding section is unchanged, since the alias sizes, hard tag, h', time-period scale and cut parameters are unchanged. Hence {\cal E}_{h,x,k}≫P² on ≫P²/log²X native pairs per actual x pair and h'. In particular \mathsf M≫P²/log²X. This proof already uses coprime, individually squarefree moduli, so removing the prime-square family does not remove the obstruction.

## The required exponent and what remains

For every admissible nonzero h', there are O(P²) balanced k pairs at a fixed x pair, and the two lower-bound families supply ≫P/(log X)^2 prime-square pairs or ≫P²/(log X)^2 prime pairs. Including all actual original x choices in their class multiplies both counts by the same factor. Thus the averaged normalized moment obeys
\[
 \mathsf M\gg P^2/(\log X)^2,\qquad
 \mathsf M^{1/2}\gg X^{47/80}/\log X .
\]
It holds on the fixed native unequal shared stratum as well, with its own constant. Averaging over the exact h' set cannot remove this positive contribution. If the intended normalization is K instead of the cardinality of an h' subset, use an original admissible annular CRT subband of cardinality ≍K as in the same-q ray and moment proofs. This is unnecessary for the per-h result.

To see the needed budget, apply Cauchy to the localized modes, whose count is O(SA/T) on each pair. The resulting per-pair bound for the signed sum is V_h sqrt(A) {\cal E}_{h,x,k}^{1/2}. Averaging this estimate by Cauchy over the actual h' and all O(XP²) aliases and restoring the P^(-2)T^(-1) prefactor leaves the natural target only if \mathsf M^(1/2)≪T/(sqrt X sqrt A) up to X^ε. This is X^(41/160). The prime contribution exceeds that by X^(53/160)/log X, and the elementary square contribution exceeds it by X^(3/80)/log X. The same conclusions hold for the analogous unweighted local Cauchy budget on the long-period pairs. The prime-square family can itself be paid separately by its sparsity: there are O(P) such pairs at each fixed x, each with completed size O(P) and endpoint ℓ¹ O(sqrt A), so its raw contribution is Oε(K X sqrt A/T) before X^(-1) and ω², below K sqrt X. The prime result identifies an obstruction beyond that removable subfamily, so a further estimate must use signed correlation or other structure beyond this positive moment. The arithmetic signed sum, its complement off the neighborhoods, and the independent projection corrections and literal endpoint atoms are not paid here.

## Replay

Run python3 -IB check_trace.py. The pinned native endpoint runner first checks both phases, both original unequal 59-adic layers, angular gates, literal hard prefix, endpoints, and 53/77. The new check uses even prime powers with exactly certified fixed prime bases to make the large balanced moduli reproducible, and evaluates their stationary root phases by exact Hensel lifting on the actual grid. It tests good modes on both stationary subintervals and an exact Legendre veto in each, and checks the retained unequal shared local factor. This finite arithmetic control verifies the native transfer and actual positive and vetoed modes. The prime-square density and the stronger single-prime trace calculation are analytic.
