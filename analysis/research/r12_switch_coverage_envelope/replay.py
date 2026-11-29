from fractions import Fraction as F
from itertools import combinations
from math import isqrt, prod

for r in range(1,201):
    t = F(1,64*r)
    ys = [(1-t)/r + F(r+1-2*i,100*r*r) for i in range(1,r+1)]
    assert sum(ys)==1-t
    assert t<F(1,32*r)<F(1,8*r)<min(ys[-1],ys[0]/4)
    assert sum(ys[:-1])+ys[0]/2<1

X, R, cap = 100000, 4, 200
ps = [p for p in range(2,isqrt(2*X+12)+1)
      if all(p%d for d in range(2,isqrt(p)+1))]
split = [p for p in ps if p<=cap and p%4==1]
sq = {a*a+b*b for a in range(isqrt(2*X+12)+1)
      for b in range(isqrt(2*X+12-a*a)+1)}

def factors(n):
    out = []
    for p in ps:
        if p*p>n:
            break
        while n%p==0:
            out.append(p)
            n//=p
    return (out+([n] if n>1 else []))[::-1]

def gap(a,k):
    return 2*a[-1]>3*k and 16*a[0]>(3*k)**4

for h in (6,12):
    den = [n for n in range(X+1,2*X+1) if n+h in sq]
    direct, switched = {}, {}
    for n in den:
        fs = factors(n+h)
        for r in range(1,min(R,len(fs))+1):
            a = tuple(fs[:r])
            P = prod(a)
            if (P<=X and a[0]<=cap and len(set(a))==r
                    and all(p%4==1 for p in a) and gap(a,(n+h)//P)):
                direct[n] = a
                break
    for r in range(1,R+1):
        for a in combinations(reversed(split),r):
            P = prod(a)
            if P>X:
                continue
            for k in range((X+h)//P+1,(2*X+h)//P+1):
                if k in sq and gap(a,k):
                    switched.setdefault(P*k-h,a)
    assert direct==switched
    cert = [(n,a,(n+h)//prod(a)) for n,a in switched.items()
            if len(a)>1 and prod(a[:-1])**2*a[0]<=X**2]
    print(h,len(den),[sum(len(a)==j for a in direct.values())
                     for j in range(1,R+1)],len(cert),min(cert))

for h,n,a in ((6,1002620,(797,37,17)), (12,1017710,(809,37,17))):
    X = 10**6
    assert all(p%4==1 and all(p%d for d in range(2,isqrt(p)+1)) for p in a)
    assert X<n<=2*X and n+h==2*prod(a)
    assert n%5==0 and 2<5<a[-1] and 5**4<a[0]
    assert prod(a[:-1])**2*a[0]<X**2
    print(h,n,a,5)

