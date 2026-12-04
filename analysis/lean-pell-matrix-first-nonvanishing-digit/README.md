# First nonzero digit of an integral matrix return

Run `bash replay.sh` from this folder with official Lean 4.28.0 on PATH, or
set `LEAN_BIN` to that executable. `bash replay.sh --core` runs only the
generic portion. Replay uses a fresh build directory and bundles every
non-Std dependency. It checks the file hashes and matches the declaration
axiom output. The numerals use kernel `decide`.

## Generic arithmetic

Let `A = I + p^w B` with integral 2-by-2 matrices, odd natural `p ≥ 2`
and `w ≥ 1`. The exact second-order binomial expansion has cubic remainder.
Its quadratic coefficient is divisible by odd `p` when taking the
`p`-th power. Thus `A^(p^s) = I + p^(w+s)(B+p C_s)`.
More generally, for a linear readout `L` and any nonnegative `i,s,m`,
Lean proves the exact signed equality
```
L(A^(i+p^s*m)) - L(A^i) = p^(w+s) (m L(B) + p z)
```
for some integer `z`. If `gcd(p,L(B)) = 1`, the readout difference has
exact depth `w+s` whenever the exponent gap has exact depth `s`. This
statement also handles either ordering of the indices. It uses no
primality of `p`.

For `u_t = L(A^t)` and `R(t) = C u_t^2 + D`, a second check
`gcd(p,2 C u_0) = 1` transfers the exact divisibility equivalence to
`R(i)-R(j)`. If also `p^w | R(0)`, all quotients `R(t)/p^w` are exact
and form an isometry in the finite-congruence sense of `TerminalParity`.
Equal indices satisfy the divisibility equivalence at every depth, and
a zero residual has no finite exact depth.

## Pinned Pell application

Use the literal integral matrix `T = ((4,3),(5,4))`, the seed `(1,1)`
and `R_6(j) = 70 u_j^2 - 2` from the pinned #3693 source, where `u_j`
is the first coordinate of `T^j (1,1)`. The exact matrix equality
`T^58 = I + 59 B` holds, with `B ≡ ((0,11),(38,0)) mod 59`. The two
even mod-29 phases are exactly `j = 8 + 58t` and `j = 20 + 58t` for
nonnegative `t`. This phase conversion uses integer arithmetic alone.

In these charts the coordinate digits are both 29 mod 59. The derivative
digits are respectively 41 and 18, and the initial quotients are 8 and
33 mod 59. Lean proves `R_6(j)/59` is an isometry separately on each
chart and composes it with the existing terminal parity theorem to
obtain a positive index of exact odd depth on each. The ordinary trace
of the same return has first digit zero. The proposed trace isometry
fails at the adjacent indices 1 and 0, at depth one.

The local chart inputs are taken from #3693 and pinned in
`SOURCE_PINS.txt`. The full integral matrix and two-phase residual
identities are verified here. The general identification of marked
torus roots with original Pell residuals, the reciprocal cyclotomic
trace formula for terminal depths, and compatibility with arbitrary
simultaneous full-return locks remain outside this package.
