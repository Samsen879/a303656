# X02 distortion simulator

Wave 4 R1 · SIM. Input commit `52259f511eb1e1323778904c00b9b1cd2ab67e4b`.

Run the stored evidence checks from the repository root with Python and NumPy at the versions in [tool_versions.json](tool_versions.json).

```sh
bash analysis/wave4/codex/X02/verify.sh
```

To regenerate a panel, use the directory name under [data](data) as the panel argument. Output includes the complete prime supply and periods, one row per round and one row per run. Fractions in the two CSVs are reduced and exact. The stored CSVs use gzip compression.

```sh
python3 -I analysis/wave4/codex/X02/simulate.py F1-315 --out /tmp/x02-F1-315
```

`--smoke` selects greedy `δ=1/4`. `--class` runs one class and makes it possible to split a larger panel into separate jobs. Full runs use seeds 0–19 and all six cap schedules. The coverage checker independently evaluates congruences and confirms complete prime supplies, exact periods, target-map coverage and the uniform union-bound certificates. The separate dense rational replay compares every probability in the ten small fixtures, round by round. The fixtures and a deterministic target map from each full panel check uniform uncovered counts with frozen X00 code.

See [SUMMARY.md](SUMMARY.md) for model definitions and results, [CHECKPOINT.md](CHECKPOINT.md) for run costs and [X04_INPUTS.md](X04_INPUTS.md) for the shared prime-pool handoff.

```text
=== TASK CARD ===
Task: X02 · Distortion feasibility simulator (SIM)
Result (one sentence): In 7,392 exact runs across seven finite panels, the largest post-head greedy inflation was 26847800/21316689, and BBMST certified 7,363 sampled target assignments.
Exact scope computed or checked: All F1 exponents, F2 sides (105,35) and (1155,165), F3 sides (2431,2431) through p=200000, F4 sides (2205,2205), all four classes, two orders, six caps, greedy and max plus 20 random seeds.
Certificates and independent checks: Ten exact probability-vector and target-choice replays, independent congruence-based cover counts for every distinct sampled target map, X00 samples across the seven panels, and exact all-target uniform margins for those panels.
Mismatches / failures / UNKNOWN items: Corrected a greedy lift-multiplicity error and reran all panels. The 29 BBMST failures all use cap 0.05 and still leave uncovered mass. Unsampled F2–F4 cases, custom order and extrapolation beyond these finite panels remain open.
How to verify (one command): bash analysis/wave4/codex/X02/verify.sh
Cost (wall clock, peak memory): Longest corrected F1-3465 class job 224.4 s, largest corrected process peak 397,684 KiB. Other panel timings are in CHECKPOINT.md.
Out-of-scope leads (at most 3 lines): None.
=== END CARD ===
```
