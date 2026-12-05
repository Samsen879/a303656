# K05 — Premise map of the quantitative chain (for the W3 referee)

- Independent of the ledger: may start in the first dispatch round.
- Branch `consolidation/K05`; folder `analysis/consolidation/K05/`. Timebox 6 hours.

## Goal

The exceptional-density bounds (#166 665 ppm → #238 228 ppm → #327 226.437 ppm → #2056 224.201827084073 ppm, with the
effective version #2091) were replayed numerically by wave 3 X5 (#3725), but their analytic premises were taken from
the source PRs as given. Map those premises so that a referee can check them in order of weight.

## Steps

1. For each version (#166, #238, #327, #2056, #2091; add #1529 and #1592 if #2056 depends on them), fetch the head and read the main documents and verify scripts.
2. Write the final inequality of each version and split the bound into its terms: finite certificate part, analytic remainder(s), constants. Compute each term and its share of the final bound with exact rationals (Python `fractions`), from the inputs in the PR's own verify script or in X5's replay. Check that the terms reassemble to the published number.
3. For each term, record the lemma or computation it rests on: file, line, the verbatim statement, whether it is analytic (proved in the text), a finite certificate, or numeric assembly, and which earlier PR it comes from.
4. Order the analytic premises by their share of the final bound (largest first). Note any premise whose proof is only cited, not given.
5. Outputs: `premises.json` (machine-readable), `PREMISE_MAP.md` (Chinese, technical terms in English), `assemble.py` (exact reassembly of every version), and `W3_packet.md`: at most 60 KB, the premises in order of weight with their verbatim statements and proofs or proof locations, ready to paste into a web Pro session.
6. README, `REPLAY.md`, `SHA256SUMS`, TASK CARD.

## Acceptance

- `python3 assemble.py` reproduces each published number exactly (or reports the mismatch with both values).
- Every premise has a file and line at a pinned head.
- No attempt to prove or improve any premise.
