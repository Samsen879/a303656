# D13 j=9 mod-67 continuation after #3078

The original keys (55969,1) and (55969,17) are excluded. This
leaves 24 open keys in the original 74-key scope.

| Key | Live bands | Inherited bands | Through mod 59 | Through mod 67 | Cover | Product gcd |
|---|---:|---:|---:|---:|---|---:|
| (55969,1) | 17 | 4 | 18,604 | 5,565 | {31} | 1 |
| (55969,17) | 17 | 4 | 18,877 | 5,738 | {31} | 1 |

The old gates leave 37,481 candidates, beyond the 30,000 cap.
The appended unit gate leaves 11,303 and saves 26,178 exact
stock tests. Every scalar gcd is 1. The inherited bands cover
17,516,720,211 and 17,516,720,210 signed addresses respectively.

## Pinned replay

Use the native input directory and prior packages from
[the exact #3078 package](https://github.com/Samsen879/a303656/blob/896956bbf1075da08bfb6fada2eab87cee6bb840/analysis/d13_j9_compact_mod59_continuation/README.md).
The `--prior-3078` directory supplies its byte-pinned replay,
policy, collective receipt and projection digests. The new
fold verifies both projection digests before retiring
(40801,1) and (74593,1) to reach the 26-key ledger.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044 --prior-3048 /path/to/3048 --prior-3052 /path/to/3052 --prior-3056 /path/to/3056 --prior-3059 /path/to/3059 --prior-3061 /path/to/3061 --prior-3063 /path/to/3063 --prior-3068 /path/to/3068 --prior-3073 /path/to/3073 --prior-3078 /path/to/3078
python3 -B replay.py "$@" --count-only
python3 -B replay.py "$@" --product-only | cmp receipt.json -
python3 -B replay.py "$@" --product-only --projection-digests | cmp projection_digests.json -
```

Add `--key 55969 1` or `--key 55969 17` to emit a complete
canonical per-key projection. Omitting the mode flag repeats
the scalar tests. The receipt contains all orientation records,
stock cover intervals, band candidate digests and scalar stream
digests. The projection file contains just hashes.

## One-pass exact trial and literal negative

The pinned engine keeps the translated order 29, 53, 43, 59
and appends 67, the next unused prime after 59 and the inherited
61 gate. It computes in one sparse pass the exact mod-67
histogram of addresses that pass the old gates. Summing it
gives the baseline and summing its accepted classes gives the
new count in every band. Both exact counts are checked before
any stock test. No second baseline traversal is required.

The residual-prime floor and actual E dividing N justify a
unit gate at 67. For this receiver the trace modulo 67 is
\(T=59e^{-1}-4e\), and the radicands are \(32-T^2\) and \(11-T^2\).
The 20 allowed nonzero e classes are verified independently
after clearing denominators and then translated by the actual E.
The two keys share E and its table, while retaining distinct
original signed progressions.

The isolated negative control is u=2463806119883015347180225 in
(55969,1), band residue 1, index 1470111642. It is in the
original signed height and passes every old gate. The checker
finds it in a bounded prefix of 51 sparse indices. Its true
mod-67 radicands are (50,29), with 50 a nonsquare. Its N/e has
nonzero remainder.

Every live allocation requires a prime from block 31. The
literal original N/E binds the appropriate stocks. The engine
retains any nonunit and checks the exact original N/e, followed
by both integer square tests when integral. There are zero
nonunits. The independent product replay uses modular products
and reproduces the scalar receipt without redoing scalar gcds.
