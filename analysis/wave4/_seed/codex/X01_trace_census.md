# X01 · Trace census

**Target:** INC-CENSUS (supports D-INC, D-CORR). **Starts:** after X00 part 1.

## Definitions

For an inert `p`, class `c`, target `z`, a prime `ℓ ∈ supp(p)` with
`e = v_ℓ(h3)` and `f = v_ℓ(h5)`, and a lower state `(a₀, b₀)`:

- `N_p(a₀, b₀; z) = #{(s mod ℓ^e, t mod ℓ^f) : (a₀ + (h3/ℓ^e)s, b₀ + (h5/ℓ^f)t) ∈ F_p^c(z)}`
  (`fibrekit.slice_count`);
- `τ = N/ℓ^{e+f}`.

Equivalently, `N` counts `X + Y = z` with `X ∈ A μ_{ℓ^e}` and `Y ∈ B μ_{ℓ^f}`.

## Runs

1. **Full census** for inert `p ≤ 10⁴`: all classes, all `ℓ ∈ supp(p)`, all
   lower states (coset pairs `(A, B)`), all `z`. Record:
   - `max N`, split by `(e, f)` type, `z = 0` versus `z ≠ 0`, and
     `A = B` versus `A ≠ B` (cosets of `μ_{ℓ^{max(e,f)}}`);
   - the distribution of `N` (histogram);
   - every equality case of L4, SC and the Wronskian bound.
2. **Sampled census** for `10⁴ < p ≤ 10⁶`: for each `(p, c, ℓ)`, 2000 random
   lower states and the worst `z` per state (the max of the sumset multiplicity).
3. **Lower-coordinate equidistribution.** For each `p ≤ 2·10⁴` and each
   `ℓ' ∈ supp(p)`, partition `F_p^c(z)` by the `ℓ'`-digits of `(a, b)`. Report
   `max_class |F ∩ class| / (|F|/#classes)` over `z`, and the same with two
   primes `ℓ', ℓ''` jointly.
4. **Violation check.** Zero violations are required for L4 (`z ≠ 0`:
   `N ≤ M − 1`; `N ≤ (M − 1)/2` for different cosets), SC (`N ≤ (M + 1)/2` for
   the same coset, `z ≠ 0`, `p ≥ 2M + 1`) and the Wronskian bound in its exact
   range. Any violation is an escalation (frozen-result error).
5. **On demand.** Whenever a lane-A card states a new trace bound, add it to the
   violation check and rerun runs 1–2.

## Outputs

- `census_full.csv`, `census_sampled.csv`, `equidist.csv`, `violations.txt`
  (must say `NONE` or list cases);
- `SUMMARY.md` (one page: the observed maxima table by `(e, f)` type and coset
  type, compared with every proven bound);
- an independent re-check of all maxima for `p ≤ 2000` by brute force.
