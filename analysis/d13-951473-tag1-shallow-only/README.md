# Fixed-U D13 (951473,1), native j=1 branch

This certificate excludes the original (951473,1) key at j=1
for receiver 1694572635 in the fixed-U low-s qp3 positive-R,
negative-L, high-t branch. The seven deeper phases of this
same tag remain open. Frozen main remains
21ca85cc4eb2058ea165ceedabeb60425532a54d.

## Exact signed comparison

The original denominator E is 42062010110491686169620305133262001.
The inclusive u=e/E interval is
[143890910056347081335826,146985479413395755500363].
The tagged signature e=1 mod 32 gives (u mod 32,rho_phi/E mod 27)
equal to (17,20). In the same numerical key at tag 17 those
normalizers are (1,7). Hence the product classes modulo 279072
differ even at common geometric states.
The independent older source (1260097,17) has the target
normalizers (17,20). The target's actual shallow phase has
u=11 mod 27 and its deeper phases have u=20 mod 27.

The replay reconstructs all target archive labels at each
phase using the actual shallow or deep table. Every surviving
state 58, 77, 96, 210, 229 and 248 has both (31,33) and
(33,31) physical directions. There are no singleton branches
in this selected key. The compact receipt records all closed
live-band endpoints and full per-phase plan digests.

For inherited unit products the checker verifies source
receipt pins, stock fingerprints, source tile progression
geometry and numeric stock gcd. Each transferred target term
must have the same stock owner and a source residue match
and lie within the source tile's inclusive endpoints. The
six block-33 smaller-factor lanes satisfy these checks
completely. The original block-31 prefix inherits from the
older source with matching normalizers. The sibling tag-17
unit receipt is also used where its owned numeric terms match.

Two block-31 gaps remain before new arithmetic, both with
step 279072 and 180,032 terms. The j=1 residue is 118865,
from 333145109585 through 383386720817 inclusive. The
deeper residue is 211889, from 333145202609 through
383386813841 inclusive. Its target index interval is
[130491,310523) in every j=2 through j=8. The shallow
branch alone receives a new sieve and stock evaluation.

## Exact shallow sieve

The authentic stocks have prime factors at least
B=296728550909. If a composite term below 2*B had an
authentic stock divisor, it would have a prime divisor
at least B and a second integer factor at least 2.
Thus all composites in the shallow interval are coprime
with authentic block 31.

An exact Eratosthenes table up to floor(sqrt(383386720817))
=619182 contains 50,554 primes. For each prime l dividing
a term in the progression, mark the corresponding index
class modulo l. Every composite has at least one prime
divisor at most the square root of the largest term, and all
terms are larger than the table cap. The surviving 22,684
terms are therefore prime. Even/odd retiling gives exactly
the same survivor lists.

Authentic block 31 divides 3^5168-1. No surviving prime
has 3^5168=1 modulo that prime. The order-gcd product,
the prime-only actual stock product, and an independent
actual stock product over all terms give unit gcd for all
three tiles. Thus the last shallow stock gap closes.
Any genuine dividing factor would be sent back to the
physical signed band with the literal k=N/e and both
original signed square equations.

## Adverse and omission controls

The actual shallow and deep tag-1 controls use their
respective first uncovered smaller factors, in real signed
height bands, with nonzero N mod e. An independent archived
tag-17 control is revalidated in its true j=1 band and gives
e=17 mod 32 and u=16 mod 27. This distinguishes the
two signatures even though some numeric stock intervals
are reusable.

The shortened last shallow tile is [131072,180032) in
local indices. It has 48,960 terms. Removing it reopens
exactly shallow target indices [261563,310523), while
the seven deep target intervals stay open unchanged.

The cold replay reproduced the receipt byte for byte in
0.920 seconds. The fixed ledger of 592 keys for j=1 through
j=8 now has 148 nonempty exclusions, 40 empty keys and 404
open keys. This is a one-key change from the pinned
(951473,17) ledger.

## Replay

Use Python 3.11+ and the standard library. Keep this
directory alongside [#3186](https://github.com/Samsen879/a303656/commit/d0d8729324b8d2dd64505b816f71ad50a7b04b5b), named D13_qp3_951473_sign17, and the earlier
transfer directories named in that package's README.
The native input manifest is in
D13_qp3_lower_phase_transfer. The original readers,
stocks and source receipts are byte-pinned.

```sh
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py --verify-stock --compare receipt.json >/dev/null
```

The first Python command reproduces the exact signed
containment and controls without evaluating a new interval.
The second command checks the single shallow closure and
its omission against the canonical receipt.
