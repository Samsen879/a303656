# D13 j=9 mod-71 continuation after #3091

The original signed keys (18721,1) and (55777,1) are excluded.
This leaves 18 open keys in the original 74-key scope.

| Key | Mod-17 depth | Live bands | Inherited bands | Through mod 67 | Through mod 71 | Stock cover | Product gcd |
|---|---:|---:|---:|---:|---:|---|---:|
| (18721,1) | 0 | 17 | 4 | 16,735 | 5,660 | {31} | 1 |
| (55777,1) | 2 | 56 | 56 | 18,519 | 6,319 | {33} | 1 |

The existing gates leave 35,254 candidates, above the 30,000
cap. One additional unit gate at 71 reduces the stock tests to
11,979. Every scalar gcd is 1. The inherited bands account
for 52,368,640,214 and 246,078,247,084 signed addresses.

## Replay

Use the native input directory and prior packages from
[the exact #3091 package](https://github.com/Samsen879/a303656/blob/7f135b795027396c5b5df54f0e54d982847d5e3c/analysis/d13_j9_stock_ownership_provenance/README.md).
`--prior-3091` supplies its byte-pinned replay, continuation,
collective receipt and projection digests. The audited fold
reconstructs #3091's exact input ledger and appends its two
retirements. Only the next two current keys are traversed.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044 --prior-3048 /path/to/3048 --prior-3052 /path/to/3052 --prior-3056 /path/to/3056 --prior-3059 /path/to/3059 --prior-3061 /path/to/3061 --prior-3063 /path/to/3063 --prior-3068 /path/to/3068 --prior-3073 /path/to/3073 --prior-3078 /path/to/3078 --prior-3079 /path/to/3079 --prior-3085 /path/to/3085 --prior-3091 /path/to/3091
python3 -B replay.py "$@" --count-only
python3 -B replay.py "$@" --product-only | cmp receipt.json -
python3 -B replay.py "$@" --product-only --projection-digests | cmp projection_digests.json -
```

Use `--product-only --key 18721 1` or `--product-only --key
55777 1` to emit a complete signed projection and check its
digest. The combined receipt includes the full live and inherited
records, stock products and candidate digests. No duplicate
full projection is stored. Omitting the mode flag repeats the
new scalar tests. Neither mode reruns old stock arithmetic.

## Gate and stock proof

The translated gate order 29, 53, 43, 59, 67 is retained.
Prime 71 is the next unused prime after 67. Both actual E divide
N and are units at 71, below the authenticated residual-prime
floor. The native trace modulo 71 is
\(T=4e^{-1}-22e\), with radicands \(4-T^2\) and \(20-T^2\).
The 24 allowed nonzero e classes are independently checked
using the cleared radicands. One sparse pass records the
pre-gate histogram and its exact allowed-class sums in every
band. No separate baseline traversal is needed.

The gate control is an actual (18721,1) address
u=7350386454667836173361505, band residue 1, index 3104826592.
It passes all older gates and has true radicands (70,15)
modulo 71. The lower one is a nonsquare. Its literal N/e
remainder is nonzero.

The checker authenticates the native stock file, every
used modulus hash and its prime-divisor orders, and the
exact stock union in each original N/E. All live allocations
of (18721,1) require block 31. For (55777,1), both live
edges (29,33) and (32,33) in actual band residue 7 require
the common cover block 33 when using that one-stock cover.
Replacing it with block 29 misses the (32,33) edge, and
replacing it with block 32 misses the (29,33) edge. The receipt
ties both rejected substitutions to the omitted stock hash.

The original mod-17 branches have depths zero and two.
A stock nonunit would trigger literal N/e and both original
integer-square tests when integral. No nonunit occurred.
The independent product-only replay reproduces the scalar
receipt and both compact projection digests.
