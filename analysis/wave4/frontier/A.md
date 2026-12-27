# Frontier · Lane A (2D distortion) · state at seed (2026-12-07)

## 1. Accepted

No wave 4 claims yet.

Inherited inputs that are already accepted (dossier §3):

- L4: `z = 0` gives a full line; for `z ≠ 0`, `N ≤ M − 1`, and
  `N ≤ (M − 1)/2` for different cosets. The two nonzero bounds are in Lean.
- SC: `N ≤ (M + 1)/2` for the same coset with `z ≠ 0` (refereed; a known
  cyclotomic-number result).
- L3, both versions (richness).
- Theorem F (exact tiling forces parallel lines of one type).
- The §5.3 count.
- The Wronskian bound has a local proof, but REF-N1a did not sign off the
  five-column Wronskian. Cite it as unreviewed.

## 2. Under review

- W4-R01-S1 (D-CRIT), PENDING 1/2 (R02 S3 OpenAI ACCEPT). Finite envelope and three-round
  controls replayed. The cap is \(10^7\); the conditional tail remains open.
- W4-R01-S2 (D-INC), PENDING 1/2 (R02 S4 OpenAI ACCEPT). Full-layer and zero-line controls,
  Wronskian grid checks and cubic grids replayed. The large pool receipts
  were reconciled from archived outputs.

- W4-R02-S1 (D-CORR), PENDING 1/2. R03 S3's first ACCEPT WITH CORRECTIONS
  requires private covariance and the whole bad-union cap condition.
- W4-R02-S2 (D-ARITH), PENDING 1/2. R03 S4's first ACCEPT covers the
  original removed-subfamily scope; the general Z tail remains open.
- W4-R02-S5 provides D-INC red-team evidence without a referee vote.
  Distinguish full layers, actual last rounds, prescribed pins and projections.

- W4-R03-S1 (D-INC) and S2 (D-ARITH) remain candidates. The finite
  2/125 controls and bounded top-3 entries replayed. The stronger all-primes
  D-INC proof remains under review.
- W4-R03-S5 (D-CORR) supplies no referee vote. The bounded support scan
  leaves the positive-denominator (7,31,271) example.

- R03 D-INC and D-ARITH and the R03 D-CORR counterexample each have
  one first referee vote from R04. D-ARITH's radius correction awaits recheck.
- W4-R04-S2 remains Tier A PENDING 0/2. The selected primitive bound and
  general remainder retain their candidate and open scopes respectively.

## 3. Failed or rejected approaches (do not repeat)

- Fixed-measure certificates: union bounds, LP duals, fixed `μ`.
  Proposition H caps them on the 19,789 inert primes up to 473,899.
- LLL with the full dependency graph (wave 2 D1a idea): small primes such as
  3, 5 and 7 divide many periods, so the graph is too dense. The distortion
  method is the sequential refinement that handles this; do not return to
  plain LLL.
- Exact-tiling descent alone covers only `t = M` (see lane B).

## 4. Open sub-questions

1. Which coordinate order (by prime, by prime power, or custom) best separates
   head and tail, given that primes with smooth large periods exist (the
   round-3 primes are `2·3^k + 1`)?
2. A density-inflation lemma for the marginal of `P_{k−1}` on overlapping
   supports (the analogue of BBMST Lemma 4.2), with the best constant.
3. Pair correlation `E_μ[τ_p τ_{p'}]` for distinct primes in one round that
   share lower coordinates, and its stability under distortion (O1).
4. Diagonal terms: sup-norm of `τ_p` for `e ≠ f`, and the treatment of `z = 0`
   lines (P-z0) inside the second moment.
5. Arithmetic (O2): an effective bound on round masses; how to control primes
   whose two orders are simultaneously smooth.
6. Head (O3): a procedure valid for all targets that outputs the density
   bounds the tail needs.
7. What arXiv:2611.03290 Theorem 1.4 (repeated indices, summability) gives
   when a fibre is viewed as a union of cosets, and why it is not enough on its
   own.

## 5. Next suggested sub-task

R1: A1 (D-CRIT) and A2 (D-INC) in parallel.

Planning numbers: dossier §4 (sum of squared round masses 0.16–0.33; tail
`ℓ > 31` at most 0.0073).
