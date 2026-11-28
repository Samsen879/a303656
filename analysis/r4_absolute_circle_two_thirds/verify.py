from collections import Counter
from hashlib import sha256
from math import gcd, isqrt

# Exact fourth-moment energy check, before subtracting the b=0 term.
for p in (3, 7, 11, 19, 43):
    inv = [0] + [pow(x, -1, p) for x in range(1, p)]
    pairs = Counter(((x+y) % p, (inv[x]+inv[y]) % p)
                    for x in range(1, p) for y in range(1, p))
    assert sum(c*c for c in pairs.values()) == 3*(p-1)*(p-2)

P = (3,7,11,19,23,31,43,47,59,67,71,79,83)
E = (2,9,5,7,4,3,3,3,3,3,3,3,3)
res = (5,79,0,4125,0,0,0,0,0,1,0,0,0)
r, M = 1, 4
for p,e,a in zip(P,E,res):
    q = p**e
    r += M*((a-r)*pow(M,-1,q) % q)
    M *= q

F = 133**2
m = M//F
w = 3**5 + 5**200
s = 3**2399 + 5**200
assert (s-w) % 84 == 0 and (r-w) % F == (r-s) % F == 0
assert ((s-w)//F) % 12 == 0 and ((s-w)//F) % 7 == 4
A, A2 = ((r-w)//F) % m, ((r-s)//F) % m
assert gcd(A,m) == gcd(A2,m) == 1 and A % 4 == A2 % 4 == 1

W = sorted(3**(5+18*u) + 5**(200+9*v)
           for u in range(144) for v in range(174))
top = min(3**2597 + 5**200, 3**5 + 5**1766)
assert len(W) == len(set(W)) == 25056 and W[21280] == s

def val(n,p):
    assert n
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

assert all((r-z) % p**e for z in W for p,e in zip(P,E))
profile = bytes(val(r-z,p) for z in W for p in P)
assert len(profile) == 325728
assert sha256(profile).hexdigest() == (
    "3e53ead450acfedddfeb08bd8fcd92907087581b0f3888afe1b5d0a22aafa74f"
)

T = 1 + isqrt((A-1)//2)
x0 = m*(2**2048//(133*m))
# Empty box: [x0,x0+T) x [0,T). All square sums reduce below A.
assert x0 % m == 0 and 2*(T-1)**2 < A < m

# Positive box of the same side, with its witness at the corner.
x = 3695350371642543720532093064637864500727186621800136902330601094909
y = 4293370026035311130339528749376825208409753067483941006313930054904
assert 0 <= x < m and 0 <= y < m and (x*x+y*y) % m == A
assert W[-1] < w+F*x0*x0
assert w+F*((x0+x+T-1)**2+(y+T-1)**2) < top
assert (w+F*((x0+x)**2+y*y)) % M == r
