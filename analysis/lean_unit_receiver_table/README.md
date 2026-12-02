# Exact unit-denominator receiver tables

The source uses signed integers for the trace and radicands. Take a modulus `p>0`, a receiver with numerator `g*N`, linear coefficient `h=13H`, and constants `c₁=σ` and `c₂=σ+52A`. An explicit inverse `i` for the denominator `e` means `e*i ≡ 1 mod p`.

- `actual_squares_direct` starts from the exact quotient equation `N=e*k` and both exact integer square equations for `cⱼ-(g*k-h*e)^2`. The quotient identity forces `k ≡ N*i mod p`, so the two table radicands are square residues. Zero is included.
- `actual_cleared_trace` gives `e(gk-he)=gN-he²` over the integers. `cleared_iff_direct` verifies that the two tests on `cⱼe²-(gN-he²)^2` are equivalent to the inverse-based tests when `e` is a unit. The reverse direction multiplies witnesses by the supplied inverse.
- `eTable_lookup` proves exact membership in the executable finite e-table, which checks unit status and uses the cleared radicands. `pullback_lookup` proves that filtering canonical u classes by `E*u mod p` gives exactly the same test for that E. `actual_squares_pullback` combines these results for `e=E*u`. The proofs also work for composite moduli with an inverse.

## Pinned controls

The literal controls are from [#3048](https://github.com/Samsen879/a303656/pull/3048), head `2464998aead03bf2b920cac90b03c771af8e0e91`. The public `receipt.json` SHA-256 is `8e33be24c7afc42690f939030998d7443054d33d507c03c56e0793f2ac980aac`; the public `SHA256SUMS` SHA-256 is `c376169323481387bed190cd06dbd3d53cd27d27a6d18b08df8af6b8861fdcba`. Both match the exact head. The standalone Lean replay uses the preserved literal values from those published controls.

Lean recomputes all 16 accepted mod-43 denominator classes from receiver residues `(24,1,42,29)`. At the archived `(148417,1)` address, the correct `E*u` has residue 6 and radicands `(38,25)`. Substituting the `(633313,1)` denominator yields residue 13 and radicands `(27,14)`, so the transplanted lookup rejects. The archived nonzero quotient remainder makes this a projected-address control.

Lean also checks that the archived `(693617,1)` denominator has valuation one at 17, hence lacks a modular inverse there. A separate exact example modulo 9 uses `N=6=e*k` with `e=3` and `k=2`. Both cleared squares pass, while the original lower radicand 2 is nonsquare. The native receiver reconstruction, nonunit depth-one radicand calculation, recorded quotient remainder and original stock claims remain external. The source runs no native stock tests.

## Flat replay

From this source directory, run

```sh
bash replay_receiver_table.sh
```

Use the included Elan marker or set `LEAN` to a Lean Std 4.28.0 release binary. The script verifies the source hashes, compiles two flat Lean modules in a fresh temporary directory, and audits 20 declarations. The development has no package dependencies.
