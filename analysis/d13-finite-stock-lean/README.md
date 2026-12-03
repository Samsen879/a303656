# Finite signed-root and stock-product certificates

`FiniteStock.lean` checks an exact ordered inventory of a finite clipped
arithmetic progression. Its domain requires both inclusive physical e
bounds, the tile bounds, the original progression, and the signed phase.
The kernel proves that this domain is exactly the enumerated address
list, which has no duplicate addresses.

For a row with a verified modular inverse of u, the signed-root cut
screens the quotient and trace at the padded modulus. Under the literal
integer `(E*u)*k=N`, an empty shortlist rules out exact signed roots.
A row with a missing or invalid inverse stays in the stock stage.
The same is true of every row with a nonempty shortlist.

The stock receipt must equal the modular product of the specified
stock factors of these retained rows. The exact product and gcd lemmas
show that a nontrivial retained factor cannot divide the configured
stock if the receipt is a unit. The combined theorem
`verified_excludes` rules out candidates that satisfy the exact
domain, quotient and signed-root hypotheses and whose stated factor
is a nontrivial divisor of the authentic stock. The choice and
ownership of that factor come from the native allocation. A rejected
certificate supplies no exclusion.

## Original D=13 control

Use only the documented singleton owner-31 shape for j=1, signed key
(74593,17), state 1. The original band and shapes are fixed by the
[#3345 manifest at f1d04a83737148482d88799dd21f0f23b95cddb6](https://github.com/Samsen879/a303656/blob/f1d04a83737148482d88799dd21f0f23b95cddb6/analysis/d13-j1-74593-17-joint-valuation/SHA256SUMS.txt).
The receipt SHA-256 is
`af84eedc89473fbac9374afdf408097da07489a7cab17033c7165135170b02df`.
The [#3016 handoff](https://github.com/Samsen879/a303656/blob/1a43c693f52966548e453250017e3fd3d3be2db7/analysis/d13_j9_factor33_final_signed_window/handoff.json)
fixes the original e cut and denominator. The F34 source supplies
the actual receiver and signed lower-root window.

The test tile uses addresses 6 through 9, inclusive, measured from
the original band start. The endpoints are 1835404339067241251354897
and 1835404339067241252192113, with stride 279072. Its exact height
bounds on e are E times those addresses. The literal positive
quotient has inclusive k bounds ceil(N/(E*tileHi)) and
floor(N/(E*tileLo)), proved from the same product equation.

The precision-11 signed joint cut at modulus 286 retains two
nonempty shortlists and drops one empty shortlist. The last
row shares the factor 11 with 286 and has no inverse there.
It is conservatively retained. The first row has projected signed
pair (64,168), but Lean proves its address fails genuine owner-31
stock divisibility.

The exact product of the three retained addresses is a unit modulo
the 3,635-bit reduced owner-31 block. Its lowercase hex SHA-256 is
`380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c`.
Replay equates the previously pinned Lean stock literal with the
entry in the original compact stock archive. The Python exporter
only reads and authenticates these bytes and exports the four
rows and residue. Lean independently verifies the CRT filters,
complete inventory, modular product and gcd.

A duplicate-address substitution and an omission both have
recomputed unit products and both fail the inventory check. A
separate injected-stock-factor control supplies the correct residue
zero and fails the unit check. Only the specified four-address
singleton tile is excluded under the stated native constraints.
The rest of the singleton band and the pair shape are outside
the certificate.

## Cold replay

Use Lean 4.28.0 Std, Python 3, unzip and sha256sum. Supply the
directory with the four prior source ZIPs named in the script
and the original `D13_fixed_U_mixed_q_order_caps.zip` archive.

```sh
sh replay.sh /path/to/prior-source-zips /path/to/D13_fixed_U_mixed_q_order_caps.zip
```

The original archive SHA-256 is
`0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957`.
Replay compares the generated data byte for byte, rebuilds from
fresh sources, and audits 20 declarations. The only allowed axioms
are `propext`, `Classical.choice` and `Quot.sound`.
