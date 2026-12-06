from collections import Counter
from fractions import Fraction as F
from math import isqrt, lcm

def beta(p,a,u):
    u %= p**a
    if not u:
        return F(1)
    j = 0
    while u%p == 0:
        u //= p
        j += 1
    return F(p+1,p) if j%2 == 0 else F(0)

checks = 0
for p in (7,11,19):
    for a in (2,4):
        m = p**a
        v = [beta(p,a,u) for u in range(m)]
        for h in (1,p,p*p,p**(a-1),0):
            direct = sum(v[u]*v[(u+h)%m] for u in range(m))/m
            spectral = 1+sum(
                F(p**j*(h%p**j==0)-p**(j-1)*(h%p**(j-1)==0),p**(2*j))
                for j in range(1,a+1))
            divisors = (1-F(1,p*p))*sum(
                F(int(h%p**j==0),p**j) for j in range(a))
            divisors += F(int(h%m==0),m)
            assert direct == spectral == divisors
            checks += 1
print("local checks",checks)

for Y in (20,50,200):
    R = lcm(108,lcm(*range(1,Y+1))**2)
    assert all(R%d == 0 for d in range(1,Y+1))
    print("panel",Y,R.bit_length(),R%2107==0)

X,s,t,a = 442368,32,368,4
lo,hi = X//4,X//2
u = [(n-t)//4 for n in range(X+a,2*X+1,432)]
Z,h,r = len(u),(t-s)//4,u[0]%108
b = bytearray(hi+1)
for x in range(isqrt(hi)+1):
    for y in range(x,isqrt(hi-x*x)+1):
        b[x*x+y*y] = 1

ledger = {}
for p in range(5,u[-1]+1,4):
    if not (X**2<p**3 and p**4<=X**3):
        continue
    if any(p%j==0 for j in range(2,isqrt(p)+1)):
        continue
    k = (u[0]-1)//p+1
    k += (r*pow(p,-1,108)-k)%108
    hits = [p*j+h for j in range(k,u[-1]//p+1,108) if b[j]]
    if hits:
        ledger[p] = hits

for D in (7*11,49*11):
    R = 108*D
    W = [v+h for v in u if lo<v+h<=hi]
    B = Counter(w%R for w in range(lo+1,hi+1) if b[w])
    copies = (hi-lo+R-1)//R
    answers = {}
    for p,hits in ledger.items():
        inside = set(w for w in hits if lo<w<=hi)
        kernel = {w:int(w in inside)-F(len(hits),Z) for w in W}
        buckets = Counter()
        for w,v in kernel.items():
            buckets[w%R] += v
        projected = sum(F(B[j],copies)*v for j,v in buckets.items())
        residual = sum(v*(b[w]-F(B[w%R],copies)) for w,v in kernel.items())
        assert projected+residual == sum(b[w]*v for w,v in kernel.items())
        answers[p] = projected,residual
    p = min(answers)
    print(D,R,copies,len(ledger),p,*answers[p])
