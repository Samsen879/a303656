from itertools import combinations, product
from math import gcd, isqrt, prod

def norm(a, D):
    x, y = a
    return x*x-D*y*y

def mul(a, b, D):
    x, y = a
    u, v = b
    return x*u+D*y*v, x*v+y*u

def edges(v):
    for s, t in product((1, -1), repeat=2):
        h = (1, s, t)
        d, r = divmod(sum(x*y for x,y in zip(v,h)), 3)
        if r == 0:
            yield h, tuple(x-2*d*y for x,y in zip(v,h))

C, rem = divmod(
    3**540+5**270+7986363-3**113-5**200, 441*39929
)
assert rem == 0 and C.bit_length() == 832 and C % 24 == 17
M = C-2370**2
r = pow(2, (M-1)//4, M)
assert r*r % M == M-1
a, b = M, r
while b*b > M:
    a, b = b, a % b
v = (b, isqrt(M-b*b), 2370)
assert sum(x*x for x in v) == C and gcd(*v) == 1

points = [v]
for h, w in edges(v):
    _, u = next((j,u) for j,u in edges(w) if j != h)
    points.extend((w,u))

zs = []
for p in points:
    for j, z in enumerate(p):
        if z % 2 == 0:
            x, y = (a for i,a in enumerate(p) if i != j)
            assert C-z*z == x*x+y*y and gcd(x,y) == gcd(z,C) == 1
            zs.append(z)

Ms = [C-z*z for z in zs]
assert len(set(Ms)) == len(Ms) == 10
assert all(gcd(m, 2*C) == 1 for m in Ms)
P = (5,13,17,53)
R = []
for m in Ms:
    for p in P:
        while m % p == 0:
            m //= p
    R.append(m)
assert all(isqrt(m)**2 != m and gcd(m,prod(P)) == 1 for m in R)
assert all(gcd(a,b) == 1 for a,b in combinations(R,2))
assert isqrt(C)**2 != C

counts = [sum(z % 4 == r for z in zs) for r in (0,2)]
assert counts == [4,6]
assert all(norm((z,1),C) % 8 == 3 for z in zs if z % 4 == 2)

z, t = zs[:2]
A = mul((z,1),(t,-1),C)
B = (A[0],-A[1])
assert norm(A,C) == norm(B,C) == (C-z*z)*(C-t*t)
S = tuple(x+y for x,y in zip(A,B))
T = tuple(x-y for x,y in zip(A,B))
assert S == (2*(z*t-C),0) and T == (0,2*(t-z))
assert S[0] and T[1] and norm(T,C) == -C*T[1]**2

magnitudes = {4*C-(z+s*t)**2 for i,z in enumerate(zs)
              for t in zs[i:] for s in (-1,1)}
assert len(magnitudes) == 89
assert all(n > 0 and isqrt(n)**2 != n for n in magnitudes)
print("literal", len(Ms), counts, len(magnitudes))

D, z = 13481, 66
assert D == 17**2+94**2+z*z and gcd(z,D) == 1
assert all(norm((z+4*a,1+4*b),D) % 8 == 3
           for a,b in product(range(2), repeat=2))
assert norm((z+50,1),D) == -25 and D == 116**2+5**2
print("escape", D, norm((z,1),D), norm((50,0),D), -25)

assert 833 == 7**2+28**2 and norm((7,1),833) == -28**2
assert gcd(28,833) == 7 and 833 % 343 == 147
assert 161 % 49 == 14
