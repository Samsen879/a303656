# D13 j=9 block-31 smaller-factor receipt replay

This bundle uses the original signed key `(1,17)` at `j=9`.
It combines the 16-interval ledger from
[PR #2968](https://github.com/Samsen879/a303656/pull/2968/files),
head `f5627d0e43a83b5bd25fe0f29c7759d389a0a5cc`, with the exact seed
bound to the [published #2957 commitment](https://github.com/Samsen879/a303656/pull/2957).

## Checked arithmetic

- The 16 labeled half-open intervals partition `[0,4016943376)`.
  Every in-range index is covered exactly once. The progression is
  `296728570193 + 93024*i`.
- The kernel verifies all 16 numeric residues are reduced units against
  the 3,635-bit block-31 modulus. It evaluates the full fold and its
  gcd, which is 1, and the whole-branch receipt reporter accepts it.
- The shortened interval `[3506438161,3758096384)` has 251,658,223 terms.
  Its four published class residues fold to its primary residue.
  Removing precisely that interval gives an exact 15-residue fold
  with gcd 1 and leaves the displayed gap. The whole-branch reporter
  rejects the omission.
- The older 15-residue proofs, the final six-product and five-product
  checks, and the prior theorem interfaces are retained.

`no_certified_block31_factor` uses the complete arithmetic check and
the explicit `Authentic` premise equating the supplied residues to
the exact progression products. Source authentication and correct
engine evaluation remain external. This replay runs no native engine
and materializes no progression products. Blocks 30 and 33 and the
whole `j=9` window remain open.

## Input pins

`inputs/initial.json` is the published digest-only receipt for
`[0,16777233)`. The independently supplied `inputs/seed-exact.json`
contains the numeric residue. Its whole-file SHA-256 is
`4b72d583d41b7c7d11cc93f85fb1d3a63f0a14d76b310536ff1a5118eaa9d891`.
The exporter checks the file digest, phase, key, block, and exact
interval against the published receipt. It parses the hexadecimal
integer, verifies its reduced range and canonical lowercase encoding,
and hashes that encoding without a newline. Its SHA-256 matches the
seed receipt and the published commitment
`cb87598c3673f1a59c27786365bbe3ce3d50c937237e97e34df29d6c9e37fc97`.
Lean separately computes the seed gcd from the numeric literal.

| Compact source archive | SHA-256 |
|---|---|
| `D13_j9_factor_min_source.zip` | `4556a8084ab91981bd24a9f22b99af66a77ce5fe2b1795999059982172f53fb0` |
| `D13_j9_factor_calibration_source.zip` | `c86b8c4b9a2aed3179fb9b4cae81858c18f7309bb4b9a6e07445b086b6fa052c` |
| `D13_j9_factor_tiles_source.zip` | `f1be3b765c10d5561af7c30b8809b433adf10e91743cf84699ba90afafdf0b86` |
| `D13_j9_factor_six_source.zip` | `0bac049d681636f4ff36eea3a1ecc4a78b7943a6474b9c5dbb48123b34b17b34` |
| `D13_j9_factor_close_source.zip` | `8d6427695172841801b5434a03e0bf87e6361d9dc7b45704b2888023c37372f2` |

The two published fold pins in `export.py` bind the full ordered
ledger and the omission to their original receipt hashes. The stock
hexadecimal literal without a newline hashes to
`380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c`.
Plan IDs 0 through 4 encode initial, first, six, close, and far-end.
IDs within each plan retain the original tile number.

## Portable replay

Use Python 3, Bash, SHA-256 utilities, and Lean 4.28.0 Std.
With elan, install the toolchain from the included marker before
running the replay.

```sh
elan toolchain install "$(cat lean-toolchain)"
bash replay.sh
```

With Lean 4.28.0 already on PATH, run `bash replay.sh` directly.
Alternatively, set `LEAN` to the intended Lean executable.
The source manifest includes `lean-toolchain`. The replay verifies
input digests, regenerates the Lean literals, and builds in a fresh
directory. It audits 27 declarations and uses `decide +kernel` for
the closed numeric checks.
