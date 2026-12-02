# Full paired exact D=13 qp3 phase j=12

This proof freezes original main 21ca85cc4eb2058ea165ceedabeb60425532a54d
and fixed-U receiver 1694572635 in the positive R, negative L, high t
branch with blocks 34 and 36 outside k. The pinned inputs fix the original signs, all order floors, and the actual residual
inventory. With F=q*p3 and E=F*s the signed height domain is

    L=ceil(EL/E) <= u <= U=floor(EU/E), e=E*u, e*k=N.

Both original signed integer square conditions are unchanged:

    T=g*k-13*H*e, L^2=sigma-T^2, M^2=L^2+52*A.

The proved lower bound B=296728550909 and s<=1588372 give
F*B^3>EU and E<EL. Therefore a genuine residual factor u must divide
the literal residual stock R1 and have one or two prime factors, counting
multiplicity. The original square masks are at
7,11,13,17,19,23,31,37,41,47,61,79,89, including the original
17-adic normalization and the exact 41^2 unit-square gate.

## Predeclaration and closed physical endpoints

The complete domain has 37 stock multipliers s and both original signs.
Before any window scan the original 74 keys are sorted by exact 7/11/13
prefix size, and by key on ties. The phase-native step b is 32*3^25, and
the immutable signed progression is u=a+b*x at 0<=x<n. Its first and
last actual u and e coordinates and the adjacent out-of-range points
are checked. Both projection constructions recover the same prefix.
The old path uses the 27 original order allocations and forward CRT;
the new path uses the six-rule shared masks and reverse CRT.
At 17/19 and the 7/11/13 prefix the same addresses occur in both.

In this domain all original rule floors are below the actual physical
lower endpoint and each rule modulus divides 323*b. The mask on
a native index class modulo 323 is consequently constant along
each common prefix step W=323323. Its value is checked against
both the literal six rules and all 27 original rules. Neither
path assigns a mask by a probabilistic lookup. The worker
receives the exact constant mask of each distinct onset class.

A window is cut into closed segments in native x. For H nonempty
prefix classes the predeclared width is the lesser of 2^39 and
W*floor(2^32/H); if H=0 use 2^39. This bounds actual index visits
in each clip by 2^32. The starts are independently clipped by
integer ceiling in one implementation and first-residue plus
onset in the other. The terminal records never span two clips.
The two physical endpoints of every block are in the ledger.

## Independent terminal paths

A uses the earlier 256-bit bitset traversal, with only its output
representation and maximum bounded block enlarged. It reads
indexed square gates, intersects eight bitsets and clips the final
word by the exact inclusive endpoint. Each mask's modular product
is accumulated in groups of at most 32 physical u factors.

B uses the j=12 four-prime shared-step CRT wheel with original
primes 61,79,89,47 and period 20157877 containing 50688 accepted
wheel residues. Put d=b*W. In each prefix run,
d^(-1)*u modulo this wheel increments by one. B advances by the
cyclic differences of the sorted allowed residues and checks the
other four physical-u square constraints directly. Its per-mask
modular product is accumulated in groups of at most 64 factors.
The two traversals have different checked recurrence and different
terminal reductions. The wheel uses no inverse modulo the stock;
both modular product algorithms work with nonunits.

Each worker emits the complete terminal sequence in the same
external prefix-start order, as an 8-byte little-endian native
index and one exact mask byte per hit. The parent compares
these byte sequences exactly, not merely their hashes, and
compares every numeric mask count and residue. Both sets of
per-mask products are independently folded. The ledger keeps
one exact atom table after equality and commits the second's
canonical atom table and the identical terminal bytes.

For a complete window the product over disjoint blocks and
mask atoms is the exact union product mod R1. A unit gcd
with the literal R1 excludes every possible actual residual
divisor. In a nonunit block the verifier localizes by exact gcd
against each permitted u, evaluates original e|N and both
signed whole-integer squares for true divisors, and records
their outcomes. An interrupted or incomplete window cannot
acquire a whole-window checkpoint.

## Complete paired result and measured resource use

    complete signed windows                    74
    whole windows with unit stock gcd          74
    inherited empty windows                     5
    inclusive paired blocks                    555
    original 7/11/13 prefix visits  1949283157326
    four-prime wheel visits            4901575099
    packed bitset words                7615299744
    terminal signed addresses            87012084
    nonunit block gcds                           0
    nonunit complete-window gcds                 0

Both original s=1 signed windows fully agree as well, with
34545054 terminal addresses at sign 1 and 34541812 at sign 17.
There are 69 newly closed complete windows and five inherited
empty windows rechecked. The scope is the original low-s j=12
phase.

The original complete paired replay took 678.71 s, including setup
and checks. Packed and wheel subprocess wall totals were 500.68 s
and 151.99 s. Separate parent and child peaks summed to 180392 KiB
(176.16 MiB), within the 512 MiB cap.

The compact expected receipt commits all 74 window records, the complete
detailed receipt, and both exact ledgers. Only the compact receipt is
shipped. The two runs produce the original detailed bytes locally.

The emitted block and complete-window ledgers can be checked
by a separate streaming numerical fold, which rechecks native
endpoints, visit conservation, each atom product, exact window
gcds, and both definitive ledger digests. The complete paired
generation is also reproducible from the pinned sources.

The three bounded j=12 prefix controls have exact block
addresses, masks and products matched against their immutable
parent receipt. The true original in-height qp3 divisor
e=6065816916062199861209125813070686788456503315399162885777
replays its closed-endpoint nonunit control. Its relevant
gcd is p3=55432752090077377 and both original signed radicands
remain nonsquares. The two original anchors 1694572635 and
337744603 retain both oriented Gaussian norms and their
difference, both heads, ordinary heights, all 49 exact valuations
and all 42 inert conditions.

The paired program has a 1230-second internal alarm and a
1260-second external timeout. Parent and one synchronous child
each inherit a 256 MiB address-space cap. Only one worker is
active at a time. The sum of separate Linux peak RSS values
is a conservative upper bound for simultaneous use. Actual
metrics are outside the deterministic receipt.

