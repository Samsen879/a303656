# Fixed-U D13 (1155169,1) by a single-owner factor projection

All eight original (j,1155169,1) keys for j=1 through j=8
are excluded for receiver 1694572635 in the fixed-U low-s
qp3 positive-R, negative-L, high-t branch. Frozen main
remains 21ca85cc4eb2058ea165ceedabeb60425532a54d.

## Owner selection before evaluation

For any native pair plan, a set of owners covering every
unordered live pair is sufficient for a unit-stock
certificate. For each selected owner include its factor's
interval in every ordered orientation in which that owner
is used. Unit gcd throughout these selected projections
contradicts every eligible pair. The proof uses actual
same-owner membership throughout. It applies independently
of whether the selected factor is the smaller one.
Singleton allocations need their own coverage proof.

Here the only surviving unordered pairs are (29,31) and
(31,32), with both physical directions for each in every
one of the fourteen live states at every phase. No
singleton remains. Owner 31 alone covers all these pairs.
The original denominator E is
51066851247830017899482295620038753, and the global
inclusive u=e/E interval is
[118517996816087279454212,121066887229402710489285].
The original e=1 mod 32, archived states, shallow/deep
allocation labels, signed phase cuts and both physical
band endpoints are reconstructed before evaluating stock.
The actual shallow u is 4 mod 27 and the deeper u is
22 mod 27. The checker retains these separately.

For an original ordered pair p<q in a closed product band
[L,U], start from the actual bounded slots for p and q.
If owner 31 is smaller, use the verified p interval. If
owner 31 is larger, write delta for the smallest positive
q-p allowed by its pair of factor residues modulo their
common slot period. Then the necessary bounds include

    q >= ceil(L/p_max), q*(q-delta) >= L,
    q <= floor(U/p_min).

The quadratic bound follows from p<=q-delta. All endpoints
are rounded inclusively to the exact class of the owner-31
factor. The checker splits the coarser 93024 progressions
into their exact lifts modulo 279072 and unions them only
inside matching owner and residue. The stock fingerprint,
residue alignment, and numerical containment of each old
source interval are checked independently.

The ordinary physically-smaller-factor plan has 10,941,874
unique uncovered terms after the same inherited coverage.
The owner-31 plan gives 1,196,217 terms per phase, of which
253,454 are inherited. The unique new stock union is:

| Owner | Residue mod 279072 | First | Last | Terms |
| ---: | ---: | ---: | ---: | ---: |
| 31 | 31009 | 296728637377 | 408005248513 | 398,739 |
| 31 | 124033 | 332094687745 | 408005341537 | 272,012 |
| 31 | 217057 | 332094780769 | 408005434561 | 272,012 |

This reduces the new numerical work to 942,763 terms.
The native countercontrol at j=1, state 103, has
(p,q)=(340621339393,347946721537) and owners (29,31).
The authentic smaller-factor cap in that band is
347946672967. The owner-31 factor exceeds it, which
exhibits the need for the larger-factor bound. The separate
(31,29) native control uses
(p,q)=(296728637377,399415596769), state 307.
Both have nonzero literal N mod e.

## Exact finite result

The largest new factor address is 408005434561, less than
2*B=593457101818 for the original stock prime floor
B=296728550909. Thus composite addresses are coprime to
the authentic stock. Exact progression sieving using
primes through 638753 and even/odd retiling give the same
prime lists, with 118,634 surviving primes. None passes
3^5168=1 modulo that prime. Both the authentic power-modulus
gcd and the block-31 stock gcd are 1 on all seventeen
evaluated tiles. There is no residual physical pair.

If a stock hit occurs in replay, the actual native
partner progression is recovered for either order and
tested against the original N. A divisor retains
k=N/e and the two signed square conditions
L^2=sigma-(g*k-13*H*e)^2 and
M^2=sigma+52*A-(g*k-13*H*e)^2.
A nonunit interval does not count as covered.

Omitting the terminal tile of any of the three new
residue classes leaves an exact owner-31 gap and opens
all eight target keys. The omissions have local index
spans [393216,398739), [262144,272012), and
[262144,272012), with their respective residues retained.
Cold replay reproduced the complete receipt byte for byte
in 2.244 seconds, within a 40-second wall guard and
384 MiB virtual address-space cap.

The fixed 592-key scope now has 163 nonempty exclusions,
40 empty keys and 389 open keys. Only these eight keys
change relative to the immediately preceding sealed ledger.

## Portable replay

The package uses Python 3.11+ and the standard library.
Keep it alongside [#3190](https://github.com/Samsen879/a303656/commit/de2599f3e60ee561d1a2f8d0cc47beba04d2de69), named D13_qp3_951473_sign1_deep,
D13_qp3_951473_sign1_shallow, D13_qp3_951473_sign17 and
the preceding transfer directories named in their READMEs.
The native input manifest remains in
D13_qp3_lower_phase_transfer. Source readers and earlier
receipts are byte-pinned.

```sh
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py --verify-stock --compare receipt.json >/dev/null
```

The first Python command verifies the owner coverage and
all closed endpoints without new stock arithmetic.
The complete replay then evaluates the three proved ranges.
