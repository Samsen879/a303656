# Joint signed cut for the original receiver

This new Lean 4.28.0 Std certificate uses the exact A-side inverse from
the previous reconstruction. Fix a positive quotient modulus q and the
original trace T. The checker enumerates the signed root labels of the
two original radicands modulo 26q, then tests each pair against the actual
four 26/2 divisions for a, b, x and y. On the resulting quotients it checks
both doubled receiver norms modulo **2q**. A zero quotient modulus cannot
give an exclusion theorem.

The denominator padding means a different representative of a signed
root label or of the trace changes each recovered coordinate only by
a multiple of q. The leading factor of 2 in the receiver norms is
retained, so their values modulo 2q are preserved. In particular q=2
checks the two original norms at the prime power 4, with signed root
labels carried modulo 52. `exact_roots_mem` proves every actual signed
root pair survives, and `empty_shortlist_rejects` rules out the A-side
before any exact root construction. A nonempty shortlist only gives
local necessary conditions.

## Independent original pattern

The archived source point uses support [5, 4289, 5501, 87613, 5301533]
in [#3337](https://github.com/Samsen879/a303656/pull/3337). It differs
from the earlier circle control (22). The exporter checks the exact
original receiver and the published rotation and coordinate digests.
Lean checks the rotated point and its original direction and L window.
The pinned support receipt has SHA-256
`875c0418d7f6555d1bc2d69232c81b0e7337968a78b7eb43c296029186a6db03`.

At q=2 both square-label lists are [10,16,36,42]. These three paired
labels pass the literal divisions. The targets for the two doubled
norms modulo 4 are (2,2).

| L label, M label | Base norm mod 4 | A-edge norm mod 4 | Survives |
|---|---:|---:|---|
| 42,42 | 2 | 2 | yes |
| 42,16 | 2 | 0 | no |
| 16,42 | 0 | 2 | no |

The two doubled norms only see even parity modulo 2, so modulus 4 is
the first distinguishing power of 2 for this carry. At q=13 the two
square-label lists are [10,328] modulo 338. The canonical label 328
reduces to 3 modulo 13, and its opposite sign 10 reduces to -3.
Only (328,328) survives the joint division and norm conditions.
The native trace still fails the independent A-side upper square
at modulus 23, so these surviving local labels are no witness.

For a separate toy at q=4, both square-label lists are nonempty, and
(42,16) passes the divisions and both doubled norms modulo 4.
At modulus 8 the joint shortlist is empty. The proved soundness theorem
excludes the whole A-side for that trace.

## Replay

Run `sh replay.sh /path/to/compact-receiver-dir` for the portable theorem and toy. For the native controls run `sh replay.sh /path/to/compact-receiver-dir /path/to/compact-f34-dir /path/to/D13_fixed_U_mixed_q_order_caps.zip` with pinned source directories from [#3364](https://github.com/Samsen879/a303656/pull/3364) and [#3353](https://github.com/Samsen879/a303656/pull/3353). The three generated data files are transient and checked against exact hashes. Lean 4.28.0 Std audits 7 standalone or 15 native declarations.
