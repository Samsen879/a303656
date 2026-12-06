# A303656: earlier rigorous effective global bounds

For all real X at or above the stated threshold, count actual integers in X<n≤2X, with the actual mod-216 slice count as denominator when applicable. The exception is absence of the original representation a²+b²+3^c+5^d in nonnegative integers.

| Scope | Sufficient X threshold | Strict cap (ppm) |
| --- | --- | ---: |
| Whole window | 2^(2^174) | 224.202369437801 |
| Whole window, tighter rate | 2^(2^178) | 224.202168635953 |
| Each fixed even slice | 2^(2^196) | 225.001963952546 |
| Each fixed odd slice | 2^(2^192) | 226.887155599480 |

The first row strictly improves the actual finite cap in #1629 and the threshold's parameter 328. The thresholds remain extremely large, are only sufficient, and do not give a pointwise or finite-prefix representation theorem. The distinct verified asymptotic result is #2056.

The source proof is FINITE_WINDOW_THEOREM.md with all-43 head, complete mixed-conductor tail, split Euler, and shaped lattice companion proofs. We retain the pinned #1548 actual shifted-convolution error chain and the exact #1592 physical scores; see PROVENANCE.md. The finite experiment portion was independently rebuilt with actual endpoints and separately verified on Wave 226, and does not stand in for the analytic lemmas. INDEPENDENT_AUDIT.md records the historical candidate review before root confirmation; root subsequently repeated the exact physical winner and stopping computations.

```sh
g++ -O3 -std=c++17 marker.cpp -o marker && ./marker
OPENBLAS_NUM_THREADS=1 python3 -I -B replay.py
```

The replay requires NumPy and gives all 216 physical head weights and four exact rational ceilings. No downloaded code was executed during root's independent replay.