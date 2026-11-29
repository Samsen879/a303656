from hashlib import sha256
from itertools import combinations, permutations, product
from math import gcd, isqrt, prod

def sat(m,d):
    d = gcd(m,d)
    while True:
        e = gcd(m,d*d)
        if d == e:
            return d
        d = e

def squares(m,v):
    assert m%2 and sum(x*x for x in v) == m and gcd(m,prod(v)) == 1
    return tuple(x*x%m for x in v)

def blocks(m,v):
    a,b,c = squares(m,v)
    d = [sat(m,a-b),sat(m,a-c),sat(m,b-c),
         sat(m,a*a+a*b+b*b)]
    d3 = gcd(d[0],d[1])
    assert d3 == sat(m,3) and all(x%d3 == 0 for x in d)
    b = [d3]+[x//d3 for x in d]
    assert all(gcd(x,y) == 1 for x,y in combinations(b,2))
    g,r = divmod(m,prod(b))
    assert r == 0 and gcd(g,prod(b)) == 1
    return tuple(b+[g])  # 3-primary, three repeats, 3-cycle, generic

def collisions(m,v,w):
    a,b,c = squares(m,v)
    return tuple(sat(m,gcd(m,a*B-b*A,a*D-c*A))
                 for A,B,D in permutations(squares(m,w)))

def orbit(v,p):
    # Independent enumeration in projective coordinates, for unit entries.
    return {(s*y*pow(x,-1,p)%p, t*z*pow(x,-1,p)%p)
            for x,y,z in permutations(v)
            for s,t in product((1,-1),repeat=2)}

v161 = (1,4,12)
assert blocks(161,v161) == (1,1,1,1,7,23)
assert (len(orbit(v161,7)),len(orbit(v161,23))) == (8,24)
assert blocks(2093,(2,8,45)) == (1,1,1,1,91,23)
assert gcd(91,23) == 1 and 91*23 == 2093 and 91%4 == 23%4 == 3
assert blocks(49,(2,3,6)) == (1,1,1,1,49,1) and 49 == 7**2
assert blocks(33,(2,2,5)) == (3,11,1,1,1,1)
assert (len(orbit((2,2,5),3)),len(orbit((2,2,5),11))) == (4,12)

def generic_triple(m,W):
    assert all(blocks(m,v) == (1,1,1,1,1,m) for v in W)
    assert all(collisions(m,v,w) == (1,)*6 for v,w in combinations(W,2))

positive = [(10,45,54),(3,46,54),(3,26,66)]
negative = [(12,48,97),(7,12,108),(3,38,102)]
generic_triple(5041,positive)
generic_triple(11857,negative)
assert 5041 == 71**2 and 11857 == 71*167
assert 5041%8 == 11857%8 == 1
for p,W in [(71,positive),(71,negative),(167,negative)]:
    os = [orbit(w,p) for w in W]
    assert all(len(o) == 24 for o in os)
    assert len(set.union(*os)) == 72
assert 71%4 == 167%4 == 3
assert all(p%d for p in (71,167) for d in range(2,isqrt(p)+1))
assert 11857%(71*71) != 0 and 11857%(167*167) != 0

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
m0 = C-2370**2
a,b = m0,pow(2,(m0-1)//4,m0)
assert (b*b+1)%m0 == 0
while b*b > m0:
    a,b = b,a%b
v = (b,isqrt(m0-b*b),2370)

W = [v]
for e in (1,-1):
    n = (1,-1,e)
    k,r = divmod(sum(x*y for x,y in zip(v,n)),3)
    assert r == 0
    W.append(tuple(x-2*k*y for x,y in zip(v,n)))
generic_triple(C,W)
assert C%8 == 1
print("composite negative block:",blocks(2093,(2,8,45)))
print("matched generic controls:",5041,11857)
print("native: three disjoint generic 24-orbits at every p|C; UNKNOWN")
