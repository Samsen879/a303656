# Original j=1 whole-key ledger

The checker uses complete keys (receiver, j, row, tag). The immutable
#3158 receipt gives 74 original keys for receiver 1694572635 at j=1.
Its recorded baseline has 14 nonempty exclusions, 5 empty keys and
55 open. The pinned #3303 atlas source identifies six further inherited
retirements and the first two updates below. The exact atlas live set
agrees with the baseline set after those eight retirements.

| Source | Exact update | Open after |
| --- | --- | ---: |
| Starting frontier | 25 inherited retirements from the 74 keys | 49 |
| #3296 | Whole key (279089,17) | 48 |
| #3300 | Whole key (148417,1) | 47 |
| #3314 | Residue 62017 cleared at (55969,17) | 47 |
| #3318 | Whole key (148417,17) | 46 |
| #3323 | Whole key (111361,17) | 45 |

The #3314 receipt lists 24 affected keys and zero whole-key closures.
Each affected key retains a class or an original non-owner-31 arm.
The target (55969,17) retains 11 classes. The generic class update
lemma therefore preserves the entire whole-key partition. Lean checks
all four exact promotions and the resulting 45-key set. Swapping the
sign of the #3318 closure points to a key already retired by #3300.
Changing its phase to j=2 also fails the scoped transition check.

The key selector in atlas3303-source.py is read as a literal syntax
node. The atlas code and published verifier scripts are not run.
The exact source scope, 25 inherited exclusions, and four whole-key
exclusion proofs are premises for a mathematical no-witness claim.
The last theorem uses those premises to locate any remaining witness
within the exact final 45 keys. No stock searches or product computations
are involved in replay.

## Immutable sources

- [#3158 baseline](https://github.com/Samsen879/a303656/tree/40a449374cda7627e899ea4259c0c81f906e428b/analysis/d13-qp3-lower-phase-factor-transfer)
- [#3296](https://github.com/Samsen879/a303656/tree/290c034ea5a4ad49fbd3e0c8aee84af51458bab9/analysis/d13-j1-279089-17-owner31)
- [#3300](https://github.com/Samsen879/a303656/tree/848372874450d3f24d4aa0ac7b5b35176455e3fc/analysis/d13-j1-148417-1-owner31)
- [#3303 exact frontier](https://github.com/Samsen879/a303656/tree/3dc1eda803308c2e87b03056d1d9be390afb9d21/analysis/d13-j1-owner31-projection-atlas)
- [#3314](https://github.com/Samsen879/a303656/tree/80fe0fad4245ba826a2c35a123bbd7e44c68dff3/analysis/d13-j1-owner31-55969-17-tile)
- [#3318](https://github.com/Samsen879/a303656/tree/010c2775406278920d79e4fc65dbf2b66d6d02e3/analysis/d13-j1-148417-17-local-order)
- [#3323](https://github.com/Samsen879/a303656/tree/b142a5141593ee6ec7c29689f8146ae17dbccfdb/analysis/d13-j1-111361-17-cross-owner-order)

## Replay

Use Lean 4.28.0 Std and Python 3.9+ in this flat directory.

~~~sh
bash replay.sh
~~~

Copy the exact #3158 receipt to source-3158.json first. The script authenticates the input bytes, regenerates the Lean data
byte-for-byte, and builds everything in a temporary directory. An
optional argument selects the Lean binary.
