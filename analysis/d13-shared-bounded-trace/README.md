# D13 shared interpolation trace, bounded phase-1348 retile

Independent Python and C++ check on the original (443713,17), state-1
owner-31 singleton, 53^2 parent 2652, phase 1348. The authentic stock
modulus, 208-position mask, progression origin and step, all four
translations, and original physical endpoints are carried in fixture.json.
The fixture was regenerated from immutable inputs. It uses a genuine
prefix of 96,648,143 parent progression indices, with output width 4
instead of the production width 64. Only 7,517 masked addresses enter
the scalar products.

The two C++ files are unaltered, hash-pinned public sources.
[Original interpolation prefix](https://github.com/Samsen879/a303656/blob/34e9a45740dab59c18303239e30d568f2b555aa5/analysis/d13-true-qp3-f20-fixed-u-closure/fast_progression.cpp)
and [shared suffix](https://github.com/Samsen879/a303656/blob/b447bbf8a3fbaea9e282fbe3a4c6ca9b29d416e4/analysis/d13-shared-interpolation-phase1348/shared_suffix.cpp).
The Python runner checks both hashes and requires unique anchors before
instrumenting their temporary concatenation. The instrumentation
prints the initial and doubled tables, the residues extracted by the
packed convolution, translated reads, and each index and integer
term of either fringe. The clean path preserves the numeric operations.

## Independent check

Let a be the parent first address, c its step, q the exterior modulus,
w the mask period, and J the actual allowed mask. For integer start i
and translation eta set

    G(i, eta) = product over j in J of (a + c*(eta + q*(w*i + j)))
    R_0(i, eta) = 1
    R_(v+1)(i, eta) = R_v(i, eta) * G(i+v, eta) mod M.

The Python alternative forms these literal groups and walks their
product. It uses no interpolation or packed convolution to obtain its
reference values. At integer table nodes it uses eta = 0. For an
exterior translation it uses eta = w*mu and starts group i at d*x.
This gives the exact literal inputs to each translated read.

If the convolution claims C_(k+j) at an interpolation request of
degree k and scale lambda, the independently calculated output V_j
must satisfy

    C_(k+j) * product over r=0,...,k of (alpha + lambda*(j-r))
      = lambda^k * V_j   mod M.

This is the Lagrange expression with its denominator cleared. The
checker establishes cancellation by a gcd on the bounded request
batch. The actual extracted residue is therefore uniquely checked
at every requested convolution slot. It also compares every
post-shift sample directly, so an error after slot extraction cannot
hide in a recomputed residue.

For each mu, the verifier independently lists all i in the exact
clipped interval for 0 <= w*mu+q*i < n with i mod w in J. It restricts
this list to the negative fringe and the clipped tail, compares
their signed indices and actual term values in order, and compares
the accepted block fold against the scalar product of the entire
list. The negative indices refer to the parameter i. Each physical
address index remains within the original positive window.

## Observed results

| mu | Complete blocks | Leading fringe | Trailing fringe | Total | gcd |
|---:|---:|---:|---:|---:|---:|
| 1661 | 2 | 82 | 133 | 1879 | 1 |
| 3929 | 2 | 189 | 25 | 1878 | 1 |
| 803 | 2 | 40 | 176 | 1880 | 1 |
| 3071 | 2 | 156 | 60 | 1880 | 1 |

The replay checks 1,459 table samples, 1,882 convolution slots,
eight translated reads and 861 explicit fringe terms. A compiled
mutation increments the first translated sample for mu=1661 after
the shift returns. The C++ code completes its ordinary fold of the
changed data and the verifier rejects the changed sample at index 0.
The complete clean trace is bound by SHA-256 in expected.json. The
other pinned receipt fields bind the instrumented C++ source and all
per-cell residues.

This checks the numerical implementation on the stated bounded
retile. The production-width table and the full published phase
receipt were outside this replay. The older 726,080-factor
denominator check was not rerun. This is a Python/C++ verification
with a mathematical argument. The separate Lean draft remains
uncompiled.

## Cold replay

Use Python 3.10 or later, g++, GMP development headers, and sha256sum.
The checked toolchain was g++ 14.2.0 and GMP 6.3.0. Build files are
temporary and the staged files are read-only inputs.

    sha256sum -c SHA256SUMS
    python3 -I -B check.py --expect expected.json

To independently regenerate fixture.json before running the same
trace, stage receipt.json, stocks.json, export_f34.py,
upstream-3337-receipt.json, and pinned-parent.json by basename from
the [five indicated immutable inputs](https://github.com/Samsen879/a303656/blob/b447bbf8a3fbaea9e282fbe3a4c6ca9b29d416e4/analysis/d13-shared-interpolation-phase1348/INPUTS.txt).

    python3 -I -B check.py --inputs STAGED_INPUTS --expect expected.json

The optional input step reconstructs the original receiver and literal
division N/E, then exactly derives the one genuine parent, mask,
exterior classes and signed window. It performs no production product
or denominator scan. No original nested archive is bundled.
