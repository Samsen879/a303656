from fractions import Fraction as F
from itertools import combinations,product
from math import isqrt,prod

primes=(7,11,19,23,31,43)
D,J=95,37
s,t=3**1000+5**224,3**2008+5**296
g={p:F(len({s%p,t%p}),p) for p in primes}
w={p:g[p]/(1-g[p]) for p in primes}
ds=[(prod(d),d) for k in range(len(primes)+1) for d in combinations(primes,k)]
def G(U,avoid=()):
    return sum(prod(w[p] for p in d) for n,d in ds if n<=U and all(p not in avoid for p in d))
def sieve(U,hit):
    return sum(prod((-1 if p in hit else w[p]) for p in d) for n,d in ds if n<=U)/G(U)
norm=0
hits={p:F(0) for p in primes}
doubles={p:F(0) for p in combinations(primes,2)}
for phase in product((0,1),repeat=len(primes)):
    hit={p for p,s in zip(primes,phase) if s}
    prob=prod(g[p] if p in hit else 1-g[p] for p in primes)
    L=sieve(D,hit)
    S=sieve(J,hit)
    norm+=prob*(L-S)**2
    for p in hit:
        hits[p]+=prob*S*S
    for p,q in combinations(sorted(hit),2):
        doubles[p,q]+=prob*L*L
assert norm==1/G(J)-1/G(D)
for p,v in hits.items():
    assert v==g[p]*(G(J,(p,))-G(J//p,(p,)))/G(J)**2
for (p,q),v in doubles.items():
    assert v==g[p]*g[q]*(G(D//q,(p,q))-G(D//(p*q),(p,q))
          +G(D,(p,q))-G(D//p,(p,q)))/G(D)**2
print('nested, all single-hit and all shared double-hit identities validated')

def square(n): return n>=0 and isqrt(n)**2==n
assert all(not square(229*y*y+4*s*233) for y in range(-8,9) for s in (-1,1))
assert 5259**2-229*256**2==233**3
assert 8*8+13*13==233
def gdiv(z,w):
    a,b=z
    c,d=w
    n=c*c+d*d
    u,v=a*c+b*d,b*c-a*d
    assert not u%n and not v%n
    return u//n,v//n

g=(68,13)
z1=gdiv((5259,512),g)
w1=gdiv((233,256),g)
assert (z1,w1)==((76,-7),(4,3))
assert gdiv(z1,(w1[0],-w1[1]))==(13,8)
assert 33%9==6 and (29*13**2-70**2)==1
print('strict signed norm-one-exponent exclusion, odd exponent 3 witness, even power countercontrol')
