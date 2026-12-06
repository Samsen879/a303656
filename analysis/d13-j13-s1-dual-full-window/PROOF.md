# Dual exact whole-window receipts for the original qp3 j=13 s=1 branch

Freeze main 21ca85cc4eb2058ea165ceedabeb60425532a54d and the
original fixed-U receiver 1694572635 in the positive R, negative
L, high t branch with blocks 34 and 36 outside k. The pinned
short benchmark and its nested predecessor fix the exact arithmetic.
Here F=q*p3=44207255603145529268429377537, e=F*u, k=N/e,
and the closed physical interval is

    ceil(EL/F) <= u <= floor(EU/F).

Both original signed square requirements are retained:

    T=g*k-13*H*e, L^2=sigma-T^2, M^2=L^2+52*A.

A true residual divisor u must divide the literal residual stock
R1=R_stock/(q*p2*p3). The existing exact prime-size cap and
order projection from original one- or two-factor allocations
apply throughout these two windows.

## Physical domain and exact gate coverage

The two signs have native length 12066264297880 and common
native stride b=32*3^27=244019119519584. Physical u=a+b*x.
Each original first and last address and its neighbor outside
the height box are independently checked. Old 27-rule
projection and six-rule compressed projection reproduce the
same eight onset classes modulo 323. Every retained rule
floor is below the actual physical lower endpoint, every
order modulus divides 323*b, and each of the eight native
onset classes in each sign has exact mask 32. Both the
actual floor/congruence check and compressed atoms agree.
All surviving union addresses retain that mask, so the
entire labelled product is recovered as the single mask-32
atom if requested.

The 17/19 joint square constraints and 7/11/13 prefix are
included in both projections. Forward and reverse CRT produce
the same full list of 2304 disjoint classes per sign with
common native index step W=323323. The remaining eight
small-prime masks implement the original simultaneous
square gates at 23,31,37,41,47,61,79,89. These use the pinned
exact 17-adic normalization upstream and the exact
unit-square lift table modulo 41^2. The same u satisfies
both radicand reads.

The 703 closed clips per sign partition x=0,...,n-1 in
width 2^34 except the last. The two constructions use
different integer clipping forms and compare the resulting
starts. Each actual u and e endpoint is recorded. The start
classes are distinct modulo W; therefore no native address
can be visited by more than one class, and the complete clip
partition loses no physical address.

## Two independent exact terminal traversals

Packed worker A is byte-for-byte the previous C++ arithmetic
worker from the short benchmark. It takes indexed masks on
x mod p. For each residue x0 mod p it forms a 256-bit word
of consecutive positions in the progression x=x0+W*t.
The AND of the eight words gives the exact accepted indices.
The final word is truncated at the physical right endpoint.
It accumulates up to 32 accepted physical u factors before
a modular reduction.

Wheel worker B builds a separate CRT wheel in y=x/W
modulo Q=61*79*89=428891. It directly reads masks as
(A+B*(x mod p)) mod p in physical u-coordinates, with
A=a mod p and B=b mod p. The three wheel gates give 4224
CRT classes. Within each of the 2304 prefix classes a run
starts at the first allowed wheel residue after its actual
start, and jumps by the ordered cyclic gaps of those CRT
classes. It applies the other five physical-u gates one
address at a time. The last allowable jump is determined
by the exact inclusive clip bound. A direct GMP modular
multiplication of each accepted u forms B's product.

This is an independent traversal and residue evaluation:
A tests packed indexed words on every prefix tail; B only
visits wheel-selected positions and evaluates the remaining
conditions in physical coordinates. The paths also use
different product accumulation. Both are exact over the
composite stock and retain nonunits. No ordinary prime
enumeration is needed.

## Complete paired results and arithmetic fold

    sign  complete clips  original prefix visits  terminal count  gcd
      1              703         85984210657           3837367      1
     17              703         85984210657           3838845      1

A visits 336589056 packed words in each sign. B directly
tests 846828945 and 846828906 wheel-selected positions in
signs 1 and 17. The exact products and terminal counts
match for all 1406 clips. Each path's ledger retains every
actual modular product. The paired checkpoints are committed
by SHA-256 and can be reconstructed exactly from the two
delivered path receipts by verify_full_ledgers.py, avoiding
a third copy of the wide residues in the archive. The
lightweight verifier independently rechecks complete
endpoints, native-prefix visits, A's word counts, exact
per-block residue equality and both whole-window products.
Every block and both whole-window gcds are units.

Any actual residual divisor in either window would appear in
the square-screened set of both exact paths and divide R1.
Its presence would make the corresponding union gcd
nonunit. Thus both complete original s=1 j=13 windows
are excluded. This certificate concerns these two windows.

## Native controls and resource scope

The two pinned benchmark short clips retain their exact
ordered terminal lists, masks, and products, verified by
the old scalar index worker and both new full traversals.
The genuine native qp3 in-height divisor
e=6065816916062199861209125813070686788456503315399162885777
is replayed at both closed endpoints of two overlapping
clips. Its actual stock gcd is
p3=55432752090077377 under R_stock/q; both original integer
radicands are nonsquares. Its true three-point product is
independently checked by the packed arithmetic helper.
Both original seven-row anchors 1694572635 and 337744603
are rebuilt with both signed Gaussian norms and their
difference, both heads, ordinary heights, all 49 exact
valuations, and all 42 inert conditions.

The complete measured replay, including native controls,
used 124.80 s on the local executor. The sum of the parent
and child separate peak RSS values is 91056 KiB (88.92 MiB),
a conservative upper bound on concurrent RSS. Only one
worker is active at a time, with an inherited 256 MiB
address-space cap on each role. A 710-second internal alarm
and 720-second outer timeout bound the paired run. Complete
blocks are flushed separately to both ledgers before the
paired checkpoint. The measured metrics are archived.
