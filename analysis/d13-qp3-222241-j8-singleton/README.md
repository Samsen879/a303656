# Fixed-U D13 (j,s,phi)=(8,222241,1), original block-30 singleton

This certifies the original j=8 key for receiver 1694572635,
in the fixed-U low-s qp3 positive-R, negative-L, high-t branch.
The frozen main is 21ca85cc4eb2058ea165ceedabeb60425532a54d.

## Native scope

The exact original denominator E is 9824664692498665570145013293200417.
The inclusive interval for u=e/E is
[616035366399731492028212,629284043240904692082908].
The replay checks both original receiver anchors, literal N,
native sign e=1 mod 32, exact phase modulo 3^17 and all
closed band endpoints from the archived allocation cuts.

All eight residual j=8 bands are owner-30 singletons,
at states 20, 39, 115, 134, 172, 191, 267 and 286.
They contain 79,405,148,652 numerical addresses before the
square gates. No ordered pair survives at this phase.
The shallow allocation differs: j=1 has sixteen typed
singleton rows across owners 30 and 33, as well as one
same-stock (33,33) smaller-factor lane. The shallow phase
has u=1 mod 27 and the deeper phases have u=19 mod 27.
Owner 33 for a singleton requires u=1 mod 27 from its
exact order 8208, which rules out that branch at deeper
phases. The j=2 through j=7 signatures remain open with
eight owner-30 singleton bands each. In particular, the
j=7 singleton total before gates is 714,646,337,865.
Only the j=8 key is settled by this receipt.

## Primitive order and actual ownership

Let M be the authentic block-30 stock. Its exact
primitive-order relation is

    Phi_2736(3) = 651169*M.

The replay checks it using the closed alternating formula
Phi_114(3^24)=Phi_57(-3^24), and independently with the full
Moebius product. It checks M divides 3^2736-1, the three
proper-order exclusions at (2736/2,2736/3,2736/19),
gcd(M,651169)=1, and M divides the authentic N/E.

The state-20 adverse has index 204923 and actual
u=616035639929749584164353 in the original signed interval.
Its gcd with the full primitive polynomial is 651169,
while its gcd with actual block 30 is 1 and its original
N mod e is nonzero. Thus a match to the primitive polynomial
alone does not establish actual stock ownership. There is
also a separately recorded address that passes every square
gate and still has nonzero original N mod e.

## Exact sparse square sieve and stock exclusion

Write u=a+D*i for each literal signed band, with
D=10336*3^17 and 0<=i<=floor((last-a)/D).
For an original singleton u, every small gate prime is below
the authenticated stock prime floor B=296728550909. Thus
u is a unit at the gate primes. At 17 the original E and
N each have valuation exactly two. Cancelling both gives
the correct unit local quotient before forming either square
radicand. Multiplying by the square of the reduced local
denominator independently checks those eight residue classes.
The exact native 19 gate is also fixed by each progression.

For the other gate primes, the checker translates the
literal trace g*N/e-13*H*e and both original square conditions
to the native index. The source unit gates are rederived
from the actual receiver, including the inherited mod-41^2
simultaneous-zero exception. The optional translated unit
gates 29, 53 and 43 are independently matched against the
pinned j=9 source tables. The additional mod-97 gate is
derived directly from both native radicands and has 20
allowed residues. The j=9 totals are not transferred.

Two finite CRT wheels enumerate precisely the indices in
the native closed bounds. Exchanging the wheels reproduces
the same index set, an independent count matches the size,
and short direct controls check both edges and a passing
region in every band. No raw signed progression is scanned.

| Stage | Exact count across eight bands |
| --- | ---: |
| Sparse two-wheel join | 1,289,145 |
| Additional inherited 7/13 | 1,019,724 |
| Through 29 | 351,694 |
| Through 53 | 159,191 |
| Through 43 | 59,594 |
| Through 97 | 12,077 |

The 12,077 admitted numeric candidates are checked against
actual M. Every band has unit gcd, and an independent
grouped product agrees with scalar checks. The analogous
primitive polynomial products are independently verified.
There is no genuine owned singleton. No primality claim
about the admitted numeric candidates is required for this
exclusion. If there is a nonunit in replay, its band stays
unresolved and the exact original N mod e is retained.
If e divides N the verifier preserves literal k=N/e and
both original square equations
L^2=sigma-(g*k-13*H*e)^2 and
M^2=sigma+52*A-(g*k-13*H*e)^2.

Omitting any single band proof opens exactly that state.
The fresh cold comparison reproduced the canonical receipt
in 11.597 seconds under a 40-second wall and 384 MiB
virtual address guard. The 592-key lower-phase ledger now
has 164 nonempty exclusions, 40 empty keys and 388 open.
The only new retirement is (j,s,phi)=(8,222241,1).

## Replay

Use Python 3.11+ and the standard library. Keep this directory
alongside the pinned ancestry in D13_qp3_lower_phase_transfer,
D13_qp3_1268081_phase_transfer, D13_qp3_j8_one_key,
D13_qp3_1155169_owner31 and D13_qp3_j8_55777_stream.
The immutable j=9 reference is the receipt in
D13_j9_post3056_input_cover. Its stock tests are not rerun.
The native input manifest is in D13_qp3_lower_phase_transfer.

```sh
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py --verify-stock --compare receipt.json >/dev/null
```

The first Python command computes the exact stock-test budget
without settling any new band. The complete replay verifies all
eight bands and their independent omissions.
