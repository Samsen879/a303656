# Exact terminal-depth parity and reciprocal increments

`TerminalParity.lean` is standalone Lean 4.28.0 Std. Exact depth e
means p^e divides a signed integer and p^(e+1) does not.

For a positive step L, suppose the residual R(j0+L*t) agrees with c
modulo p^s for every natural t, and c has exact depth tau. When
s <= tau, assume that the exact quotient
Q(t) = R(j0+L*t)/p^s preserves and reflects congruence modulo every p^e.
Here p >= 2. `terminal_odd_iff` proves that a positive index with odd
exact depth exists exactly when tau is odd or s <= tau. If tau < s,
the depth is frozen at tau. Otherwise injectivity on the finite
residue block implies surjectivity. The proof chooses Q(t) = 1
modulo p when s is odd and Q(t) = p modulo p² when s is even. The
synthetic controls exercise both saturated branches and frozen even
rejection.

`ReciprocalDepth.lean` proves the unordered two-depth formula.
For positive exact depths a and b of x and y, given depth w of U−1,
the congruence U(1+x)(1+y) = 1 modulo p^(w+1) gives exact depth w
for x+y+xy. Given D = a+b, the two marked depths are both D/2 if
D <= 2w, and are w and D−w in either order otherwise. The proof
uses only signed divisibility. The unequal synthetic case has
opposite parities, so its ordering still matters.

## Pinned #3693 controls

At p = 59, Lean checks the exact primitive trace quotient by direct
integer recurrence, its depth D = 2, and the reciprocal residue
data modulo 59². The scalar lift has w = 1 and both marked
increments have depth one. The original shift-6 phases 8 and 20
modulo 29 have positive prime-zero seeds 472 and 1180. Their units
are 21 and 30 modulo 59 in the exact depth-one residuals. The full
holding step 3422 preserves both phase locks and the prime-square
digits. Both native sequences instantiate the frozen part of the
positive-index theorem at truncation s = 2.

The general derivation of the normalized isometry, the p-adic
terminal trace identity, and the identification of a rational
primitive valuation with the sum of marked depths are external
inputs to the corresponding abstract results. The native fixture
checks its finite modular and trace arithmetic directly.

## Cold replay

Run `bash replay.sh --core` for the standalone lemmas or
`bash replay.sh UNIFORM NESTED CLASSIFICATION NORM FRESHNESS CLOCK` for the native replay as
well.
`LEAN_BIN` can select the official Lean binary.
Both modes check source hashes and compare declaration-level axiom
output after a fresh build. The full mode also checks each dependency source manifest or authenticated
archive hashes.

Each full-mode input is an immutable public source directory (SOURCE_PINS.txt) or its authenticated original ZIP.
