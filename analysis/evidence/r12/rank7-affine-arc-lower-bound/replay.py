from math import isqrt

def lift(n, p, k, r):
    assert (n-r*r) % p == 0 and r % p
    m, inv = p, pow(2*r, -1, p)
    for _ in range(1, k):
        r += m * (((n-r*r)//m)*inv % p)
        m *= p
    assert (n-r*r) % m == 0
    return r

N = 3**540 + 5**270 + 7986363 - 3**113 - 5**200
C, rem = divmod(N, 441*39929)
assert rem == 0 and C.bit_length() == 832
n = 39929*C
assert (n % 3, n % 5) == (1, 1)
F = 5**85
M, R = F*F, isqrt(n)
r = lift(n, 5, 170, 1)

counts = []
for z in (r, M-r):
    a, rem = divmod(n-z*z, M)
    assert rem == 0
    hi = (R-z)//M
    residues = [t for t in range(15)
                if (z+M*t) % 3 == 0 and (a-2*z*t) % 5 in (1, 4)]
    assert len(residues) == 2
    count = sum((hi-t)//15+1 for t in residues)
    counts.append(count)
    print(hi+1, residues, count)
assert counts == [63176779, 63176779]
for s in (2, 8):
    d = 2*s+2
    print("leaf bound", s, (sum(counts)+d-1)//d)

q3, q5 = 3**20, 5**20
m = q3*q5
limit = F**3//(2*(R+1))
assert m <= limit
print("curvature bound", limit)

def A(t):
    a, rem = divmod(n-(r+M*t)**2, M)
    assert rem == 0
    return a

ys = {t: isqrt(A(t)) for t in range(100, 161)}
slopes = (0, ys[130]-ys[129], ys[151]-ys[150])
ranges = [
    (min(y+(y*y != A(t))-s*t for t, y in ys.items()),
     max(y-s*t for t, y in ys.items()))
    for s in slopes
]
t = 102
a = A(t)
assert (r+M*t) % 3 == 0 and a % 5 in (1, 4)
z3 = lift(a, 3, 20, 1)
z5 = lift(a, 5, 20, 1 if a % 5 == 1 else 2)
z0 = z3 + q3*((z5-z3)*pow(q3, -1, q5) % q5)
lo = max(lo+s*t for s, (lo, hi) in zip(slopes, ranges))
hi = min(hi+s*t for s, (lo, hi) in zip(slopes, ranges))
z = lo+(z0-lo) % m
assert 0 <= z <= hi and (z*z-a) % m == 0 and ys[t]**2 != a
print("literal false positive", t)

nn = 126**2 + 2500**2
assert lift(nn, 5, 8, 1) == 126
assert (nn-126**2)//5**8 == 4**2
print("integer positive control passed")
