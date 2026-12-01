from array import array
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt

p, h, g = 1152921504606843299, 576460752303421649, 2771445924535681
small = (2, 3, 5, 7, 17, 97, 241, 257, 673)
assert all(all(r % j for j in range(2, isqrt(r)+1)) for r in small)
assert g-1 == 2**7 * 3**2 * 5 * 7 * 17 * 97 * 241 * 257 * 673
for n, a, primes in ((g, 11, small), (h, 3, (g,)), (p, 2, (h,))):
    assert pow(a, n-1, n) == 1
    assert all((n-1) % r == 0 and gcd(pow(a, (n-1)//r, n)-1, n) == 1
               for r in primes)
assert g*g > h and h*h > p
assert p == 2*h+1 and 2**50 < p < 2**60 and p % 4 == 3
assert all(pow(b, h, p) == 1 and b % p != 1 for b in (9, 5**18))
L = 2**62
assert (594*L//1000-2)//2 >= 2*h
assert (660*L//1000+3)//2 < 3*h
assert (495*L//1000+36)//18 < h

def ceildiv(a, b):
    return -(-a // b)

B, M = 2**24, 10**24
spf = array("I", range(B+1))
for r in range(2, isqrt(B)+1):
    if spf[r] == r:
        for q in range(r*r, B+1, r):
            if spf[q] == q:
                spf[q] = r

def factors(n):
    while n > 1:
        r = spf[n]
        yield r
        while n % r == 0:
            n //= r

def order(base, q):
    k = (q-1)//2
    for r in factors(k):
        while k % r == 0 and pow(base, k//r, q) == 1:
            k //= r
    assert pow(base, k, q) == 1
    return k

groups = [defaultdict(lambda: F(1)) for _ in range(2)]
up = [M, 0, 0, 0]
smallest = (B, 0)
count = 0
for q in range(35803, B, 4):
    if spf[q] != q:
        continue
    orders = (order(9, q), order(5**18, q))
    for k, D in zip(orders, groups):
        r = max(factors(k), default=1)
        if r > 1:
            D[r] *= F(q-2, q-1)
    if q < 2**20:
        count += 1
        smallest = min(smallest, (max(orders), q))
        up = [ceildiv((q-2)*v + (up[j-1] if j else 0), q-1)
              for j, v in enumerate(up)]

assert (count, smallest, M-sum(up)) == (
    39158, (505, 205031), 14146529784591100810)
charge = (M-sum(up)) * (F(1, 2)-F(1, 505))
assert charge > 7045251962029033373 > 9500*741350529927283

def caps(D, budgets):
    dp = [0]*(max(budgets)+1)
    total = 0
    for r, d in D.items():
        w = (1-F(1, r))*(1-d)*M
        total += w.numerator//w.denominator
        upper = ceildiv(w.numerator, w.denominator)
        cost = r.bit_length()-1
        for j in range(len(dp)-1, cost-1, -1):
            dp[j] = max(dp[j], dp[j-cost]+upper)
    out = []
    for j in budgets:
        v = F(total-dp[j], M)
        assert v > 0
        z = 10**9/(1+v+v*v/2)
        out.append(ceildiv(z.numerator, z.denominator))
    return out

assert caps(groups[0], (30,49,58,60)) == [
    800656703,803457356,804668132,804946364]
assert caps(groups[1], (19,28)) == [799099133,800504868]

print('exact terminal anchor, four-selection lower error, and periodic caps passed')
