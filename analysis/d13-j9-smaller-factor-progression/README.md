# Exact factor-side reduction for the original D=13 j=9 (1,17) window

## Inputs and scope

Use the previously authenticated fixed-U mixed qp3 bridge, receiver tag
1694572635. The reusable window interface reconstructs the signed height
domain and tests the actual allocation edges. It reads the pinned phase
projection and the pinned gate and residual stock members. It performs
no native candidate or clip scan.

| Prior input | SHA-256 |
|---|---|
| `D13_fixed_U_qp3_cross_phase_compression.zip` | `008c0c01e07e9a940d2c252018624489d565711eee608882e6ccb44cfc199741` |
| `D13_fixed_U_qp3_j10_s1_sign17_seventeenth_raw.zip` | `1e0fd451fb8047fe786066815058b35bd0460b83ab2aaad3f049df2d31b4cc1d` |
| `D13_fixed_U_mixed_q_order_caps.zip` (prior proof of the residual prime floor) | `0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957` |

The earlier floor and multiplicity certificate is a premise of this
increment. The bounded replay does not recompute it. The stock seal
authenticates just two named data members for this replay. No clipped
receipts are opened or regenerated.

## Smaller-factor cover and congruences

Write the original candidate as e = F u, where
F = 44207255603145529268429377537 and s = 1. The certified residual
prime floor is B = 296728550909. Since F B^3 exceeds the original
upper bound on e, u has at most two prime factors counted with
multiplicity. The authenticated projection and order tests leave exactly
the necessary allocations (30,31) and (31,33), with no singleton or
same-block cases. Thus every genuine candidate has
u = p q with p prime in block 31 and q prime in block 30 or 33.
The verifier checks pairwise coprimality of the block integers. In
particular p and q are distinct. Every prime of block i has exact order
O_i of 3, verified using a modular power and gcd tests for every prime
divisor of O_i.

Each q is 1 modulo O_i, for O_30 = 2736 and O_33 = 8208, both
multiples of 9 and 16. Thus (3/q) = +1 by quadratic reciprocity.
Euler's criterion and exact order imply q = 1 modulo 2 O_i.
The signed phase gives u = 5 modulo 9 and u = 17 modulo 32, so
p = 5 modulo 9 and p = 17 modulo 32. Block 31 has O_31 = 5168
= 16 * 323, hence p = 1 modulo 323. The CRT gives
p = 56849 modulo 93024. Equivalently (3/p) = -1 and the ratio
(p-1)/O_31 is odd, consistent with the signed class modulo 32.

There is a unique smaller factor, and it is at most
floor(sqrt(139852715053901899673197607380)) = 373968869097284.
This gives three disjoint branches of true allocations by the block
of the smaller factor. Their necessary progression supersets follow.

| Smaller-factor block | Residue | Step | First | Last | Count |
|---|---:|---:|---:|---:|---:|
| 30 | 1 | 5472 | 296728551649 | 373968869095009 | 68288037381 |
| 31 | 56849 | 93024 | 296728570193 | 373968869086193 | 4016943376 |
| 33 | 1 | 16416 | 296728557121 | 373968869089537 | 22762679127 |

If the product of each progression has unit gcd with its assigned
block, the whole signed window is excluded. A nonunit only yields a
factor-side prospect. Its complementary block, literal e divisibility,
exact signed height and original two square equations remain to be
checked. These three full products have not been run.

## Complete bounded certificate

Over the first 16777233 terms of the block-31 progression, the last
term is 1857413799761. The product modulo the pinned block 31 has gcd 1
with that block. The SHA-256 of its lowercase hexadecimal expansion
without a newline is
`cb87598c3673f1a59c27786365bbe3ce3d50c937237e97e34df29d6c9e37fc97`.
Every true candidate with its block-31 factor in this interval is
excluded, regardless of whether that factor is the smaller one. In
particular all true remaining candidates satisfy p >= 1857413892785
and q <= 75294319482130727. This is a complete factor-coordinate
subwindow, rather than a consecutive native clip range.

For the product over a progression a+bi, let
P_h(X) = product of (a+b(X+i)) for 0 <= i < h. Then
P_(2h)(X) = P_h(X) P_h(X+h). Doubling uses values at X=d*j and
uses Lagrange interpolation to evaluate the translated grid. Batch
denominators are nonzero integers of absolute value at most d*d+d.
This bound lies below B at all listed degrees, so the denominators
are units modulo every stock block. The packed convolution is an
exact integer product with enough radix bits to prevent digit carries.
The 4096-by-4096 main grid and the 17-term tail account for every
term exactly once. Four independent progression classes of the term
index modulo 4 reproduce the full product using the same interpolator
at degree 2048. An independent scalar loop checks the first and last
257 terms against the engine. These endpoint checks are controls of
the interpolator, not second independent evaluations of the full
product.

## Cost and acceptance

A direct packed native replay requires at least
564142406121824 prefix visits and 2203681275648 packed words before
the extra masks. These are exact pre-clipping lower bounds, not the
optimized native CRT terminal count or a measured runtime comparison.

All three factor branches contain 95067659884 addresses in total.
A proposed job handles no more than d*d addresses with one call, so
exact job counts under a fixed degree are as follows.

| d | Block 30 | Block 31 | Block 33 | Total |
|---:|---:|---:|---:|---:|
| 4096 | 4071 | 240 | 1357 | 5668 |
| 8192 | 1018 | 60 | 340 | 1418 |
| 16384 | 255 | 15 | 85 | 355 |
| 32768 | 64 | 4 | 22 | 90 |

These are job counts. Higher degrees are uncalibrated. The receipt
provides modulus-specific packed input byte bounds. They bound only
those inputs and exclude other simultaneous GMP temporaries and
buffers. Before a full branch attempt, measure one authentic full
tile at the proposed degree for each block, compare an independently
direct scalar endpoint control and a complete disjoint retiling, and
record actual peak RSS and elapsed time. Accept a full branch only
after all interval endpoints and product factors have been verified
and every nonunit separately resolved. An incomplete branch keeps
whole-window gcd and exclusion unresolved.

## Short offline replay

Requires Python 3, a C++17 compiler, GMP and Linux prlimit. Run from the
unpacked source directory with the two original ZIP inputs in its
parent, or substitute their original local paths.

```sh
sha256sum -c SHA256SUMS
c++ -O3 -std=c++17 fast_progression.cpp -lgmpxx -lgmp -o factor_progression
timeout -k 1 180 python3 -IB factor_min.py \
  --projection ../D13_fixed_U_qp3_cross_phase_compression.zip \
  --stock-seal ../D13_fixed_U_qp3_j10_s1_sign17_seventeenth_raw.zip \
  --binary ./factor_progression --expect expected.json
```

The deterministic receipt comparison excludes elapsed time and peak RSS.
The numerical subprocesses have a 128 MiB address-space cap and a
30-second limit each.
