# Shared interpolation with the fixed coefficient cap on native block 29

Frozen repository: Samsen879/a303656.
Frozen main: 21ca85cc4eb2058ea165ceedabeb60425532a54d.

The new work is on (s,i)=(3281,29) and (13073,29) in the literal qp2
branch. Each has the three remaining old raw phases j=1,2,3. The
already closed block-32 cases are not recalculated. The two old ZIP
inputs are byte-pinned, not reproduced here.

## Exact two-pair windows

The actual residual block 29 after the known factors are removed
has 1013 bits. Each raw progression is filtered by the original
mod-11/41 classes and independently re-derived two-square classes
at 19. In these pairs all accepted classes at 19 have two square
units. The resulting masks have 1120 offsets in period 8569. The
verifier checks equality of the full CRT progression sets including
the literal starts, steps and lengths. It partitions every raw
progression into consecutive whole-period-aligned windows; every
raw endpoint is retained exactly once in its label.

For a power of two D of periods per polynomial block and c complete
blocks, the largest summed input length of any convolution is
1120*D+1+c. The older exact cap 112491 selects D=64,c=40810 for
the largest serviceable windows, each of raw length 22380856960.
Short remainder windows choose the least feasible power of two
under the same cap. The 14 resulting windows are evaluated as
10 batches, each of size at most two. There are exactly two
batches that take one window from each of the two different pairs.

In both of those mixed batches, the masks differ. For example,
the two raw progressions have equal step at j=1. If the two
indices' projected mod-11 mask sets were equal, the two affine
maps to e would give an affine symmetry of {2,5,6,9} with slope
13073/3281=9 mod 11. The sum of that set is zero mod 11,
so the translation would vanish. The slope has order five on
units, which cannot preserve a set of four units. The verifier
also checks the two full offset masks are actually different.

## What is shared and why

In one doubling stage let the polynomial degree be d and its
sampling points 0 through d. At x=alpha/lambda+j, the interpolation
splits into a fixed signed factorial weight for each input, a
convolution with the inverses of alpha+lambda*(j-i), and a fixed
output multiplier lambda^(-d)*product_i(alpha+lambda*(j-i)).
All three fixed arrays depend only on the modulus and the stage
geometry. They do not depend on the raw AP, the mask offsets,
or the sample values. The native worker prepares these once and
reuses the fixed weights, the already packed inverse-denominator
kernel, and the output scales for both sample vectors. It also
shares the inverse-factorial table across both jobs in the batch.
Seed polynomial samples stay separate. This is exact in the
composite ring since all denominators are units by the inherited
prime floor and explicit denominator bound. GMP integer
convolution uses a radix that prevents cross-coefficient carries.

Each prepared shift is used and released stage by stage. The
worker does not keep a cache of all stages or increase the bound
on the size of any individual convolution. Retaining two lanes'
sample vectors can still increase total resident memory.

## Native result and exact comparison

The two products have gcd one with the actual residual block 29.

| Pair | Labelled projected addresses | SHA-256 of lowercase hexadecimal modular residue |
|:---|---:|:---|
| (3281,29) | 26189134714 | 78ac00e422e5d1e7972d7720c203c1818011a832bbfd0eeedaf018fa70817abd |
| (13073,29) | 6572825762 | 91a5803a7ce7c382dddbe1cb4192bed5503496f8a7d5cabf12378b2b5ffb6b5e |

Every one of the 14 individual modular residues agrees exactly
with the old pinned independent-window engine, before multiplying
the residues of each pair. The verifier saves and checks all
window digests in addition to the pair products. There are no
nonunit gcds in the 14 windows. Both pairs are therefore fully
closed on the original signed integer bridge. The remaining
projected ledger has 13 pairs and 1,178,356,381,380 labelled
addresses, with actual divisibility still untested there.

| Quantity | Separate pinned windows | Shared batch windows |
|:---|---:|---:|
| Window outputs | 14 | 14 |
| Shift preparations | 156 | 108 |
| Modular inversions during preparation | 248 | 172 |
| Inverse-kernel coefficients prepared | 3445696 | 2281440 |
| Largest convolution input-coefficient sum | 112491 | 112491 |
| Measured Linux child CPU seconds | 52.8375 | 50.2454 |
| Measured max child RSS KiB | 239492 | 244456 |

Preparation counts for the separate path follow directly from
the pinned engine's per-window inversion and shift structure; the
new engine records its counts and the verifier checks both against
the exact geometry. The CPU and RSS measurements are actual
sequential child-process measurements for this comparison, not
claims about other machines. The dominant seed and convolution
sizes are similar, so the observed time gain is modest. The
RSS tradeoff is distinct from the identical coefficient cap.

Two literal q-hit windows give independent direct gcd controls,
one hit in a full block and one in the exact tail, with the
prepared-kernel engine. Any real candidate hit is checked as a
literal integer gcd. If the gcd is the whole ell, the subsequent
checks reconstruct e=qp2*s*ell dividing N, k=N/e, the signed
height orientation and both original square differences.
The two original seven-row controls 1694572635 and 337744603
retain their heads, ordinary height, signed Gaussian norms and
difference, 49 exact valuations and 42 inert checks. The actual
in-height qp3 divisor still has both signed differences
non-square over the integers.
