# X54 — Exact cancellation and a pairwise coprime blocked canonical block

Use the canonical target and physical blocks from [#3882](https://github.com/Samsen879/a303656/pull/3882). A norm here is a sum of two integer squares. The four corners are ordered as (ell,ell), (7ell,ell), (ell,3ell), (7ell,3ell).

## Separate shared valuations from excess valuations

Write the positive residuals R_i as r, r-D, r-E, r-D-E. Set g = gcd(r,D,E) and S_i = R_i/g. A prime dividing any three S_i would divide the fourth by the alternating sum, contradicting gcd(S_0,S_1,S_2,S_3)=1.

For i<j set T_ij = gcd(S_i,S_j). These six integers are pairwise coprime. Put Q_i = S_i divided by the product of the three incident T_ij. The Q_i are pairwise coprime: if a prime occurs at two S corners, the smaller valuation is removed at both and any excess remains at only one. In particular,
    
    product R_i = g^4 (product T_ij)^2 product Q_i.

Thus the four-corner product is a norm exactly when every Q_i is a norm. In that event a corner is a norm exactly when g times the product of its incident T_ij is a norm. This keeps unequal and arbitrarily high valuations, including primes shared with g.

There is also an exact determinant for the shared factors. Let A=T_01 T_02 T_13 T_23 be the product over the sides, and M=T_03, N=T_12 the diagonal gcds. The four side gcds divide D/g or E/g according to direction, so A divides DE/g^2. The normalized determinant is

    M^2 Q_0 Q_3 - N^2 Q_1 Q_2 = -DE/(g^2 A).

For instance, if the rectangle product and g are norms, make a multigraph with one edge ij for every inert prime occurring to odd order in T_ij. For the canonical blocks each R_i is 1 mod 4, hence every vertex has even degree. A corner is a norm exactly when its degree is zero. In particular a forest, interpreted as a multigraph so that parallel edges form a cycle, forces all four corners to be norms. If every corner fails under those two norm hypotheses, the graph must have positive even degree at every vertex. This criterion holds at every prime index in the growing family, but the rectangle-product hypothesis need not hold.

## One canonical block has four private valuation-one witnesses

Take U=29 and ell=17, with 29/2 < 17 <= 87/5. Here H=133^29 * 11 * 23, B=12*3^29, and k=759333566689 satisfies 0<k<B and Hk congruent to 1+8*3^29 modulo B. The actual canonical target is

    n = 7503272301140393999007595274150929631165528043782166441152869940451144540001.

All six pairwise residual gcds are 1. The witnesses are as follows. The last column is computed after exact division by p.

| c | d | p | (R/p) mod p |
|---:|---:|---:|---:|
| 17 | 17 | 83 | 76 |
| 119 | 17 | 205483 | 35530 |
| 17 | 51 | 479 | 69 |
| 119 | 51 | 3181861367 | 2108339950 |

The witness primes are 3 mod 4 and were checked by trial division through their square roots. The integer checks can be reproduced with Python:

```python
from math import gcd, isqrt
from itertools import combinations

u = 29
h = 133**u * 11 * 23
b = 12 * 3**u
k = 759333566689
n = h * k
assert 0 < k < b and n % b == 1 + 8 * 3**u

rows = [
    (17, 17, 83, 76),
    (119, 17, 205483, 35530),
    (17, 51, 479, 69),
    (119, 51, 3181861367, 2108339950),
]
residuals = []
for c, d, p, expected in rows:
    r = n - 3**c - 5**d
    assert r > 0 and r % 12 != 0 and r % 4 == 1
    assert p > u and p % 4 == 3
    assert all(p % q for q in range(2, isqrt(p) + 1))
    quotient, remainder = divmod(r, p)
    assert remainder == 0 and quotient % p == expected != 0
    residuals.append(r)
assert all(gcd(x, y) == 1 for x, y in combinations(residuals, 2))
```

This gives an actual failure of a universal one-norm-per-block claim for the X51 window, even when every shared-factor budget is empty for the block. It leaves open the existence of a good block at each canonical target, growing families of fully blocked blocks, and the full conjecture.
