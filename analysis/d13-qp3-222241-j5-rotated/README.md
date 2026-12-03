# Fixed-U D13 (222241,1), original j=5 singleton

The original j=5 key is excluded for receiver 1694572635 in
the positive-R, negative-L, high-t low-s qp3 branch. The main
pin is 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The eight owner-30 singleton bands are reconstructed with their
literal signed endpoints and phase. The exact denominator E is
9824664692498665570145013293200417 and the inclusive u=e/E
range is [616035366399731492028212,629284043240904692082908].
The original e=1 mod 32 and phase modulus 3^11 are enforced.
The exact phase inventory retains the separate j=1 owner-33
singletons and (33,33) pair branch.

## Rotated monotone CRT join

Let m and q be the coprime wheel moduli. For each native phase
stride D_j, construct the two index lists at zero band shift.
In a closed band u=B+D_j*i with n terms, let alpha and beta
be B/D_j modulo m and q. Write v=m^(-1) mod q. For a base left
residue l, the actual left class is

    a=l-alpha+m*c, c=1 if l<alpha and 0 otherwise.

When a<n, the index is a+m*k for
0<=k<=floor((n-1-a)/m). After scaling the base right list
by v, the possible entries lie in the circular arc starting at

    z=(v*l+v*(beta-alpha)+c) mod q.

For each carry group, sorting v*l mod q once and rotating at
q-((v*(beta-alpha)+c) mod q) restores the monotone order of z.
The right list is unrolled by appending a copy translated by q.
With H=floor((n-1)/m), two monotone pointers locate each
inclusive interval [z,z+H]. The actual upper limit is H or H-1.
Exactly one upper endpoint is subtracted in the latter case
when the endpoint is present. When a>=n the row is empty.
The invariant n<=m*q ensures the arc never spans a second wrap.
The sorted arrays are reused over all bands of the phase.
This replaces per-row binary searches by linear pointer walks,
apart from the rotation pivots and the initial sorts.

The numeric wheel-gate lists are shared across depths.
The derived normalized index lists account for the actual D_j.
The arithmetic admission run verified both CRT directions at all
four depths. It compared the full j=5 band count with the original
binary-search binary. The measured forward j=5 counts took
0.312 seconds for the rotated engine and 1.418 for the previous
engine. These are same-host observations on identical input;
they do not change the proof or budget.

| j | Exact early CRT indices across all eight native bands |
| --- | ---: |
| 2 | 48,698,708,921 |
| 3 | 5,411,011,366 |
| 4 | 601,222,652 |
| 5 | 66,801,710 |

The 70,000,000 early-index budget admits j=5 only. The other
three rows are exact counts, with no emitted stock tests.
The original 30,000 final stock cap is also checked before
any stock evaluation. There are 1,860 small exhaustive
scalar wrap controls against the two CRT directions, including
the cases m>q, an empty row, and an endpoint exactly at a wrap.

## Exact selected phase and controls

The authenticated j=5 native singleton union contains
57,886,353,367,075 original addresses. The E and N depth is
exactly two at 17, so the original local quotient is reduced
by cancelling those factors. Every other translated unit gate
is derived from both original radicands, with their cleared
denominator equivalence checked. The small gate primes are
below the proven stock prime floor. The new mod-223 gate
has 42 allowed residues and is applied first after the wheels.
The admitted set has 10,302 indices. Both CRT directions
reproduce its full ordered index stream, and direct native
checks match the edges and first-survivor neighborhoods.

The actual owner is block 30. The independent primitive
identity is Phi_2736(3)=651169*M30. All eight admitted-band
products have unit gcd against M30, in both the scalar and
grouped multiplication checks. The state-267 primitive
product has gcd 651169, with a fully gate-passing adverse at

    i=2113447350031, u=619905070305084409208929.

Its actual M30 gcd is 1 and its literal N mod e is
1042637131657222344192328300129132447538122911265582379965.
Thus even a fully gate-passing primitive hit must be
checked against the actual owner stock. A separate raw
native adverse at state 20 is also retained.

A nonunit owned hit in replay preserves original N mod e,
then on an exact divisor uses the literal k=N/e and the two
original signed square conditions
L^2=sigma-(g*k-13*H*e)^2 and
M^2=sigma+52*A-(g*k-13*H*e)^2.
Omitting any band makes that individual state unresolved,
and the whole j=5 exclusion becomes null.

The complete cold replay reproduced the canonical receipt
byte for byte in 13.593 seconds under a 40-second and
384 MiB virtual address guard. The 592-key original ledger
now has 167 nonempty exclusions, 40 empty keys and 385 open.
Only (5,222241,1) advances here.

## Replay

Use Python 3.11+ and a C++17 compiler. Keep this package beside
D13_qp3_222241_j6_j7 and D13_qp3_222241_j8_singleton, and their
pinned lower-phase ancestry. The native input manifest remains in
D13_qp3_lower_phase_transfer. Run from this directory:

```sh
sha256sum -c SHA256SUMS
g++ -std=c++17 -Wall -Wextra -O3 wheel.cpp -o wheel
g++ -std=c++17 -Wall -Wextra -O3 ../D13_qp3_222241_j6_j7/wheel.cpp -o legacy
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py --engine ./wheel --legacy ./legacy
python3 -B replay.py --inputs /path/to/native-inputs --receiver /path/to/3038/replay.py --engine ./wheel --legacy ./legacy --verify-stock --compare receipt.json >/dev/null
```

The first Python command performs count-only admission and the
independent legacy comparison. Add --timing to either command
for per-engine timings on stderr.
