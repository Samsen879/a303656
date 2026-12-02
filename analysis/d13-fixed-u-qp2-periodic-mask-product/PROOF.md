# Exact periodic regrouping of native qp2 congruence products

Frozen source: Samsen879/a303656 at 21ca85cc4eb2058ea165ceedabeb60425532a54d.
This increment works on the same fixed-U ordinary-height complement bridge.
It reads the exact byte-pinned prior certificate and both original
seven-row anchors 1694572635 and 337744603, with both heads, height,
oriented norm identities, exact 49 valuations and 42 inert checks.
The actual qp3 signed double-nonsquare control remains unchanged.
All new exclusions below refer only to the qp2 branch.

## Periodic group product over a composite modulus

For a literal progression ell_r=a+b*r, 0<=r<n, select the positions
r mod P in a nonempty set S of w different offsets. Let R denote an
actual residual divisor block. For a power of two D and h dividing D,
evaluate the polynomials

    G_h(X) = product_{0<=t<h, o in S} (a+b*(P*(D*X+t)+o)) mod R.

Their degrees are w*h and

    G_(2h)(X) = G_h(X) * G_h(X+h/D).

The values of G_D at integers X=0 through floor(n/(P*D))-1 give the
full-block products. The tail visits only selected offsets within the
final incomplete interval. The implementation seeds G_1 at w+1
points and doubles h, using exact barycentric shift interpolation
and integer convolution with enough radix bits to prevent carry.
No field assumption on R is needed when the integer denominators
are units. The same native binary also supports a baseline that
computes each accepted offset as its own progression.

More precisely, put c=floor(n/(P*D)). Use c<=w*D+1. The right shift
denominators at degree wh are h+D(j-i). At the intermediate stages
h<=D/4 and j<=2wh; at the final stage h=D/2 and j<c. A sufficient
absolute bound for all shift denominators, the left shift and
factorials is

    max(D, w*D/2, w*D^2/2+D/4, D/2+D*(c-1)).

For the two tested real lanes this is 2,312,544 and 256,936, both
strictly below the certified lower bound 296,728,550,909 for every
prime factor of the modulus. The h/D shift never has a zero
denominator with the integer interpolation nodes because 0<h<D.
A nonunit product gcd is localized first to blocks, then to selected
raw integer indices in those blocks. All hits are checked against
the direct integer gcd. For a viable ell the verifier requires
ell to be the entire gcd, e=qp2*s*ell to divide N, and the two
original signed square equations with the literal k=N/e and
ordinary height. Both real final products are units, so no such
candidate occurs in these lanes.

The core coefficient volume uses O(w*D+c) rather than the sum of
separate interpolation sizes for w residue classes, with a
quadratic w(w+1) seeding cost and a larger single convolution.
Choosing D on the scale sqrt(n/(P*w)) balances the degree and number
of complete blocks. The shorter real benchmark below measures the
benefit including seeding and the terminal incomplete block.
No CRT combination of gcd values alone is used.

## Real block 32 closure

The pair is (s,i)=(3281,32). It has two remaining raw lanes with
(j,side)=(2,17),(3,17); the other phases were already excluded.
The prior mod-11 and mod-41 classes give 80 offsets in period 451.
The exact missing-19 gate has 14 jointly square-unit ell classes,
so the period is 8569 with 1120 allowed offsets in each lane.
The coded mask independently compares the exact resulting literal
progressions, including endpoints and individual counts, to the
previous CRT ledger intersected with these 19 classes.

    j   raw length       D    selected addresses   gcd against block 32
    2   19816839277     64      2590134204           1
    3    2201871031     16       287792684           1

These disjoint lanes contain all candidates in this pair. They
exclude it completely and remove 2,877,926,888 labelled projected
addresses from the previous 17-pair all-depth ledger. Sixteen
pairs remain, with 1,216,968,879,062 projected addresses in the
unchanged scheme. These figures include label multiplicity and
say nothing about actual prime divisors in the remaining pairs.

The exact product residue of the complete j=3 lane agrees in both
modes. Both use the same GMP convolution kernel and a single native
process. An independent-column run chooses D=512 per column; the
folded run uses D=16 periods per block. The following counts are
native recorded work. "Input coefficients" sums the lengths of
both arrays of each convolution; the peak is the largest such sum
for one convolution, not total process memory.

| Mode | Convolutions | Input coefficients | Peak array-coefficient sum | Seed factors | Tail factors | Full block values |
|:---|---:|---:|---:|---:|---:|---:|
| Periodic groups | 8 | 113888 | 33980 | 1255520 | 15404 | 16059 |
| Independent columns | 20160 | 4009600 | 1014 | 2240 | 499244 | 561120 |

The measured child CPU times on this host were 5.136 s folded and
111.859 s split, a ratio of about 21.8. This is a benchmark of one
real lane, not a hardware-independent bound or a proof that all
masks benefit. The folded mode has a larger peak and seed bill.
Both the folded and split modes also pass direct whole-product
tests including a synthetic composite with two distinct hits and
two real q-hit windows, one full block and one partial tail.
These controls test exact recovery of raw candidate indices.
The original qp3 integer-nonsquare control is separate.
