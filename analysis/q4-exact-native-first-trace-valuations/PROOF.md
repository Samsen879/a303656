# Exact 2-adic first-trace valuations for the two native w=1 compact fibres

For each nonzero original argument L, pair x with L/x in the Kloosterman sum. A nonsquare L contributes only paired terms and hence is divisible by two coefficientwise in the cyclotomic integral group ring. After division by two, reduce using each pair representative once. For square L, the fixed points supply the reduced sum directly. The two original rates are squares, so a true physical point with h nonsquare centres has valuation at least 2h.

The complete native finite-field scan over collision-free b=u² and y finds exactly two (b,y) at the least h for each original 18-tuple. The reduced contributions of these points are combined with both signs of u and the original additive twist. The bit-polynomial arithmetic checks coprimality of the resulting leading coefficient with the p-th cyclotomic polynomial modulo two. Thus it is a unit at every place above two. Dividing the trace by the original odd powers of p does not change its valuation.

| Tuple | Good square b | Least h | Minimizing (b,y) | Exact trace valuation |
|---|---:|---:|---|---:|
| A | 132 | 20 | (70,866), (939,139) | 40 |
| 11A | 160 | 18 | (398,144), (611,861) | 36 |

Replay: `python3 -I -B check.py`. This finite statement verifies exact leading trace orders on the two original compact fibres. It does not compute either characteristic polynomial, decide its signed roots, or assert a global layer.
