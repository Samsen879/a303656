# Division-free arithmetic-progression product batches

This is a Python-only exact checker for runs of masked progression
groups. It uses forward differences of the small group polynomial
before folding groups into the requested full blocks. It does not
use the monic remainder tree or the #3453 interpolation engine.
The new native control is the genuine phase-1348 parent 157, on
signed key (443713,17), state 1, owner-31 singleton.
[Original phase source at #3453](https://github.com/Samsen879/a303656/tree/b447bbf8a3fbaea9e282fbe3a4c6ca9b29d416e4/analysis/d13-shared-interpolation-phase1348)

## Exact transform

Let the modulus be M > 1. For a product of r affine integer factors
P(X), at any integer starting index s consider the function on
nonnegative integer offsets T:

    P(s+T) = sum over k=0,...,r of C_k binom(T,k) mod M.

The binomials here are integers subsequently reduced modulo M.
No claim about a polynomial basis involving modular denominators
is needed. Start from C_0=1 for the empty product. For a newly
multiplied factor a+bX, the coefficients update by

    C'_k = (a+b*s+b*k) C_k + b*k C_(k-1)  mod M,

using zero outside the current vector. This follows immediately
from the integer identity
T*binom(T,k) = k*binom(T,k) + (k+1)*binom(T,k+1).
It proves by induction that the seeded vector is correct, including
over composite M and when a leading coefficient is a zero divisor.
Pascal's identity then identifies its coefficients with
C_k = Delta^k P(s). In general the state at s is the state at
s+1 after replacing each C_k by C_k+C_(k+1), with C_(r+1)=0.
Updating entries from low to high is valid because the next higher
entry has not yet been changed. The emitted group value is C_0.

For L consecutive group values, the seed needs O(r^2) ring operations
and the scan needs r*L modular additions. The fold uses L modular
multiplications. The working difference state has r+1 entries.
All divisions in selecting the native interval are ordinary integer
floor or ceiling operations. Neither the transform nor the fold
inverts a factor, node difference, factorial, or progression step.

The result is deterministic for the whole ordered run. The replay
regenerates the factor data and computes all block values. The digest
of the ordered block values binds that vector to the compact receipt;
it is not a substitute for the recurrence.

## Authentic boundary and fold

The original address is a+c*t, with q=4297, w=2491, mask J of size 208
and block width d=64. The group at index i in phase mu has polynomial

    P_mu(i) = product over j in J of (a+c*(w*mu+q*(j+w*i))).

In full block b, its group indices are i=d*b,...,d*b+d-1. Write n for
the length of the parent progression. The complete-block count is

    B_mu = floor((floor((n-1-w*mu)/q)+1)/(d*w)).

Indeed i<=floor((n-1-w*mu)/q) is the upper physical constraint. The
nonnegative complete blocks cover initial intervals of width d*w
in i, with only the permitted mask positions. Our contiguous query
interval in each of the four authentic phases is [12100,12356),
ending at the last complete block. Distinct blocks and phases give
disjoint addresses. Each source denominator e=E*u obeys the original
physical bounds and e=17 mod 32. The fixture preserves the literal
N/E quotient. For an actual witness, ek=N and the original source
requirements remain necessary.

All 65,536 group values produce 1,024 exact block products and cover
13,631,488 projected addresses. Every block has gcd 1 with the
authentic owner-31 stock. The package records exact per-phase and
combined fold residues and a digest of each ordered block vector.

The replay checks the seeded states independently from scalar values
at the first r+1 groups using the ordinary finite-difference triangle.
It checks the exclusive final state by seeding at the last r+1
in-window groups and advancing to the exclusive endpoint. The first
and last full block in each phase also match independently computed
scalar products. These literal checks are bounded, in-window
supplements to the exact transform.

On real data a one-group shift at (mu,b)=(4129,12100) changes the first
claimed residue and is rejected. Block 12356 is rejected by the
complete-block guard. Its last factor 315187421573100713706161 lies
beyond the physical denominator cut after scaling by E. A composite
modulus-12 control has nonunit affine coefficients and nonunit 3!,
yet produces the exact alternating values 6,0. A changed initial
difference can preserve the first value but is rejected at the second.
The small test suite runs 192 deterministic cases.

## Replay

The pilot measured about 0.006, 0.049 and 0.197 seconds for 64, 512 and
2,048 groups at the native 3,635-bit modulus. The bounded native replay
then took about 6.8 seconds with the scalar endpoint checks enabled,
using Python 3.12.16. There is no full-grid replay. Python alone
executed; no C++, GMP or Lean was compiled. Lean 4.28.0 remained
unavailable.

    sha256sum -c SHA256SUMS
    python3 -B check_ap.py --pilot
    python3 -B check_ap.py --expect expected.json

For fixture regeneration, stage the first five immutable inputs
by basename from [the authenticated #3453 input list](https://github.com/Samsen879/a303656/blob/b447bbf8a3fbaea9e282fbe3a4c6ca9b29d416e4/analysis/d13-shared-interpolation-phase1348/INPUTS.txt)
and add --inputs INPUT_DIR. Their byte hashes are embedded in
check_ap.py. The original parent archive is not bundled.
