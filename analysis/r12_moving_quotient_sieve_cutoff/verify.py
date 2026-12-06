from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod

def primes(a,b):
    return [p for p in range(a+1,b+1) if p%4 == 3
            and all(p%j for j in range(2,isqrt(p)+1))]

def selberg(R):
    P = primes(1,R)
    fac = {}
    for d in range(1,R+1):
        ps = tuple(p for p in P if d%p == 0)
        if prod(ps) == d:
            fac[d] = set(ps)
    w = {d:F(1,prod(p-1 for p in ps)) for d,ps in fac.items()}
    V = sum(w.values())
    lam = {d:(-1)**len(ps)*d*w[d]*sum(w[m] for m in fac
           if d*m<=R and not ps.intersection(fac[m]))/V
           for d,ps in fac.items()}

    @lru_cache(None)
    def amp(k):
        return sum(z for d,z in lam.items() if k%d == 0)
    return amp

K,E,D = 64,4096,128
X,R = K*E,K//4
small,edge = selberg(R),selberg(K)
def floor6(z):
    return int(z*10**6)

l2 = sum((small(k)-edge(k))**2 for k in range(K//2+1,4*K+1))
print("L2 at 10^6",floor6(l2))
ds,es = primes(D,2*D),primes(E,2*E)
for h in (3**2-3,7**2-7):
    direct = [F(),F()]
    changed = over = 0
    P = primes(1,K)
    for e in es:
        for k in range((X+h)//e+1,(2*X+h)//e+1):
            n = k*e-h
            hits = sum(n%d == 0 for d in ds)
            a,b = small(k)**2,edge(k)**2
            direct[0] += hits*a
            direct[1] += hits*b
            changed += hits*(a != b)
            over += hits*(prod(p for p in P if k%p == 0)>R)
    crt = [F(),F()]
    for d in ds:
        for e in es:
            assert e>K and d*e>X
            r = d*(-h*pow(d,-1,e)%e)
            n = r+((X-r)//(d*e)+1)*d*e
            if n<=2*X:
                crt[0] += small(n+h)**2
                crt[1] += edge(n+h)**2
    assert crt == direct and changed>0 and over>0
    print(h,changed,over,*map(floor6,direct))
