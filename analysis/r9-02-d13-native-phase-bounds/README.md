# R9-02 exact native D=13 phase bounds

For the fixed complete receiver whose tag is `1694572635`, every point in the
original signed integer chamber satisfies

- `J=f34` implies `τ ≤ 3515`.
- `J=f36` implies `τ ≥ 19097`.

These bounds exclude 57 more original phases in each branch than #3456.
The bounds are necessary conditions. The endpoint phases `τ=0` and `τ=22610`
remain in their respective allowed windows.

## Offline replay

Run with Python 3.10 or newer, with assertions enabled. All inputs are in this
directory. The verifier uses only the Python standard library.

```sh
sha256sum -c SHA256SUMS
python3 -I -B verify.py
```

The verifier authenticates the original input bytes, reconstructs the complete
receiver and both exact physical endpoints, checks all four signed polynomials,
and verifies contiguous coverage. Its deterministic output matches
[RECEIPT.json](RECEIPT.json). The [proof](PROOF.md) gives the integer implications
behind the checks.

| Row | Depth r | Original τ | K | P degree | V | Height | Strict binary margin |
|---|---:|---:|---:|---:|---:|---|---:|
| F3516 | 3516–3569 | 3516–3569 | 38082 | 5 | 79769 | Triangle | 0 |
| F3570 | 3570–4732 | 3570–4732 | 35702 | 4 | 78541 | Signed constant interval | 0 |
| G3514 | 3514–3567 | 19043–19096 | 38086 | 5 | 79724 | Triangle | 2 |
| G3567 | 3567–4729 | 17881–19043 | 35762 | 5 | 78567 | Triangle | 21 |

For a selected height bound `H`, the margin is the largest integer `b`
with `2**b * H < 3**V`. A margin of zero still certifies the strict inequality.
F3570's triangle bound fails. On G3567, the archived lift has weighted
constant-layer valuation 78700. In this replay the reconstructed lift gives
78567, tying the first layer. Both lifts give the same minimum and margin.

## Exact vectors and provenance

The four vector payloads contain every exact signed coefficient. They are
required for replay. Each ASCII file is Base85 of zlib-compressed binary records
with 76-column wrapping. A record begins with the big-endian header
`>BBII` containing the two monomial indices, a power of 3, and the byte count
of a signed big-endian two's-complement integer. The exact coefficient is
that integer times the indicated power of 3. For a zero coefficient the
exponent is zero. The canonical decoded SHA-256 hashes the ASCII lines
`i,j,signed_lowercase_hex\n` in archived order, without hex prefixes.
[rows.json](rows.json) records the canonical vector, payload, and archived
certificate hashes. The verifier reconstructs `P`, expands every Taylor layer,
and calculates both height bounds.

The source archive `A303656_R9_02_research_bundle.zip` has SHA-256
`49163f6d67b893a63cbaf3abe982bfe61303f12c06b4f08dd6050be596fd24a3`.
With a copy of that archive, a separate check compares every decoded
coefficient and monomial to the archived rows.

```sh
python3 -B audit_archive.py /path/to/A303656_R9_02_research_bundle.zip
```

The [authenticated source inputs](https://github.com/Samsen879/a303656/tree/e8f36f9ef2ee2b217f0cf92c0d47e15aea6cd0e2/analysis/r7-02-synchronized-integral-chamber/fixed_inputs)
are from commit `e8f36f9ef2ee2b217f0cf92c0d47e15aea6cd0e2`. The
[prior phase bounds](https://github.com/Samsen879/a303656/blob/c2e74fc4eb0f6ba6e942072e59566cc992cd0160/analysis/r8-02-d13-exact-phase-restrictions/README.md)
are from #3456 at `c2e74fc4eb0f6ba6e942072e59566cc992cd0160`.
