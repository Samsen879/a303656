from math import gcd, isqrt

N = 3**540 + 5**270 + 7986363
S = 3**113 + 5**200
R = N - S
F = 441 * 39929
assert F == 2100**2 + 3633**2
C, rem = divmod(R, F)
assert rem == 0 and gcd(C, 30) == 1

p, q, r, s = 1000000009, 1000000033, 1000000007, 1000000087
assert all(all(n % d for d in range(2, isqrt(n)+1)) for n in (p, q, r, s))
P, M = p*q, r*s
assert P == 986879316**2 + 161459771**2
assert r % 4 == 3 and gcd(r, M//r) == 1
assert all(n % 8 == 1 and pow(2, n-1, n) != 1 for n in (C, P, M))
assert gcd(R, 3**3+1) == 7 and gcd(C, 3**3+1) == 1

A = [3**c for c in range(542)]
B = [5**d for d in range(370)]
assert N < min(A[541]+1, 1+B[369])
count = [0, 0]
for c, x in enumerate(A):
    for d, y in enumerate(B):
        residual = N-x-y
        inside = (c <= 539 and d <= 368) or (c == 540 and d <= 270)
        assert (residual > 0) == inside
        if inside:
            count[c == 540] += 1
            anchor = (c, d) == (113, 200)
            assert gcd(C, residual) == (C if anchor else 1)
            assert gcd(P*M, S-x-y) == (P*M if anchor else 1)
assert count == [199260, 271]

W = C*P*M
U = [pow(9, i, W) for i in range(541)]
V = [pow(25, j, W) for j in range(369)]
for i, x in enumerate(U):
    for j, y in enumerate(V):
        if i or j:
            assert gcd(W, (x*y-1)*(x-y)) == 1

print("PASS", sum(count), sum(count)-1, len(U)*len(V), P, M)
