# Complete original fixed-U D=13 low-s qp3 phase j=15

Freeze main 21ca85cc4eb2058ea165ceedabeb60425532a54d and
receiver 1694572635 in the original positive R, negative L, high
t branch with blocks 34 and 36 outside k. The embedded six-rule
product archive pins the cross-phase bands, the older endpoints,
and the original arithmetic controls. With F=q*p3 and E=F*s,
the original physical box is

    L=ceil(EL/E) <= u <= U=floor(EU/E),   e=E*u,   k=N/e.

The native sign, endpoints and step are literal. The verifier
checks the adjacent indices immediately outside each original
closed interval and independently derives both unsigned and
physical endpoints. The native step is 32*3^31.
For s|P, s<=1588372, the pinned floor B=296728550909 satisfies
F*B^3>EU and E<EL. Every valid residual divisor u thus has one or
two prime factors with multiplicity. The complete original phase
domain contains precisely 37 possible s and both signs per s.
Both methods run every one of the 74 signed windows. Five are
already empty in the inherited 17/19 gate, and their emptiness
is checked again in both constructions.

## Paired exact evaluation on identical windows

Use the original native closed progression and all the original
joint square panel primes

    7 11 13 17 19 23 31 37 41 47 61 79 89.

The 17-adic valuation normalization and the exact unit table
for 41^2 are the prior verified arithmetic. Every condition
reads both original signed radicands at the same u.

The baseline regenerates the height/order projection from all
27 singleton and doubleton rules by two generalized CRT
constructions. Relative index steps divide 323. It forms the
earliest anchor in each residue, applies 17/19, and then uses
forward offsets for the 7/11/13 prefix. The earlier C++ index
selector visits the entire remaining index progressions and
checks the other eight masks. It computes atom products by
ordinary modular multiplication and derives subset queries by
direct selection of exact-mask product factors.

The transferred path reads the original six-rule shared band
receipt and intersects each rule with its exact signed j=15
class. It splits the closed intervals at their rule changes.
Each segment has its true six-bit mask. It checks the original
rule congruence, floor, native index and upper height. The
17/19-valid segments then produce a disjoint union and retain
the membership labels for every segment. It uses reverse CRT
for the 7/11/13 prefix and exact 2048-bit packed scans for the
remaining masks. Each word gives a set of eligible indices,
with its last block masked to the exact closed endpoint.

The full square panel leaves sparse points in the segments.
The transferred product code accumulates each exact-mask atom
by chunks of up to 32 surviving integers. It multiplies the
selected factors once and reduces modulo the literal inventory
R1. The older block polynomial for contiguous progressions is
not applied across holes in the screened set. The transferred
path uses the division-free superset transform and
least-selected-bit partitions. Each terminal mask in both
paths is checked against the six literal floor-and-congruence
tests, and boolean membership is checked against all original
27 rules. A mask refers to the same six rules in both paths.

Both paths compare exact physical/native endpoints, every
onset, every prefix CRT start, indices visited, the complete
terminal (u,mask) lists, exact atom counts and products, and every
intersection/union product and count. All arrays are compared
as integers before a canonical receipt hash is calculated.
Progression coverage is exact, while stored hashes are
identifiers of the two compared results.

## Exact whole-phase result

    original signed windows                  74
    inherited empty windows rechecked          5
    projected addresses after 17/19     9293707339
    after 7/11/13                      2673913830
    terminal distinct signed addresses     119222
    terminal six-rule labelled addresses   121487
    nonunit union-window gcds                    0
    actual residual divisors                     0

Every genuine u must divide the literal remaining inventory R1.
The product of all terminal distinct addresses in each signed
window has unit gcd with R1. Hence there is no retained actual
residual divisor in any window. The result is for this complete
original j=15 phase. The program makes no aggregate claim for
the rest of the older ledger.

The pinned setup independently reconstructs the two genuine
seven-row anchors 1694572635 and 337744603, checking both
signed Gaussian norms and their difference, both heads,
ordinary heights, all 49 exact valuations, and all 42 inert
conditions. The true original qp3 divisor control repeats
the inclusive endpoints of two overlapping two-address
fragments. Its intersection product is the actual nonunit
with gcd p3=55432752090077377 under the literal modulus R_stock/q.
The two independent six-rule product algorithms agree on this
test, and both exact original signed radicands are nonsquares.

## Resource and benchmark contract

Both paths are evaluated in a single Python process. The C++
selector is called synchronously with at most one active child.
Each process inherits an address-space hard cap of 256 MiB;
their combined cap is 512 MiB. A 590-second alarm covers the
paired replay, and the documented invocation adds a 600-second
outer timeout. The version intended for Linux reports
RUSAGE_SELF and RUSAGE_CHILDREN peak RSS in KiB. The sum of
the separate peaks is a conservative upper bound for the
parent plus one worker alive together. Both full-stage wall
times and sums of like-for-like per-window evaluation wall
times are reported. The full new stage also includes exact
old/new comparison, inventory gcd and receipt generation.
Shared anchor/frozen-data preparation has its own stopwatch.
Timing output is separate from the deterministic receipt.
