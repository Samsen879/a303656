from collections import Counter
from fractions import Fraction as F
from math import gcd,isqrt
def disk(Y,d):
    k=isqrt(Y.numerator//Y.denominator)
    return Counter((x*x+y*y)%d for x in range(-k,k+1) for y in range(-k,k+1) if x*x+y*y<=Y)
def r2(n):
    z=0
    for x in range(-isqrt(n),isqrt(n)+1):
        y=n-x*x
        if isqrt(y)**2==y:
            z+=1 if y==0 else 2
    return z
def difference(high,low):
    return [high[a]-low[a] for a in range(8)]
def ring8(z):
    return [z[i]-z[i+4] for i in range(4)]
G = Counter(x*x%8 for x in range(8))
G2 = [sum(G[k]*G[(i-k)%8] for k in range(8)) for i in range(8)]
assert ring8(G2)==[0,0,16,0] # G^2=16i, not |G|^2=16.
q,M=360,12
a,d,b=1,8,1
assert q%d==q%M==0
assert F(a,d)+F(b,M)==F(5,24) and 24<d*M
labels=[3**u+5**v for u in range(4) for v in range(3)]
assert labels.count(28)==2
for X in [F(401,2),F(201)]:
    lo,hi=X//1,(2*X)//1
    assert abs((hi-lo)-X)<=F(1,2)
    for s in labels:
        bins=Counter()
        for n in range(lo+1,hi+1):
            bins[(n-s)%8]+=r2(n-s)
        assert difference(disk(2*X-s,8),disk(X-s,8))==[bins[a] for a in range(8)]
assert r2(401-28)==8 and r2(201-28)==8
assert (3**1+5**2,3**3+5**0)==(28,28)
print("PASS: G(1,8)^2, exact reduced conductor, both physical endpoints and duplicate shift 28.")
