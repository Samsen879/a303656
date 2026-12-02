# Exact product algebra on the original D=13 signed phase bands

Freeze main 21ca85cc4eb2058ea165ceedabeb60425532a54d and the
original fixed-U receiver 1694572635 in the positive R, negative
L, high t branch with blocks 34 and 36 outside k. The embedded
cross-phase certificate pins both height endpoints, signs,
order and prime floor arithmetic, and the original 17/19 gates.

This increment designs an exact product evaluator and tests eight
bounded windows. It does not change the previous phase coverage.
The tested candidate set is the original signed, closed-height
six-rule order union with the 17/19 joint square masks. Actual
division by the remaining stock R1 and both original integer
square tests remain the conditions for a genuine representation.

## Disjoint labelled intervals

In a fixed (s, sign, j) window each compressed band has u=a+Px,
P=10336 and a distinct residue modulo P. The phase formula imposes
x=x0 mod m_j, where m_j=3^(2j+1). Put x=x0+m_j*k. The six
retained rules give at most six closed intervals in k,
possibly empty. Their lower bounds contain the actual rule floor
and the lower physical height; the upper bounds come from the
same physical height. Each rule bit toggles at its first k and
one past its last k. Sweep these ordered events and emit each
nonempty interval with its exact bit mask. A rule has one
interval within a band/phase, so XOR event cancellation is exact.
There are at most 11 nonempty elementary intervals per band.

Every qualifying index is emitted once. Across different bands
the residues modulo P differ. Across different phases the
original 3-adic valuation gates are mutually exclusive. Form
atoms independently for each (s, sign, j) and only combine
products at the end when the represented address sets are
known disjoint. The audit windows are disjoint as signed
addresses; the two cuts of the j=15 window also have disjoint
integer index intervals. No calculation treats different phase
classes as one progression.

## Intersection and union products over a ring

Take modulus m, including a composite m, and let P_T be the
product of all addresses with exact nonempty rule mask T,
reduced modulo m. Let c_T be their cardinality. The exact
intersection product for a query S is

    meet(S) = product of P_T over T containing S.

For S empty this is the product of the audited universe.
The exact union product is

    join(S) = product of P_T over T with T intersect S nonempty.

The empty union has product 1. The all-rules union multiplies
each nonempty atom exactly once. The same formulas with addition
give exact cardinalities. A multiplicative superset zeta
transform computes all intersection products with 6*32
ring multiplications. To evaluate a union, partition its masks
by the least queried bit present in each T; those sets are
disjoint. This gives a division-free algorithm even when an
intersection contains a zero divisor. In the verifier a direct
mask selection independently checks all 64 intersection and
64 union values and counts.

## Shared polynomial products and space

An emitted interval in a fixed phase has step b=P*m_j.
For a block width w use the common polynomial

    B_w(X) = product of (X+i*b), i=0,...,w-1, in (Z/mZ)[X].

Construct it once per phase and reuse it across all rule
masks and windows of that phase. A complete block contributes
B_w(a) for its actual first address a. Partial blocks at the
inclusive right endpoint are multiplied literally. Separate
phase steps keep separate polynomials.

Take up to t block starts and form the balanced monic point tree
with leaves X-a. Compute B_w remainders down the tree. Monic long
division only subtracts multiples of a polynomial with leading
coefficient 1, so it works over Z/mZ even at repeated abscissae
or nonunit-separated points. Since each child polynomial divides
its parent, the propagated remainder has the same leaf evaluation.
The constant remainder at X-a is B_w(a). Horner evaluation
independently checks every block. The ordinary literal point
scan independently checks every atom product and cardinality.

With k rules, one progression contributes at most 2k cut events.
The ring-residue working space for streamed atoms in a fixed
phase is O(2^k+w+t log(t+1)) coefficients: exact-mask products
and tables, one width-w polynomial, and the point tree with at
most O(t) coefficients per level. A depth-first remainder walk
needs O(t+w) further coefficients. Three polynomials are cached
in this specific audit; processing consecutive windows phase
by phase permits a single polynomial cache. The signed band
metadata has O(323*k) entries per signed interval.
A pending batch never has more than t block starts. Space for the
product path is independent of the number of addresses in a long
signed interval. Arithmetic uses one block start per complete
block plus at most w-1 tail factors per atom. This is an exact
deterministic evaluation method, not a claim of a sublinear-time
evaluation of the full remaining low phases. The deliberately
bounded validation enumerates its native points and keeps
explicit comparison lists separate from the product algorithm.

## Bounded native audit and nonunit control

Two exact caps are checked before the product scan:
100000 native indices and 25000 projected unique addresses.
Only the following explicit windows are in scope.

    s        sign  j   physical window       unique  labelled
    1326817  1     16  whole                    310       310
    1326817  17    16  whole                    308       308
    1326817  1     17  whole                     35        35
    1326817  17    17  whole                     34        34
    443713   1     16  whole                  12936     18132
    443713   1     17  whole                   1437      2016
    443713   1     15  first 4096 indices      1421      1992
    443713   1     15  last 4096 indices       1419      1990

The physical intervals are independently read from the original
signed phase function, and the compressed representation must
produce the same complete point lists and masks. All original
27 floor and congruence rules are also checked for union
equivalence on the literal audited points. Every complete
j16/j17 window matches the earlier signed endpoints and count.
There are 77,360 native indices, 17,900 unique tested addresses
and 24,817 labelled visits. At least one nonempty atom has all
six rule bits. Width 16, batch cap 16, three polynomials,
816 full blocks, 4,844 tail factors, and 51 batches are recorded.
All terminal products on these eight windows are coprime to
the literal remaining stock R1. The result applies to these
windows only.

The genuine known qp3 divisor
e=6065816916062199861209125813070686788456503315399162885777
lies at a shared inclusive endpoint of two overlapping two-term
clips in its literal signed j=2 progression for u=e/q.
The atom with both bits has gcd
p3=55432752090077377 with R_stock/q. The union multiplies it once,
and the intersection value remains exact despite being a
nonunit. The two adjacent progression addresses fail exact
division in N/q. The original e divides N at the exact height,
and each original signed integer radicand is a nonsquare.
A separate small composite-modulus fixture exercises changing
clipped masks and monic multipoint evaluation at repeats.

Both original seven-row anchors are rebuilt by the pinned setup:
1694572635 and 337744603. This rechecks both oriented Gaussian
norms and their difference, both heads, ordinary heights,
49 exact valuations and 42 inert conditions.
