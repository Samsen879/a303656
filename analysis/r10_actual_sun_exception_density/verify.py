from collections import Counter
from fractions import Fraction as F
from itertools import product

def norm_density(p,e):
    m=p**e
    a=Counter(x*x%m for x in range(m))
    d=[0]*m
    for x,c in a.items():
        for y,b in a.items():
            d[(x+y)%m]+=c*b
    assert sum(d)==m*m
    return [F(v,m) for v in d]

def phase(n):
    return next((c,d) for c,d in product(range(2),range(18))
                if (n-pow(3,c,8)-pow(5,d,8))%8==(1 if n%2 else 2)
                and (((n-pow(5,d,27))%3)!=0 or (n-pow(5,d,27))%27==9))

assert len({pow(5,d,27) for d in range(18)})==18
assert pow(5,18,27)==1
used=set()
for n in range(216):
    c,d=phase(n)
    used.add((c,d))
    for u,v in product(range(12),repeat=2):
        s,t=c+2*u,d+18*v
        # Any late 3 exponent realizes the eventual 3-adic coordinate.
        while s<3:s+=2
        j8=(n-pow(3,s,8)-pow(5,t,8))%8
        j27=(n-pow(3,s,27)-pow(5,t,27))%27
        assert j8==(1 if n%2 else 2) and (j27%3 or j27==9)
for e in range(3,9):
    d=norm_density(2,e)
    assert all(val==2 for n,val in enumerate(d) if n%8 in (1,2))
for e in range(3,6):
    d=norm_density(3,e)
    assert all(val==F(4,3) for n,val in enumerate(d) if n%3 or n%27==9)
for p in (7,11,19):
    for e in (1,2):
        d=norm_density(p,e)
        assert all(val==F(p+1,p) for n,val in enumerate(d) if n%p)
for p in (5,13,17):
    for e in (1,2,3):
        d=norm_density(p,e)
        assert min(d)==F(p-1,p)
        if e>=2:
            assert [sum(d[x+j*p**(e-1)] for j in range(p))/p for x in range(p**(e-1))]==norm_density(p,e-1)
assert F(2)*F(4,3)/36==F(2,27)
print("216 low cells, four norm-kernel families and prime-power pushforward verified", len(used))


from math import isqrt
cc=Counter(sum(
    (n-pow(3,c,8)-pow(5,d,8))%8==2-n%2
    and (((n-pow(5,d,27))%3)!=0 or (n-pow(5,d,27))%27 in (9,18))
    for c,d in product(range(2),range(18))) for n in range(216))
assert cc=={2:72,9:144}
T=10**7
c,r=F(11597226,10**12),F(339970117,10**9)
g=r*F(891,500)*F(513,512)/3
tail=g*F(T,T-1)**2*(F(205,24*isqrt(T))+F(11,10*T))
assert F(10769,9040)*(c+tail)<F(664964,10**9)<F(665,10**6)
print("All 216 conditional phase counts and independent rounded bound passed.")
