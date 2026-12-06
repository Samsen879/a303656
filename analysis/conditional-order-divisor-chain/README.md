# Couple conditional exponent orders along complete-modulus divisor chains

A303656 frozen base 21ca85cc4eb2058ea165ceedabeb60425532a54d. This is a reusable estimate for conditional label collisions, not a new numerical window cap. It strengthens the single-axis conditional read in #2418, separately from the prior terminal budget.

Fix one native phase. Write its label as c3·9^u+c5·(5^18)^v, with the two phase exponents independent. Let C_d be the congruence of two independently drawn labels modulo d. Each coefficient is a power of the same prime as its own axis, so eventual periods are the precise periods of the scaled read, also at the nonunit coordinates. Use the eventual uniform law first. For an anchor modulus P, let o_i(d) be the eventual axis period on the complete modulus d and K_i(d)=o_i(d)/gcd(o_i(d),o_i(P)). For every divisor chain 1=d0|d1|…|dL=m,
$$
\Pr(C_m\mid C_P)\le\prod_{j=1}^L
\frac{1}{\max_i\{K_i(d_j)/K_i(d_{j-1})\}} .
$$

Condition on the four exact anchor phase exponents modulo their anchor periods, not only on the occurrence of equality. Fix the full second draw. The two first-draw exponents are still independent uniform lifts of their respective classes. Refine both reads at each divisor. Given exact prior reads, the new read has K_i(d_j)/K_i(d_{j−1}) equally likely choices on each axis. Fix either axis. Equality modulo d_j permits at most one scaled read on the other axis. Thus each factor is uniform over all prior exact reads, including those compatible with all prior collisions. Multiply conditional probabilities, and then average over the anchor reads and second draw.

For the best bound of this type, set D_P(1)=1 and take the maximum over each prime q dividing d of D_P(d/q) times the larger of the two read ratios from d/q to d. Refining by an extra divisor cannot reduce this chain denominator: max(a,b)max(c,d)≥max(ac,bd). The denominator is the product of the two full residual orders if and only if there is a chain on which at least one clock is unchanged at each step. In a positive expansion of products of (1+w_q 1_Cq), use the denominator for the least common multiple in each term, so the rule accommodates genuine prime powers without multiplying two overlapping full orders.

## Native controls

* At P=7, m=31·11², phase (0,4), reading the 31-part before the 11-part gives denominator 275, and the eventual law attains 1/275. The single-axis denominator is only 55.
* At the later actual inert anchor p=1048583 and target q=35831, both phase periods at q are h=(q−1)/2 and lift normally. Since gcd(p−1,qh)=1, their target reads are independent of the anchor on each axis. The target phase orbits are the unit squares, and multiplication by the phase coefficient 5^4 preserves them. Modulo q, the two nonzero classes of sums of two squares (square and nonsquare) have respectively (h−1)/2 and (h+1)/2 ordered square pairs, while the zero sum has none because q≡3 mod 4. This follows by counting x²+y²=t over the field and removing the zero-coordinate representations. Uniform lifts then give exactly (h²+1)/(2h³q^(ν−1)) at q^ν. This is more than half the single-clock bound, not the product of the two full clock bounds.

## Finite windows

On an actual interval of exponents, each defined eventual branch cuts a single arithmetic progression. For M remaining positions and ratio r, replace uniform 1/r by ceil(M/r)/M; split nonunit transient branches at the exact stabilization depths, keeping actual branch counts. A literal finite control in the checker has 25 and 2 positions in phase (0,4), exact conditional probability 45/418 (versus eventual 1/275) and finite chain bound 1/8. Its real X and exact native shift give the unchanged denominator floor(2X)−floor(X)=2^80+1. This illustrates why the eventual law must not silently replace the physical finite law.

Run the standard Python replay. It checks both complete-modulus controls and the exact finite denominator. General efficient aggregation of the coupled law over all positive posterior terms is not established here.
