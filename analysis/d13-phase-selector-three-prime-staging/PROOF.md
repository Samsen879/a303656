# Exact phase selection and a staged hard-prime join for D=13

## Height selection for a proposed split

Keep the original dimensions and directions. Let B=3^92378, C=3^22610, A=(B-C)/2 and S=(B+C)/2. Write ab=A and dt=S. The frozen ordinary upper limit is V=floor(sqrt(2B^2+25)). The signed Gaussian formulas give the exact budget
\[
(13a-b)^2+(13d-t)^2=26(U-B)\leq H=26(V-B).
\]
For either axis let D be its product A or S. With the other axis fixed and residual budget K>=0, replace sqrt(K) by j=floor(sqrt(K)). Monotonicity of x -> 13x-D/x gives the exact positive integer interval [L,R] obtained by rounding the two endpoints
\[
\frac{\sqrt{j^2+52D}-j}{26},\qquad
\frac{\sqrt{j^2+52D}+j}{26}
\]
inward. This equivalence applies when the coordinate is an actual divisor of D, so 13x-D/x is integral. The lower strict bound U>B remains in the native test.

Both intervals satisfy R/L<4 whenever nonempty. In fact V<3B/2 because B>10. Also A>4B/9 and S>4B/9 because C<B/9. Hence 16j^2<=16H<208B<468D. Substituting into the real endpoint ratio gives (\sqrt{j^2+52D}+j)/(\sqrt{j^2+52D}-j)<4. Integer rounding can only decrease that ratio.

Now fix the product w of all stock factors other than a capacity-one atom f, and fix a possible phase e of 3. A proposed proper component h of f is height eligible precisely when
\[
\left\lceil\frac{L}{w3^e}\right\rceil\leq h\leq
\left\lfloor\frac{R}{w3^e}\right\rfloor .
\]
Divisibility and the atom allocation are separate hypotheses. If both h and f/h are at least 4, any passing h certifies that the old choices 1 and f both fail height at that same phase and backbone. This gives a strict phase gain at that fixed backbone, with no assertion about other stock choices. For any fixed component, the interval admits at most two exponents e because three distinct powers of 3 have ratio at least 9. If the intended comparison allows the old components to change phase, explicitly test their at-most-two possible phases. For endpoints-only charts that test consists of evaluating the two endpoint choices directly.

The 3-head further restricts what a split can gain. Both A and S have valuation m=22610 at 3. An endpoint exponent on an axis gives exactly one unit among its coordinate and complement. An interior exponent gives none. Since 169=1 mod 3 and 26U=1 mod 3 for the required U=2 mod 3, exactly one of the two axes must be at an endpoint. Thus a 3-free plus split cannot create an interior plus phase while the minus phase is interior. For a backbone known only to lie in [w_min,w_max], the wider component interval from ceil(L/(w_max*3^e)) to floor(R/(w_min*3^e)) is a certified necessary condition for the entire backbone range. Exact novelty is certified at an actual backbone. To certify the latter, apply the local root and digit test below at the indicated height-admissible allocation. Both known physical seven-row plus coordinates were tested against all 37 whole atoms as a small authentication check. They use only whole atoms within their capacities, so these controls supply no new proper split. No new atom was opened in this work.

## Sparse join with arbitrarily many hard primes

Let p_1,...,p_r be distinct odd row primes, all prime to 26, the signed orientation modulus 13 and the plus product S. Each query has one minus axis, one fixed scale s and two lists of positive half-products x_i,y_j with d=s x_i y_j dividing S. Keep distinct indices even if their residues coincide. Use certified log enclosures or any equivalent outward height bounds. At a prime p, with M=169a^2+b^2, admissible d^2 residues are roots that are nonzero squares of
\[
169z^2-(26\epsilon-M)z+S^2=0\pmod p ,
\]
for the required values epsilon of U modulo p. On each such root, the prescribed 0/1 valuation pattern at p is checked by the first-order expansion of the trace residual in the digit of z modulo p^2. As in the preceding signed-join proof, unit roots permit the same exact digit pullback to d. Record the allowed digits or their exclusion sets. In D=13 the orientation at 13 is the unsquared residue d=-2S/(3b) mod 13, and the 64-head and exact Gaussian integrality remain required.

Choose any subset J of the hard primes as the front of a staged join. Index the left list by the unsquared orientation and the squared residues at J. Keep the rest of the coordinates as payload. For each retained right record and each projected target at J, the multiplicative group law gives the single required bucket after dividing by the scale and the right key. Slice that bucket by the paired height enclosures. For a remaining index, evaluate the missing prime gates on its payload. On a full match reconstruct the literal coordinate and evaluate the complete native conditions. Using full residues modulo p^2 as payload allows digit checks before reconstruction. Using base residues alone is also complete if the exact digit tests remain in the terminal verification.

Completeness follows since a true pair has one projected target, one compatible indexed bucket and an intersection of the outward enclosures. The rest of the local tests use exactly that pair's residues. Conversely every reported terminal point has passed the original predicates, including exact height, both heads, seven valuation columns, 42 inert conditions, and the two signed Gaussian products. No assumption of independence between primes or stock products enters the argument. The independent signs at every odd hard prime are quotiented only there, never at 13. For a compatible folded target there are exactly 2^r raw base targets under the unit hypotheses, regardless of the stock support.

Here is an explicit work bound. At phase theta let R_theta be the number of right records retained after the necessary one-sided height cut, and let T_theta(J) be the product of the allowed base root counts for the front coordinates. Let E_theta be the number of candidate left records inspected after any indexed bucket range slice, and C_theta the number passing the paired height bounds. With a hash dictionary, the number of residue probes is exactly sum R_theta*T_theta(J). The number of missing-coordinate base tests is at most sum (r-|J|)*C_theta, plus the explicitly accountable work of any digit tests. For maximum bucket size b, E_theta<=b R_theta*T_theta(J). A sorted interval slice adds at most O(log b) comparisons per hit but may reduce E_theta; both its construction and right sorting use O((N_L+N_R) log(N_L+N_R)) comparisons. Storing r coordinates uses O(r(N_L+N_R)) words of coordinate-sized storage. These are word-operation bounds with per-modulus arithmetic accounted separately. Choosing a small J avoids the Cartesian product over all primes when its buckets are sparse and narrow. The b or C_theta dependence is essential because a front projection can place all left words in the same bucket. With J the full prime set one recovers the original fully folded join.

## Actual three-prime replay on the existing split

The verifier reuses exactly the 72 phase/component cases of the frozen split-29 family. They consist of the existing 18 admissible one-factor minus anchors, either endpoint plus phase and either of the two proper components of atom 29. The half-list sizes are 786432 and 131072. The tested primes are P=956353, Q=5301533 and W=5501. Using J={Q}, including the signed orientation, gives 780004 occupied left buckets with maximum size 3. The occupancy counts are 773580 buckets of size 1, 6420 of size 2 and 4 of size 3.

The common right height screen retains 30479 right phase records. The Q-first join uses 84670 probes and inspects 2116 raw bucket records. Exactly four survive the paired height bounds. An independent full-three-coordinate index has an injective left key and makes 596064 probes on the same right phase sets. Its terminal list and that of the staged join are both empty. The four Q survivors even fail both remaining hard primes separately at base precision. There are eight missing-coordinate reads in the staged replay. This statement concerns a specific sparse authenticated stock and does not predict density or performance on the full D=13 domain.

All four Q survivors were reconstructed as actual ordinary-height integers and satisfy the exact seven-cell Q valuation pattern. The height selector verifies that neither old choice for atom 29 can use the identical backbone at either endpoint plus phase. The low 32 bits of U identify the four controls as 1198448091, 2104726299, 3116554459 and 451996315. The first three pass all 42 inert tests. The last fails the third test row at 23. The replay also checks the two known seven-row positive controls, the original three-row height failure 42623835, and the known two-hard-row height failure 3486667867. All systems are in the original signed orientation. The calibration supplies earlier hard-row evidence for the existing split only.
