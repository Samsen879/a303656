from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

def order(b, p):
    assert p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))
    a, n = b % p, 1
    while a != 1:
        a = a*b % p
        n += 1
    return n

def phi_prime(b, q):
    return (b**q-1)//(b-1)

def h(u, v, mod):
    return (pow(9,u,mod)+pow(25,v,mod)) % mod

def reject(a, hval, p, e=2):
    r = (a-hval) % p**e
    if not r:
        return False
    i = 0
    while not r % p:
        i += 1
        r //= p
    return i % 2 == 1

def panel(q, kx, ky, p, r, low, expected):
    R = (p,r)
    L = q*p*r
    m = 4*kx*ky*L
    assert kx*L <= m//4 and ky*L <= m//2
    assert 9**5 < 25**4 and 5 < 9
    cells = list(product(range(q), repeat=2))
    masks, residues, endpoints = [], [], []
    for ell, b in zip(R,low):
        cap = ell**2
        gx, gy = pow(9,kx*q,cap), pow(25,ky*q,cap)
        assert gx % ell == gy % ell == 1
        axis = 0 if gx != 1 else 1
        assert (gx,gy)[axis] != 1
        H = h(m,m,cap)
        a = H if b == H % ell else b
        assert not reject(a,H,ell)
        S = {}
        for i,j in cells:
            u,v = m+kx*i, ky*j
            value = h(u,v,ell)
            S.setdefault(value,set()).add((i,j))
            if value != b:
                assert not reject(a,h(u,v,cap),ell)
                continue
            # A literal full orbit on an active higher-digit axis.
            hits = sum(reject(a,h(u+(kx*q*t if axis == 0 else 0),
                                  v+(ky*q*t if axis == 1 else 0),cap),ell)
                       for t in range(ell))
            assert hits == ell-1
        masks.append(S)
        residues.append(a)
        endpoints.append(H)

    w,z = (F(ell-1,ell) for ell in R)

    def union(x,y):
        return (w*len(x)+z*len(y)-w*z*len(x&y))/q**2

    x,y = (S[b] for S,b in zip(masks,low))
    info = len(x), len(y), len(x&y), union(x,y)
    assert info == expected
    assert union(x,y) == max(union(s,t) for s,t in
                             product(*(d.values() for d in masks)))
    assert endpoints == [2,2]
    for a,H,ell in zip(residues,endpoints,R):
        if a == H:
            assert reject(a+ell,H,ell)
    print(q, (kx,ky), R, m, [(order(9,i),order(25,i)) for i in R], info)
    if q == 11:
        left,right = masks[0][21], masks[1][39]
        assert (len(left),len(right)) == (6,4)
        assert left & right == {(8,3),(10,8)}
        assert not reject(21,endpoints[0],p)
        assert not reject(39,endpoints[1],r)
        assert union(left,right) == F(1092,16951)
        print("Other legal maxima", sorted(left&right), union(left,right))

assert gcd(phi_prime(9,11),phi_prime(25,11)) == 23*67
panel(11,1,1,23,67,(22,54),(6,4,0,F(1356,16951)))
panel(3,15,9,19,271,(2,2),(3,3,1,F(2796,5149)))

p,q,kx,ky,m = 7,3,7,7,4116
assert q*kx*p*p == m//4
assert order(pow(9,kx,p),p) == order(pow(25,ky,p),p) == 3
assert pow(9,21,343) == pow(25,21,343) == 295
assert 295 % 49 == 1 and h(m,m,49) == 2
C = [(i,j) for i,j in product(range(q),repeat=2)
     if h(m+kx*i,ky*j,p) == 5]
assert C == [(0,1),(2,0)]
for a,size in ((19,0),(26,2)):
    assert not reject(a,h(m,m,49),p)
    assert sum(reject(a,h(m+kx*i,ky*j,49),p) for i,j in C) == size
    for i,j in C:
        n = sum(reject(a,h(m+kx*(i+q*t),ky*j,p**4),p,4)
                for t in range(p*p))
        assert n == (6 if a == 19 else 49)
print("Ramified p=7", C, "depth-two counts 0,2; depth-four lifts 6,49")
