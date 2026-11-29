from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod

Y, N, CORE = 35801, 32843, 64*27
EXCLUDE = (5, 7, 11, 23, 29)
COMP = ((7,11,19,31,43,71), (23,67), (47,), (59,))
SCALE = 10**15


def primes(y):
    ok = bytearray(b"\1")*(y+1)
    ok[:2] = bytes(2)
    for p in range(2,isqrt(y)+1):
        if ok[p]:
            ok[p*p:y+1:p] = bytes(1+(y-p*p)//p)
    return [p for p in range(2,y+1) if ok[p]]


PS = primes(Y)


def period(a,m):
    seen,x,k = {},1%m,0
    while x not in seen:
        seen[x] = k
        x,k = a*x%m,k+1
    return k-seen[x]


def prime_order(a,p):
    d = k = p-1
    for l in PS:
        if l*l>k:
            break
        if k%l:
            continue
        while k%l==0:
            k//=l
        while d%l==0 and pow(a,d//l,p)==1:
            d//=l
    if k>1:
        while d%k==0 and pow(a,d//k,p)==1:
            d//=k
    return d


def axis(p):
    return prime_order(pow(3,16,p),p),prime_order(pow(5,144,p),p)


assert (period(3,CORE),period(5,CORE)) == (16,144)
prefix = tuple(p for p in PS if 7<=p<=71 and p%4==3)
assert list(prefix) == sorted(sum(COMP,()))
periods = [tuple(lcm(*(axis(p)[i] for p in C)) for i in (0,1))
           for C in COMP]
assert periods == [(315,35),(11,11),(23,23),(29,29)]
M = 12*prod(EXCLUDE)
phi = 4*prod(l-1 for l in EXCLUDE)
nclass = prod(l-2 for l in EXCLUDE)
delta = F(2*nclass,3*phi)
assert delta == F(243,2816)

broad = [p for p in PS if p>71 and p%12==7
         and pow(3,(p-1)//3,p)!=1]
eligible = [p for p in broad if all((p-1)%l for l in EXCLUDE)]
assert len(broad)==630 and len(eligible)==320
assert all(axis(p)[0]%3==0 for p in broad)
print("M, phi, residue count, eligible density:",M,phi,nclass,delta)
print("cutoff, broad and eligible rows:",Y,len(broad),len(eligible))


def orbit(base,size,p):
    values = []
    x = 1
    for _ in range(size):
        values.append(x)
        x = x*base%p
    assert x==1 and len(set(values))==size
    return values


def norms(m):
    squares = [a*a%m for a in range(m)]
    return Counter((a+b)%m for a in squares for b in squares)


assert N%216==11 and 2**15<N<=2**16
f64,f27 = norms(64),norms(27)
total = 0
for i in range(0,16,2):
    for j in range(0,144,18):
        t = N-pow(3,i+16,CORE)-pow(5,j,CORE)
        total += f64[t%64]*f27[t%27]
assert F(total,CORE*16*144)==F(2,27)
print("native target, phase, core weight:",N,(0,0),F(2,27))

C = COMP[0]
A = {p:orbit(pow(3,16,p),axis(p)[0],p) for p in C}
B = {p:orbit(pow(5,144,p),axis(p)[1],p) for p in C}
bins = [0]*9
for u in range(315):
    for v in range(35):
        w = prod(p+1-p*((A[p][u%len(A[p])]+B[p][v%len(B[p])])%p==N%p)
                 for p in C)
        bins[u%9] += w


def interval(x):
    return (x*SCALE).__floor__(),(x*SCALE).__ceil__()


sum_e = F(0)
grids = Counter()
for p in eligible:
    a,b = axis(p)
    g,h = gcd(a,315),gcd(b,35)
    assert g in (3,9) and h==1
    assert all(gcd(a,u)==gcd(b,v)==1 for u,v in periods[1:])
    grids[g,h] += 1
    weights = [sum(bins[j::g]) for j in range(g)]
    A = orbit(pow(3,16,p),a,p)
    B = set(orbit(pow(5,144,p),b,p))
    den = sum(weights)*(a//g)*b
    hit = sum(weights[u%g] for u,x in enumerate(A) if (N-x)%p in B)
    sum_e += F(p*hit,(p+1)*den)
    if p==eligible[0]:
        hist = Counter()
        for u,x in enumerate(A):
            for y in B:
                hist[(x+y)%p] += weights[u%g]
        assert hist[N%p]==hit and sum(hist.values())==den
        assert F(p,p+1)*F(sum(hist.values()),p*den)==F(1,p+1)
        print("p, residual orders, native hit rate, mean e:",
              p,(a,b),F(hit,den),F(1,p+1))

print("shared grid counts:",sorted(grids.items()))
print("broad harmonic budget x1e15:",interval(sum(F(1,p+1) for p in broad)))
print("eligible harmonic budget x1e15:",interval(sum(F(1,p+1) for p in eligible)))
print("native sum e x1e15:",interval(sum_e))

d = F(999,1000)
assert 1-2*d+d*d == F(1,10**6) and 2*d<2
