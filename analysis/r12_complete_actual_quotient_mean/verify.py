from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod

def at(d,n):
    return sum(F((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(n))

pl,pu = F(314159,100000),F(355,113)
assert pl < 16*at(5,6)-4*at(239,3)
assert 16*at(5,7)-4*at(239,2) < pu
def low(t):
    return 1+sum(1/(j*(2*j-1)*t**j) for j in range(2,9))
a = low(F(2))
b = a+F(1,2**8*153)+F(1,1512)
assert 8*a*a > (F(9482,10000)*pu)**2
assert 8*b*b < (F(9490,10000)*pl)**2
t = F(571,250)
assert 4*t*(low(t)+1/(840*t**4))**2 > pu**2
print("analytic enclosures PASS")

def primes(a,b):
    return [p for p in range(a+1,b+1) if p%4 == 3
            and all(p%j for j in range(2,isqrt(p)+1))]

X,D,E,R = 2**16,32,4096,31
P = primes(1,R)
S = {}
for d in range(1,R+1):
    pp = tuple(p for p in P if d%p == 0)
    if prod(pp) == d:
        S[d] = pp
w = {d:F(1,prod(p-1 for p in pp)) for d,pp in S.items()}
mu = {d:(-1)**len(pp) for d,pp in S.items()}
V = [sum(z for d,z in w.items() if d<=u) for u in range(R+1)]
lam = {d:mu[d]*d*w[d]*sum(w[m] for m in S
       if d*m<=R and not set(pp).intersection(S[m]))/V[R]
       for d,pp in S.items()}

@lru_cache(None)
def amplitude(k):
    ds = [d for d in S if k%d == 0]
    via_diff = F()
    for m in range(1,R+1):
        z,c = m,F(1)
        for p in P:
            if k%p == 0:
                while z%p == 0:
                    z //= p
                    c *= -F(1,p-1)
        if z == 1:
            via_diff += c*sum(mu[d]*V[R//(m*d)] for d in ds)
    direct = sum(lam[d] for d in ds)
    assert direct*V[R] == via_diff
    return direct

ds,es = primes(D,2*D),primes(E,2*E)
for h in (3**2-3,7**2-7):
    layers = defaultdict(F)
    for e in es:
        for k in range((X+h)//e+1,(2*X+h)//e+1):
            pp = [p for p in P if k%p == 0]
            j = -1 if any(k%(p*p) == 0 for p in pp) else len(pp)
            layers[j] += amplitude(k)**2*sum((k*e-h)%d == 0 for d in ds)
    crt = 0
    for d in ds:
        for e in es:
            z = d*(-h*pow(d,-1,e)%e)
            n = z+((X-z)//(d*e)+1)*d*e
            if n <= 2*X:
                assert amplitude(n+h) == amplitude((n+h)//e)
                crt += amplitude(n+h)**2
    assert crt == sum(layers.values()) and layers[-1]>0 and layers[2]>0
    print(h,layers[-1],layers[2],crt)

for r in range(2,100):
    ratio = F(2*r-1,2*(r+1))**2 * F(r+1,2) / (F(4*r+1,2)*F(4*r+3,2))
    assert ratio < F(1,10)
print("Dirichlet layer-ratio controls passed")
