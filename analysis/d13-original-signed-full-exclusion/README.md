# D13 original (1,1) source bridge

`D13SourceBridge.original_full_exclusion` in `Bridge.lean` uses the actual
accepted 16,001-clip report under stock block 31 from the original
receipt transfer. It derives the two late gates with
`D13Gate17.native_both_late_gates`. A kernel check binds the two bundles'
scale, progression and residue lists to `NativeD13.lateGates`. This is the
same Boolean used by the original finite route and primewise order proof.

## Eligible index bound

Let `u(x) = firstU + stepU*x` and `e(x) = F*u(x)`, as in the original
`s=1` row. The inherited `exact(s,u)` requires `EL <= e <= EU`. The
new extractor reads the two literal ends from the pinned weighted
ancestor and checks their linkage to the exact rank row. Lean checks that
the first and last indexed physical exponents lie in `[EL,EU]` and that
the adjacent predecessor and successor lie outside. Monotonicity then
proves `EL <= e(x) <= EU` iff `x < 8796306673154233` for every natural
index. The last accepted index is `8796306673154232`. The endpoint
model is closed in the physical variable and half-open in the index.

## Final theorem premises

- `NativeResidues` supplies the original modular and stock residue data.
  The pinned Python replay reconstructs these values, and Lean checks the
  implications of their residue identities.
- `NativeEquationWitnesses` supplies the original closed physical interval
  and natural quotient, height and two square witnesses for each eligible
  candidate at its given original native index. It also supplies the
  original stock equality `gcd(F*u,R) = F*u`. The hypotheses express the
  original `exact` source constraints. The eligible-to-witness and
  source-to-Lean linkage stay external.
- `NativeRouteAllocation` supplies the prior candidate-to-route and
  prime-allocation claims exactly as before.
- `NativeTerminalComplete` and `AuthenticReceiptProducts` keep the
  original terminal-capture and receipt-product semantics explicit.
  Terminal generation and terminal completeness are external.

The last-clip omission still has covered-product gcd 1 and the actual
whole reporter rejects it. A separate in-window synthetic witness on
the original signed index 25 satisfies the exact equations and both
sets of gate residues, with `e % 96 = 1`. Omitting the stock equality
allows it to fail the actual two-gate Boolean. The two fixtures exercise
different premises.

## Pins and replay

The exact prior receipts and gates ZIPs are bundled under `upstream/` and
checked by SHA-256. All upstream source pins remain in those bundles.
The final raw ZIP is pinned at
`561980df1369213be47b0fc08639d4e6e7f2265804d5af40b9b82f26327230cc` and the
embedded range certificate at
`9086fe8aed56c48c61fd215066151a2ea68c85c3b3b647aeca796f01bf803e2f`.
The replay stages a single shared `RouteKernel` after checking that its
gate declarations match the separately published gate source. The two
gate modules that imported `GateTable` import that shared module instead.
All Lean proof bodies are copied as-is.

Use Lean 4.28.0 Std release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`, Bash and Python 3.9 or later.
The exact upstream source directories are pinned to:
- [Receipt and exclusion kernel (PR #2862)](https://github.com/Samsen879/a303656/tree/177f7759c05d38af6acaf1c572944f12c9b6781b/analysis/lean-native-sign1-full-receipt-certificate)
- [Both native gate proofs (PR #2867)](https://github.com/Samsen879/a303656/tree/a492df3268a7952b4e8684f24fc4ed8fed31aa8f/analysis/analysis/d13-original-both-late-gates)

Download or check out those directories independently. The full proofs and
extraction inputs actually used are checked against their per-file SHA-256
pins. Set RECEIPTS_DIR and GATES_DIR to those directories. Use
`bash replay.sh --lean-only` to build from their checked reductions,
or `bash replay.sh ARCHIVES ANCESTRY VERIFIER PHASE10 ROUTES_ZIP GATE19_ZIP`
to redo the original-source extraction. Pin provenance travels with the
two dependency folders. No raw receipt ZIPs are distributed by this increment.

Full source replay reads the ten pinned raw archives, verifies per-clip
receipt identities and regenerates the grouped product data, both gate
data files and the physical endpoints byte-for-byte. It reads the
archived verifier as source bytes. It uses no native search or scan.
