from fractions import Fraction as F
from math import isqrt

z = F(13,35)                     # log(24/11) / 2 = artanh(z)
u = F(77,200)
assert z + z**3/3 > u
assert F(223,1000)**2 < F(1,20)
assert F(32,1000)**2 > F(1,1000)
assert 2*F(11,100)*F(191,1000)*(u-u*u/2) > F(13,1000)

def split(a, b):
    return {p for p in range(a+1,b+1) if p%4==1
            and all(p%d for d in range(2,isqrt(p)+1))}

X, P0, P1 = 200000, 120000, 197000
ls = split(59,131)
es = {e for e in split(P0//131,P1//60) if e>131}
ds = (13,17)
sq = {a*a+b*b for a in range(isqrt(2*X+12)+1)
      for b in range(isqrt(2*X+12-a*a)+1)}

for h in (6,12):
    den = [n for n in range(X+1,2*X+1) if n+h in sq]
    direct = set()
    for n in den:
        for l in ls:
            if (n+h)%l:
                continue
            q = (n+h)//l
            for k in range(1,(n+h)//P0+1):
                e = q//k
                if q%k==0 and e in es and P0<l*e<=P1:
                    direct.add((n,l,e))

    switched = {(l*e*k-h,l,e) for l in ls for e in es
                if P0<l*e<=P1
                for k in range((X+h)//(l*e)+1,(2*X+h)//(l*e)+1)
                if k in sq}
    assert direct == switched
    assert len(switched) == len({n for n,l,e in switched})

    hist, duplicates = [0,0,0], []
    for n,l,e in switched:
        k = (n+h)//(l*e)
        assert max(l**3,e**3,k**3) < X**2
        j = sum(n%d==0 for d in ds)
        hist[j] += 1
        if j == 2:
            duplicates.append((n,l,e,k))
    print(h,len(den),tuple(hist),sum(hist[1:]),min(duplicates))

