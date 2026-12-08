# CORE-X8 · Two pointwise shortcuts

Public base: `315f33cbc3122567a3f5fb947ee1ccc085c1c937` (merge of
[#3839](https://github.com/Samsen879/a303656/pull/3839)).

## Two exact strip controls

Write r(c,d) = n − 3^c − 5^d. The strip starting at (c,d) uses
three consecutive c indices and two consecutive d indices. Its two
blocks consist of the first two and last two rows, respectively,
with both columns in each block. The kernel of a positive product
is the product of its primes p > 3 with p ≡ 3 (mod 4) and odd
valuation. The shared middle row cancels in the equality test,
because exponents add modulo two.

For both targets the legal labels are exactly 0 ≤ c ≤ 15,
0 ≤ d ≤ 10, and all residuals are strictly positive. This follows
by comparing 3^15 + 5^10 to n and comparing n to the first shifts
outside either exponent cutoff. The two labels of shift 28 are
kept at their own grid positions. The legal starts are exactly
0 ≤ c ≤ 13 and 0 ≤ d ≤ 9.

| Target | Legal strips | Equal-kernel starts | Common kernel |
|---|---:|---|---|
| 30,050,950 | 140 | (8,5) | 11 × 103 × 47,363 |
| 30,050,952 | 140 | none | — |

The equal strip has cell v3 rows (0,1), (0,1), (0,1). Its two block
products each have v3 = 2. The [receipt](receipt.txt) retains all 176
cell valuations at each target and the six complete factorizations
for the equality. At 30,050,952, the verified representation
808² + 5422² + 3¹ + 5⁰ shows that an equal strip is unnecessary
for representation.

## A fixed finite subgrid can miss every representation it tests

**Theorem.** Let S be any finite subset of the distinct shifts
3^c + 5^d. There are fixed nonnegative integers a,b and infinitely
many represented integers n for which every shift in S leaves a
positive nonnorm. Moreover, on the constructed family a rule using
only n recovers a working shift: subtract the largest power of 3
at most n, then take the largest power of 5 at most the remainder.

This applies to every finite subgrid C × D with both index sets
fixed and finite, and to any finite union of such subgrids.

**Proof.** Choose a seed s₀ = 3^u + 5^v. For each distinct s in S
choose a different prime q_s ≡ 3 (mod 4), q_s > 3. There are
infinitely many such primes: given a finite list including 3,
a prime factor congruent to 3 mod 4 of four times its product
minus one lies outside the list.

For each s impose
a² + b² ≡ s − s₀ + q_s (mod q_s²).
Every class modulo q² whose reduction mod q is nonzero is a
sum of two squares modulo q². The sets of squares and of the
target minus squares each have (q+1)/2 elements modulo q, giving
an intersection. A nonzero coordinate can be adjusted by a
multiple of q to match the next digit because twice that
coordinate is invertible modulo q. To ensure the required class
is a unit, exclude primes dividing nonzero differences s − s₀
and choose the seed s₀ greater than all s in S. This excludes
only finitely many primes per s. Apply CRT separately to the
two coordinates and take fixed nonnegative representatives a,b.

Put M = ∏ q_s² and L = φ(M), with M = L = 1 for the empty
set. The congruences persist for the family
n_j = a² + b² + 3^(u+2Lj) + 5^(v+Lj), j ≥ 0.
Indeed 3 and 5 are units mod M and their L-th powers are 1
mod M. Hence n_j − s ≡ q_s (mod q_s²), so v_{q_s}(n_j−s)=1
once the residual is positive. If an inert odd prime divides a
sum of two squares, it divides both coordinates, by the
nonexistence of a square root of −1 mod q. Thus valuation one
excludes a representation at each shift in S.

Since 3^(2L) > 5^L, for all sufficiently large j one has
n_j < 3 × 3^(u+2Lj). The largest power of 3 at most n_j is
therefore 3^(u+2Lj). After subtracting it the remainder is
5^(v+Lj) + a² + b² < 5 × 5^(v+Lj) for sufficiently large j.
The second selection is 5^(v+Lj), leaving the fixed norm
a² + b². Both chosen indices grow. ∎

The target-dependent rule is proved on this explicit family.
The fixed-subgrid obstruction concerns finitely many tested
shifts. It leaves unrestricted unions of entire rows or columns
and a selection rule for general targets open.

## Replay

```sh
python3 -I analysis/wave4/codex/X08/core-x8/verify.py
```
