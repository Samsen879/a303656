# X03 · Structured covering search (Y side)

**Targets:** Y-WEAK, Y-STRONG (with lane C). **Starts:** R2, or when the first
C2 card arrives.

## Default families (lane C may add families)

1. **Smooth equal periods.** Odd `N` with many divisors, for example
   `N ∈ {3465, 10395, 15015, 45045, 135135, 225225}`. The supply is
   `S(N) = {p inert : h3(p) ∣ N, h5(p) ∣ N}`, read from the complete
   factorization of `gcd(9^N − 1, 25^N − 1)`:
   - use gmp-ecm with time limits;
   - if a cofactor stays composite, record "supply incomplete" and its size;
   - never treat an incomplete supply as complete.
2. **Unequal periods.** `(N3, N5)` pairs of divisors of the above, with supply
   `{p : h3 ∣ N3, h5 ∣ N5}` (factor `gcd(9^{N3} − 1, 25^{N5} − 1)`).
3. **Lane-C families** from C1/C2 cards (alignment families with `9 ∈ ⟨25⟩`
   mod `p`, line-heavy layouts, and so on), exactly as specified there.

## Procedure per family and class

1. Compute the exact weights `w_p^c` and the fibre-bound sum
   `Σ_{p∈S} w_p^c`. If the sum is `< 1`, record an exact non-cover proof
   (X4 style) and stop.
2. Otherwise solve exactly:
   - LP relaxation first (record the optimum);
   - then SAT (CaDiCaL or Kissat) with the X00 encoder, using symmetry
     breaking by the multiplicative action where valid (document it);
   - time limit per instance agreed in the card estimate.
3. Certificates:
   - **COVER:** `(c, T, z)` plus the independent verifier output. Then
     escalate at once (Y-WEAK); lane C runs C3.
   - **NO COVER:** a fibre-bound proof, or a DRAT/LRAT proof checked by
     `drat-trim` or `cake_lpr`. Record the proof size and check time.
   - **UNKNOWN:** record it as such, with the solver statistics.
4. Relation to Theorem A. A family consisting only of primes with
   `H_p < 16384` cannot cover (Theorem A). Report how many primes in each
   family have `H_p ≥ 16384`; families without such primes still serve as
   solver calibration, but are not Y candidates.

## Outputs

- `families.json` (supply, completeness, weights);
- `results.csv` (per family and class: sum, LP optimum, SAT status, time);
- `certificates/`;
- `SUMMARY.md`.
