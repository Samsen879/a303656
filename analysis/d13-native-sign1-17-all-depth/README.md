# D13 sign-1 two singular branches at every 17-adic depth

The original mark-two exponent is e=289*a, with a a unit at 17.
Write N=289*N0, K=C*N0, B0=289*(13*H), and
S0=sigma, S1=sigma+52*A. For each positive depth d, define the local
system with modulus q=17^d by

```text
a*k             = N0       mod q
T + 13*H*e      = C*k      mod q
L*L + T*T       = S0       mod q
M*M + T*T       = S1       mod q
```

The first relation is exactly the original quotient congruence e*k=N
modulo 17^(d+2). It is a local congruence.

## Verified all-depth criterion

Put W(a)=K-B0*a² and P(a)=S0*a²-W(a)².
The Lean theorem `native_mark_two_every_depth` says that the local
system is solvable iff the least nonnegative residue of P(a) modulo q
passes `squareGate d`. To see the reduction, multiply the height
congruence by a using the quotient, obtaining a*T=W(a) mod q.
The factor a is invertible at every depth. The upper numerator
S1*a²-W(a)² has residue 4 modulo 17, so its square root always
lifts and places no further restriction. The asserted equivalence
is for both square equations and the quotient and height together.

`square_unit_step` lifts an existing unit square root by one digit.
`square_at_strip` cancels one factor 17² at a zero first read.
The resulting exact recurrence uses a small fixed-size field check
and no table that grows with d. In valuation form, zero modulo q
passes. If the first nonzero digit is visible at valuation v<d,
`square_at_visible_valuation` proves the condition is even v and
a square leading unit modulo 17.

## Singular root discs

On either residue r=3 or r=14 modulo 17, the signed polynomial has
the exact secant identity

```text
P(a)-P(b)=(a-b)*(a+b)*(S0+2*K*B0-B0²*(a²+b²)).
```

When a and b both have residue r, the factor after (a-b) has
residue r. It is a unit. `singular_root_step` extends a root by one
digit, and `singular_roots_every_depth` supplies roots at each
positive depth. `same_branch_congruence_iff` proves equality of
polynomial residues iff the arguments have the same residue at that
depth. In particular each disc has a unique root class modulo q.
These are finite-depth theorems, with a compatible one-step lift.

Equivalently, take the root for the chosen branch modulo q. An a
equal to that root modulo q passes. Otherwise let v<d be the first
digit at which a differs from the root, and let c be the leading unit
of their signed difference. The secant identity gives valuation v
and leading unit r*c for P(a). Both r values are nonsquares.
Consequently the displacement rule is even v and a nonsquare c.
The kernel checks the secant formula, congruence preservation,
both first-digit unit effects, and the square valuation test.

## Controls on the original sign-1 phase

All four controls use the original j=10, sign-1 row, its full residue,
and its closed e cut. Each exponent fails literal divisibility into N.

| Native index | a mod 17 | Lower numerator mod 17³ | Checked result |
| --- | --- | --- | --- |
| 1385 | 3 | 3757 = 17²*13 | The earlier positive passes every positive depth. |
| 25950 | 3 | 2941 = 17*173 | The earlier negative still fails, by odd valuation. |
| 243278 | 14 | 3757 = 17²*13 | A positive on the other disc passes every positive depth. |
| 502511 | 3 | 867 = 17²*3 | Passes at depth two and fails at depth three, with even valuation and a nonsquare unit. |

The two all-depth positive controls demonstrate that solving the
17-adic system does not supply literal e*k=N. One-variable lifting
supplies local k and square residues. The original integer quotient,
integer square witnesses, stock membership, and candidate eligibility
are separate requirements.

## Replay

Use Lean 4.28.0 Std release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`, Python 3.8 or newer,
Bash and coreutils. Apply the plain patch in an empty directory or
extract the source ZIP.

```bash
bash replay.sh "$STOCK_SPLIT" "$PRESTOCK"
```

The two inputs are the pinned
`D13-original-sign1-stock-split.zip` and
`D13-original-sign1-prestock-eligibility.zip`. Their archive and
module digests are in `SOURCE-PINS.json`; the preceding next-digit
ZIP is listed as provenance and is not a replay dependency. The
script stages just two literal modules and the pre-stock gate,
builds fresh sources, and audits 27 new declarations. It uses no floor,
stock lane, native range, or receipt replay. No original archive or
receipt data is in this bundle.
