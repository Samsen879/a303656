from collections import Counter
from fractions import Fraction as F
from functools import reduce
from math import gcd, isqrt, lcm

g = 1512
b8 = (1,2,2,0,1,2,0,0)

def beta_num(x):
    # 21 times beta_1512.
    y = x%27
    if y == 0:
        r = 1
    elif y%3:
        r = 4
    elif y%9:
        r = 0
    else:
        r = 4
    return b8[x%8]*r*(1 if x%7 == 0 else 8)

cs = [pow(3,c+6,g) for c in range(6)]
ds = [pow(5,d,g) for d in range(18)]
core = [sum(beta_num(x-c-d) for c in cs for d in ds) for x in range(g)]
assert (min(core),max(core),len(set(core))) == (1134,3204,26)
gs = Counter(reduce(gcd,core[r::216]) for r in range(216))
assert gs == {3:36,6:72,12:36,21:36,24:36}

def orbit(a,p):
    if a%p == 0:
        return [0]
    x,out = 1,[]
    while not out or x != 1:
        out.append(x)
        x = x*a%p
    return out

def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))

# Counts in each pair of exact shared exponent classes.
def kernels(p):
    a,b = orbit(3,p),orbit(5,p)
    u,v = gcd(6,len(a)),gcd(18,len(b))
    tab = [[0]*p for _ in range(u*v)]
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            tab[i%u*v+j%v][(x+y)%p] += 1
    m = (len(a)//u)*(len(b)//v)
    assert all(sum(row) == m for row in tab)
    return tab,u,v,m

def weighted(x,p,data):
    tab,u,v,m = data
    coeff = [0]*(u*v)
    for i,c in enumerate(cs):
        for j,d in enumerate(ds):
            coeff[i%u*v+j%v] += beta_num(x-c-d)
    vals = [sum(k*z for k,z in zip(coeff,col)) for col in zip(*tab)]
    assert len(vals) == p and sum(vals) == core[x]*m
    return vals

def raw_defect(p):
    a,b = orbit(3,p),orbit(5,p)
    hits = Counter((x+y)%p for x in a for y in b)
    m = len(a)*len(b)
    assert m%p
    return F(p*sum(z*z for z in hits.values())-m*m,p*p*m*m)

for p,want in ((3,F(1,18)),(11,F(18,15125)),
               (19,F(5,526338)),(43,F(1,136988712))):
    assert raw_defect(p) == want

candidates = [p for p in range(11,max(core)+1,4)
              if prime(p) and any(n%p==0 for n in core)]
assert candidates == [11,19,23,31,71,83,103,199,283,311]
for p in candidates:
    data = kernels(p)
    m = data[3]
    for x,a in enumerate(core):
        if a%p == 0:
            assert any(p*v != a*m for v in weighted(x,p,data))
print("exhausted numerator-divisor primes",candidates)

expect = {
    11:(F(56027,43659000),F(33191,40020750)),
    19:(F(165727,1044517761),F(22310,116057529)),
    43:(F(8903,1387010709),F(163708,22654508247)),
}
for p in (11,19,43):
    data = kernels(p)
    m,L = data[3],2268*data[3]
    pieces = []
    for x,a in enumerate(core):
        vals = weighted(x,p,data)
        pieces.append(sum((p*z-a*m)**2 for z in vals))
    full = F(sum(pieces),g*p**3*L**2)
    r11 = F(sum(pieces[11::216]),(g//216)*p**3*L**2)
    assert (full,r11) == expect[p] and full >= raw_defect(p) > 0
    print("prime, whole window, slice 11",p,full,r11)

# Independent replay over literal joint periods.
for p,x in ((19,0),(43,11)):
    data = kernels(p)
    P = lcm(6,len(orbit(3,p)))
    Q = lcm(18,len(orbit(5,p)))
    direct = [0]*p
    for c in range(P,2*P):
        for d in range(Q):
            y = (pow(3,c,p)+pow(5,d,p))%p
            direct[y] += beta_num(x-pow(3,c,g)-pow(5,d,g))
    assert direct == weighted(x,p,data)
    if p == 19:
        ratio = F(core[x],2268)*(1+F(1,p))-F(direct[0],2268*data[3])
        assert ratio == F(12721,10773)
        assert ratio != F(core[x],2268)*F(341,342)

p = 13
data = kernels(p)
vals = weighted(0,p,data)
assert len(set(vals)) == 5
# The split-prime factor is 1 for every residual.
assert F(sum(vals),2268*data[3]) == F(core[0],2268)
print("split control: distinct weighted counts, increment",len(set(vals)),0)
