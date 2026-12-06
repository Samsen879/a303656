# Fixed-U D=13 qp2 block 30

Frozen Samsen879/a303656 main 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The scope is the original positive-R, negative-L, high-t qp2 bridge
and the two literal residual prime classes (s,i)=(6529,30),(13073,30).
The first contains all three j=1,2,3 phases on side 1 and the second
all three on side 17. The residual modulus M is the actual 1351-bit
block 30 after the known factors have been removed.

## Exact coverage and ledger counts

Write e=F*s*ell, F=q*p2, and recover k=N/e if ell divides M. In each
literal raw progression ell=a+b*j the step is divisible by 19 and
coprime to 451. The two square readings modulo 19 are constant and
are two nonzero squares in all six progressions. Therefore the
joint 11/41/19 gate is an 80-offset mask of period 451. The verifier
checks the exact accepted progression triples (start,step,length)
against the earlier literal CRT ledger, and verifies both raw
endpoints and the disjoint progression window partition. No 17-adic
gate is required in the product because it tests a superset.

| Pair | Tested superset | All-depth 17/19 projected addresses removed | Residue SHA-256 |
|---|---:|---:|:---|
| (6529,30) | 15980913367 | 5692547561 | f3185fc74027ca7a25a0a90c5dba1c0a8204288edbb8d200ab8c9905662a3310 |
| (13073,30) | 7981288412 | 4694875547 | d88b83ab8b1da5fc7d8c8096aaf68e8d8498d99d04b1d20500a17c541a699d5a |

The residues are integers in [0,M), encoded in lowercase hexadecimal
without prefix or newline before hashing. Both products, and each
individual window product, have gcd one with M. A nonunit hit would
be localized to a literal integer index and checked with a direct
integer gcd. For a hit equal to the whole ell, the verifier checks
e divides N, the signed height constraints and both original square
equations. The unit results exclude the two pairs. The number removed
from the old all-depth ledger is 10,387,423,108, while the tested
coarser superset contains 23,962,201,779 labelled addresses. The exact
surviving 11-pair projected ledger has 1,167,968,958,272 addresses.
The verifier independently replays the frozen all-depth projection
and emits per-pair counts for both resolutions.

## Exact shared shifts at a fixed packed-input cap

For width w, D a power of two, and c complete blocks per window,
c <= w*D+1 and the peak sum of two convolution input lengths is
w*D+1+c. At modulus bitlength b, if the largest number of summands
per coefficient is t, the nonnegative integer radix needs at most
ceil((2*b + bitlength(t))/64) words per coefficient. This follows
since each summand is strictly below 2^(2*b). With a word budget W,
each coefficient needs at least ceil(2*b/64) words in this packing.
Two input lengths whose sum respects W therefore admit the safe
overlap bound t <= floor(W/(2*ceil(2*b/64))). Applying the resulting
conservative word width gives a sufficient coefficient cap without
GMP performance assumptions. This caps the packed input volume of
an individual convolution, with two lanes processed sequentially
per convolution; it is not a process-wide RSS claim.

The inherited block-29 budget is W=112491*32=3599712 words. Here
the coefficient width upper bound is 43 words and the allowed sum
is 83714 coefficients. The largest selected geometry has D=512,
c=40961, raw length 9458386432 and peak 81922 coefficients or
3522646 packed input words. Each actual interpolation denominator
is strictly below the certified residual prime floor 296728550909,
so all inverses are legal in the composite residue ring. At each
stage the signed factorial weights, the packed inverse-denominator
kernel, and the output scales depend only on the modulus and
geometry. Two lanes can therefore share these values even when
their original arithmetic progressions and masks differ.

The 18 native windows are grouped into 12 batches of at most two
lanes. Four pairs of windows genuinely mix the two distinct s
values and use different period-451 masks. Two additional batches
share shifts between windows of the same s. All six real phase
prefixes also agree with direct integer products.

| Deterministic preprocessing quantity | Separate windows | Shared batches |
|:---|---:|---:|
| Shift plans | 313 | 205 |
| Modular inversions | 489 | 321 |
| Inverse-kernel coefficients prepared | 3152928 | 1926474 |

Separate-window operation counts follow from the exact per-window
geometry. Shared counts are independently checked from the worker
registers. Timings are only measured Linux child CPU and peak child
RSS, printed separately. The first full shared run used 60.3059 CPU
seconds and peak 240940 KiB. For its first mixed batch, the shared
run used 7.6483 s and 240872 KiB, versus 7.7816 s and 238864 KiB for
the two old runs. No stable speed ratio is inferred.

The all-ledger planner independently constructs certified superset
window capacities for the remaining block moduli at this same
packed-input budget. Other scheduled windows have not been tested
for integer divisibility. The exact seven-row anchors 1694572635
and 337744603 retain both heads, ordinary height, signed Gaussian
norm identities and difference, all 49 valuations and 42 inert
checks. The real qp3 divisor
6065816916062199861209125813070686788456503315399162885777
still gives two signed integer nonsquares. Raw true-prime hit
recovery is also retested in a full window block and a partial tail.
