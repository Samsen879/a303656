# Fully scoped literal D=1 certificate in Lean 4.28.0

Lean 4.28.0 checked all **42 literal inert-prime residues**. The bundled theorem `SevenRows.Native.original_d1_certificate` now proves both representations, the height bound, both physical heads, all 49 exact marked valuations, and all 42 inert-panel nondivisibilities for the fixed \(D=1\) target.

The columns below are the original exponents of \(3\), in certificate order. Lean verified all six primes and their congruence to \(3\bmod 4\). Python independently reconstructed \(U\) and reproduced the table.

| \(p\) | 20748 | 45220 | 13260 | 184756 | 15708 | 20020 | 12540 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 7 | 1 | 5 | 1 | 5 | 1 | 5 | 1 |
| 11 | 10 | 3 | 3 | 1 | 10 | 3 | 3 |
| 19 | 12 | 18 | 12 | 18 | 12 | 18 | 12 |
| 23 | 9 | 10 | 5 | 17 | 17 | 17 | 17 |
| 31 | 10 | 20 | 13 | 17 | 10 | 20 | 13 |
| 101399 | 75001 | 9973 | 55662 | 4590 | 59915 | 44734 | 58963 |

The fresh `Std`-only replay rejected replacing \(7\) with \(47\). Lean proved that \(47\) is prime, is \(3\bmod4\), and divides the same literal remainder at \(c=13260\). The inert-residue theorem reports only `propext`. The bundle reports `propext`, `Classical.choice`, and `Quot.sound`. These results certify the specified fixed target and panel. No GitHub writes were made.


Place these two delta sources in the same directory as the immutable sources of [#2254](https://github.com/Samsen879/a303656/tree/b903914f5120be4b8b58143d221d12e69020d4ed/analysis/native-d1-literal-u-independence-lean) and the geometry files from [#2260](https://github.com/Samsen879/a303656/tree/dd41e70b09bc88daff4786f93bf47e6ab58260e8/analysis/native-d1-literal-gaussian-geometry-lean), then run `sh replay-certificate.sh` with Lean 4.28.0. The recorded Sol replay checked the Lean bundle; the root verified the pinned delta and independently reproduced the full matrix of 42 inert residues and the actual failure of the 47 mutation. Formal scope: this one target and this finite panel, not the pointwise A303656 conjecture.
