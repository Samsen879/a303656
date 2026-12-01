from functools import cache
from math import gcd, isqrt

@cache
def atom(n):
    lower = 1
    for d in range(1, n):
        if n % d == 0:
            lower *= atom(d)
    value, rem = divmod(gcd(9**n - 1, 25**n - 1), lower)
    assert rem == 0
    return value

def order(a, p):
    k = 1
    while pow(a, k, p) != 1:
        k += 1
    return k

def difference(u, w, m):
    return (pow(9, max(u, 0), m)*pow(25, max(w, 0), m)
            - pow(9, max(-u, 0), m)*pow(25, max(-w, 0), m)) % m

p = 271
assert p % 4 == 3 and all(p % j for j in range(2, isqrt(p) + 1))
assert (order(9, p), order(25, p)) == (15, 27)
assert abs((-5)*9 - 10*9) == 135
assert [difference(u, 9, p*p) for u in (-5, 10)] == [34959, 41734]
assert 34959 % p == 41734 % p == 0
assert atom(135) == 271*541
assert (atom(3), atom(21)) == (7, 301)
assert all(atom(n) % 49 for n in (3, 21))
