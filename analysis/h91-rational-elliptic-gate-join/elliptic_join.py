from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm

P = (1,6)

def add(P,Q,p=None):
    if P is None:
        return Q
    if Q is None:
        return P
    x,y = P
    u,v = Q
    if x == u and (y+v if p is None else (y+v)%p) == 0:
        return None
    a,b = (3*x*x-30*x+50,2*y) if x == u else (v-y,u-x)
    s = F(a,b) if p is None else a*pow(b,-1,p)%p
    h = s*s+15-x-u
    j = s*(x-h)-y
    return (h,j) if p is None else (h%p,j%p)

def mul(n):
    Q,R = None,P
    while n:
        if n&1:
            Q = add(Q,R)
        n //= 2
        if n:
            R = add(R,R)
    return Q

def D(x):
    return 5*(x*x-20*x+50)

def mod(a,m):
    a = F(a)
    return a.numerator*pow(a.denominator,-1,m)%m

def zmod(n,m):
    x,y = (mod(c,m) for c in mul(n))
    return 2*y*pow(D(x),-1,m)%m

def H(e,z):
    return 1000*z**4+360*z*z+e

def hits(p,e,h):
    Q, out = None,[]
    for n in range(1,h+1):
        Q = add(Q,P,p)
        assert (Q is None) == (n == h)
        if Q is None:
            continue
        x,y = Q
        if D(x)%p:
            z = 2*y*pow(D(x),-1,p)%p
            if H(e,z)%p == 0:
                out.append(n)
    return out

def crt(a,m,b,n):
    g = gcd(m,n)
    if (b-a)%g:
        return None
    k = ((b-a)//g)*pow(m//g,-1,n//g) % (n//g)
    return (a+m*k)%lcm(m,n),lcm(m,n)

# p, e, exact order h, even representative r, a, b, all mod-p hits
rows = [
    (631,73,158,8,414,169,[8,71,87,150]),
    (227,37,114,36,61,104,[21,36,78,93]),
    (431,61,54,6,283,148,[6,21,33,48]),
    (359,65,30,8,175,231,[7,8,22,23]),
]

assert P[1]**2 == P[0]*(P[0]-5)*(P[0]-10)
assert mul(2) == (F(2401,144),F(-62279,1728))
assert tuple(mod(c,49) for c in mul(2)) == (0,0)
assert zmod(1,7) == 5 and H(0,5)%7 == 3
assert all(D(x)%7 for x in (0,5,10))
for p,e,h,r,a,b,all_hits in rows:
    assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
    assert e%p and all(D(x)%p for x in (0,5,10))
    assert hits(p,e,h) == all_hits
    assert [n for n in all_hits if n%2 == 0] == [r,h-r]
    m = p*p
    assert H(e,zmod(r,m))%m == p*a
    assert H(e,zmod(r+h,m))%m == p*((a+b)%p)
    failed = (r-h*a*pow(b,-1,p)) % (h*p)
    print(p, all_hits, (a,b), (failed, (-failed)%(h*p)))

assert all((1+c*198**2)%631 for c in (125,250))
assert H(61,zmod(60,431**3))%(431**3) == 96*431**2

def digit(n,row):
    p,e,h,r,a,b,all_hits = row
    for s in (1,-1):
        if (s*n-r)%h == 0:
            return (a+b*((s*n-r)//h))%p
    return None

bases = set()
for signs in product((1,-1),repeat=3):
    a,m = 0,1
    for sign,(_,_,h,r,_,_,_) in zip(signs,rows[:3]):
        a,m = crt(a,m,sign*r,h)
    assert m == 81054
    bases.add(a)
assert sorted(bases) == [10752,19758,27168,36174,44880,53886,61296,70302]
assert [digit(10752,row) for row in rows] == [548,76,427,None]
assert [digit(8,row) for row in rows] == [414,None,None,175]
assert [digit(23111142,row) for row in rows] == [495,117,0,None]
for row in rows[1:3]:
    assert all(n%3 == 0 for n in row[-1])
assert all(n%3 for n in rows[3][-1])
assert all(gcd(row[0],81054)==1 for row in rows[:3])
assert lcm(*(p*h for p,_,h,*_ in rows[:3])) == 5003880604938
assert len(bases)*630*226*430 == 489787200

# Independently verify the named prime pairs on the frozen progression.
R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def power(n,m):
    def times(a,b):
        y,w = a
        u,v = b
        return (y*u+250*w*v)%m,(y*v+w*u)%m
    a,b = (1,0),(39480499,2496966)
    while n:
        if n&1:
            a = times(a,b)
        b = times(b,b)
        n //= 2
    return a

assert power(R,49) == power(M,49) == (1,0)
for p,e,k in [(227,37,103),(431,61,326),(359,65,235)]:
    m = p*p
    assert power(M,m) == (1,0)
    y,w = power(R,m)
    assert H(e,2*y*w%m)%m == p*k

print("joined seed digits: 548 76 427")
print("incompatible branch control: n=8, 631 and 359 pass")
print("joined classes: 489787200 modulo 5003880604938")
