# Exact j=12 mask metadata and bounded shared-step product benchmarks

Freeze original main 21ca85cc4eb2058ea165ceedabeb60425532a54d,
the fixed-U receiver 1694572635, and the original positive R,
negative L, high t branch with blocks 34 and 36 outside k. The
embedded benchmark and its nested pinned predecessors fix the two
signed Hensel phase gates, the inventory R1 and exact physical
bounds. For each s let E=q*p3*s and e=E*u. The immutable height
box is ceil(EL/E)<=u<=floor(EU/E), with e*k=N. The original
signed square equations are unchanged.

## Exact 74-window residue and mask partition

The metadata covers all 37 original low-s multipliers and both
signed windows at j=12; the only sample enumeration is declared
below. Each native coordinate u=a+b*x has step b=32*3^25.
Both ends are closed and checked against the adjacent indices
outside the height box. Old 27-rule and new six-rule projections
are checked exactly by their native onset and prefix starts.

All 27 rule floors lie below each actual low-s physical lower
endpoint. Every rule modulus divides 323*b. Therefore the exact
six-bit membership is constant on each native index residue
modulo 323. Over the 74 windows the possible nonempty labels
are 8,16,25,32,42,52,63. The receipt lists each window's mask
partition before and after every wheel. A mask refers to the
same six rules as the prior exact six-rule engine.

The 17/19 projection and the 7/11/13 prefix gates precede all
wheel operations. Their native clipping and exact valuation
normalization are pinned. The exact original unit-square
table modulo 41^2 is used for the downstream 41 gate.
Consecutive terms of one prefix class are u=u0+d*j
with d=b*323323. This d is common across signs and classes.

## Shared physical wheel and exact count arithmetic

The downstream 3-prime wheel uses 61,79,89, with period
428891 and 4224 allowed residues. Adding 47 gives period
20157877 and 50688 allowed residues. The rule gating on u
for fixed E is independent of the sign and the first index.
Since d is a unit modulo both wheel periods, write
z=d^(-1)*u mod Q. Then a prefix run increments z by one at
each term. The wheel is built once per s and shared across
both signs, all onset classes, and any native subinterval.
The worker builds the fourth wheel by extending the third.

For a run of length n beginning at residue z, the exact
number of hits is floor(n/Q)*K plus the number of allowed
residues in the cyclic interval of length n mod Q starting
at z. The C++ metadata implementation builds a CRT wheel
incrementally. The independent Python path computes a
direct Cartesian CRT sum and verifies each mask's exact
closed-tail count by sorted cyclic rank. These counts require
no enumeration of terminal addresses in full windows.

    predicate reached                 exact projected addresses
    17/19                          6775112640595
    7/11/13 added                  1949283157326
    three-prime downstream wheel      19197819906
    four-prime downstream wheel        4901575099

The two last rows count visits before testing the remaining
downstream primes, not actual residual divisors or whole
terminal hit counts.

## Bounded integer product experiment

Only three predetermined first prefixes are scanned.
Use the lesser of 2^34 native indices and floor(n/16) in each
of (s,sign)=(1,1),(1,17),(443713,1). They are strict subintervals
of their original windows. The worker rejects larger scan
requests and bounds prefix visits to 2^29. The planning requests
for full windows only calculate residue counts. Native
endpoints, exact labels, terminal lists and modular products
match the pinned packed audit worker on the sampled prefixes.
Both original anchors and the true original nonunit
closed-endpoint control also replay successfully.

The three traversal/product modes are 3-prime wheel with
individual reduction, 4-prime wheel with individual reduction,
and 4-prime wheel with batched reduction. The last two have
exactly the same sieve. For each exact mask, buffer a product
of at most 32 actual u factors and fold it into the running
residue. No inverse is used, even when some factors are
nonunits. The per-mask integer count and residue tables
agree in every repeat of all three modes. The two s=1
prefixes reduce the modulus 170 instead of 5416 times and
174 instead of 5563 times, respectively. The multi-label
prefix gives counts 49,11,4,1 at masks 8,25,42,63; its 65
individual reductions become five. All three bounded
sample moduli have unit stock gcd.

## Measured saving and resource control

On the portable replay, the three-repeat median scan times
in milliseconds for (3-prime, 4-prime, 4-prime batched) were:

    s=1, sign=1        23.896   13.516   11.307
    s=1, sign=17       26.119   17.266   11.120
    s=443713, sign=1    5.220    5.634    5.233

The small multi-label prefix has no measured speedup over
the 3-prime path; per-run starts dominate there. The
original separately archived run has similar qualitative
behavior. In both runs the 4-prime batch is faster on
both large s=1 prefixes at identical exact outputs.

As a throughput model, scale the sum of the two s=1
prefix scan times by full-phase visits divided by these
prefix visits at the respective wheel stage. The two runs
give about 371–398 s for the 3-prime kernel, 217–245 s for
the 4-prime kernel with individual reductions, and 150–179 s
for the shared 4-prime batch kernel. These estimates cover
terminal scanning only, with rate transfers from the two
prefixes; they are neither bounds nor completed full scans.
The independent existing packed reference scales to about
583–761 s of scan time by its own original-index visit rate.
Pairing that reference with the new batch does not satisfy
the 600-second budget in this throughput model. This is a
negative resource estimate, not a worst-case proof.

The independent bounded portable replay took 18.77 s in
total with sum of parent/child peak RSS 164312 KiB
(160.46 MiB). Variable memory retains at most one s's
wheel tables and its bounded terminal-prefix list. Each
role is capped at 256 MiB; there is only one active worker
at a time. The paired height estimates and per-prefix
benchmarks are separate from the deterministic metadata
receipt. No j=12 whole window is claimed closed.
