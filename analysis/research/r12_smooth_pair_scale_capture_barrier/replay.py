from fractions import Fraction as F
from itertools import combinations
from math import ceil, isqrt

delta = F(1,10)
for r in range(2,201):
    v = F(1,r)-F(3,16*r*r)
    a,b = v-delta/(2*r),v+delta/(2*r)
    step = (b-a)/ceil(64*delta*r)
    assert F(3,4*r)<=a<b<(1+delta)/r
    assert r*step<=F(1,64*r)
    assert F(1,32*r)+r*step<F(1,16*r)
    assert r*v-F(1,16*r)==1-F(1,4*r)
    assert r*v+F(1,16*r)==1-F(1,8*r)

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
s0,s1 = xp(F(7,8)),xp(F(15,16))
ps = [p for p in range(2,isqrt(2*X+12)+1)
      if all(p%d for d in range(2,isqrt(p)+1))]
band = [p for p in ps if a<p<=b and p%4==1]
sq = {i*i+j*j for i in range(isqrt(2*X+12)+1)
      for j in range(isqrt(2*X+12-i*i)+1)}

def factors(n):
    out = []
    for p in ps:
        if p*p>n:
            break
        while n%p==0:
            out.append(p)
            n//=p
    return out+([n] if n>1 else [])

for h in (6,12):
    den = [n for n in range(X+1,2*X+1) if n+h in sq]
    direct = set()
    for n in den:
        fs = factors(n+h)
        if len(fs)<2:
            continue
        p,q = fs[-2:]
        if p<q and p in band and q in band and s0<p*q<=s1:
            assert (n+h)//(p*q)<p
            direct.add((n,p,q))
    switched = {(p*q*k-h,p,q) for p,q in combinations(band,2)
                if s0<p*q<=s1
                for k in range((X+h)//(p*q)+1,(2*X+h)//(p*q)+1)
                if k in sq}
    assert switched==direct and len(switched)==len({n for n,p,q in switched})
    assert all(q**20<X**11 for n,p,q in switched)
    n,p,q = min(switched)
    print(h,len(den),len(switched),(n,p,q,(n+h)//(p*q)))

