from itertools import combinations
from math import gcd, lcm, isqrt

M, a = 695533608, 644012603
P = (379, 1567, 1783, 163, 811)
T = (3, 3, 3, 9, 9)

def order(b, p):
    x, k = b % p, 1
    while x != 1:
        x, k = x*b % p, k+1
    return k

assert all(p % 4 == 3 and all(p % d for d in range(2, 1+isqrt(p)))
           for p in P)
L = lcm(630, *(p*order(3, p)//t for p, t in zip(P, T)))
D = lcm(90, *(p*order(5, p) for p in P))
assert (L, D) == (28131911385903468990, 23017018406648292810)

def shift(k, q):
    return (pow(3, 10+L*k, q) + pow(5, 8, q)) % q

assert gcd(a-shift(0, M), M) == 1 and (a-shift(0, M)) % 4 == 1
assert pow(5, D, M) == 1
assert all(pow(3, L, p) == 1 for p in (8, 7, 19, 31, 11, 71))
for p, t in zip(P, T):
    assert order(pow(3, L, p), p) == order(pow(3, L, p*p), p*p) == t
    assert pow(5, D, p*p) == 1

# One physical target address blocks the whole three-row progression.
n, modulus = a, M
for k, p in enumerate(P[:3]):
    q = p*p
    n += modulus*((shift(k, q)+p-n)*pow(modulus, -1, q) % q)
    modulus *= q
assert n == 574688283790938890325728363
assert all((n-shift(k, p*p)) % (p*p) == p for k, p in enumerate(P[:3]))

# A true hit at the positive panel's live anchor.
n = 1339546211
remainder = n - 3**10 - 5**8
assert n % M == a and remainder == 1036**2 + 36579**2
assert all(remainder % p for p in (379, 1567, 163, 811))
# All 2^9 menus are checked independently against every pair of coarse deletes.
for K in range(10):
    enough = any(all(sum(k%3 not in delete for k in subset)>2
                    for delete in combinations(range(3),2))
                 for subset in combinations(range(9),K))
    assert enough == (K==9)
print("shared order controls and sharp native nine-class minimum verified")
