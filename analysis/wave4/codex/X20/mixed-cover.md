# CORE-X20 · Mixed-prime exclusion in truncated exponent rectangles

Public base: wave4/integration at 2d27d45db44132a52f0a7ca8d2ba286c2ae0a681.
Use the 330-of-900 residue-tile bound from [#3849](https://github.com/Samsen879/a303656/pull/3849)
and the complete-period bound ab/p + 80(ab)^(1/3) for nonzero targets supplied
in the CORE-X20 prompt. The small-order estimate below depends on this
complete-period input. All logarithms are natural.

## Statement

Fix 2/3 < alpha < 1 and 0 < beta < 1. Put L = log n, P = exp(L^alpha),
Q = n^beta, A = 3^30, B = 5^30. Let C and D be the largest numbers of
exponents in a single residue class mod 30 in the lists 3^c < Q and
5^d < Q, respectively. For sufficiently large n, P > 11 and P < Q.

Consider a panel of inert primes making a putative cover by odd valuations
of every positive physical residual. If a zero residual exists, it represents
n immediately. Require every panel prime below P to lie in {3,7,11}. Among
panel primes in [P,Q) that do not divide n, count in E only those with
ord_p(A) > C or ord_p(B) > D. Count in F the panel primes at least Q that
do not divide n. There is no cardinality restriction on the other
panel primes. Then a full cover requires

    F + K_beta E L^(2-4 alpha/3)
      >= (11/30) beta^2 L^2/(log 3 log 5) - o_(alpha,beta)(L^2).

Here K_beta can be taken as 32(4 log(AB))^(4/3) beta^2/(log 3 log 5),
independent of the panel and target. In particular for any fixed
eta < (11/30) beta^2/(log 3 log 5), F <= eta L^2 and
E = o(L^(4 alpha/3)) exclude a full cover for all sufficiently large n.
Any fixed strict margin in the displayed inequality also suffices.
For alpha > 3/4 the admissible count of primes with a nonfitting
period can grow faster than L, alongside unrestricted fitting-period
primes and unrestricted prime divisors of n above P.

## Short boxes, for every p >= P

On a single residue class for each exponent, the hit equation in local
box coordinates is U A^i + V B^j = n mod p, where U,V are units.
Take boxes of at most h consecutive indices in each direction with
h = floor(log(P/2)/(2 log(AB))). Assume n large enough that h >= 1.
Any three hit points (A^i,B^j) have determinant with leading column 1
divisible by p. Subtract the first row from the other two. Its absolute
value is at most 2(AB)^(h-1) < P, so the determinant vanishes over Z.
Hence all hits in a box lie on a single real line. Two hits cannot
have equal first coordinates or equal second coordinates: the pertinent
nonzero difference would be smaller than p, and its coefficient is a unit.

For a line through the origin there is at most one point, since
A^i/B^j is injective by unique factorization. Otherwise write the line
as y = m x + b, with both m and b nonzero if there are at least two hits.
In exponent coordinates the hits belong to the graph of
f(x) = log(m A^x + b)/log B on its positive domain. Its first derivative
has constant sign, and its second derivative has sign of mb, since the
numerator of the latter is mb A^x (log A)^2 and the denominator is positive.
Thus successive slopes in increasing i are strictly monotone, and the
integer edge vectors are distinct with total L1 length at most 2h.
For t = ceil(h^(1/3)), there are at most t^2 short vectors of L1 length
at most t (the vertical sign is fixed and the horizontal component is
positive), and at most 2h/t long edges. The number of points is at most
1 + t^2 + 2h/t <= 7h^(2/3), hence also <= 8h^(2/3).

If p divides n, use the stronger two-hit relation
A^i B^j' - A^i' B^j = 0 mod p. Its absolute value is < (AB)^h < P
and unique factorization makes it nonzero for distinct pairs. Thus
each such prime has at most one hit per box. The product of these
distinct primes divides n, so there are at most L/log P of them.

Sum over the 900 residue classes. The total number of boxes is at most
900 ceil(C/h) ceil(D/h). Since h = o(L) and
C ~ beta L/(30 log 3), D ~ beta L/(30 log 5), this is at most
4 beta^2 L^2/(log 3 log 5 h^2) for all sufficiently large n.
Also h >= L^alpha/(4 log(AB)) eventually. Together these give the
stated K_beta per prime and O_beta(L^3/(log P)^3) incidences for all
p | n above P.

## Fitting-period primes

A class rectangle has side lengths at most C,D. For p not dividing n
with a = ord_p(A) <= C and b = ord_p(B) <= D, supplement the partial
periods using at most ceil(C/a) ceil(D/b) complete periods.
Counting all 900 classes yields per-prime occupancy at most

    3600 C D [1/p + 80 (ab)^(-2/3)].

The count does not assume that the terminal partial period has average
density. For orders in dyadic bins 2^i <= a < 2^(i+1) and
2^j <= b < 2^(j+1), the product of all primes in these bins divides
both products

    product_(1 <= k < 2^(i+1)) (A^k - 1),
    product_(1 <= k < 2^(j+1)) (B^k - 1).

The log of the product is O_(A,B)(2^(2 min(i,j))). This is a
simultaneous order constraint on the actual primes. It gives
O_(A,B)(2^(2 min(i,j))/log P) primes in the bins. On i <= j, the
corresponding weighted contribution to the sum of (ab)^(-2/3)
is O(2^(4i/3-2j/3)/log P). Summing first in i and then in j,
and using the symmetric calculation on i > j, bounds the sum
by O_(A,B)(max(C,D)^(2/3)/log P). The sum of 1/p is
O_(A,B)(max(C,D)^2/(P log P)) by the single-base product directly.
Therefore these primes cover at most

    O_beta(L^(8/3)/log P + L^4/(P log P))

labels. This is o(L^2) when alpha > 2/3, regardless of panel size.

## Physical menu

Take all labels with 3^c < Q and 5^d < Q. Their shifts are < 2Q < n
eventually. After filtering 3,7,11, the exact 30-by-30 tile count
from #3849 leaves at least (11/30) beta^2 L^2/(log 3 log 5) - O_beta(L)
labels. Here one discards c=0 before applying the tile count.
Discard also c <= 1 + log_3(log_5 n), losing O(L log L).
The remaining labels have distinct shifts. Indeed a collision with
c<c' requires d>d' and c = v_3(5^(d-d')-1). This valuation is
zero for odd d-d' and equals 1 + v_3((d-d')/2) otherwise, by the
geometric sum and lifting at 3 as in #3849. It contradicts the cutoff.

Every shift is even, so a prime p >= Q can hit at most one of these
distinct shifts: a nonzero difference divisible by p would be divisible
by 2p and all differences have absolute value < 2Q. This bounds the
contribution from F. Apply the preceding bounds to the other primes.
The resulting error terms are o(L^2), uniformly in n and the panel.
The estimates allow every divisibility incidence as an upper bound
for true odd-valuation witnesses, so the exclusion applies to covers
by the actual valuations at the one fixed integer n.

This leaves arbitrary panels using intervening primes outside the
specified ranges or exceeding the mixed budget unresolved. The
exponent 4 alpha/3 comes from the convex-chain bound and no optimality
claim is made for exponential points. This is a cover exclusion,
with no global A303656 conclusion.

## Exact controls

The following Python replay checks the inherited residue floor and three
short boxes. The first box has a nonzero-target odd-valuation hit, the
second has a zero-target odd-valuation hit, and the third shows why the
upper bound may count a divisibility hit that is not a witness.

```python
from itertools import product

rows = [
    (pow(5, d, 3), (pow(3, c, 7) + pow(5, d, 7)) % 7,
     (pow(3, c, 11) + pow(5, d, 11)) % 11)
    for c, d in product(range(30), repeat=2)
]
assert min(
    sum(all(x != y for x, y in zip(row, target)) for row in rows)
    for target in product(range(3), range(7), range(11))
) == 330

for n, p, c0, d0, expected in [
    (10013, 10007, 0, 0, [(0, 1, 1)]),
    (310, 31, 4, 0, [(1, 1, 1)]),
    (100140055, 10007, 0, 0, [(0, 1, 2)]),
]:
    assert p > 2 * 3 * 5
    hits = []
    for i, j in product(range(2), repeat=2):
        residual = n - 3**(c0+i) - 5**(d0+j)
        assert residual > 0
        valuation = 0
        while residual % p == 0:
            residual //= p
            valuation += 1
        if valuation:
            hits.append((i, j, valuation))
    assert hits == expected
```
