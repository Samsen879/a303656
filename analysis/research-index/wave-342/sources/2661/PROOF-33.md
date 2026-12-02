# D=13 fixed-U low qp2, block 33 at s=769

Frozen Samsen879/a303656 main 21ca85cc4eb2058ea165ceedabeb60425532a54d.
This certificate concerns only the original positive-R, negative-L,
high-t pair (769,33). Its actual 4074-bit modulus has order 8208.
Both raw labels have side 1, with (j, raw start, raw step, length):

    2  519699847680902593  147744   75650115962
    3  519699847681099585  1329696  8405568441

The worker only tests these new labels. The already-closed s=6529 and
s=13073 pairs on this block are used in tally accounting.

## Literal projection and exact closure

Write e=F*s*ell, F=q*p2, and R=g*N/e-13*H*e. Direct reduction at
u=ell mod 61 gives R=9/u-49*u and original reads 13-R^2,17-R^2.
The 12 admitted units are 1,2,8,16,22,27,34,39,45,53,59,60.
They give two nonzero square units, so the square test never excludes
a further point within those 61-adic residue classes. Genuine ell
primes exceed the 61 modulus. Both raw steps are coprime to 11*41*61
and divisible by 19, where both constant reads are nonzero squares.
The verifier reconstructs 960 mask offsets per raw phase in period
27511 and compares every literal CRT progression with the frozen
ledger. Direct short products check both phases independently.

| j | Tested mod-61 mask | Joint with full original 17 gate | Original all-depth ledger cut |
|---|---:|---:|---:|
| 2 | 2639820847 | 940328338 | 4780002405 |
| 3 | 293313428 | 104480943 | 531111362 |

The original all-depth 17 partition has 54 disjoint ordinary
cylinders and two terminal cylinders. After intersecting with the
61 classes it has 18 actual terminal singleton tests, of which
only ell=525759902091904897 passes. Its numerator valuation and
unit digit at 17 are 8 and 2. The terminal address
526391039606901697 has the same valuation 8 but digit 6, a nonsquare.
Both addresses have integer gcd one with the actual residual block,
as do all 18 terminal controls. The code derives these numbers
from the positive exact numerator, using the original height
interval and the literal integer address.

The 16 window products and their combined product are units modulo
the actual residual block, so no projected address supplies ell.
All 2933134275 tested addresses use the 61 necessary condition and
the 11/41/19 projection. Only 1044809281 also pass the full 17
projection, which is checked separately. Removing this entire pair
from the original tally subtracts 5311113767 from 1142760433396.
The remaining seven-pair tally is 1137449319629. It is an address
count, with no new divisibility verdict for the other seven pairs.

The combined residue SHA-256, using lowercase hexadecimal without
prefix or newline, is
d45695bcc90499d1326495b315490335e93ae125bdc8cdbf187c11e8866fe218.
The two residues by phase are
4f5415d72ab4d4fcbab397f085df51138905f75319ea9ad9885248ee73eb7eea
and
751b43d4215cae218fdebae0d73790d4706b165fa0b4f2295c91f37da8e6f1a3.
All 16 window residues are pinned by separate digests.

## Window and seed arithmetic

The packed-input bound is 3599712 words, with 128 words per
coefficient and at most 28122 input coefficients in a convolution.
The observed exact peak is 3599616 words. Using the same aligned
window rule without the 61 gate would schedule 96 windows. With
the gate there are 16 windows in 9 batches; one paired batch shares
geometry between the two different original phases and masks.
The clock-independent preparation counts (separate to shared)
are shifts 126 to 70, inversions 206 to 115, and inverse-kernel
coefficients 1030126 to 562498. The main shared pass measured
65.6578 child CPU seconds and peak RSS 237892 KiB.

An additional exact control evaluates two consecutive full windows
of phase j=2 with identical mask and step. Let S be the literal
mask, w=|S|, D=16, and define the seed polynomial

    G_a(X)=product_{r in S}(a+b*r+b*P*D*X).

If a' = a+b*P*D*t, then G_(a')(X)=G_a(X+t).
The actual pair uses t=12761. Starting from the first window's
w+1 samples, a unit-denominator Lagrange shift with alpha=t,
lambda=1 yields all w+1 samples for the second. The denominators
t+j-i are between 11801 and 13721, below the certified prime
floor, so this construction is exact over the composite modulus.
One additional interpolation replaces 922560 direct seed factors,
with the convolution input peak unchanged. Both complete modular
products agree exactly with the regular worker. This is a tested
two-window transfer, separate from the main exclusion and from any
untested production tuning.

The original seven-row anchors 1694572635 and 337744603 replay
both heads, ordinary height, both signed Gaussian products and
their difference, 49 exact valuations and 42 inert conditions.
The true qp3 divisor
6065816916062199861209125813070686788456503315399162885777
again gives two integer nonsquares. A nonunit product would be
localized to real integer indices and checked by direct gcd.
A whole residual hit would require e divides N and recovery of
k=N/e, the original signed square equations and height. No hit
occurs in this new pair.
