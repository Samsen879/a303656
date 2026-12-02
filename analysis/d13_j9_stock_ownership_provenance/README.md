# D13 j=9 stock-provenance continuation after #3085

The original signed keys (28033,17) and (110993,17) are excluded.
This leaves 20 of the original 74 keys open.

| Key | Mod-17 depth | Live bands | Inherited bands | Through mod 59 | Through mod 67 |
|---|---:|---:|---:|---:|---:|
| (28033,17) | 2 | 17 | 4 | 37,718 | 11,194 |
| (110993,17) | 1 | 88 | 52 | 49,235 | 14,654 |

The 25,848 candidates fit under the 30,000 cap. All scalar
and product gcds are 1. The inherited bands account for
34,972,828,930 and 114,828,079,917 signed addresses respectively.
No extra prime was used.

## Replay

Use the native inputs and prior packages from
[the exact #3085 package](https://github.com/Samsen879/a303656/blob/711f13a79171ee9bf5a507d66b64e9732e3c1fbd/analysis/d13_j9_split_cover_after3079/README.md).
The new `--prior-3085` argument supplies its pinned script,
continuation, collective receipt and projection digests.

```sh
set -o pipefail
sha256sum -c SHA256SUMS
set -- --inputs /path/to/inputs --prior-3035 /path/to/3035 --prior-3038 /path/to/3038 --prior-3041 /path/to/3041 --prior-3044 /path/to/3044 --prior-3048 /path/to/3048 --prior-3052 /path/to/3052 --prior-3056 /path/to/3056 --prior-3059 /path/to/3059 --prior-3061 /path/to/3061 --prior-3063 /path/to/3063 --prior-3068 /path/to/3068 --prior-3073 /path/to/3073 --prior-3078 /path/to/3078 --prior-3079 /path/to/3079 --prior-3085 /path/to/3085
python3 -B replay.py "$@" --count-only
python3 -B replay.py "$@" --product-only | cmp receipt.json -
python3 -B replay.py "$@" --product-only --projection-digests | cmp projection_digests.json -
```

Use `--product-only --key 28033 17` or `--product-only --key
110993 17` to emit a complete signed projection and compare
its digest. No duplicate signed files are stored. Omitting the
mode flag runs the new scalar tests.

## Covers and provenance

| Key | Cover | Bands | Candidates | Product gcd |
|---|---|---:|---:|---:|
| (28033,17) | {31} | 17 | 11,194 | 1 |
| (110993,17) | {29} | 65 | 10,789 | 1 |
| (110993,17) | {29,30,31,35} | 1 | 165 | 1 |
| (110993,17) | {29,32} | 13 | 2,229 | 1 |
| (110993,17) | {30} | 4 | 649 | 1 |
| (110993,17) | {30,33} | 5 | 822 | 1 |

The receipt records the native stock-file hash and for each
used stock its modulus hash, exact order and first integer in
the required order class at or above the residual floor. All
prime divisors of each stock have the stated order of 3, by
modular exponentiation and proper-order gcd exclusions. Live and
covered allocations, and both inherited and current cover blocks,
reference this manifest. The checked union divides original N/E
for each key, with pairwise coprime stocks.

Deleting any member of the actual cover {29,30,31,35} of band
residue 1 of (110993,17) leaves its singleton uncovered. The
validator rejects all four deletions and records every uncovered
orientation and the omitted stock's hash.

The audited fold reproduces the exact #3085 input ledger and
appends its two retirements. The engine then visits only the
next two keys. The one-pass exact translated histograms reuse
mod 67 with actual unit denominators below the residual-prime
floor. The two nonunit mod-17 branches use depths two and one.
An arbitrary stock hit would trigger literal N/e and both
integer-square tests if integral. This run had no nonunits.
The independent product-only replay matches the scalar receipt
and both complete projection digests byte for byte.
