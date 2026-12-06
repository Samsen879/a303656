# Original D13 j=9 continuation after #3117

The original signed keys (769,17) and (289,17) are excluded.
Eight of the original 74 keys in this fixed-U scope remain open.

| Key | v17(E) | Live bands | Inherited whole bands | Through 97 | Through 223 | Block-31 gcd |
|---|---:|---:|---:|---:|---:|---:|
| (769,17) | 0 | 21 | 0 | 15,468 | 2,993 | 1 |
| (289,17) | 2 | 17 | 4 | 33,349 | 6,407 | 1 |

The exact live address totals are 6,693,192,321,765 and
14,417,548,726,714. The four inherited whole bands of the second
key cover 3,392,364,406,286 more. Every one of the 9,400 scalar
stock gcds was 1. Separate modular products gave the same full
receipt. The scalar and product comparison took 27.8 seconds in
the local executor.

## Gate and ownership

Only mod 223 was added. It was selected on exact receiver densities
before inspecting any extra-prime candidate histogram. In the native
receiver, gN, 13H, sigma and sigma+52A reduce to 205, 73, 161 and 70.
For e=Eu dividing original N, both native square radicands are
evaluated using T=g(N/e)-13He. At 223, E is a unit for both original
keys, E divides N, and the residual-prime floor makes u a unit.
The two equivalent tables use T=205/e-73e and denominator clearing
by e squared. They agree on 42 nonzero classes. Applying that one
table to the ordered old survivors gives the exact per-band
histograms and 9,400 survivors, below the 30,000 hard cap.

A genuine signed in-height address in the first key passes the old
gates and yields (220,129) at 223. Here 129 is a nonsquare, and the
address has nonzero N mod e. The second key uses v17(E)=2. At u=2
mod 17, the correct two readouts (10,1) reject; using the depth-one
table for E/17 would read (9,2) and accept.

Every live allocation contains block 31. The proof checks every
inherited and live orientation, the stock orders and exact ownership
in N/E. Substituting the authentic block 29 for block 31 in the first
key, residue 1, fails to cover the actual allocation (31). If a scalar
check were nonunit, the stock engine would test literal divmod(N,e)
and both original integer squares when the quotient is integral.

## Replay

Use the native inputs and previous packages identified in the exact
[#3117 package](https://github.com/Samsen879/a303656/tree/a90227f0edccb2b539f3591a12aeec25519c1ba2/analysis/d13_j9_post3110_mod97).
The authenticated #3117 directory supplies the four proof pins and
the published native census. Its original receipt.json can be used
directly if its SHA is 5bf5873f112bda5a472a1ebbeb6b2fe2b3d9b2adba13fda27264cbc08c579153.
The public ASCII parts can also be joined as instructed in #3117.

```sh
sha256sum -c SHA256SUMS
g++ -std=c++20 -O3 -Wall -Wextra /path/to/3117/census.cpp -o /path/to/3117/census
set -- --local /path/to/3117 \
  --inputs /path/to/native-inputs \
  --prior-3035 /path/to/3035 \
  --prior-3038 /path/to/3038 \
  --prior-3041 /path/to/3041 \
  --prior-3044 /path/to/3044 \
  --prior-3048 /path/to/3048 \
  --prior-3052 /path/to/3052 \
  --prior-3056 /path/to/3056 \
  --prior-3059 /path/to/3059 \
  --prior-3061 /path/to/3061 \
  --prior-3063 /path/to/3063 \
  --prior-3068 /path/to/3068 \
  --prior-3073 /path/to/3073 \
  --prior-3078 /path/to/3078 \
  --prior-3079 /path/to/3079 \
  --prior-3085 /path/to/3085 \
  --prior-3091 /path/to/3091 \
  --prior-3094 /path/to/3094 \
  --prior-3098 /path/to/3098 \
  --prior-3105 /path/to/3105 \
  --prior-3110 /path/to/3110
python3 -B replay.py "$@" --product-only --verify-dir .
python3 -B verify_projections.py --inputs /path/to/native-inputs
```

The independent product replay reconstructs all candidate bands and
compares the combined receipt and both signed digests. The baseline
census compares opposite sparse CRT traversals for every band, the
historic Python count for each initial cardinality, and a complete
50-million-index Python control prefix per key. The final mod-223
histograms sum over exact baseline survivors. The short readback
checks endpoints, stock ownership, the product fold and the actual
wrong-block control without enumerating candidates. Omit the mode
flag for scalar plus product or use --count-only to skip all stock
tests. At the next frontier the ordered input-key digest is
92ddb8b16517e746fd7add00381686c0c1e1c6f4059e7b93bccc431794ce4b44.
