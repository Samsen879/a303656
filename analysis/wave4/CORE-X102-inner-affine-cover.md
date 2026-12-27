# CORE-X102 · Four-prime covering on a physical inner lattice

A303656 remains unresolved. This note uses the depth-one target family of [X93](https://github.com/Samsen879/a303656/pull/3919) and [X99](https://github.com/Samsen879/a303656/pull/3927).

Let x = 339705636 + 782843985t for t ≥ 0 and N = 9^x + 44207. Use labels c = 2y, y = 17 + 11385i and d = 422727 + 2254230j for nonnegative i,j. Write R = N − 9^y − 5^d. Fix any 0 < η < 1. The inner rectangle defined by 9^y ≤ η9^x/2 and 5^d ≤ η9^x/2 gives R ≥ (1−η)N > 0. Before imposing the lattice, the rectangle with y ≥ 1 and odd d ≥ 1 contains all but O_η(x) positive-even-c, odd-d legal labels, since legality bounds y by x and d by log_5(N), and each upper limit is decreased by only O_η(1). The two side lengths in lattice indices i,j grow linearly in x.

## Simultaneous exact valuations

Put X = 339705636, T = 782843985, C = 11385, D = 2254230 and d0 = 422727. The table gives A and B for R/p^e ≡ 1 − Ai − Bj modulo p.

| p | e | A | B |
|---|---|---|---|
| 7 | 1 | 3 | 1 |
| 11 | 3 | 1 | 7 |
| 19 | 1 | 3 | 10 |
| 47 | 1 | 19 | 43 |

Here is a modular certificate. With m = p^(e+1), repeated squaring gives 9^T ≡ 1, 9^X + 44207 − 9^17 − 5^d0 ≡ p^e, 9^17(9^C−1) ≡ Ap^e and 5^d0(5^D−1) ≡ Bp^e, all modulo m. Since 2e ≥ e+1, the binomial expansion leaves only the linear terms. Also 5^D ≡ 1 modulo 243 and 44207 − 5^d0 ≡ 81 modulo 243, so v3(R)=4 throughout. All four table primes are inert. At each of them the valuation is exactly e off its displayed affine line, which certifies a nonnorm.

For fixed i, each prime's line selects a single j class modulo p. For fixed j it selects a single i class. With P = 68761 = 7·11·19·47, CRT gives exactly one simultaneous exception class modulo P per row or per column. Thus the first-level certificates cover a fraction 1−1/P up to an O(1/side length) boundary error on the physical lattice. In fact any specified subset of the four primes can be the set of first-level witnesses at one label in each complete period on a fixed row, using equality on the complementary lines and inequality on that subset. This is a simultaneous statement at the same N. The lattice itself has limiting density 2/(CD) in the inner even-c, odd-d rectangle.

## Exact even valuations in the simultaneous exceptions

For a fixed j take the simultaneous exception i0 modulo P, with 0 ≤ i0 < P. At i = i0 + Pk, changing k by one changes the p^(e+1) digit with a nonzero slope modulo p. Indeed v_p(9^C−1)=e from the table, hence v_p(9^(CP)−1)=e+1 by LTE. Expanding modulo p^(e+2) gives the required affine slope, multiplied by the unit −9^(17+Ci0). Exactly one k class modulo p is forbidden for v_p(R)=e+1. The four exclusions can be avoided simultaneously by CRT. Consequently every complete i-period of length P² on each fixed column contains (7−1)(11−1)(19−1)(47−1) labels with v3=4 and with all four other valuations exactly even. The exact first-level and next-level identities were checked independently by prime-wise modular enumeration and a separate CRT period replay.

## Compatibility with the moving X99 frontier

The X99 phase selection persists on this progression of x, including its odd-v11 frontier subfamily. For the latter impose the single admissible h class modulo 5 for v11≥1 and remove the single lift modulo 55 for v11≥2 after fixing x modulo 110. The irrational rotation used by X99 still has irrational step on the resulting x progression and intersects the required open height window for the remaining h classes. The interior identities hold at every such selected target, without involving the selected frontier column.

The theorem covers a growing but sparse lattice. The exact-even labels can still have other odd inert valuations. Their norm status, the rest of the inner rectangle, and the full legal menu remain open.
