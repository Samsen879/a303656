# Q4 d=65. Endpoint Fourier cost at the natural hard-tag width

## Result

The exact two hard leg differences and the original hard tag can retain Fourier ℓ¹ cost X^(7/160) on a long balanced pair at T≍X^(4/5). This cost occurs on the actual joint time-period lattice, after signed integration in the common tag frequency and with both hard difference-arc ends present. It is an obstruction to a bound using only the supremum of the completed arithmetic coefficients and cancellation internal to the endpoint weight. It is not a lower bound on the signed arithmetic sum.

Use the original d=65 same-q family, the two distinct phases 73 and 181, hard physical prefixes q_j≤u, literal vertical endpoints Z and Z+H, the original h' and angular gates, and the 53/77 twist. Keep the unequal 59-adic shifted layers (2,1) or (3,2) on their literal congruence classes. The prescribed cuts below are one admissible native dual-near rectangle with a central hard tag, chosen before any Fourier manipulations. More generally the proof applies to central tags with affine ends within O(W) of the sum of the two leg centres and cardinality ≍W. It does not cover arbitrary joint masks or infer pointwise cancellation.

## The native rectangular cut and coefficients

Fix a retained physical row j and the original angular pair at a nonzero h'. Put N=sqrt X, U=X^(1/4)T, W=U/N, P=X^(3/16)sqrt T, and A=P/N. Use a positive hard synchronous block r in an interval of length ≍T with r≍T. For the stated obstruction take T≍X^(4/5). On the Pell native rows V_+/V_-=1+o(1): indeed V_± is the same fixed common factor times p U_x ∓ U_y in the notation of the row construction. Both V_i≍X^(1/4), m_i≍N, and Q_i=m_i+V_i r≍U. Use u_r as the integer parameter on the fixed original progression r=r_*+d u_r, d=59^(e+1), where (e,f)=(2,1) or (3,2). Use the true hard interval in u_r. Write λ_i=ell_i/m_i and ξ_i=λ_i Q_i. The near rectangle and tag are literal integer intersections of
\[
 [\xi_i-W/2,\xi_i+W/2],\qquad
 [\xi_++\xi_- - W/8,\xi_++\xi_-+W/8].
\]
The tag condition remains J=n_++n_- and is never substituted for a leg condition. A small fixed constant c>0 gives the natural tag band |θ|≤a=c/W. The leg intervals stay in one original representative period. The proof works equally with fixed comparable constants in the widths and offsets if the separated-corner condition below holds.

Use original x_i in their class 1 mod M and aliases k_+=-(1+o(1))P, k_-=-(2+o(1))P. For an exact shared-power example pick a fixed prime p_0∤M·59·h'·V_+V_- in an admissible unit class at one r. Take y_+≡1 mod M of exact p_0-order 2 near MP, and put y_-=2y_++C, where C≡-1 mod M and v_(p_0)(C)=1. Avoid the primes of C/p_0 in y_+, the native slope primes in the respective y_i, and the shifted nonunits at the checked r. One can prescribe y_+≡p_0² mod p_0³ and impose these exclusions by CRT, or by counting the allowed classes in an interval of size P: at most a fixed number of classes per excluded prime, and the errors from expansion of the fixed-number-of-classes prime sieve are X^ε. The product of the allowed proportions is X^(-o(1)). In these examples the excluded primes outside M p_0 are ≥17, so the classes do not exhaust a prime. In particular a lift can be found in y_+=MP+o(P) (M fixed), as in the exact replay. Then gcd(y_+,y_-)=p_0, the translated p_0 exponents are (2,1), and k_i=(x_i-y_i)/M have the claimed ratios. The joint period used for completion in u_r is the original S=lcm(n_+/(n_+,V_+d),n_-/(n_-,V_-d)) with n_i=|y_i|. In the displayed examples (y_i,V_i d)=1, so S=n_+n_-/p_0≍P²≫T. There is no change to any prime power in Q_i or n_i. There are also P^(2−o(1)) such translated pairs at each fixed admissible r and h'. To see this, choose the magnitudes independently in intervals of length P/log X immediately above MP and 2MP, in their classes 1 mod M and with exact p_0 orders 2 and 1. First choose y_+ coprime to its slope and shifted value; then choose y_- coprime to its own slope and shifted value and to y_+/p_0². The fixed congruence step is prime to each remaining exclusion after removing redundant primes of M p_0. Inclusion–exclusion gives the interval length divided by the fixed step, times a product of (1−1/p) over the remaining excluded primes, with error O(2^ω), where ω counts those prime divisors. The products and errors are X^(±o(1)), since the integer being sieved against has polynomial size and has O(log X/log log X) distinct factors. This gives P^(1−o(1)) choices in each step. If the chosen prime is allowed to vary with the sample, a good p_0 of size X^o(1) suffices throughout: include the two shifted values at the fixed r among the exclusions and apply Bertrand's postulate to bound an available prime beyond the O(log X/log log X) excluded primes. The congruence steps then also cost only X^o(1). For a full native x-class of length ≍N the same count is available for each of its choices of x_i, since x_i=o(P). Thus rarity of the separated-corner configuration does not remove the Fourier cost.

Use the exact grid identity in LOW-TAG-CORE.md. The translated arithmetic character f_h(u_r) includes all the unit projectors and the two signed inverse phases of SHARED-COMPLETION.md, on the full period S. The remainder of the weight includes the exact small reciprocal factors, the original frozen angular factors, and the two explicit hard leg coefficients
\[
 c_i(\theta_i;r)=
 \frac{e((\theta_i-k_i/Q_i)L_i)-e((\theta_i-k_i/Q_i)(R_i+1))}
 {|Q_i|(1-e(\theta_i-k_i/Q_i))},
 \qquad \theta_+=\theta,\quad\theta_-=-\theta.
\]
Conjugate the minus leg. Let g_h(u_r) be the product of the following, extended by zero off the hard r interval in one period S:
- the exact original difference-arc coefficient, including both edges a_0,b_0, multiplied by T e(53r/77) and the original smooth factor hat φ(r/X) when present;
- the exact frozen and reciprocal grid prefactors;
- P² times the signed integral of hat 1_{I(r)}(θ)c_+(θ;r) conjugate(c_-(-θ;r)) over |θ|≤a;
- the physical endpoint product E_+(q_j,h') conjugate(E_-(q_j,h')) and the original vertical cutoff weight.

Here I(r) is the same literal tag throughout. At T≍X^(4/5), the usual normalized outer smooth factor stays nonzero; in general take a block on which its modulus is bounded below and its scaled derivative is bounded. Assume the original hard difference-arc width satisfies T ||d(b_0−a_0)||→∞, as for the genuine widths ≍X^(-1/40) used in the controls or width ≍1/K. No step changes either edge. The 53/77 shift is common to both carriers.

Use the normalized S-point Fourier transform of this exact weight, and denote the magnitude of its physical vertical prefactor by V_h. Then for V_h>0,
\[
 \sum_{t\bmod S}|\widehat g_h(t)|\asymp V_h\sqrt{A}.
\]
There are two frequency neighborhoods, around d(53/77−a_0) and d(53/77−b_0) modulo 1, each of radius C_0 A/T with a fixed sufficiently large C_0. Outside their union \cal B the same sum is O(V_h log(2S)). The statement applies at each retained h' in the displayed native slice, with no change to the signs or the q prefix. The case V_h=0 has zero weight.

## Proof on the finite lattice

Divide out the constant physical vertical prefactor while proving the norm claims. First replace rounded hard ends by their affine real values *inside the endpoint exponentials*. For the two n legs the uniform error in the normalized coefficient is O(P/U). For the tag use its exact Dirichlet factor formula from COPRIME-COMPLETION.md. Moving its integer ends to the specified real ends costs O(1+|θ| W)=O(1) before θ integration. Hence the normalized weight error is O(P/U+1/W), with the true endpoints recovered after this debit. Parseval and Cauchy on the exact S-point lattice give
\[
 \|\widehat{\mathrm{error}}\|_1\ll \sqrt T(P/U+1/W)=o(1).
\]
The change in Fourier supremum is O((T/S)(P/U+1/W))=o(T/(S sqrt A)). These estimates use the original hard r support.

After the affine substitution each of the four signed leg corners has reciprocal phase β_+/Q_+ + β_-/Q_−, with β_+=-k_+ b_+, β_-=k_- b_- and b_i=±W/2. The constant phase −k_+λ_++k_-λ_− stays in the prefactor. In the θ integral the θ term of the corner is e(θ(ξ_++ξ_-+b_++b_-)); the opposite central tag carrier cancels just ξ_++ξ_-. The difference of the two chosen offsets can be absorbed in the amplitude after θ integration. Specifically, the real tag Fourier factor after removing that carrier is a positive sinc factor on |θ|≤c/W, up to the common analytic ratio 2πiθ/(1-e(-θ))=1+O(|θ|). For every corner |θ(b_++b_-)|≤c. The two grid denominators at θ differ from the denominators at zero by relative O(N/P), with the same scaled derivative bound. Therefore each integrated corner amplitude has modulus ≍1, derivative in r/T bounded, and supremum bounded. This argument uses the signed θ integral, with the same literal tag for the four terms. It also works when the tag centre differs from ξ_++ξ_- by an affine O(W) displacement and its affine length is ≍W. The exact small grid factors and T/r have bounded scaled derivatives and nonzero modulus, and the hard arc contributes its two carrier exponentials with their original signs.

For the four corners, the leading reciprocal coefficient B=β_+/V_+ + β_-/V_- has |B|≍PW/min(V_i)≍A T. The exact replay compares with PW/min(V_i) directly, since the fixed proportionality constants in V_i≍X^(1/4) need not be close to one. The difference for any two *distinct* corners also has this size. This follows from |k_- / V_-|/|k_+ / V_+|=2+o(1) and the symmetric offsets. Since |m_i|/(|V_i|T)≪N/U, replacing Q_i by V_i r for the purpose of comparing second derivatives incurs relative O(N/U). Thus every individual phase and each distinct-corner difference has second derivative of size ≍A/T² on the block, with fixed sign. In u_r the derivative is multiplied by d², a fixed constant. The standard second-derivative bound on a hard interval, followed by partial summation against these bounded-variation amplitudes, gives O(T/sqrt A) uniformly after every real linear twist. This yields the Fourier supremum bound O(T/(S sqrt A)) for the full eight signed corner/edge terms and their recovered rounding errors.

The sum of their diagonal squares on the hard interval is ≍T. Distinct-corner cross terms are O(T/sqrt A) by the same second-derivative bound, regardless of which real edge carrier they use. Cross terms with the same corner and different edges are O(min(T,||d(b_0−a_0)||^(-1))) by the geometric bound and partial summation, hence o(T). The exact rounding errors change this squared norm by o(T). Parseval now gives \|\hat g_h\|₂²≍T/S after the physical prefactor is stripped. Dividing this by the Fourier supremum gives the lower bound ≫sqrt A. Restoring V_h proves the lower bound with literal endpoint amplitude.

On the complement of \cal B the first derivative in u_r for each phase has distance ≫dist(t/S, its carrier) from integers. Its reciprocal component varies by O(A/T), is monotone by the second-derivative bound, and has no wrap in this region. The first derivative geometric bound and partial summation give the normalized estimate O((S dist)^(-1)) outside the corresponding neighborhood. Summing by distance on the actual S-grid costs O(log(2S)); rounding contributes o(1) in ℓ¹. Inside the union there are O(1+S A/T) modes. Parseval and Cauchy bound their ℓ¹ by O(sqrt A) since S≫T. These estimates give the upper and the two-neighborhood localization without evaluating a complete arithmetic period in place of the hard interval.

## Meaning for the original r,h' problem

The literal physical vertical factor also has no annular amplitude saving. Write ω=U_(Z+H)−U_Z and Σ=U_(Z+H)+U_Z for the two real radicals at the fixed physical q. The exact cross product has its carrier e((h'/L)Σ) and squared amplitude [sin(π (h'/L)ω)/(π h'/L)]². On the native wide layer ω=4H/(qΣ)≍X^(-37/120), so Kω≍X^(-13/120). On the whole retained band the amplitude is ω²(1+O(X^(-13/60))) before the specified smooth vertical cutoff. The carrier shifts a genuine h'-phase and may enter a signed mixed estimate; it supplies no size gain to a bound taking absolute values at each original h'. This observation is uniform over every retained h' and uses both literal endpoints. The physical endpoint atoms remain separate.

At T=X^(4/5), A≍X^(7/80). On the displayed native pairs, taking the supremum of the full completed arithmetic factor against \|\hat g_h\|₁ therefore retains the X^(7/160) cost even after signed θ integration. For a fixed shared prime the two neighborhoods contain O(X^(37/80)) Fourier grid points at this T, since S≍P² and S A/T≍X^(37/80). The existing balanced majorant at natural width has deficit X^(53/160) over baseline. Even dropping the curvature cost entirely would leave X^(23/80) in that majorant. These are costs of the method. There is no assertion that its arithmetic coefficients align with the endpoint weight.

For precision, with the common P²T normalization used above and complete coefficients C_{x,k,h}(t)=∑_{u_r mod S} f_h(u_r)e(tu_r/S), a sufficient remaining fixed-row signed estimate for the balanced part is
\[
 \left|\sum_{h'\ {\rm retained}}\sum_{x,k\ {\rm balanced}}
        \sum_{t\bmod S(x,k)} \widehat g_{x,k,h}(t)\,C_{x,k,h}(t)\right|
 \ll_\epsilon K\,\omega^2 P^2 T\,\sqrt X\,X^\epsilon .
\]
For the nondegenerate centred long-period pairs, all but O(log(2S)) of the endpoint Fourier ℓ¹ budget lies in the two indicated neighborhoods, with S and the cut phases retained for each pair. This identifies which part needs a mixed arithmetic estimate. The off-neighborhood envelope bound alone also leaves a power deficit at natural width. No unsigned norm lower bound here is a lower bound on this signed sum, or on the original Boolean remainder.

## Replay

Run python3 -IB check_endpoints.py in this directory. The algebraic replay checks native balanced translated pairs with exact unequal powers and long period, four reciprocal corners and their nondegenerate curvature conditions, the exact affine carrier and integer rounding, natural-width tag admissibility, and the literal vertical window bound. The included pinned seed checks the two physical phases, original angular gate, 53/77, hard q and literal vertical endpoints. The finite checks certify the input to the analytic Fourier argument rather than enumerating its exponentially large S-grid.
