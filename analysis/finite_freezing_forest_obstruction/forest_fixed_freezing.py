from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod

Y, N, CORE = 35801, 32843, 64*27
COMP = ((7,11,19,31,43,71),(23,67),(47,),(59,))
PHASE = (0,0)

def primes(y):
    ok = bytearray(b"\1")*(y+1)
    ok[:2] = bytes(2)
    for p in range(2,isqrt(y)+1):
        if ok[p]:
            ok[p*p:y+1:p] = bytes(1+(y-p*p)//p)
    return [p for p in range(2,y+1) if ok[p]]

PS = primes(Y)

def factors(n):
    out = []
    for p in PS:
        if p*p > n:
            break
        if n%p == 0:
            out.append(p)
            while n%p == 0:
                n //= p
    if n > 1:
        out.append(n)
    return out

def period(a,m):
    seen,x,k = {},1%m,0
    while x not in seen:
        seen[x] = k
        x,k = a*x%m,k+1
    return k-seen[x]

DA,DB = period(3,CORE),period(5,CORE)
assert (DA,DB) == (16,144)

def prime_order(a,p):
    d = p-1
    for ell in factors(d):
        while d%ell == 0 and pow(a,d//ell,p) == 1:
            d //= ell
    return d

def axis(p):
    return prime_order(pow(3,DA,p),p),prime_order(pow(5,DB,p),p)

T = tuple(tuple(lcm(*(axis(p)[i] for p in C)) for i in (0,1)) for C in COMP)
assert T == ((315,35),(11,11),(23,23),(29,29))
fixed = (set(factors(DA*DB)) | {ell for ab in T for t in ab
                               for ell in factors(t)}) - {2}
assert fixed == {3,5,7,11,23,29}

def norms(m):
    sq = [a*a%m for a in range(m)]
    return Counter((a+b)%m for a in sq for b in sq)

f64,f27 = norms(64),norms(27)
assert N%216 == 11 and 2**15 < N <= 2**16
w = 0
for c in range(0,DA,2):
    for d in range(0,DB,18):
        z = N-pow(3,c+DA,CORE)-pow(5,d,CORE)
        w += f64[z%64]*f27[z%27]
assert F(w,CORE*DA*DB) == F(2,27)
print("native target, phase, core weight:",N,PHASE,F(2,27))

def family(ell,Fset):
    return [p for p in PS if p>71 and p not in Fset and p%4==3
            and p%ell==1 and all((p-1)%r for r in Fset)
            and pow(3,(p-1)//ell,p)!=1]

def orbit(base,size,p,offset):
    x = offset
    out = []
    for _ in range(size):
        out.append(x)
        x = x*base%p
    assert x == offset and len(set(out)) == size
    return out

def hits(p,g,h,step=1,shifts=(0,0)):
    a,b = axis(p)
    c,d = PHASE
    A = orbit(pow(3,DA*step,p),a,p,pow(3,c+DA*shifts[0],p))
    B = orbit(pow(5,DB*step,p),b,p,pow(5,d+DB*shifts[1],p))
    where = {y:v for v,y in enumerate(B)}
    hist = [0]*(g*h)
    for u,x in enumerate(A):
        v = where.get((N-x)%p)
        if v is not None:
            hist[(u%g)*h+v%h] += 1
    return hist

def exact_pair(p,q):
    a,b = axis(p)
    c,d = axis(q)
    g,h = gcd(a,c),gcd(b,d)
    x,y = hits(p,g,h),hits(q,g,h)
    r,s = F(sum(x),a*b),F(sum(y),c*d)
    joint = F(sum(i*j for i,j in zip(x,y))*g*h,a*b*c*d)
    return r,s,joint,joint-r*s

expected = {
    13: (36,443,1847,F(729,73216),F(321,246207481),F(3539,41609064289)),
    17: (27,647,1259,F(243,34816),F(180,142826401),F(1466,41276829889)),
}
for freeze in ({3},{3,13}):
    Fset = fixed | freeze
    ell = next(l for l in PS if l>2 and l not in Fset)
    rows = family(ell,Fset)
    density = F(1,2*ell)*prod(F(r-2,r-1) for r in Fset)
    for p in rows:
        a,b = axis(p)
        assert a%ell == 0 and gcd(a*b,prod(Fset)) == 1
        assert all(gcd(a,u)==gcd(b,v)==1 for u,v in T)
    p,q = rows[:2]
    step = 9*prod(freeze-{3})
    for prime in (p,q):
        assert hits(prime,1,1) == hits(prime,1,1,step,(4,7))
    _,_,joint,cov = exact_pair(p,q)
    result = len(rows),p,q,density,joint,cov
    assert result == expected[ell]
    print(ell,*result)
