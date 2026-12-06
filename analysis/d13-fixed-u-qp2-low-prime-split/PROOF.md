# Fixed-U qp2: close 18 lower-phase (s,i) pairs and count the residue intersection

Base repository: Samsen879/a303656.
Frozen main: 21ca85cc4eb2058ea165ceedabeb60425532a54d.
This increment uses the exact byte-pinned qp2 singleton certificate; it
keeps the same fixed receiver 1694572635 and positive trace R, negative L,
high-t bridge and the same ordinary-height interval [EL,EU].
The original identities use e=F*s*ell, F=q*p2, s|P and a single literal
prime ell|R'_i of the remaining stock. They give e|N, k=N/e and
R=gk-13He, and the squares

    L^2 = sigma - R^2
    M^2 = sigma + 52A - R^2.

Here H=f[34]f[36], d=He and t=gk. The certified bound ell>=296728550909
and the exact order M_i enforce the existing block and height lanes.
Only j=1,2,3 in the old 35 (s,i) pairs are considered here.
There is no overlap with j=46, or with previously sealed high phases.

## Exact tested complete pairs

For the three already narrowed, singular-at-17 pairs with block i=31
and s=97,16417,55969, intersect each of their actual closed progressions
with the nine residues modulo 17^3 certified in the input proof.
The 162 resulting lanes contain 22,386,949,596 labelled addresses.

In the other pairs e is an 11-adic unit since N is a unit. Modulo 11, the
actual two square polynomials at R=gN/e-13He admit precisely

    e = 2,5,6,9  mod 11.

Both entries are square units there. Since the lane step is coprime to
11, each condition gives a unique progression in the literal ell
interval, obtained by CRT with e=F*s*ell. Test whole pairs for which all
four split progressions fit at most 32768*32769 terms, or at most
16384*16385 for the larger 21,879-bit modulus in block 35.
This selects a disjoint 15 more complete pairs and 228 lanes.
Their 22,557,164,652 labelled addresses are tested by sublinear modular
interpolation, with one native worker in block 35.

Each of the 390 products has gcd one with its actual assigned stock
block. This is integer divisor exclusion over all progression terms.
The native fallback for a nonunit gcd checks every reported term's
literal gcd, requires equality with the term itself (hence a true prime
divisor by the inherited height), reconstructs e|N and k=N/e, and
checks both original exact signed radicands. The anchors and local
countercontrols are not counted as new matches.

The 18 pair exclusions collectively leave just 17 (s,i) pairs over
s=17,193,289,769,3281,6529,13073. Twelve of the previous 19 known parts
are therefore fully closed. No further presence or absence of a true
prime divisor is asserted in those 17 pairs.

## A second prime and its common-zero obstruction

For p=41, N is a unit and 52A=1599=41*39 modulo 41^2. The four classes
e=1,19,22,40 modulo 41 give L^2=M^2=0 modulo 41. If both were squares,
both would be divisible by 41^2. The nonzero 52A modulo 41^2 forbids
this, at every lift of these four classes. After removing them, the
20 accepted classes have two square units at 41. The verifier
independently enumerates all 1640 units modulo 41^2 and checks the
exact classification. The CRT controls give a class that passes both
mod-prime reads and fails at 41^2, and a class passing both local gates.
They are residue controls, separate from the actual signed qp3 divisor
with two nonsquare integer radicands reconstructed from the parent.
That actual divisor passes both new gates: its e residues are 6 and 27,
and the original two reads are (4,9) modulo 11 and (32,32) modulo 41.

For each remaining old lane the step is coprime to 11*41. The two
necessary conditions split it into 80 classes modulo 451. Clipping
each class to its literal original height gives the following exact
ledger. Here W is the sum of ceil(sqrt(n)) over the labelled runs of
length n, a work proxy for choosing one interpolation block size per
run. J is the number of contiguous shards if each must have length
at most 32768*32769; this is a common comparison cap, without the
tighter block-35 condition used in the tested slice.

    restrictions    runs      projected terms         W         J
    original         51     9863423235258       13780427      9215
    mod 11          204     3586699358282       16619872      3464
    mod 11 and 41  4080     1749609443049       51913680      5120

This is an exact address count, including label multiplicity, not a
density on the actual divisors. The simultaneous filter removes
more addresses than the first filter. If each progression is handled
independently by the current engine, it also increases W and J relative
to mod 11 alone. This quantifies the remaining obstruction to a naive
modular-product replay of these 17 pairs. The largest individual lane
after both cuts has 6,015,124,164 terms.

The byte-pinned inputs rebuild the genuine original seven-row witnesses
1694572635 and 337744603, both original heads, both signed Gaussian
identities and their difference, ordinary height, 49 exact valuations
and all 42 inert tests. The actual mixed qp3 nonsquare control and
native exact-product control also replay. The standard entry repeats
only those controls and the new slices, not the earlier high layers.
