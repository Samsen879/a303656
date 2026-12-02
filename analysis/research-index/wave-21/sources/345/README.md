# Literal first-failure ledger for 121 index-76 parents

Fix p=11, native catalog index 76, twist 1, constants (1740,1722,1688,1362), gauge x_0=1 and the specified 121 distinct mod-121 parents in its (alpha,beta) plane. Write q=beta-3*alpha mod 11. The least failing precision and root count at the previous precision are:

| q | No roots modulo | Per-parent previous count |
|---|---|---|
| 3,5,10 | p^6 | p^20 |
| 0,2 | p^7 | 2*p^23 |
| 6,9 | p^7 | p^23 |
| 7 | p^8 | p^28 |
| 1 | p^10 | at least one original root; exact count not asserted |
| 8 | p^10 | 2*p^32 |
| 4 | p^11 | 12*p^35 |

Thus none of these literal balls contains an original-system Z_11 point. The deepest positive precision is p^10, realized in all eleven q=4 balls before the final obstruction. Other mod-121 parents, other catalog indices, and the representation conjecture are not excluded by this local result.

The checker reconstructs all 121 original parent coordinates and their distinctness. It computes the p^5 and p^6 tables anew with a unit minor of the original Jacobian. Later certificates are joined by actual original parent coordinates and exact free-coordinate charts: q=1 bridge and closure have identical 121 tangent cosets, q=4 has identical eleven t mod p coarse classes across the four later certificates, and q=8 has the same 22 disjoint 121-point planes in each parent at the last two stages. It also repeats the eleventh-layer q=4 computation with signed Newton nodes and independent digit-by-digit scalar pivots. It checks original-coordinate witnesses and inconsistent next original Jacobian lifts. The full ledger is keyed by the literal parent, not a reduced root label.

## Transferable certificate and original index-1 control

For a literal parent modulo p^r and a unit minor of the original Jacobian, solve the chosen unit rows uniquely as an integral implicit graph. For free-coordinate perturbations p^r*t each Taylor term of degree d has factor p^(r*d). At precision p^e the residual is a polynomial of degree at most floor((e-1)/r). If this is strictly less than p, the usual multi-index Newton nodes determine the coefficients uniquely modulo p^e because all factorials used are units. If all rows vanish on the graph at p^(e-1) and a normalized residual row is a nonzero constant mod p, the whole ball has exactly p^(k*(e-1-r)) roots at p^(e-1) for k free coordinates and none at p^e.

The pinned native index-1 control uses its own gauge x_2=1 and an independently printed full parent. The original rank is 27, k=5, r=2, e=5. One residual row (28) is the constant 8 after division by p^4 mod p; the parent has p^10 roots modulo p^4 and none modulo p^5. A different named parent in index 1 has a genuine p^5 root, so the control does not claim index-wide closure.

## Replay

Use the [pinned index-76 evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero) for frozen inputs and replay.py, sixth121.py and seventh_rankzero.py. Add [the eighth-layer helper](https://github.com/Samsen879/a303656/tree/1e540aa0d8d5b344e9da94a7fadb301ee5cb3005/analysis/r11_eighth_one_parent) and [parent frame](https://github.com/Samsen879/a303656/tree/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template) to PYTHONPATH.

In SOURCES assemble close_remaining.py from #303, bridge.py from #306, slice_transition.py from #310, eighth_transition.py from #314, native_transition.py from #318, the original unguarded q4_tenth.py from #322, both q8 files from #328 and q4_eleventh.py from #334. The checker verifies the preceding SHA-1 Git blob identities before applying in-memory ledger hooks and signed-pivot substitutions. The expected whole-plane canonical SHA-256 is c7781f5eb5490bcb0a13ef09c1618901cdba23d404c401e67a502cc7f9d41a3e. The exact q=4 layer check is separately pinned inside.

    python3 -B plane_certificate.py "$BASE/frozen" "$SOURCES"
