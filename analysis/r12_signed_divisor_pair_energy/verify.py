from math import isqrt

X, n, D = 2**40, 1123822238555, 2**20
assert X < n <= 2*X and n % 216 == 11 and n % 7 == 2
for c, p, q in [(4, 11, 93816031), (10, 19, 18205151)]:
    s = 3**c + 5**5
    m, rem = divmod(n-s, 9)
    assert rem == 0 and m % 24 == 5 and s % 7 != 2
    assert m == p**3*q and p**3 < D < q and q % 4 == 3
    assert all(q % d for d in range(2, isqrt(q)+1))
    # log(D) * w_D(m) = constant * log(D) + slope * log(p)
    constant = sum((-1)**j for j in range(4))
    slope = -sum(j*(-1)**j for j in range(4))
    assert (constant, slope) == (0, 2)
    print(s, m, p, q, constant, slope)

