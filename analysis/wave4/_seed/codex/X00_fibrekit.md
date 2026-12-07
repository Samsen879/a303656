# X00 · fibrekit: shared toolkit

**Targets served:** all lanes (TOOLING). **Priority:** first. **Starts:** R0.

## Part 1 (deliver within 2–4 hours; G0 depends on it)

1. Copy `_seed/tools/` to `analysis/wave4/tools/`, and make
   `python3 -I analysis/wave4/tools/test_fibrekit.py` print `ALL PASS` in CI.
2. Add a CLI `python3 -m fibrekit` (or `tools/fk.py`) with these subcommands:
   - `periods P` → `h3`, `h5`, `supp`, `top_prime`, `top_prime_power`
   - `weights P` → `w_p^c` for the four classes (exact Fractions)
   - `fibre P C Z` → the points
   - `slice P C Z ELL A0 B0` → `(N, e, f)`
   - `cover C FILE.json` → the number of uncovered points (small tori only)
3. Batch period computation for all inert `p ≤ X`, using a smallest-prime-factor
   sieve. Output `periods_<X>.tsv` with columns `p h3 h5 top top_pp H`.
   Must reproduce `_seed/data/round_mass/round_mass_crude_1e7.json` totals at `X = 10⁷`.
4. Write a short `TOOLKIT.md`: definitions (identical to the dossier §2.1),
   function list, and how each test traces back to a repo fact.

## Part 2 (by R3)

1. A C or Rust kernel for periods up to `X = 10⁹` (segmented sieve; orders via
   the factorization of `(p − 1)/2`), cross-checked against Python on
   `p ≤ 10⁶`.
2. Exact fibre counts by FFT (verified against direct counting for `p ≤ 2000`),
   and a direct-count C kernel for `p ≤ 10⁶`.
3. CNF generator for `ACP_c(T, ·)`:
   - one Boolean per `(p, z)` with `F_p^c(z) ≠ ∅`;
   - an at-most-one constraint per `p` (sequential encoding);
   - one cover clause per cell of `Z/N3 × Z/N5`, optionally reduced by cell
     orbits.
   Must reproduce the X4 results on its 58 instances (ACCEPT only if identical).
4. Independent cover verifier: a separate code path that, given `(c, T, z)`,
   checks every cell of the torus using periodicity, as X4's `verify_cover.py`
   does.

**Done when:** tests pass in CI; the CLI and batch tools are documented; the X4
reproduction matches; the task card is written.
