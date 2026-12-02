# A303656 Wave 223 — parent-cap energy and H91 ninth-power exclusion

Both supplied arguments check within their stated scopes. Exact profile arithmetic was recomputed independently, as were both literal prime signatures. The existing #1529 and #1629 records, historical #367/#356/#693/#765–774 scopes, protected H91 9/47/e73, and literal C/T UNKNOWN carry forward.

## C3 — what the scalar budget can accommodate

The profile is #208's full-label Haar profile with Gaussian normalization V_X/pi. Reduction preserves the joint exponent and norm laws, so projections are compatible under divisibility. For a nonsplit Q, H_Q is the conditional mean of H^- by the tower property, and #212 identifies its zero event with the full terminal zero event. The parent caps are #1529's certificates, using their exact pre-final-rounding score sums. The audit uses them at the terminal stage of that proof. An upper bound for the actual integers alone would not justify a terminal cap in the reverse direction.

On a finite atom of mean h>0, zero fraction z requires conditional variance at least h²z/(1−z). Cauchy–Schwarz on the positive part proves this, with equality at the two-point law supported on 0 and h/(1−z). Zero means force all-zero atoms. On a slice, the derivative of the atom cost is h²/(1−z)², so strict convexity on the positive atoms and the active-set boundary give z=(1−h/t)_+. If the active atoms are a fraction u and the proposed zero probability is p, include forced zeros in u. Their first moment is t(u−p). Cauchy gives cost at most t²p(u−p)/u, and t≤m/(1−p) for parent mean m. Thus the cost is at most m²p/(1−p). Keeping each coarse atom's assigned p when refining gives the same inequality within each coarse atom, proving that the optimum cannot increase under refinement. A scalar budget larger than the minimum can be matched by adding variance with fixed mean on a positive part.

The whole-window budget averages the 216 conditional costs. Reaching the unrounded global cap, which is the average of the slice caps, forces every parent cap to be attained. The cost functions are continuous at the caps and convex, so strict improvement in this relaxation occurs exactly when the budget falls strictly below the summed saturation cost divided by 216. A localized conditional budget uses the conditional cost itself.

| Modulus and question | Feasible global energy cost | Certified lower bound for actual global omitted energy |
|---|---:|---:|
| Q₀ = 332856, saturate all 216 caps | ≤ 1594950707264504155/6529350239342928460656 | 551/285768 |
| Q* = 1586215633700434968, saturate slices 71 and 179 only | ≤ 8580619043945312497040271091/6109023640595035757656873416414768 | 3875/679184872 |

Both comparisons are strict. The first cost uses every mod-216 parent mean and the common cap ceiling. The second uses the independent joint Q₀ computation in each worst slice. Of 1,541 atoms, 90 have minimum 456530/559383 and 99 lie below the exact threshold 62124545584500000000000000/75840301335417720129649709. Both conditional costs are 8580619043945312497040271091/56565033709213294052378457559396. The script builds the common pair of exponent cycles and convolves in physical CRT coordinates by expanding the two inert norm counts. The omitted energies use separate direct CRT computations at 7 and 59 across all 216 slices. Each increment has zero conditional expectation on its respective Q₀ or Q* because its extra prime is omitted, and is the corresponding projected increment of H^-−H_Q.

Positivity at Q* uses the pinned #1529 phase floor 1095, the positive low norm kernel, and the exact five added v-periods 7, 7, 3, 11, 11. At each fixed u, two mod-7 deletions and one mod-3 deletion leave at least 10 of 21 lifts for each live base class. Holding v fixed modulo 105 and lifting by steps of 105, the next two rows delete at most two of 11. When the u-period increases, repeat the old classes in every u-lift, applying these deletion bounds at each actual u rather than imposing independence. Thus assigning zero probability zero outside the worst slices is feasible. The two saturated slices together allocate about 2.100805 ppm, within the global cap.

The Q* comparison leaves all-slice saturation open. It also leaves the localized test open. The 59 increment contributes 625/169796218 conditionally in each worst slice. This is between the live-class cost floor and the coarse conditional cost. Separate finer cell caps and omitted profile constraints are outside both scalar comparisons. No actual exception bound was improved. See [#208](sources/208/README.md), [#212](sources/212/README.md), [#367](sources/367/README.md), and [#1529](sources/1529/README.md).

## C4 — two Chebotarev families exclude H91 primes

Write R=√250 Z and Y=X+R. The two trace branches solve σ²=−11, X²=−44+10σ and R²=−45+10σ. Then Y⁻¹=X−R. The two radicand norms are 3036 and 3125. Y and its inverse are algebraic integers, hence T=Y² is a unit. Taking T+T⁻¹ gives the quartic (T²+178T+1)²+17600T², with two reciprocal pairs, so both branches exhaust the torus norm roots. Adjoining all four signed-square-root coordinates, √250, i and μ₉ to Q(√−11) costs degree at most 2·2⁴·2·2·6=768. Adding ninth roots of one representative from each reciprocal pair costs at most 81. The resulting extension is Galois because conjugates of the radicands permute or invert the two generators and μ₉ is present. The only possible ramified primes are 2, 3, 5, 11 and 23, by the quadratic radicand norms, the two auxiliary quadratic fields, μ₉, and the unit Kummer polynomials, which are étale off 3.

| Control p | Torus | Cube-test orders | Ninth-power-test orders | Frobenius order |
|---:|---|---|---|---:|
| 20431 | Split | 1, 1 | 3, 3 | 6 |
| 4211 | Nonsplit | 1, 3 | 3, 9 | 18 |

The independent script searches both branches directly in the prime fields, checks signatures for the squared torus points and checks the literal frozen-W residue at each prime. At both controls, Frobenius s fixes σ and X, acts by χ=(250/p) on R and √250, takes each Y and T to its χ-th power, acts by χ on μ₉, and conjugates i. The base restriction has order exactly two because of i. For τ⁹=T define u=s(τ)τ^(−χ). Its reduction is T^((p−χ)/9), and reduction on μ₉ is injective. Thus s²(τ)=u^(2χ)τ, giving the two exact orders in the table. An odd generator power sᵏ retains the base action and replaces u by uᵏ. Conjugacy permutes or inverts the radicands and acts by a unit power on μ₉, preserving each unordered signature. Factors from alternative choices of τ cancel because s acts on μ₉ by χ.

These actions also recover the complete torus root set at primes in those conjugacy classes. Reducing (Y+Y⁻¹)/2 and (Y−Y⁻¹)/(2√250) recovers X and Z in the prime field whether χ is +1 or −1. Since 9 divides E and S, a frozen T is always a ninth power in the norm-one torus. Both reconstructed branches fail that test in each family, while at least one passes the cube test. The two and six generator elements give disjoint conjugacy closures, distinguished by the √250 action. The union therefore has natural prime density at least 8/62208=1/7776. This is a set of primes excluded from the search for active blockers. The size or existence of the actual blocker set, a global profinite pass, and a literal tenth witness remain unresolved. [Chebotarev, theorem 28.9 and remark 28.11](https://math.mit.edu/classes/18.785/2025/LectureNotes28.pdf)

## Reproduce

```sh
python3 -B check.py --full
```

Three local receipts record the independent arithmetic and the protected verifier. The full checker validates source blobs and reproduces their stdout and stderr byte-for-byte. It does not enumerate Q*, rerun the old 695,533,608-address #1529 scan or compute a Galois splitting field. Source pins and typed dependency edges are in [source-map.json](source-map.json) and [scope.json](scope.json).
