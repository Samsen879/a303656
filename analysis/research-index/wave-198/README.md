# Wave 198 independent audit

| Draft | Finding | Scope |
|---|---|---|
| [#1939](https://github.com/Samsen879/a303656/pull/1939) | Verified repeated-kernel separation through the closed endpoint ℓ=3n/2. All eight independent strict enclosures passed. | On the frozen parameters, repeat indices satisfy t'>5t/2. This is kernel spacing, with no new two-square witness or positive-density conclusion. |
| [#1938](https://github.com/Samsen879/a303656/pull/1938) | Verified positive all-inert limiting projection, above 0.04785 on the divided cell and above 0.03255 on every fixed 19-power cell. The latter floor strengthens to 0.03369 at 11 mod 19. | Additional inert primes outside the established cell modulus. Projection limits are successive fixed-panel limits. The true covariance and zero event remain open. |
| [#1941](https://github.com/Samsen879/a303656/pull/1941) | Verified removal of the one common root mod 43, retained projection above 0.024035, decrease greater than 0.023248, and exact finite residual decomposition. | The loss is a projection comparison. A numerical bound on actual normalized root residuals is still needed for a residual estimate. |

## #1939. Cubic Cauchy interval and both boundaries

The inherited #1895 proof covers 1≤ℓ<n and supplies the determinant. Let A₀=Xₙ²+44, B₀=Xₙ₊ₗ²+44. The exact Pell identity is 625Wₙ=A₀²+1100. With J=B₀√(A₀²+1100)−A₀√(B₀²+1100), a shared squarefree kernel forces J² integral. Also V²=1100²·250·Z₂ₗ² is integral. Thus G=V²−J² must be integral in a collision. The furnished #1885 byte-identical replay reran the protected 9/47/e73 controls.

Put x=γ^(2n), λ=γ^(2ℓ), u=x⁻¹, v=x/λ, b=vu, and Q(y)=1+178y+y². For n≤ℓ we have v∈(0,1]. Then B₀/A₀=λr with r=Q(ub)/Q(u). If s is the inverse arithmetic mean of √(1+17600u²/Q(u)²) and √(1+17600u²b²/Q(ub)²), the difference of the normalized squares is
[
G/(550²λ²)=(1-b²)^2-s²(r-b²/r)^2
=1-r²s²+2b²(s²-1)+b⁴(1-s²/r²).
]
In the analytic expansion v is held fixed. The last two terms start at order four. Expanding Q(u)⁻¹ and the principal square roots by exact formal division gives
[
356u-(86250+356v)u²+(16292340+126736v)u³.
]
The independent checker reconstructs the coefficients from truncated power-series operations. The dependence on v through degree three is affine, since it first enters Q(vu²) at order two.

For the Cauchy estimate take |u|≤ρ=10⁻³ with fixed v∈[0,1]. The triangle inequalities for Q bound |Q(u)| below by 0.821999 and |Q(ub)| below by 0.999821999999. They give |r|<1.22, |1/r|<1.18, |a(u)|<0.027 and |a(ub)|<10⁻⁶, using a(y)=17600y²/Q(y)². Both principal square roots are holomorphic on a neighborhood of the disk. Their real parts exceed 0.986 and 0.999, respectively, so their sum has no zeros and |s²|<1.03. Substitution bounds |F|<4 on the entire circle, independently of v. Cauchy gives Taylor coefficients bounded by 4ρ^(−j). On 0<u<10⁻¹⁵ the geometric tail past degree three is bounded by 4ρ^(−4)u⁴/(1−u/ρ)<5·10¹²u⁴. These bounds were checked exactly with fractions. [Cauchy inequalities](https://math.berkeley.edu/~avizeff/complex_analysis_S26/lecture_10.html)

Write C=107690000, A=26090625000, D=4928432850000, σ=550², and P=Cλ²/x−Cλ/x−Aλ²/x². The integer I₀ replaces each positive γ power in P by its integral trace and uses T(0)=1. The enclosing integer is I₀ in the first two cases and I₀+D at the upper endpoint.

- For n<ℓ and 2ℓ<3n, set g=γ⁻²<10⁻¹⁵. Then 0<P−I₀=C(g^(ℓ−n)−g^(2ℓ−n))+A g^(2ℓ−2n)<10⁻⁶. The cubic has positive coefficient even after the remainder, and λ²/x³≤g gives 0<G−P<0.006.
- For ℓ=n, v=1 and λ²/x³=u. The trace correction is I₀−P=Cu. The linear coefficient in G−I₀ divided by u is σ(16292340+126736)−C, positive even after subtracting σ·5·10¹²u. Hence 0<G−I₀<0.006.
- For 2ℓ=3n, λ²/x³=1 and u=v² with 0<v≤g. Subtracting D leaves G−P−D=σ(126736v+ε), |ε|<5·10¹²v². This is positive, and adding P−I₀ leaves a sum below 0.001. The strict lower bound scales with v and holds at the exact endpoint.

All three intervals contradict integrality. The independent replay uses the second-order Pell recurrences and separately encloses the two radicals in J at 620 decimal digits. It squares the positive J interval and subtracts with reversed endpoints. This independently proves strict enclosures for exactly (1,1),(2,2),(2,3),(3,4),(4,5),(4,6),(5,7),(6,9). The smallest tested lower endpoint is about 1.5862361·10⁻³⁷. On n=E+St a repeat with t'≤5t/2 would have ℓ≤3St/2<3n/2. For positive t<K the j-th repeat is later than (5/2)^j t. Counting the possible starting indices and summing the geometric series bounds strictly increasing positive collision pairs by 2(K−1)/3. Diagonal and zero-index pairs give the stated probability bound (7K/3+O(log K))/K².

## #1938. Positive divisor expansion and exact sign

The physical base is the #1927 true quotient cell. The additional inert primes are p≥11. The first profiles follow from fixed-modulus endpoint subtraction as in #1935. On a phase difference h, subtracting imprimitive characters gives c_(p^j)(h)=p^j·1_(p^j|h)−p^(j−1)·1_(p^(j−1)|h). Inserting into the finite-depth kernel leaves a constant 1−p⁻², the positive coefficients (1−p⁻²)p^(−j) below the terminal digit, and p^(−k) on the terminal digit k. At infinite depth this is (1−p⁻²) times the entire positive divisor factor. Finite products and then successive fixed-panel limits yield the claimed positive divisor expansion, with the physical window limit taken first. The terminal finite-depth coefficient is at least its infinite-depth counterpart, so the same lower certificate holds on finite panels containing the requisite primes. The fixed 19-power conditional law omits 19 and tilts the label weights by the actual mean multiplier. [Selberg–Delange](https://arxiv.org/abs/2010.12929)

The independent replay used one complete common-period histogram per component, summing the positive gcd-dependent pair weight directly. Component periods are pairwise coprime on each axis, permitting product factorization only across components. The first component gives 97519820/95576517, and 43 gives 44/43. In the conditional calculation the other retained periods have no factor 19, so the 19 lift averages to the mod-19 weight and preserves the coupled mod-3 phase. The independent tilted sums are 15131020/15091029 off the support, 2829349004/2818668861 at 5 or 15, and 943083224/939556287 at 11.

The first unseen integer congruent to 3 mod 4 is 4003. By convexity, the sum of the reciprocals of their squares is bounded by one fourth of the integral from 4001, namely 1/16004<1/16000. The exact finite product times 15999/16000 is therefore a valid lower prefactor for all omitted primes. Independent exact arithmetic produced one-sided enclosures approximately 0.0478540290 on the base, 0.0325548936 at the worst 19 cell and 0.0336916645 at 11. The asserted rounded floors are strictly below these enclosures.

For the explicit tail, in a dyadic order shell [M,2M) the supporting prime product has logarithm below 3900 M² because ∑_{m≤2M}1176m log 3 < 3900 M². At Q=2¹⁶M² the portion above Q of the log Euler product costs at most 7800 M²/(Q log Q)<1. Below Q, compare with ζ(1+1/log Q). The difference of logarithms is at most ∑_{p≤Q}(log p)/(p−1)/log Q. The factorial and binomial-coefficient bounds give ∑(log p)/p≤log Q+3, and the sum of log p/[p(p−1)] is below 2, even over all integers ≥2 by summation by parts. Therefore the difference is below 2, and the full shell product is bounded by e³(1+log Q)<64(1+log Q). The order test on one original exponent contributes 1/M for the shell, with exact limiting phase probabilities. Marking a prime >Z costs at most 3900 M²/(Z log Z) relative to the product (or one if larger). Marking an omitted power >p^k costs p^(−k−1). Summing the shell bounds proves convergence. Both normalized conditional label weights are at most 3/2, so their product costs at most 9/4 in that upper remainder. These are tails of limiting projected coefficients with no moving-modulus integer error.

## #1941. Selector and exact residual decomposition

The gcd of the two relevant step differences factors as 2⁵·7³·13·29·43·73·197·1009·3529. A common fixed root needs both axis steps to be one and 5^3528=1; the gcd condition suffices because 10584=3·3528. Thus the only new inert prime with this property is 43 and the common congruence stops at depth one. Both families have root 14. On the retained 42/43 mass the fixed p-unit multiplier is 1+1/43 for every label and each physical residue. It cancels when normalizing by the new means, regardless of shared exponent periods with other conductors.

For vₚ(s−t)≥1, the positive kernel satisfies (1−p⁻²)(1+p⁻¹)≤Kₚ≤1+p⁻¹. The old and retained expressions for one plus the coefficient differ only by averaging this factor against the same positive product and phase law. Using the #1938 floor, the retained floor is exactly 21151/880000 and the gain is strictly larger than 0.023248. The conditional retained floors 0.0090829 and 0.010197 also follow by exact rational comparison. This does not bound the actual orthogonal residual.

At the removed targets partition by n≡14+pj mod p². A hit requires the same label residue and divides the remainder by 49p² exactly. The step is 1+13p mod p², so the 3-axis gives all p lifts regardless of the 5-axis translation. Its additional period p is coprime to every fixed 19 lift period. Thus each branch mean relative to the original mean tends to 1/p: fraction 1/p of labels and no extra density loss within each compatible exact squared address. The retained ratio tends to 1+1/p. For a panel containing the p² partition, the conditional expectation of either orthogonal residual is zero on each part, including the union of retained residues. The restricted projections agree with restriction of the original projection, so total covariance gives the exact weighted sum with weights equal to the physical cell proportions times the products of actual mean ratios. Their limits are (p−1)(1+1/p)²/p and p⁻⁴ per root branch. For the unprojected variables, the between-cell term is the covariance of the two mean-ratio vectors and tends to (p−1)/p² because their two leading values differ by one. The total root residual weight p⁻³ alone does not supply a useful error bound.

## Reproduction and records

    python3 -I -B check.py --full

All three draft checkers and three separate implementations are captured. The dependency graph distinguishes the #1895 inherited proof range, the #1885 frozen executable input, geometry and first moments, and the two projection predecessors. Historical scopes #367, #356, #693 and #765–774 and records #1529/#1629 carry forward. The true zero rate, tenth protected H91 positive, and literal C/T remain open.
