# j=10 engine dependency audit

## Shared native inputs and certificate assumptions

The three engines consume the same frozen native (a,b,n), aligned lane
starts, six-bit tags, prime masks, and product modulus. The wrapper
independently rebuilds the old and compressed projected starts, clips
them both ways, and compares with the sealed j=10 rank. This controls
the inputs. Agreement of downstream streams cannot independently validate
a wrong shared mask table or stock support argument.

All estimates and residues assume the unchanged fixed-U plan, all
original square admit sets, and the necessity of that plan's stock
cover. GMP integer arithmetic and the little-endian record encoding
are common to the three implementations. The terminal records agree
in bytes, so no sorting or coincident digest is used to reconcile
two different sequences.

## Packed reference used for this batch

The pinned packed_binary.cpp translates physical restrictions into
residue masks on x. It advances direct x-residue counters and
intersects 256-step words, then masks the final partial word.
For a full 64-bit suffix it retains the word without a shift.
Its modulus products use the physical value a+b*x of each accepted
record. The independent packed coordinates are direct x residues throughout.

The batch tests the packed executable against explicit scalar
enumeration at lengths 1, 2, 63, 64, 65, 127, 128, 129,
191, 192, 193, 255, 256, and 257, each with an all-pass and a
three-gate mask. These controls check an origin away from zero,
first and last admitted addresses, exact inclusive highs, masks,
full and partial words, bytes, and numeric products.

The native reference clips are the first and last frozen clips in
both sign-1 and sign-17 windows at s=1, j=10. Their exact signed
physical endpoints and masks are checked by the same packed and
eight-gate pair. In addition, each emitted physical address passes a
separate scalar gate and lane-membership check.

## Faster implementations

The six-prime wheel in the sealed j=11 package normalizes to a
unit-step lane and constructs its first four CRT gates at
{61,79,89,47}. Quotient masks add 31 and 37. Its enumerator visits
the resulting six-gate set and checks 23 and 41 directly as
physical residues before multiplying and emitting a record.

The newer band_worker.cpp also uses a unit-step normalized lane,
but builds the base residue set and all four remaining masks in a
separate implementation. It emits directly from the intersection of
four quotient bitmaps. At rank-only endpoints it clips the
intersection with lower bounds in the base residue sequence.
Full-band memoization keys the resulting counts by the quotient
period and is confined to rank-only mode.
The alternate arrangement moves 31 into a base {61,79,89,31} and
moves 47 into the quotient masks. This changes the CRT basis,
base list length, quotient period, and word boundaries.

The normalizer, exact native clips, shared prime inputs, and GMP
arithmetic remain common mathematical dependencies. The alternate
base helps expose split-specific errors but is insufficient evidence
against mistakes in the shared projection or a shared coordinate
convention. The distinct downstream tests and enumeration methods
are meaningful differential evidence. The seven earlier bounded
native controls used the packed reference as well as both faster
paths. This initial whole-window batch uses the packed reference
and the standard eight-gate path only.

The frozen first and last signed phase controls and the exact
whole-window rank/atom checks are the applicable precedents before
larger fast-fast jobs. Production evidence in this packet covers the packed and standard
eight-gate pair.
