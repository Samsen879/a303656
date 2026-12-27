# X02 · Distortion feasibility simulator

**Target:** SIM (Gate G1 evidence for lane A). **Starts:** after X00 part 1.
**Priority:** highest among computations.

## What to simulate

The BBMST distortion (dossier §5.1; arXiv:2211.01417, Theorem 2.1 and
Lemma 3.2), run exactly on finite 2D models:

- **Space.** `G = Z/N3 × Z/N5`, decomposed as `∏_ℓ G_ℓ` with
  `G_ℓ = Z/ℓ^{a_ℓ} × Z/ℓ^{b_ℓ}`. Use torus sizes up to about `2·10⁸` points
  (bitsets, numpy, or C).
- **Coordinate order.**
  - (O-prime): `ℓ` increasing, each `G_ℓ` revealed at once.
  - (O-pp): prime powers increasing, digit by digit, with the `a`-digit
    before the `b`-digit at the same power.
  - Optionally (O-custom), given by lane A.
- **Rounds.** A fibre joins the round of its last revealed coordinate.
- **Distortion.** For each round `k` and lower state `x`, set
  `α_k(x)` = covered fraction of the fibre above `x`. Update with the BBMST
  formula, using a cap `δ_k` from the schedule. Use exact rational or
  high-precision arithmetic; double precision only for exploration, labelled.
- **Targets.** Three strategies:
  - (T-rand): uniform random `z_p`, 20 seeds.
  - (T-greedy): in each round, choose the targets of that round's primes one
    by one, each maximizing the `P_{k−1}`-mass it covers given the choices so
    far.
  - (T-max): each prime gets the `z` maximizing `E_{P_{k−1}}[τ_p]`.
  T-greedy is the adversary that matters.

## Families

1. **F1.** All inert primes with `h3, h5 ∣ N`, for `N ∈ {315, 945, 3465}`, all
   four classes. Take the prime supply from X4's `instances.json` or recompute
   it from `gcd(9^N − 1, 25^N − 1)`.
2. **F2.** F1 with `N3 ≠ N5` allowed (pairs of divisors of `15015`), within the
   size limit.
3. **F3.** "Tail-like" families: inert primes `p ≤ 2·10⁵` whose periods divide
   a chosen `(N3, N5)` with only primes `≥ 11`, for example `N = 11·13·17` or
   `N = 11·13·19·23` (as size allows).
4. **F4.** "Head" families: all inert primes with `supp(p) ⊆ {3, 5, 7}` and
   `h3, h5 ∣ 3^a 5^b 7^c` within the size limit.

## What to record per run (CSV)

- **Per round:** `k`, `ℓ_k`, number of primes, `M(k) = Σ w_p^c`, the realized
  `Σ μ(F_p(z_p))`, `E[α_k]`, `E[α_k²]`, the diagonal part
  `Σ_p E[τ_p²]`, the inflation `ι_k = (E[α_k²] − diag)/M(k)²`, the cost
  `E[α_k²]/(4δ_k(1 − δ_k))`, and the running sum.
- **Final:** uncovered `P_n`-mass, uncovered uniform mass, and whether the
  family covers (cross-check with the X00 exact cover check).
- **δ schedules:** constant `0.05`, `0.1`, `0.25`, `0.5`; and `δ_k = min(1/2, c/ℓ_k)`
  for `c ∈ {1, 2}`.

## Questions SUMMARY.md must answer (for G1)

1. Is `ι_k` bounded (say `≤ 3`) beyond the first two or three rounds, for some
   order and schedule, under T-greedy?
2. Does the planning heuristic `Σ_k M(k)²` predict the measured `Σ_k E[α_k²]`
   within a constant factor? Which rounds dominate?
3. Do primes sharing small factors (3, 5) in their periods create visible
   positive correlation?
4. For which families would the criterion certify non-covering, and by what
   margin?

**Independent check.** A second implementation of the BBMST update (sharing no
code) on 10 small instances must match to exact equality (rational
arithmetic).
