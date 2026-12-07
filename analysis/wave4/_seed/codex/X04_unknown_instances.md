# X04 · The three UNKNOWN finite instances

**Target:** UNK3. **Starts:** R1; runs in the background with checkpoints.

## Instances

The wave 3 triage (§4) lists three instances on which CP-SAT returned UNKNOWN:

- base-2, `N = 630`;
- base-2, `N = 6930`;
- the `α`-line, `N = 3465`.

Recover their **exact** definitions from:

- `analysis/acp_wave2_2026_11_16/source/acp_packet/` at commit `4548059`:
  `REPORT.md` §3, the cert files, and the run scripts;
- `analysis/wave3/X2/` at commit `b8c83cd`.

The definitions cover the prime pool, the filter (inert only or all odd), the
fixed and free coordinates, and the cell set. Reproduce the original encoding
first and confirm it is again UNKNOWN or slow. Only then change the solver.

## Procedure

1. A CNF with the X00 encoder (or the original encoder, if it differs, with the
   difference documented).
2. Try CaDiCaL and Kissat with proof output, plus symmetry breaking where it is
   provably valid.
3. **COVER:** independent verification. **UNSAT:** DRAT/LRAT checked by
   `drat-trim` or `cake_lpr`.
4. **Budget:** at most 48 h wall clock in total, with checkpoints. If still
   unknown, record the solver statistics and stop (kill rule K5).

## Outputs

- `instances/` (definitions and CNF hashes);
- `results.md`;
- `proofs/` (or the cover files);
- the task card.
