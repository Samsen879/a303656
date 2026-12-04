# Positive product convolution for three genuine partial transfers

The fixed receiver is the complete integer with tag 1694572635. The source of the receiver, the signed endpoint cuts and the stock are pinned in sources.json. The public upstream receipt is #3570 at 10735c66c4be74b6ab104a4b3ae01f8bc9554864. The frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d.

## Exact convolution and pruning gaps

Let T_i(s) be the finite set of positive rational multipliers in an independent stock group with state s in an associative monoid. For example, use the sum of degrees, the product of unit residues, and a literal donor-mode tag. “Independent” means that every combination represented in the join is permitted by the underlying stock allocation. If an ownership rule couples choices, carry that rule in the state or restrict the matched cells before using the product bounds. The cell bounds still give outer bounds after dropping an ownership rule, and exact endpoint attainment can fail.

At state s the exact support of a two-group join is the union of T_1(u)T_2(v) over uv=s. For each nonempty matched pair, with extrema l_1,h_1 and l_2,h_2, independent choices attain l_1 l_2 and h_1 h_2. Positivity makes these the minimum and maximum. Taking the minimum of these lower endpoints and maximum of the upper endpoints therefore recovers exact join extrema. The final gap test is relative to the chosen partition, and an earlier flattening can remove its power. This identity commutes with further convolution and with projection by a state-monoid homomorphism. Thus it holds for any number of groups, any parenthesization, and either order of projection and convolution. Cartesian multiplicities are found by multiplication within cells and addition across disjoint cells; they count assignments, including any multiplicative collisions.

For an inclusive physical target [L,H], keep one interval [l_1 l_2,h_1 h_2] per compatible cell. If [L,H] misses their union it contains no actual product. In particular if every cell lies strictly below or strictly above, joining all cells into one hull can conceal an exact gap even though both global extrema are exact. For a proposed positive prefix x, the union of the intervals [L/h_s,H/l_s] over compatible suffix states contains all prefixes that can reach the target. Its complement is safe to prune. An intersection with an interval hull is still a necessary test. A physical extremizer or a true interior multiplier requires reconstruction, and all remaining original arithmetic then still applies.

## Native charts and exact height

Put j=3^22609, g=3j, B=3^92378, A=(B-g)/2, S=(B+g)/2, A0=A/g, F=f34, G=f36 and N=S/(gFG). The two pinned seed constructions are in replay.py. The F chart uses (a,b,d,t)=(j alpha,3 beta,g F z,G K), (e,k)=(z,K), and the G chart uses (a,b,d,t)=(3 beta,j alpha,G K,g F z), (e,k)=(K,z). Here z=N/K, alpha beta=A0, and each chart keeps its original actual K fixed. In the F chart K=1 modulo 96.

In each seed, beta owns the full product of three disjoint true donors:

- Phi_54(3) = 19441 × 19927.
- Phi_18(3) = 19 × 37.
- Phi_19(3) = 1597 × 363889.

The verifier tests each factor for primality and all three donor products for exact ownership. Alpha owns a separate frozen copy of 19. In the three-partial chart precisely one prime from each donor moves to alpha. The other movable inventory consists of the actual disjoint, odd, 13-unit whole cyclotomic blocks fully owned by one of the seed axes, as reconstructed by replay.py. All other factors are frozen. Eight literal donor modes follow by convolution of the three two-choice tables; each mode is checked against the rational multiplier 1/D, where D is the product of the removed primes. No prime support outside the stated chart is classified.

The verifier reconstructs both inclusive original cuts. For the beta cut, the positive root solving b−13a=L is (sqrt(L²+52A)+L)/6 for F and (sqrt(L²+52A)−L)/78 for G. The first increases with L and the second decreases. The replay takes exact directed integer roundings at both original endpoints. It also checks the fixed t and positive T=t−13d. For seed beta_0 the original beta range is entirely contained in (0.9 beta_0,1.1 beta_0). For a movable whole block C_i=Phi_i(3) of degree w_i, write C_i=3^w_i Q_i. Then beta/beta_0 = 3^delta rho/D, where delta is the signed even degree sum and rho is a product of appropriately signed Q_i. Independent minima and maxima give exact rational bounds on rho. For 3^m ≤ D < 3^(m+1), the replay verifies 1/8 < 3^m rho/D < 6; hence delta−m ≤−2 or ≥2 misses the physical cut. The remaining degree checks use exact rational arithmetic.

## Orientation, the joint residues and controls

Let P0 be the seed product of movable whole factors in beta. In a particular donor mode put C=beta_0/(P0 D); let X,Y be the products selected for beta from the two independent halves of the whole stock. Then beta=CXY and XY must lie in [ceil(beta_min/C),floor(beta_max/C)]. All transfers are odd and 13-units. The mod-2 orientation therefore stays fixed. The mod-13 orientation is equivalent to t=5b modulo 13, with b and t units. The seed has the correct orientation, so the new relative beta multiplier must be 1 modulo 13 in either label, which is exactly XY=P0 D modulo 13.

The fixed-receiver identity 169a²+b²=26U−169d²−t² gives the exact permitted beta addresses at 577 and 97 through alpha=A0/beta modulo the respective prime. Both primes are coprime to A0 and each C. The residue test for XY therefore uses multiplication by C inverse at the relevant prime. This residue requirement is imposed together with the modulo-13 direction and the exact interval. Any genuine original point must meet all these tests regardless of the further ordinary integer constraints.

At 577, F gives 10 matched cells, of which nine are excluded by the exact physical interval. G gives 18 matched cells, of which 15 are excluded by that interval. The four remaining cells are in three donor modes. Under the joint 577 and 97 residues none of those modes has a matched cell. This excludes every allocation in the specified three-partial charts, for both labels.

Two controls distinguish geometry from the receiver. A literal actual allocation for F removes (19927,37,363889), and one for G removes (19441,37,363889). They pass both original interval cuts, the Gaussian orientation and the fixed receiver's mod-577 condition. Each has the literal stock quotient ek=N and both signed Gaussian norm identities at its own reconstructed receiver U′. The G allocation also meets the ordinary height at its own U′. The F allocation exceeds that height and supplies a control for using the two endpoint cuts without the fixed-receiver equation. Both have U′ different from U and fail the additional mod-97 condition. Neither is a fixed-receiver witness.

A separate F gap at the mode (19441,37,363889) and degree 24 has one exact cell entirely below the physical interval and one entirely above it. The coalesced hull contains the entire interval. The receipt pins the four signed-gap boundaries by hash of their hexadecimal values. These controls show why retaining matched cells matters even if the coalesced extrema are attained.

## Cold replay

Materialize the five public source files identified by commit, path, blob and SHA-256 in sources.json, in this order: axes, bridge, phase source, the #3570 receipt, compact stock. No search data or raw archives are included.

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json STOCK.txt > replay.out
cmp replay.out receipt.json
~~~

The checker uses only the Python standard library and the pinned phase source. It reconstructs the complete U and checks both heads, the ordinary height, all 49 exact valuations and 42 inert tests at U. It verifies each literal control under its own reconstructed receiver and checks the discrepancy from the fixed U. The exclusion concerns only the two declared stock charts and proves no claim about arbitrary D=13 allocations.
