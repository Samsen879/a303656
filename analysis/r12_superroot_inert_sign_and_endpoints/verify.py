from itertools import product
from math import isqrt, prod

X, D, s = 2**48, 2**24, 3**4 + 5**5
rows = [
    (281474976880883, 2843181584623, [(11,1)], [1]),
    (281487325924667, 65092519, [(11,3),(19,2)], [2,0]),
    (281475029737379, 6506137571, [(11,1),(19,1),(23,1)], [0,0,0]),
]
for n, p, f, expected in rows:
    B = prod(q**e for q,e in f)
    assert X < n <= 2*X and n % 216 == 11 and n % 7 == 2
    assert n-s == 9*p*B and B < D < p
    assert all(q % 4 == 3 and all(q % d for d in range(2,isqrt(q)+1))
               for q in [p] + [q for q,e in f])
    js = list(product(*(range(e+1) for q,e in f)))
    assert sum((-1)**sum(j) for j in js) == 0
    coefficients = [-sum((-1)**sum(j)*j[k] for j in js)
                    for k in range(len(f))]
    assert coefficients == expected
    print(n, coefficients)

