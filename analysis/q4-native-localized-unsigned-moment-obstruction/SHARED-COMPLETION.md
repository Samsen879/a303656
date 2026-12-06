# Q4 d=65. Shared translated prime powers in the balanced hard aliases

## Result and native scope

Use the hard rectangles, fixed physical angular choices, r intervals, and actual tag-cut hypotheses in COPRIME-COMPLETION.md. In particular the two literal n-leg ends are the integer versions of affine functions λ_i Q_i(r)+b_i, fixed before imposing the auxiliary tag, with λ_i=O(1) and b_i=O(W). At each fixed physical row and h', the original x sets and M-classes are frozen in r. The original tag interval is fixed in r or has rounded affine ends; the latter case has the separate rounding debit below. Keep the physical endpoints Z,Z+H, the arbitrary original hard prefix q_j≤u, both phase classes 73 and 181 modulo 216, the 53/77 twist and its real difference-arc endpoints, and the full native shifted unit tests. The original h' is nonzero with |h'|≪K=X^(1/5). Set N=sqrt X, U=X^(1/4)T, W=U/N, P=X^(3/16)sqrt T on a sign block |r|≍T, X^(3/4+δ)≤T≤cX. The native Q_i(r)=m_i+V_i r have |Q_i|≍U, 0<|V_i|≪X^(1/4), (m_i,V_i)=1 and (Q_i,M)=1. Work on |θ|≤a≪1/D with D≥W inside the original low cutoff plateau. Write Ω=∑_{q_j≤u, retained} ω_j² for the physical endpoint weight bound, in the prior normalization.

For |k_i|≍P put y_i=x_i−Mk_i and n_i=|y_i|. For *all* possible gcd(n_+,n_−), the signed bound is
\[
 O_\epsilon\big(X^{-3/10+\epsilon} X^{17/32}T^{-1/4} L_J a\,\Omega\big).
\]
An r-varying rounded affine tag contributes the separate debit O(K a(1+a L_J) Ω). It is within baseline O(X^(-3/10) Ω) in the paid range. The assertion is uniform in the physical start within the original hypotheses, without averaging physical starts. Shared prime powers of Q_+ and Q_− remain intact and are distinct from the shared powers of the translated n_i studied here.

Combining with the existing off-balance alias estimates yields a bound for the entire literal hard × hard inner component under these same affine-cut hypotheses, with factor X^(29/80) L_J a in place of X^(3/8) L_J a, up to X^ε and the affine-tag debit. The proof is below. The scale-resolved factor can also be taken as X^(7/16) T^(-1/10). The uniform baseline follows for L_J a≲X^(-29/80), with the usual X^ε allowance.

## Exact local character and cancellation criteria

Since (y_i,M)=1 and M is even, every prime here is odd. In fact M is divisible by 6, so p≥5. At p let a_i=v_p(n_i), and for a_i>0 set
\[
 A_{i,p}=\sigma_i\,4\,\overline{M(n_i/p^{a_i})}\pmod{p^{a_i}},
 \qquad \sigma_+=\operatorname{sgn}(y_+),\quad
 \sigma_-=-\operatorname{sgn}(y_-).
\]
The sign on the minus leg incorporates conjugation. The actual local factor is
\[
 f_{i,p}(r)=1_{p\nmid Q_i(r)}\,e_{p^{a_i}}\big(h'A_{i,p}\overline{Q_i(r)}\big).
\]
For a_i=0 use the constant 1, without a p-unit test. The CRT factorization of the original signed e_{y_i} is exact, with full p powers and the other-prime cofactor in A_{i,p}.

For a shared p, put A=max(a_+,a_−), B_i=p^{A-a_i} A_{i,p}, and
\[
 C=B_+m_-+B_-m_+,\qquad F=B_+V_-+B_-V_+.
\]
On common units the pair phase is exactly e_{p^A}(h'(C+Fr)/(Q_+ Q_-)), with both original p-unit tests. It is identically 1 on the unrestricted local common-unit domain if and only if p^A divides both h'C and h'F. For necessity the common-unit domain includes two distinct classes mod p, since at most two classes are forbidden. When a_+=a_− and p^A divides Δ=m_+V_-−m_-V_+, primitivity of both affine rows yields Q_-≡λ Q_+ mod p^A for a unit λ. The phase then coalesces to e_{p^A}(h'(B_++λ^(-1)B_-)/Q_+), still with its unit test. If the original powers differ and h' is a unit, the higher-power coefficient B_i is a unit and (C,F) is nonzero mod p by primitivity of the opposite row. Thus complete cancellation on that domain is impossible. Coincidence for one residue and exact vanishing from the original p-unit gate are separate cases.

## Completion on the shared time period

Put s_i=a_i−min(a_i,v_p(V_i)). The exact local r-period available for leg i is p^{s_i}; any further accidental period reduction is harmless. Let S_p=p^{max(s_+,s_-)}. Choose a leg * attaining this maximum, with a deterministic tie break. Write o for the other leg. For S_p=1 use the trivial bound 1 and record no divisor loss.

For S_p>1, on the chosen leg the permutation of the coset Q_*(r)≡m_* mod p^{a_*-s_*}, as r varies mod S_p, gives
\[
 \sup_t\left|\sum_{r\bmod S_p} f_{*,p}(r)e_{S_p}(tr)\right|
 \ll (a_*+1)\sqrt{p^{a_*}(h',p^{a_*})}.
\]
Indeed the time character becomes e_{p^{a_*}}(tw(Q_*−m_*)), where w is the inverse of V_*/p^{a_*-s_*} modulo p^{s_*}. Inserting the exact additive coset filter expresses the complete sum as an average of full p^{a_*}-modulus Kloosterman sums. The general-modulus Kloosterman bound gives the displayed estimate, since the inverse coefficient is h' times a unit. This argument leaves the full original p^{a_*} in the inverse, even when the time period is smaller.

Use normalized Fourier coefficients on the common p-power period. The other leg, lifted from p^{s_o}, has ℓ¹ at most p^{s_o/2} by Parseval and |f_{o,p}|≤1. Its lift has identical ℓ¹ since the additional coefficients are zero. Convolution of the exact signed transforms therefore gives
\[
 \sup_t\left|\sum_{r\bmod S_p} f_{+,p}(r)f_{-,p}(r)e_{S_p}(tr)\right|
 \ll (a_*+1)p^{(a_*+s_o)/2}(h',p^{a_*})^{1/2}.
\]
This holds in the distinct-pole, coalesced, canceled and nonunit-slope cases. The bound uses a single factor p^{max(s_+,s_-)} as the complete period at this prime.

Let d_i=(n_i,V_i), l_i=n_i/d_i and S=lcm(l_+,l_-). CRT uses the product of the relatively prime S_p only. Set B_*=∏_{p:S_p>1}p^{a_*(p)}. Since s_o≤a_o, the full complete bound is
\[
 \ll_\epsilon X^\epsilon \sqrt{n_+n_-}\,(h',B_*)^{1/2}.
\]
B_* depends on the actual y pair and slopes, and divides lcm(n_+,n_-). For each pair its total over the original nonzero h' band costs Oε(K X^ε sqrt(n_+n_-)), by summing over d|B_* and counting nonzero multiples of d. Indeed ∑_{d|B_*} sqrt(d) K/d ≤ K τ(B_*). This step can majorize a restricted h' set after the signed r estimate and after bounding the original physical weights. The same pair domain can be used to majorize h'-dependent x selections within their containing sets. There is no additional h' cancellation in this argument.

For S≥T, restrict to the actual incomplete r interval and any real carrier frequency using normalized Fourier ℓ¹ O(log(2S)), uniformly for length O(T), with a bounded number of period pieces. The 53/77 carrier and hard difference-arc phases are retained. Original fixed congruence tests use an additive projector of ℓ¹ one per class, including the exact unequal (2,1) and (3,2) 59-adic layers, whose fixed modulus is independent of X. The native (Q_i,M)=1 test is a fixed finite union of such classes. If isolating an exact common gcd of Q_i, the original optional divisor projection via Δ from COPRIME-COMPLETION.md still applies.

## Summing genuine gcd strata

For arbitrary distinct dyadic bands |k_i|≍P_i, with N≪P_i≪U, n_i≍P_i. For a fixed g=(n_+,n_−) there are O(P_+P_-/g²) y pairs, including both signs. Once each signed y_i is fixed, x_i determines k_i. Thus the long-period normalized estimate summed after h' retains the factor g^(-2) per exact stratum. Its sum over g is bounded, and its tail starting at g≥G has the factor O(1/G).

For the short-period part set c=(l_+,l_-), the common *time* divisor. Fix actual d_i|V_i. The equality S=n_+n_-/(d_+d_-c) shows that S<T forces c≫P_+P_-/(T d_+d_-). For each c there are at most O(P_+P_-/(d_+d_- c²)) pairs of magnitudes, since n_i are nonzero multiples of d_i c in comparable dyadic ranges. Dropping the exact g constraint only increases the count. Sum c over that lower range. The bound is O(T) per d_+,d_- even when the lower threshold is <1, in which case P_+P_-/(d_+d_-)≪T. Summing divisors gives Oε(T X^ε) short-period pairs. This handles every true short period arising from shared or slope primes.

On |θ|≤a the two literal hard coefficients have denominators of size P_i. Keeping both real leg ends and the original difference-arc ends gives the same real phase as in COPRIME-COMPLETION.md, with linear carrier 53/77−a_*+θ(λ_+V_++λ_-V_-) and reciprocal terms β_i/Q_i, |β_i|≪P_i W. The minus leg is conjugated at −θ, giving the plus sign in that carrier. The normalized amplitude, including the small exact grid reciprocity terms, is smooth on the block. The same real Fourier interpolation charges at most (1+(P_++P_-)W/U)^(1/2) for the reciprocal terms. The actual hard integer ends are recovered with raw error O(KX(P_++P_-)/U), before the common label multiplier. All physical endpoint factors are unchanged and independent of r at fixed j,h'.

Consequently, after summing r,h' but before angular normalization, physical endpoint weights and L_J a, the three amounts are
\[
 KX^{1+\epsilon}\frac{\sqrt{P_+P_-}}{T}
       \left(1+\frac{(P_++P_-)W}{U}\right)^{1/2},\qquad
 KX^{1+\epsilon}\frac{T}{P_+P_-},\qquad
 O\!\left(KX\frac{P_++P_-}{U}\right).
\]
The second uses the trivial r estimate on the short-period pairs. For P_i≍P the first is K X^(33/32+ε)T^(-1/4), and the other two are smaller. Multiply by the original X^(-1) and sum Ω. For an affine r-dependent tag the Fourier integral of its affine ends contributes another real carrier, with the exact rounding debit O(K a(1+aL_J) Ω) as in the prior proof.

## Composition and remaining quantitative boundary

Take η=1/80 and split the two grids disjointly into off×all, balance×off, and balance×balance, where balance means P X^(-η)≤|k|≤P X^η. The first two cost the prior factor X^(3/8−η) from HARD-HARD.md, which permits the actual bounded tag multiplier. In balance×balance use all gcd strata above in dyadic pieces. The first amount loses at most X^(3η/2) from the enlarged ranges, so its factor is ≪X^(11/32−δ/4+3η/2)=X^(29/80−δ/4). The second and third amounts are smaller, and the dyadic sums cost logarithms. This proves the stated X^(29/80) bound for the entire hard × hard inner component under the stated hypotheses. To retain the T dependence choose η=(log_X T)/10−1/16, which stays inside (0,1/16) in this range. It equates X^(3/8−η) with X^(17/32+3η/2)T^(-1/4), giving X^(7/16)T^(-1/10). The short-period and rounding amounts remain smaller uniformly since η≤3/80+O(1/log X).

At natural width a≍1/D with L_J≍D, the scale-resolved factor X^(7/16)T^(-1/10) still exceeds the baseline by a power. The projection corrections, zero-frequency deductions and literal physical atoms remain in their previous accounting. Arbitrary joint J-dependent n-leg selectors require a separate operator estimate or rectangular decomposition. For offsets bounded by B_i beyond W, the same calculation replaces (P_++P_-)W by P_+B_++P_-B_-. The increased reciprocal-phase cost may exhaust the improvement. There is no whole-window or Boolean assertion.

## Replay

Run python3 -IB check_shared.py in this directory. It uses the pinned native physical rows, original angular gate, hard q prefixes and literal endpoint controls, both phase classes, and the actual unequal powers at 59. It checks true balanced translated residues of gcd p and unequal exponents (2,1), both original inverse phases and exact normalized Fourier convolution in the cyclotomic ring. It also checks coincidence and noncoincidence for equal translated residues within the same physical layer, both sides of the short/long common-time-period cutoff, and the coalescence and vanishing unit gate at the inherited prime 59.
