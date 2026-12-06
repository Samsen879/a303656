**There is a minimal three-row conflict on the literal frozen ladder.** A complete Pell read at \(5039\), even valuation at \(10079\), and exact valuation one at \(161263\) are jointly impossible. Every pair is realizable on an infinite frozen refinement.

### Constructive restoring order

First combine the ladder and the prescribed complete reads into a compatible anchor \(t\equiv b\bmod B\). Keep valuation constraints as separate rows. For inert prime rows draw \(r\to s\) when \(r\mid d_s\), where \(d_s=\operatorname{ord}_s(\gamma^S)\). This edge records that row \(s\) reads the \(r\)-adic coordinate.

Mark the reserved witness, every row whose required valuation cannot be repaired on every phase, and every row whose prime divides \(B\). **The full panel is feasible exactly when the marked rows and their ancestors are feasible.** To construct an extension, freeze a realizing core’s reads at sufficient finite depth, then restore discarded rows in increasing prime order. When repairing \(r\), the anchor and core periods leave its digit free by construction. Earlier restored rows also leave it free, since \(d_s\mid s\pm1\). Holding \(t\bmod d_r\) then leaves the \(r\)-adic lift available. For parity, a step of \(d_r r^2\) suffices to freeze the repair.

Every edge satisfies \(s\ge2r+1\). The lower candidate \(s=2r-1\) is \(1\bmod4\). Thus a path of length \(k\) from \(r\) to \(s\) requires \(s+1\ge2^k(r+1)\). With only a target \(q\) marked, every other row above \((q-1)/2\) is restorable after the core is fixed.

### Minimal conflict with actual frozen rows

Use the depth-one ladder \(t\equiv43494\bmod811\cdot1621\), and impose:

| Row | Constraint |
|---|---|
| A | Complete Pell read at \(5039^2\) from \(t=3043\) |
| B | \(v_{10079}(W)\) even, with zero allowed |
| C | \(v_{161263}(W)=1\) |

A has exact period \(229\cdot5039\), so it fixes \(t\equiv3043\bmod5039\), a hit phase at \(10079\). In this phase the unique lift to divisibility by \(10079^2\) is \(t\equiv7390\bmod10079\). C requires \(t\equiv3013\) or \(5656\bmod10079\). Therefore A and C force \(v_{10079}(W)=1\), violating B.

Exact CRT controls realize every proper pair:

| Retained rows | Frozen \(t\) | \(v_{10079}(W)\) | \(v_{161263}(W)\) |
|---|---:|---:|---:|
| A, B | \(104123142233293159804\) | 2 | 0 |
| A, C | \(1387935965718397115227\) | 1 | 1 |
| B, C | \(1413378384843020981536\) | 0 | 1 |

The \(5039\) row is a unit everywhere on the frozen orbit. Replacing A’s complete read by a parity-only requirement therefore makes the triple feasible. This is a conflict caused by what the smaller read preserves.


Independent frozen replay: `python3 -I -B check.py`. It verifies the period of the complete read, the distinct phase and lift conditions, the joint conflict, and all three CRT controls. The finite panel theorem holds for rows whose valuation can be repaired on every shallow phase when their own digit stays free; report explicitly when this is not guaranteed, and mark those rows. This does not settle an infinite panel or H91’s tenth item.
