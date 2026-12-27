# SIM · Model and provenance

## Model

For class `c=(c1,c2)`, the fibre at `p,z` is the set of residues `(a,b)` where `3^(c1+2a) + 5^(c2+2b) ≡ z (mod p)`. Its active sides are `h3=ord_p(9)` and `h5=ord_p(25)`. The support of `p` consists of prime factors of `h3*h5`, with the exponent in each period kept separately for the digit order. The active torus has sides equal to the separate least common multiples of the periods. Extra declared coordinates lift every fibre by the same multiplicity and preserve all probabilities. The simulation works on that active quotient.

In prime order, each prime-primary block on both axes is revealed together, with `axis=-1`. In prime-power order, the next base-`ell` digit on axis 0 or 1 is revealed in increasing order of its power, with axis 0 first at equal powers. A fibre enters when both periods divide the two revealed moduli for the first time. Empty coordinate reveals count in the round index. The post-head comparison uses `k>3` and requires nonzero round mass.

At each lower state, `alpha` is the child fraction covered by the union of the current round. `tau_p` is the child fraction covered by the single chosen fibre at `p`. The update multiplies the uniform child extension of the parent mass by `min(1/(1-alpha),1/(1-delta))` on a miss and `max(0,(alpha-delta)/(alpha*(1-delta)))` on a hit. The formula uses the finite cap on a miss when `alpha=1` and no hit exists when `alpha=0`. Parent mass stays fixed. The support of the distorted measure consists of cells with positive mass. A zero-mass parent has only zero-mass descendants, and hits lose all mass where `alpha<=delta`. The uniform fractions still use the full active torus. The CSV records the cost `E[alpha²]/(4 delta (1-delta))`, its running sum, and the mass left by the union of all revealed rounds under both measures.

`M(k)` sums the maximum uniform single-target masses over the round's primes. All expectations in that round use the previous distorted measure. The diagonal is `Σ E[tau_p²]`. Inflation is the signed difference `(E[alpha²]-diag)/M(k)²`. The CSV leaves it blank when `M(k)=0`. The independent nested-fibre fixture has `c=00, z23=1, z67=57` and signed inflation `-1/100` because the five-point fibre contains the one-point fibre. Pair covariance uses the single-fibre traces on the parent measure. A pair counts as sharing a small factor when the full supports intersect at 3 or 5, whether or not that coordinate has been revealed.

Greedy chooses one prime at a time in increasing order, maximizing the added mass on the uniformly extended previous measure, excluding points already selected in that round. Max maximizes the individual mass on that measure. Both break ties by minimum target. In greedy scoring, each compatible period cell contributes once per lift above the parent, before subtracting overlap measured in the same units. Uniform random uses seeds 0–19 and draws from the complete residue set in filtration and prime order, so the same seed can give different target maps under the two coordinate orders. The six cap schedules are four constants and `min(1/2,c/ell)` for `c=1,2`.

## Scope and provenance
The frozen fibrekit blob is `bcba5e6aec8700fd8195ba85ee24e2e914dba92b`.

- F1 uses all three prescribed exponents and complete exact inert prime supplies. Each pool records the complete GCD factorization.
- F2 uses two asymmetric divisor pairs of 15015 with asymmetric active tori, including one panel with an 11-round.
- F3 uses the complete bounded supply through 200,000 for equal sides `11*13*17`.
- F4 uses the complete inert pool for equal sides `3²*5*7²`. F1-315 and F1-945 are also 3,5,7-smooth head panels.
- Recorded results apply to the specific exact panels. Unsampled F2 pairs, other F3 moduli, additional F4 exponents and an optional custom order remain open as simulation coverage. The experiment makes no Gate G1 decision.
