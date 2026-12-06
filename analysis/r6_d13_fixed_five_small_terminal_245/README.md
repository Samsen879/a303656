# D=13: exact 245-terminal ledger at the frozen five-small-row plus axis

This is a complete finite enumeration for the 44 explicitly disjoint paired minus-factor exchanges with the **one fixed** d of ternary valuation 22061. It expands [#2383](https://github.com/Samsen879/a303656/pull/2383)'s two direct controls into a scoped terminal ledger. It does not enumerate other plus divisors or the broader joint large-prime family.

| Cut | Ordered masks |
|---|---:|
| Four necessary exact base residue menus | 145,641,865 |
| Original orientation and mod-64 head | 3,033,352 |
| Fifth base residue menu | 4,340 |
| All five small exact p² rows | 3,247 |
| Original mod-3 head and all 42 inert constraints | 947 |
| Actual integer coordinates and ordinary height | 245 |

The 245 literal points split into 122 for K=49 and 123 for K=70 modulo 73; both distinct large rows fail for each. Each terminal reconstructs the two signed Gaussian outputs and tests the exact valuation rows (including the large rows). Correct CRT matching retains all equal keys via sorted table continuation, not just one. The two large-row direct controls at different d are separately [#2388](https://github.com/Samsen879/a303656/pull/2388).

Run `python3 verify_terminal.py` with NumPy installed. Exact modular arithmetic in int64 arrays is safe: the largest join product is <132509381²<2^63; all constructions of original integers use Python arbitrary-precision integers. The replay verifies the pinned ledger SHA-256 and all intermediate counts. Expect roughly 0.8 GB RAM or more for the dense key lookup and work arrays.
