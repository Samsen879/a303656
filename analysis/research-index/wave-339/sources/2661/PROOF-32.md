# D=13 fixed-U low qp2, block 32 at s=769

Frozen Samsen879/a303656 main 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The certificate covers the original positive-R, negative-L, high-t
pair (769,32). Its actual residual modulus has 3557 bits and order
7344. The two side-1 phases have literal raw progressions

    j     start                  step      length
    2     519699847680840385      132192    84550129605
    3     519699847681589473      1189728   9394458845

Let e=F*s*ell, F=q*p2, and R=g*N/e-13*H*e. At u=ell mod 61 the
actual reads are 13-R^2 and 17-R^2 with R=9/u-49*u. Direct
comparison with the original numerator at all 60 units gives
the admitted u=1,2,8,16,22,27,34,39,45,53,59,60. Both admitted
reads are square units, and both original steps are prime to
11*41*61. Hence their literal CRT progressions equal the verified
960-offset masks at period 27511. Both raw steps are multiples
of 17, whose original reads are constant square units. The older
ledger uses the additional 14 unit classes modulo 19. Mod 19 is
omitted from the tested mask and its exact intersection with
mod 61 is counted separately by independent CRT.

| j | Mod-61 product addresses | Joint mod-19 and mod-61 addresses | Original ledger cut |
|---|---:|---:|---:|
| 2 | 2950388025 | 2173970136 | 11051014722 |
| 3 | 327820884 | 241552220 | 1227890522 |

Both raw intervals and every endpoint are covered by the aligned
window partition. All 15 actual window products
are units against the actual residual block. The combined full
product residue SHA-256 (lowercase hexadecimal without prefix or
newline) is
0fa80df21f445821f0fa83e19cfc5db9bc1e8fc72a62572cb21cdc3f34442963.
The old worker independently agrees on all 15 complete residues.
The exact pair cut is 12278905244 from the old tally 1137449319629.
Six other pairs with 1125170414385 old-ledger addresses remain.

## Production seed translations and work

The unchanged 3599712-word input budget permits at most 32140
coefficients, at 112 words each for this modulus. The largest
actual sum is 30722 coefficients or 3440864 words. The largest
full window has D=16, c=15361 and 6761543536 raw positions. Over
the new mask there are 15 windows and 9 batches (one mixed-phase
pair, five same-phase pairs, three singleton windows).

A shared phase and fixed D give seed polynomial
G_a(X)=product_{r in S}(a+b*r+b*P*D*X).
For a'=a+b*P*D*t one has G_(a')(X)=G_a(X+t). All five eligible
same-phase production pairs have t=15361>w=960. Denominators
t+j-i lie between 14401 and 16321, well below the actual prime
floor. Each transport adds one preparation and one convolution
but replaces one window's w*(w+1) direct seed multiplications.
The direct seed count thus drops from 13838400 to 9225600.
The 15-window run with shared/translated data used 76 shift
preparations and 121 inversions (119 and 194 in separate windows).
CPU measured 58.2622 s shared versus 65.6613 s independently,
with peak child RSS 231168 and 230476 KiB respectively. These
measurements are independent of the exact work and cutoff counts.

## What the finite plan can and cannot pack

At the same actual budget, using 19 alone would schedule 49
windows. Using 61 alone schedules 15. Stacking 19 and 61 makes
the flat mask width 13440, requiring 18 windows with over three
billion direct seed factors. Using 47 and 61 gives just 5
windows but 663609600 direct seed factors. Those are exact
comparisons of flat-mask geometry and initial sampling work,
not executions of the alternative products.

The planner compares eight explicitly specified flat recipes on
the seven input pairs. For any admissible D and c, one window
covers at most P*D*(c+1)-1 raw positions including the tail.
This gives exact per-phase lower bounds on window counts.
On still-open (769,35), the actual 21879-bit modulus permits
at most 5262 coefficients at the same budget. Stacking 47 and
61 gives width 11520, requiring at least 23042 just for D=2
and one full block. It cannot fit that flat layout. Using 61 alone
has lower bound 289 windows, with the replayable aligned plan
using 290. No large product was truncated or run for this block.

Both authentic seven-row anchors 1694572635 and 337744603
retain their ordinary height, heads, signed original Gaussian
products, 49 exact valuations, and 42 inert tests. The authentic
qp3 divisor 6065816916062199861209125813070686788456503315399162885777
again gives two signed integer nonsquares. If any product gcd
were nonunit the verifier would locate literal hits, check e|N
and recover k=N/e, then verify both signed squares and height.
No such hit occurs for the excluded pair.

Splitting the otherwise infeasible block-35 mask by each of the 12
admitted mod-47 classes does fit. The verifier enumerates those disjoint
tiles by lifting every mod-61 mask offset through the single added
linear congruence. Each tile has period 1293017 and width 960, with
D=4 and c=1421 at maximum aligned capacity. The planned counts are
6, 1, and 1 windows per tile for the three original phases, hence 96
total. Their exact candidate counts by phase are 356821730, 39646880,
and 4405222; the combined prospective product has 400873832 labelled
addresses. The only work done on this pair was exact mask counting and
budgeting, so its exclusion remains open. Use --tile35-plan to replay
the diagnostic.
