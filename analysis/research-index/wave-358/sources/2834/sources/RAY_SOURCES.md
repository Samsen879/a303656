# Source pins

The replay bundles the analytic pair theorem, its odd-prime input, the aggregate pair and order-tail arguments, and the repeat-shift estimate. The exact source members are protected by the bundle's SHA256SUMS.

| Predecessor archive | SHA256 | Bundled use |
|---|---|---|
| a303656-mod60-individual.zip | a4c6606b17774a6d71aaf5d98864c836bfdad0118e1a2a5643dbe16c390aaad3 | sources/PAIR_INPUT.md and sources/ODD_INPUT.md |
| a303656-aggregate-mod60.zip | d32278bdaa2965358251fe27e3ed1880fc79812863f0dcb6352816474da966e4 | sources/AGGREGATE_PROOF.md, order_input.py, and excerpts for the coefficient and order kernels |
| a303656-third-moment-repeats.zip | 47aa7d321ac120b9cfb67cb5c7ce20f2ef0e29ebe534ce2f7543b51ba3fae845 | sources/REPEATS_PROOF.md |
| a303656-eight-phase-contrast.zip | bb6b64e73979195b683aae4c8edb19cc919e568f51f541cf8045449f0c29feca | earlier \(10\bmod60\) method and the provenance of the reused directed envelopes |

The high-order bound in the bundled recurrence is obtained at \(U=2^{14}\) from the pinned public divisor-product proof's Section 2. Substitution gives \(3773/122880\). The weighted \(2\)-parts used here follow the bundled aggregate proof. [Public proof pinned at 6f5aad1815b826f6b96ba0c25ba2a1d3d728b1b4](https://raw.githubusercontent.com/Samsen879/a303656/6f5aad1815b826f6b96ba0c25ba2a1d3d728b1b4/analysis/ordinary-support-local-series-density/PROOF.md)

The replay runs offline. The default uses the pinned outward envelope ceilings. With --recheck-order it validates those ceilings by the reused order recurrence, including the exact prefix subtraction. It evaluates the target physical pair matrix in \(8\bmod60\).
