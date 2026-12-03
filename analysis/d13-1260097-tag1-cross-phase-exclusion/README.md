# Fixed-U D13 (1260097,1) across j=1 through j=8

This certifies the eight original tag-1 exclusions for receiver
1694572635, within the original low-s qp3 positive-R, negative-L,
high-t branch. Frozen main remains
21ca85cc4eb2058ea165ceedabeb60425532a54d. The separate tag-17
receipt is an authenticated numeric stock source and the immediately
preceding ledger, with SHA-256
0de89dc2bd0e4d721d619d91711b24ed0a1ed250df3c387f39529b855b64a4db.

## Native geometry and stock containment

The original E is 55705430163756871994560053346241089, with inclusive
u=e/E range [108649029292223318141256,110985674161514470452034].
Each target phase is reconstructed with its own e=1 mod 32,
D_j=10336*3^(2*j+1), exact allocation cut and physical endpoints.
The replay checks the actual original receiver and N, the pinned
stock owners, the original shallow versus deep table, and the
original archived phase totals and orientation digests.

The allocation labels are the same in the eight states at j=1
and j=2. The residual states 77, 96, 210 and 229 retain both
ordered orientations (31,33) and (33,31) in every phase. There
are no singleton branches. The actual u residue is 16 mod 27 at
j=1 and 7 mod 27 at j>=2. The full plan is reproduced on every
replay, and the compact receipt stores its digest, its phase
counts and the exact closed endpoints for all live bands.

Only the four block-33 smaller-factor lanes are inherited.
The source stock identities, exact tile products and endpoints
come from the pinned preceding receipts. The checker requires
same owner, source stride dividing target stride, source
residue alignment and inclusive containment of each claimed
target interval. This transfers unit products on individual
stock terms across signed keys while retaining each target's
independent original signed band.

| Target phase | Required lane terms | Inherited terms | New terms |
| --- | ---: | ---: | ---: |
| j=1 | 652,456 | 521,964 | 130,492 |
| each j=2 through j=8 | 652,457 | 521,966 | 130,491 |

The two uncovered progressions have true owner 31 and step 279072.
The deeper progression is residue 155041, inclusive endpoints
[296728761409,333144866689]. The shallow progression is residue
248065, inclusive endpoints [296728575361,333144959713].
The exact union of new terms has size 260,983.

The forward product, parity retile and independent Python scalar
product and stock-divisibility checks agree on all four new tiles.
Every gcd with authentic block 31 is 1, so no original residual
factor pair remains. The fallback for a nonunit keeps only
certified-unit intervals in the coverage, reports affected
phases as unresolved, and retains the original quotient and
both signed square equations for any literal divisor.

## Controls and omissions

All three controls use native state 77 and physical orientation
(31,33), with q=366156302689. The shallow tag-1 factor is
p=296728575361 and the deep tag-1 factor is p=296728761409.
They yield u=16 and u=7 mod 27, respectively. The shallow
tag-17 adverse has p=296728725233 and u=11 mod 27. The first two
give e=1 mod 32 and the adverse gives e=17 mod 32. All three
have individually verified nonzero literal N mod e.

Removing the last deep tile, its local indices [65536,130491),
leaves j=1 closed and returns null at exactly j=2 through j=8.
Removing the last shallow tile, [65536,130492), returns null
only at j=1. Their integer parity lengths are 32478 and 32477,
and 32478 and 32478, respectively. These are the precise
uncovered target intervals in the omission receipts.

The fresh-build cold replay reproduced the canonical receipt
byte for byte in 1.130 seconds under a 40-second wall guard and
384 MiB virtual address-space cap. The updated fixed 592-window
ledger for j=1 through j=8 has 139 nonempty exclusions, 40
empty keys and 413 open keys. Exactly eight tag-1 keys advance.

## Reproduce

Keep this directory beside [#3178](https://github.com/Samsen879/a303656/tree/3e1f4d582a1f6db3cdf1e55203922668a8e8ed7b/analysis/d13-1260097-tag17-cross-phase-exclusion), named D13_qp3_1260097_sign17,
D13_qp3_1268081_phase_transfer, D13_qp3_j8_one_key,
D13_qp3_j8_55777_stream and D13_qp3_lower_phase_transfer.
The input manifest is in the preceding transfer package.
The checker pins each necessary original reader and source receipt.
Use Python 3.11+ and C++17/GMP.

```sh
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py
g++ -std=c++17 -Wall -Wextra -O3 ../D13_qp3_j8_55777_stream/products.cpp -lgmpxx -lgmp -o products
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py --engine ./products --compare receipt.json >/dev/null
```

The first invocation evaluates the signed coverage arithmetically.
The second compares the complete stock evidence and the two
separate omissions.
