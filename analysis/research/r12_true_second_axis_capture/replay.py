from fractions import Fraction as F
from math import isqrt

N, S, eta = 2000, 10**12, F(1,1000)

def series(x):
    z = (x-1)/(x+1)
    a = sum(2*z**(2*j+1)/(2*j+1) for j in range(12))
    return a, a+2*z**25/(25*(1-z*z))

a2, b2 = series(F(2))

def logs(x):
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    a,b = series(x)
    return a+k*a2, b+k*b2

def g(u):
    return u-u*u/2 if u <= 1 else u/(1+u)

lo = hi = 0
for i in range(892):
    a,b = F(i,N), F(i+1,N)
    assert 5*b*b < 1-4*eta
    u = logs((1-b*b)/(4*(b*b+eta)))[0]/2
    lo += (S*g(u)/(N*(1-a*a))).__floor__()
for i in range(1155):
    a,b = F(i,N), F(i+1,N)
    x = (1-a*a)/(2*a*a) if a else None
    u = F(1) if x is None else F(0) if x<=1 else min(F(1),logs(x)[1]/2)
    hi -= (-S*u/(N*(1-b*b))).__floor__()
assert 3*F(1155,N)**2 > 1
assert 5*lo > S and 1000*hi < 431*S
print(lo, hi)

X,E0,E1 = 200000,65000,110000
Ds = (13,17)
Es = {p for p in range(E0+1,E1+1) if p%4==1
      and all(p%d for d in range(2,isqrt(p)+1))}
sq = {a*a+b*b for a in range(isqrt(2*X+12)+1)
      for b in range(isqrt(2*X+12-a*a)+1)}
for h in (6,12):
    den = [n for n in range(X+1,2*X+1) if n+h in sq]
    direct = {(n,(n+h)//k) for n in den
              for k in range(1,(n+h)//E0+1)
              if (n+h)%k==0 and (n+h)//k in Es}
    switched = {(e*k-h,e) for e in Es
                for k in range((X+h)//e+1,(2*X+h)//e+1) if k in sq}
    assert direct == switched
    assert len(switched) == len({n for n,e in switched})
    hist = [0,0,0]
    for n,e in switched:
        hist[sum(n%d==0 for d in Ds)] += 1
    t1,t2 = hist[1]+2*hist[2],hist[2]
    assert t1-t2 == sum(hist[1:])
    print(h,len(den),tuple(hist),t1,t2,t1-t2)

