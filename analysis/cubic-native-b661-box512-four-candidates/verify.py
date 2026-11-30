from collections import defaultdict
from functools import cache, lru_cache
from math import gcd, isqrt
from time import perf_counter

J, D, H = 78013467072450, 661, 512
E = (16421658242965910275055840472270471049,
     638728478116949861246791167518480580)
p, r = E
assert p*p-D*r*r == 1
K = (isqrt(2*p)+2)//2+1
CAP = 1+(3*J+(3*D).bit_length())//(p.bit_length()-1)
DEPTH, MQ = 30, 5**30

@cache
def fac(n):
    out = []
    p = 2
    while p*p <= n:
        e = 0
        while n%p == 0:
            n //= p
            e += 1
        if e:
            out.append((p,e))
        p += 1
    if n > 1:
        out.append((n,1))
    return out

@cache
def divisors(n):
    out = [1]
    for p,e in fac(n):
        out = [h*p**k for h in out for k in range(e+1)]
    return out

@cache
def roots(p,e):
    if D%p == 0:
        return []
    out = [a for a in range(p) if (a*a-D)%p == 0]
    m = p
    for _ in range(1,2*e):
        if p == 2:
            out = [a+j*m for a in out for j in (0,1)
                   if ((a+j*m)**2-D)%(2*m) == 0]
        else:
            out = [a+m*((D-a*a)//m*pow(2*a,-1,p)%p) for a in out]
        m *= p
    return out

def crt(h):
    m, rr = 1,[0]
    for p,e in fac(h):
        q = p**(2*e)
        inv = pow(m,-1,q)
        rr = [a+m*((b-a)*inv%q) for a in rr for b in roots(p,e)]
        m *= q
        if not rr:
            break
    return rr

def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

def gauss(a,b):
    if dot(a,a) > dot(b,b):
        a,b = b,a
    while True:
        n = dot(a,a)
        k = (2*dot(a,b)+n)//(2*n)
        b = (b[0]-k*a[0],b[1]-k*a[1])
        if dot(b,b) >= n:
            return a,b
        a,b = b,a

grids = boxes = 0
@cache
def primitive(h):
    global grids,boxes
    L,m = K*h,h*h
    B = (2*K+1).bit_length()
    S = 1 << (2*B+10)
    R = isqrt(D*S*S)
    z = h*(S<<B)
    center = (6*z,-3*z)  # Four times the scaled center.
    out = set()
    for r in crt(h):
        grids += 1
        U = 1<<B
        a,b = (U*S*m,U*S*m),(U*(S*r+R),U*(S*r-R))
        for j in range(B):
            boxes += 1
            U,V = 1<<(B-j),1<<(B+j)
            a,b = gauss(a,b)
            aa = dot(a,a)
            assert aa >= z*z
            k0 = det(a,center)//(4*det(a,b))
            for k in (k0,k0+1):
                v = (center[0]-4*k*b[0],center[1]-4*k*b[1])
                l0 = dot(a,v)//(4*aa)
                for l in (l0,l0+1):
                    X = (l*a[0]+k*b[0])//U
                    Y = (l*a[1]+k*b[1])//V
                    assert (X+Y)%(2*S) == (X-Y)%(2*R) == 0
                    x,y = (X+Y)//(2*S),(X-Y)//(2*R)
                    if 0<=x<=L and y>0 and x*x-D*y*y==-m and gcd(x,y)==1:
                        out.update(((x,y),(-x,y)))
            a,b = (a[0]//2,2*a[1]),(b[0]//2,2*b[1])
    return tuple(sorted(out))

def seeds(delta):
    return [(g*x,g*y) for h in divisors(delta) for g in [delta//h]
            for x,y in primitive(h)]

def mul(a,b,q):
    x,y = a
    u,v = b
    return (x*u+D*y*v)%q,(x*v+y*u)%q

binary = [tuple(t%MQ for t in E)]
for _ in range(1,max(CAP,2*MQ).bit_length()):
    binary.append(mul(binary[-1],binary[-1],MQ))

@lru_cache(maxsize=180000)
def pw(n):
    out = (1,0)
    while n:
        k = (n&-n).bit_length()-1
        out = mul(out,binary[k],MQ)
        n &= n-1
    return out

assert tuple(t%5 for t in E) == (4,0)

def lift(rows,values):
    P,q = 2,5
    target = {c%q for c in values}
    state = [(a,n) for a in rows for n in range(P)
             if mul(a,pw(n),q)[0] in target]
    last,prev = 1,state
    for j in range(2,DEPTH+1):
        if not state:
            break
        last,prev = j,state
        q *= 5
        target = {c%q for c in values}
        jump = pw(P)
        state = []
        for a,n in prev:
            value = mul(a,pw(n),q)
            for k in range(5):
                t = n+k*P
                if t <= CAP and value[0] in target:
                    state.append((a,t))
                value = mul(value,jump,q)
        P *= 5
    assert not state
    return last,prev

def good5(A):
    while A%25 == 0:
        A //= 25
    return A%5 in (1,4)

start = perf_counter()
mods = (64,3,7,11,13,17,19)
tests = [(m,pow(5,J,m),{a*a%m for a in range(m)}) for m in mods]
groups = defaultdict(set)
full = parallel = admissible = passed = 0
for x in range(-H,H+1):
    for y in range(-H,H+1):
        A = x*x+y*y
        if isqrt(A)**2 == A:
            continue
        full += 1
        delta,C = abs(6*x-25*y),25*x+6*y
        if not delta:
            parallel += 1
            continue
        if not good5(A):
            continue
        admissible += 1
        if all((A+2*C*q+D*q*q)%m in sq for m,q,sq in tests):
            groups[delta].add(C)
            passed += 1

total = last = 0
edge = []
for delta,values in groups.items():
    rows = seeds(delta)
    total += len(rows)
    j,prev = lift(rows,values)
    last = max(last,j)
    if j == 27:
        edge.append((delta,prev))

assert (full,parallel,admissible,passed) == (1044808,40,373544,3308)
assert (len(groups),sum(map(len,groups.values())),total) == (2519,3307,75072)
assert (primitive.cache_info().misses,grids,boxes,last) == (5080,10471,659673,27)
assert edge == [(2931,[((555298474747610,21598607426149),1690646306849)])]
assert 645 in groups[2931]
a,n = edge[0][1][0]
assert mul(a,pw(n),5**27)[0] == 645+5**26
assert 89+2*(-173)*5+661*25 == 122**2
print("PASS", full, passed, total, boxes, last, perf_counter()-start)
