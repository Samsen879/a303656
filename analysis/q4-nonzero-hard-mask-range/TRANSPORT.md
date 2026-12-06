# Q4 d=65. Order-zero trace transport and cross-alias near collisions

## Result

The exact private Kloosterman change of variable linking the two order-zero endpoint harmonics need not compare any modes in the original neighborhoods. On the native rational-edge controls below its image misses both neighborhoods, uniformly across the balanced aliases under the congruence test. Exact coincidences across different CRT alias grids are absent on a nearby native alias pair. Nonetheless that pair has ≫X^(67/80) near coincidences in each neighborhood at physical resolution 1/T, and the actual deterministic endpoint-weighted time Gram on these pairs remains of size ≫ω⁴T after an explicit unit rotation. Thus deleting exact coincidences does not provide the remaining separation. The missing estimate is an arithmetic correlation of signed completed traces with these weights. No lower bound on the signed arithmetic aggregate is asserted.

Use [Samsen879/a303656 at the frozen commit 21ca85cc4eb2058ea165ceedabeb60425532a54d](https://github.com/Samsen879/a303656/commit/21ca85cc4eb2058ea165ceedabeb60425532a54d), verified read-only. Keep the setup of ORDER-ZERO.md on the same fixed-angle, fixed-CRT hard h interval, with both actual endpoint amplitudes nonzero. In particular use the same physical q_j and hard q prefix, both literal physical endpoints, the full shifted 59-adic layer in either phase, the exact rounded-affine hard masks, and the actual 53/77 carrier. Write \(h_L=Lk_0\), \(h_R=L(k_{\rm last}+D)\), so \(h_R-h_L=M B_h\). Neither frequency is changed. On the rational-edge controls the true two hard difference-arc edges are \(\alpha_-=-1/R_0,\alpha_+=1/R_0\), \(R_0=\lfloor X^{1/40}\rfloor\), as in the pinned native replay. They are separate from the literal physical vertical endpoints. We also state a test for other actual real edges without changing them.

Let \(d_r\) be the actual time step, \(z\) its integer time parameter on the literal block. Use a fixed shared translated \(p^a/p^b\), \(a>b\), or no shared translated prime, and private coprime \(q_i\asymp P\) with unit time slopes. Work in the subslice with \(h_Lh_R\) a unit on both private moduli. The true period is \(S=S_0Q\) with \(S_0=p^a\) (or 1) and \(Q=q_+q_-\). The two neighborhoods \(\mathcal B_\pm\) are the actual intervals in \(t/S\) about \(\gamma_i=d_r(53/77-\alpha_i)\pmod1\), with widths \(\asymp A/T\). Here \(T\asymp X^{4/5}\), \(K=X^{1/5}\), \(P=X^{3/16}\sqrt T\), and \(A=P/\sqrt X\). No extra cut replaces either neighborhood.

## Exact private transport and its image

On \(Q\) the signed dual character has the form \(B/(z+b)\) by CRT, with \(B\) a unit. For example \(b_i\equiv Q_i(0)\overline{d_r V_i}\pmod{q_i}\); place these two shifts in \(b\bmod Q\). The nontrivial signed coefficients from the two private factors determine \(B\). With \(\lambda=\overline{S_0}\pmod Q\) the exact private completed factor is
\[
 C^{\rm priv}_h(t)=e_Q(-\lambda t b)K_Q(\lambda t,\lambda h B).
\]
The original shared factor \(C^{(0)}_h(t\bmod S_0)\) still multiplies it, with its full prime powers. At either endpoint harmonic the two private conditional subtractions make no change, since \(h_L,h_R\) are nonzero of size O(K) and are not multiples of the private moduli.

Write \(t'\equiv h_R\bar h_L\,t\pmod Q\). Rescaling the Kloosterman variable gives the exact relation
\[
 C^{\rm priv}_{h_R}(t)=e_Q(\lambda(t'-t)b)\,C^{\rm priv}_{h_L}(t').
\]
One may keep \(t'\equiv t\pmod{S_0}\) when lifting the comparison, without altering the private formula. The original shared factors at \(h_R\) and \(h_L\) must still be inserted at their respective values. In particular the proof never divides by a shared factor that might vanish. The condition \(h_Lt'-h_Rt\equiv0\pmod Q\) is necessary for this unit-rescaling transport, independent of how the shared residue is treated.

For \(t/S\in\mathcal B_i,\ t'/S\in\mathcal B_j\) the test is
\[
 \mathrm{dist}_{(1/S_0)\mathbb Z}
   \big(h_L\gamma_j-h_R\gamma_i\big)
 \ \le\ O\big((|h_L|+|h_R|)A/T\big).
\]
Representatives modulo one do not affect it. At the rational hard edges the contribution from \(d_r(53/77)(h_L-h_R)\) is integral because \(M\) is a multiple of 77. Write \(\alpha_i=\sigma_i/R_0\) with \(\sigma_i=\pm1\). If
\[
 R_0\nmid S_0 d_r(\sigma_i h_R-\sigma_j h_L)
 \quad\text{for all four }(i,j),
\]
then the displayed distance is at least \(1/(S_0R_0)\). This exceeds the width error by a power since \(K A/T=X^{-41/80}\) while \(1/R_0\asymp X^{-1/40}\). The transport therefore has no match between the true windows on such a slice. The congruence test involves only the actual edges, step and two h endpoints, so it is uniform across the aliases at that row and shared period. It is checked on both phases and both unequal 59-adic layers by the replay. It neither changes the 53/77 origin nor presumes separation for all real choices of edge.

For arbitrary actual edges or if the congruence fails there are still at most \(O(1+Jg/K)\) possible transports in the four window pairs, where \(J\asymp SA/T\), \(g=(h_L,h_R)\). On any pair of unwrapped intervals the range of \(h_Lt'-h_Rt\) has width \(O(KJ)=o(Q)\), hence at most one multiple of \(Q\). On that line integer solutions advance by \(h_L/g\) and \(h_R/g\) in the respective coordinates. This is an obstruction to the private dilation comparison within the true windows. It makes no claim that unrelated Kloosterman values at two modes cannot correlate.

## Exact coincidences across different grids

At fixed shared period, for distinct denominators \(S,S'\), equality of physical frequencies \(t/S=t'/S'\pmod1\) implies \(S/(S,S')\mid t\). Equality of the h-rescaled frequencies \(h_Rt/S=h_Lt'/S'\pmod1\) imposes \(S/(S,S')\mid h_Rt\), with the symmetric condition on \(t'\). If the private factors are distinct primes (or prime squares with the same exponent across the family), any alias with a genuinely different unordered private pair misses at least one whole private prime factor of its own modulus. Since the incident harmonic is a unit there, t must be a multiple of a full private factor of size ≍P. Each true neighborhood contains at most one multiple of each such factor because \(J=o(P)\). Thus all modes in this alias involved in exact coincidence with any different unordered private pair are among O(1) exceptional t. This is a count of modes in the original sum, not of how many possible partners each mode can have.

Those exceptional contributions of the two literal endpoint harmonics can be removed at the natural-width budget. On the true hard support \(|a(z)b_\eta(z)|\ll\omega^2\) for the two harmonics by ORDER-ZERO.md, so \(|\widehat{a b_\eta}(t)|\ll\omega^2 T/S\). The signed complete bound gives \(|C_\eta(t)|\ll_\epsilon P X^\epsilon\) on this unit-private family, with fixed shared factor. Summing the O(1) modes per alias and O(XP²) aliases, and restoring \(P^{-2}T^{-1}\), gives \(O_\epsilon(\omega^2 X^{1+\epsilon}/P)\) before the original final \(X^{-1}\). This is \(X^{-23/80+\epsilon}\) times the raw target \(K\omega^2\sqrt X\). This pays only these exact-coincidence modes of the two endpoint harmonics. Same-lattice duplicates are not removed by this argument.

## A native pair with resolvable weights and unresolved near frequencies

Take two nearby native alias pairs in the fixed \(p^2/p\) shared case. Choose \(y_+=y,\ y_-=2y+C\) with \(y\equiv1\bmod M,\ v_p(y)=2,\ C\equiv-1\bmod M,\ v_p(C)=1\). Set \(y'_+=y+\Delta,\ y'_-=2y+C+2\Delta\), \(\Delta=M p^3\) fixed. Choose \(y=MP+o(P)\) with both exact shifted unit and slope tests at one actual r, and with both h endpoints units on the private factors. This is possible by the same elementary finite-prime sieve as NATURAL-TAG.md: at any prime outside \(Mp\), exclude the roots of the four linear forms \(y,y+\Delta,2y+C,2y+C+2\Delta\) as needed. The primes in the fixed gcd tests can likewise be excluded. More explicitly impose coprimality of the first private factor of either pair with \((C/p)((C+2\Delta)/p)((C-2\Delta)/p)\), by excluding a zero of its own linear form modulo those primes; this ensures the within-pair and cross-pair gcd claims. All primes outside \(Mp\) are at least 17, so four forbidden classes cannot exhaust them. The allowed proportion is \(X^{-o(1)}\), with inclusion–exclusion error \(X^{o(1)}\), since the integers being sieved have polynomial size. Keep the original x choices in the legal M-class. The two balanced k pairs differ by the fixed displacements \(\Delta k_+=-p^3,\ \Delta k_-=-2p^3\).

For each sign the corresponding private factors of the two pairs differ by \(Mp\) or \(2Mp^2\) and are relatively prime; the cross-sign common factors divide the fixed integers just excluded. The two full periods \(S,S'\asymp P^2\) thus have gcd \(p^2\). For either ordinary or h-rescaled exact equality, t would be a multiple of its entire private modulus and \(t/S\in (1/p^2)\mathbb Z\). On the pinned rational edges both neighborhoods miss this grid. If \(p^2 d_r(53/77)\) is not integral, there is a fixed rational gap as the edge offset tends to zero; if it is integral, the nonzero \(d_r/R_0\) offset exceeds the arc widths. The replay checks the former case on the native step, including the exact large private factors in both periods.

In either actual neighborhood take t/S in an interior subarc of comparable width, so there are ≫\(SA/T\) t. For each of them there are ≫\(S'/T\) t' in the *same* true neighborhood with
\[
 0<\|t'/S'-t/S\|\le c/T
\]
for any fixed sufficiently small positive c. This follows just from spacing \(1/S'\); equality has just been excluded. Thus there are ≫\(X^{37/80+3/8}=X^{67/80}\) pairs. These frequencies are much closer than the original physical hard block can resolve by pure Fourier separation.

The deterministic weights also fail to separate them. Write \(a,a'\) for the actual two time weights. The rounded-affine endpoints of a leg are \(\lambda_i Q_i+O(W)\) including the actual rounding. For the fixed \(\Delta k_i\), its two numerator terms under \(k_i\mapsto k_i+\Delta k_i\) both gain the same \(e(-\Delta k_i\lambda_i)\) up to \(O(1/N)\). In fact their phase errors are \(O(|\Delta k_i| W/U)\). The two denominators change by relative \(O(1/P)\) uniformly on the fixed natural tag band. The exact tag, frozen x factor and hard arc stay in the expression. Therefore, with the original minus conjugation, uniformly on the hard block
\[
 a'(z)=E_\Delta a(z)+O(1/N),
 \qquad E_\Delta=e(-\Delta k_+\lambda_++\Delta k_-\lambda_-).
\]
This estimate only compares the exact masks; it does not replace them. Both pairs are in the nondegenerate ratio slice, so \(\sum_{z\ {\rm hard}}|a(z)|^2\gg T\) by the four-corner and two-edge calculation in NATURAL-TAG.md. The true near-centre rounded masks and hard time interval are the same. The endpoint coefficients \(b_{h_L},b'_{h_R}\) are the exact ones in ORDER-ZERO.md, hence constant nonzero multiples of \(\omega^2\) up to \(o(\omega^2)\) uniformly on the block; their constants are precisely the left and signed forward-right reference phases, with both physical endpoints.

Consequently the signed time Gram
\[
 \sum_{z\ {\rm hard}}
    a(z)b_{h_L}(z)\,
       \overline{a'(z)b'_{h_R}(z)}
       e\!\left((t'/S'-t/S)(z-z_*)\right)
\]
has real part ≫\(\omega^4 T\) after rotation by the conjugate unit phase of the product of the two reference coefficients and \(\overline E_\Delta\). Here \(z_*\) is any actual reference time in the block; the omitted phase of translating the origin is another fixed known unit. The proof is to use the pointwise error bounds and the inequality \(\Re e((t'/S'-t/S)(z-z_*))\ge1/2\) for sufficiently small c. The leading term is the positive fixed-phase integral of \(|a(z)|^2\) over the actual hard times, with total error \(o(\omega^4 T)\). With normalized Fourier factors the lower bound is \(\omega^4 T/(SS')\), of the same size as the corresponding diagonal scale. This is a signed geometric Gram estimate for the **actual endpoint weights**. It contains no Kloosterman coefficients and provides no lower bound for a Gram with their signs inserted. In particular a large sieve based on simply dropping exact collisions cannot give a saving here. It would need cancellation of the original signed arithmetic weights on these unresolved near coincidences, or a different mechanism involving the other harmonics of ORDER-ZERO.md.

## Closing the zero-trace loophole on an analytic subslice

The nearby construction can be made with all four private factors squarefree. This is an existence refinement, independent of the finite composite-period replay. In the fixed initial y progression each private quotient is an integer linear form with unit slope at every prime outside \(Mp\). Retain the same forbidden gcd classes, which involve primes dividing a polynomially bounded product of the h endpoints, slopes, shifted moduli and fixed cross differences. For each prime \(\ell\le Y=(\log X)^{1/2}\) outside \(Mp\), also exclude the at most four residue classes mod \(\ell^2\) on which one private quotient is square-divisible. The loss in local density from these additional conditions is \(1-O(\ell^{-2})\) times the previous density, since the earlier exclusions cost at most \(4/\ell\) and \(\ell\ge17\). The product is bounded below by a positive constant. At the finitely many primes of \(Mp\) the four private quotients are already units. The earlier gcd density is \(\gg(\log\log X)^{-C_1}\) for a fixed \(C_1\): split its prime product at \(\log X\), use the classical prime Mertens bound below it and the polynomial bound on the number of divisors above it.

Expanding these finitely many congruence exclusions gives \(X^{o(1)}\) terms and hence \(X^{o(1)}\) counting error. Use a y interval of length \(\asymp P/\log X\) so both alias ratios tend to the ones claimed above. Writing \(V_y\) for the length in the initial progression coordinate, the number affected by a prime \(\ell>Y\) with \(\ell^2\) dividing a private quotient is \(O(V_y/Y+\sqrt P)\): for each linear form and each \(\ell\ll\sqrt P\) count one congruence class with \(V_y/\ell^2+1\) points. This is \(o(V_y(\log\log X)^{-C_1})\). Therefore simultaneous squarefreeness is compatible with every previous native condition.

At a private prime, a classical Kloosterman sum is never exactly zero, even for a zero coefficient. Its polynomial in a primitive prime root has degree at most \(\ell-1\) with nonnegative integer coefficients of total \(\ell-1\), so it cannot be a multiple of \(1+X+\cdots+X^{\ell-1}\). Multiplicativity gives nonzero private factors on the squarefree subslice. At the full shared \(p^2\) each endpoint's time function is nonzero on its unit domain, so its finite Fourier transform has a nonzero residue class; use that class separately on the two grids. Both near-frequency grids now have spacing \(p^2/S\) and \(p^2/S'\), and the \(\gg X^{67/80}\) count in each neighborhood still holds with fixed constants. Thus the deterministic coherence can occur with both exact completed coefficients nonzero. No quantitative lower bound for their magnitudes or for their signed arithmetic correlation is inferred.

## Remaining signed compensation

For the homogeneous prime or prime-square alias family in the exact-coincidence payment, let \(E_{x,k}\) denote just the removed exceptional private-multiple modes of its two endpoint harmonics. A sufficient remaining fixed-row bound, after removing their paid contribution, is
\[
 \left|\sum_{x,k}
 \left[
 \sum_{\substack{t\in{\cal B}_{x,k}\\t\notin E_{x,k}}}
      \big(\widehat{a b_{h_L}}(t) C_{h_L}(t)
           +\widehat{a b_{h_R}}(t) C_{h_R}(t)\big)
 +\sum_{t\in{\cal B}_{x,k}}
      \sum_{\eta\bmod S,\;\eta\notin\{h_L,h_R\}}
         \widehat{a b_\eta}(t)
         1_{q_+\nmid\eta}1_{q_-\nmid\eta}C_\eta(t)
 \right]\right|
 \ll_\epsilon K\omega^2P^2 T\sqrt X\,X^\epsilon.
\]
Here \(b_\eta\) is the exact moving-cut coefficient from ORDER-ZERO.md and every \(S\) is the actual full period of its alias. In the nearby composite pair the exact-coincidence set between those two grids is empty. The weighted Gram obstruction identifies nonorthogonality of their surviving real-frequency modes; it says nothing about cancellation of their completed arithmetic traces. There is no payment here for this remaining order-zero aggregate or for the signed near sum.

## Replay

Run python3 -IB check_transport.py. The inherited controls verify the literal vertical endpoints, rounded-affine masks, exact order-zero harmonic shifts, and both original neighborhoods. The new checks certify the four-edge dilation veto, the CRT phase on the exact two private factors and the full shared power, two legally translated close alias pairs with distinct full periods, and rational near-frequency certificates in both original neighborhoods. The analytic argument gives the many-mode count and the weighted Gram lower; the replay verifies the exact native parameters and performs no enormous arithmetic moment.
