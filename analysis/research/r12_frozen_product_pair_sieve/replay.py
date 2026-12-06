from fractions import Fraction as F
from itertools import combinations
from math import isqrt

def bad(P,h,p,k):
    return any(v%p==0 and v%(p*p)!=0 for v in (k,P*k-h))

P = 149*173
for h,expected in ((4,4),(6,3),(18,2)):
    omega = {p:sum(bad(P,h,p,k) for k in range(p*p)) for p in (3,7)}
    assert omega == {3:expected,7:12}
    g = {p:F(omega[p],p*p) for p in omega}
    w = {p:g[p]/(1-g[p]) for p in g}
    V = 1+sum(w.values())
    S = sum((1+sum(w[p]*(1-int(bad(P,h,p,k))/g[p]) for p in g))**2
            for k in range(441))
    assert S/(441*V**2) == 1/V
    print(h,omega[3],omega[7],1/V)

X = 100000
def xp(a):
    lo,hi = 0,X+1
    while lo+1<hi:
        m = (lo+hi)//2
        if m**a.denominator <= X**a.numerator:
            lo = m
        else:
            hi = m
    return lo

a,b = xp(F(137,320)),xp(F(153,320))
S0,S1 = xp(F(7,8)),xp(F(15,16))
ps = [p for p in range(a+1,b+1) if p%4==1
      and all(p%d for d in range(2,isqrt(p)+1))]
sq = {i*i+j*j for i in range(isqrt(2*X+18)+1)
      for j in range(isqrt(2*X+18-i*i)+1)}

for h in (6,18):
    rows = {(p*q*k-h,p*q,k) for p,q in combinations(ps,2)
            if S0<p*q<=S1
            for k in range((X+h)//(p*q)+1,(2*X+h)//(p*q)+1)
            if k in sq}
    assert len(rows)==len({n for n,P,k in rows})
    assert all(n+h in sq for n,P,k in rows)
    survivors = {(n,P,k) for n,P,k in rows
                 if not any(bad(P,h,p,k) for p in (3,7))}
    pairs = {(n,P,k) for n,P,k in rows if n in sq}
    assert pairs <= survivors
    print(h,len(rows),len(survivors),len(pairs),min(pairs,default=None))


for P in (1,2,5*29,169*37,2*149*173):
    for p in (3,7,11,19,23):
        for h,t in ((1,2*(p-1)),(-p,p),(2*p*p,p-1),(-p**3,p-1)):
            assert sum(bad(P,h,p,k) for k in range(p*p))==t
print('All 100 literal collision classes for five frozen products PASS.')
