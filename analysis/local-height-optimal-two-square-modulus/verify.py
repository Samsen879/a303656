from bisect import bisect_right
from math import isqrt

def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))

def first_false(M):
    e = (M & -M).bit_length()-1
    blind = []
    p = 3
    while len(blind) < 2 or p < blind[1]:
        if prime(p):
            m, v = M, 0
            while m % p == 0:
                m //= p
                v += 1
            blind = sorted(blind + [p**(2*(v//2)+1)])[:2]
        p += 4
    b, c = blind
    return min(b*c, (1 << max(0, e-1))*b)

def optimum(X):
    marks = []
    for p in range(3, X+1, 4):
        if prime(p):
            b = p
            while b <= X:
                marks.append((b, p))
                b *= p*p
    marks.sort()
    keys = [b for b, _ in marks]
    prefix = [1]
    for _, p in marks:
        prefix.append(prefix[-1]*p*p)
    best = prefix[-1]
    for b, p in marks:
        T = max(b, X//b)
        odd = prefix[bisect_right(keys, T)]
        power = b
        while power <= T:
            odd //= p*p
            power *= p*p
        best = min(best, odd << ((X//b).bit_length()+1))
    return best

def norm(r):
    return any(isqrt(r-a*a)**2 == r-a*a for a in range(isqrt(r//2)+1))

real = [norm(r) for r in range(301)]
for M in range(1, 257):
    sq = {a*a % M for a in range(M)}
    residues = {(x+y) % M for x in sq for y in sq}
    brute = next((r for r in range(1, 301)
                  if not real[r] and r % M in residues), None)
    f = first_false(M)
    assert brute == (f if f <= 300 else None)

for X, M in ((76, 288), (77, 7056), (100, 14112)):
    assert optimum(X) == M and first_false(M) > X
    assert all(first_false(m) <= X for m in range(1, M))
assert (2**2 + 19**2 - 77) % 288 == 0

assert 3**5 <= 385 < 3**6
assert 9*385-1 == 10**2+58**2 and 385 % 3 == 1
for c, p in enumerate((3, 191, 47, 179, 19, 71)):
    r = 385-3**c
    assert prime(p) and p % 4 == 3 and r % p == 0 and r % (p*p) != 0
for t in range(5, 30):
    M, order = 2**t, 2**(t-2)
    assert pow(3, order, M) == 1 and pow(3, order//2, M) != 1
    assert pow(3, order-2, M) == pow(9, -1, M)
assert 386 == 6**2 + 18**2 + 3**0 + 5**2
