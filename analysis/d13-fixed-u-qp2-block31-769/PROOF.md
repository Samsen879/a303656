# D=13 fixed-U qp2, block 31 at s=769

Frozen Samsen879/a303656 main 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The scope is (s,i)=(769,31) in the original positive-R, negative-L,
high-t qp2 bridge. The actual residual block is 3635 bits; the
literal order is 5168. The raw phase addresses are (j,side) in
{1,2,3} times {1,17}. No previously closed pair is recomputed.

## Exact finite projection at 61

Write e=F*s*ell, with F=q*p2, and R=g*N/e-13*H*e. A genuine ell
prime exceeds 296728550909 and is a unit modulo 61, as is F*s.
Direct reduction of the two original differences gives, for u=ell
modulo 61,

  R=9/u-49*u,
  (Sigma-R^2, Sigma+52*A-R^2)=(13-R^2,17-R^2).

The verifier compares this reduction with the original square
readings for all 60 units. The allowed 12 units are
1,2,8,16,22,27,34,39,45,53,59,60, giving only the pairs (60,3),
(9,13), and (12,16). Every admitted reading is a nonzero square, so
both separate local square equations also pass in Z_61 by Hensel.
The 61 gate is necessary for an original integer and is constant
in its accepted unit classes at every higher 61-adic depth.

All six literal raw steps are units modulo 11*41*61. The code
compares the exact union of old CRT progression intersections with
the 61 classes against a 960-offset period-27511 mask, including
the literal starts, steps and counts. Consecutive aligned windows
preserve the mask and cover every raw endpoint once. The three
phases and the two sides retain their independent labels.

| j | side 1 masked addresses | side 17 masked addresses |
|---|---:|---:|
| 1 | 1397552218 | 1397552215 |
| 2 | 155283577 | 155283578 |
| 3 | 17253723 | 17253725 |

Each of the 16 window products is a unit modulo the actual
residual block 31, and all six short literal prefixes agree with
direct products. Thus no selected address can supply a divisor.
The full product residue SHA-256, lowercase hexadecimal without
prefix or trailing newline, is
39dbd9440f91c1fc952d0ba15f9d5b6536d745a4047e4d454d41adc9789f79f4.
The standalone verifier pins every window digest.

This product tests 3,140,179,036 addresses. The previous all-depth
17/19 ledger for this pair had 15,962,576,823 addresses. All removed
addresses either fail the new necessary 61 gate or are ruled out by
the exact modulus product. The old 11-pair total 1,167,968,958,272
therefore becomes 1,152,006,381,449 over ten still open pairs. The
original all-depth counts are replayed from the frozen input;
there is no inference about true divisibility elsewhere.

## Packed budget and shared shifts

Using the inherited packed-input cap of 3,599,712 words and the
3635-bit actual modulus yields 114 words per coefficient and a cap
of 31,576 coefficients in the sum of two convolution input lengths.
In a window of width w, D a power of two and c complete blocks, the
sum is bounded by wD+1+c. The actual largest window uses D=16 and
c=15361 and reaches 30,722 coefficients or 3,502,308 words. All
interpolation denominators are strictly below the known prime floor
and are units in the composite ring. This is a packed-input bound,
independent of measured process RSS.

At the same cap, the older period-451 mask would require 74
separate windows by the same exact scheduling rule. The new
period-27511 mask requires 16, arranged into eight matched
side-1/side-17 batches with distinct masks. The same-stage signed
factorial coefficients, packed inverse-denominator kernels and
output scales can be reused as they depend only on the common
modulus and geometry. Counts at the new mask resolution are

| Quantity | Independent windows | Shared |
|---|---:|---:|
| Shift preparations | 122 | 61 |
| Modular inversions | 200 | 100 |
| Inverse kernel coefficients prepared | 1023304 | 511652 |

The first shared full pass used 61.6638 child CPU seconds and
234484 KiB peak child RSS. The verifier prints CPU and RSS
separately from exact preprocessing counts. The old-mask window
count comparison is a deterministic schedule, not a timing claim.

Any nonunit result would be localized to a literal raw index and
rechecked by the integer gcd. For a whole residual hit the verifier
requires e to divide N, uses k=N/e and substitutes in both signed
square equations and the fixed original height bounds. No hit
occurs. The two true seven-row controls 1694572635 and 337744603
replay with both original oriented Gaussian norms and their signed
difference, both heads, ordinary height, all 49 exact valuations
and all 42 inert nondivisibilities. The real qp3 divisor
6065816916062199861209125813070686788456503315399162885777
still produces two signed integer nonsquares.
