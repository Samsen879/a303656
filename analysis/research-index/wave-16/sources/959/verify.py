from fractions import Fraction
from math import isqrt

Q = 103*131*151
P = 127*Q
G, D = 72*P*P, 16*Q*Q
C, U, W = 20186395111860173428050, 696150, 156026934144900
K = C - U*(P+1)//2
labels = ((C,C), (K+U,U), (K,U+W))

def differences(m):
    modulus = G*m
    h = [(pow(3,a,modulus)+pow(5,b,modulus)) % modulus
         for a,b in labels]
    d = [(h[0]-x) % modulus for x in h[1:]]
    assert all(x % G == 0 for x in d)
    return tuple(x//G for x in d)

def chi(x,p):
    t = pow(x % p, (p-1)//2, p)
    return -1 if t == p-1 else t

ps = (103,131,151)
assert [differences(m) for m in (64,3,*ps)] == [
    (4,57), (0,0), (94,20), (130,39), (60,72)]
assert [tuple(chi(x,p) for x in differences(p)) for p in ps] == [
    (-1,-1), (-1,1), (-1,1)]

for b, expected in [(179,(-1,1,-1)), (27611,(-1,-1,-1))]:
    mu = 4+b*b
    assert mu % 13716 == 4613 and mu % 8 == 5
    assert tuple(D*mu % m for m in (64,27,103,127,131,151)) == (
        16,2,0,73,0,0)
    assert tuple(chi(mu,p) for p in ps) == expected
    print(mu, expected)

small = tuple(3**c+5**d for c,d in ((0,0),(2,1),(2,3)))
for n, coords, expected in [
    (139, ((4,11),(5,10),(1,2)), [(1,2)]),
    (151, ((7,10),(4,11),(1,4)), []),
]:
    r = [n-h for h in small]
    for value,(x,y) in zip(r,coords):
        assert value == x*x+y*y and value % 3 == 2
        assert ((value & -value).bit_length()-1) % 2 == 0
    pairs = [(i,j) for i in range(3) for j in range(i+1,3)
             if isqrt(r[i]*r[j])**2 == r[i]*r[j]]
    assert pairs == expected
    if pairs:
        assert coords[1] == tuple(5*x for x in coords[2])
    print(small, n, r, pairs)

density = 1-Fraction(Q, 8*104*132*152)
assert density == Fraction(14655805,16693248)
print(density)
