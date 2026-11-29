from fractions import Fraction as F
from math import isqrt

assert F(5,12) > F(2,5)             # log(17/7)/2 = artanh(5/12)
assert F(1732,10000)**2 < F(3,100)
assert F(317,10000)**2 > F(1,1000)
assert F(27,4)*F(3,100)*F(11,200)*F(283,2000)*F(8,25) > F(1,2000)

X = 100000

def xp(a,b):
    lo,hi,target = 0,X+1,X**a
    while lo+1 < hi:
        m = (lo+hi)//2
        if m**b <= target:
            lo = m
        else:
            hi = m
    return lo

A = (xp(24,100),xp(27,100))
B = (xp(29,100),xp(345,1000))
L,U = xp(97,100),xp(999,1000)
bound = max(isqrt(2*X+12),U//((A[0]+1)*(B[0]+1)))
ps = [p for p in range(2,bound+1)
      if all(p%d for d in range(2,isqrt(p)+1))]
split = {p for p in ps if p%4 == 1}
sq = {a*a+b*b for a in range(isqrt(2*X+12)+1)
      for b in range(isqrt(2*X+12-a*a)+1)}

def factors(x):
    out = []
    for p in ps:
        if p*p > x:
            break
        while x%p == 0:
            out.append(p)
            x //= p
    return out + ([x] if x>1 else [])

for h in (6,12):
    den = [n for n in range(X+1,2*X+1) if n+h in sq]
    direct = set()
    for n in den:
        fs = factors(n+h)
        if len(fs)<3:
            continue
        a,b,e = fs[-3:]
        if (a%4==b%4==e%4==1 and a<b<e
            and A[0]<a<=A[1] and B[0]<b<=B[1] and L<a*b*e<=U):
            assert all(p<a for p in fs[:-3])
            direct.add((n,a,b,e))

    switched = {(a*b*e*k-h,a,b,e)
                for a in split if A[0]<a<=A[1]
                for b in split if B[0]<b<=B[1]
                for e in split if e>b and L<a*b*e<=U
                for k in range((X+h)//(a*b*e)+1,
                               (2*X+h)//(a*b*e)+1)
                if k in sq}
    assert direct==switched and len(direct)==len({v[0] for v in direct})

    hits = []
    for n,a,b,e in switched:
        assert e**3 < X**2 and (b*e)**2*e < X**2
        ds = [d for d in (5,13) if n%d==0 and X<a*b*e*d and d*d<e]
        if ds:
            hits.append((n,a,b,e,min(ds)))
    print(h,len(den),len(switched),len(hits),min(hits))

