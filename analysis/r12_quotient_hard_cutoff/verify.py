from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod

def primes(a,b):
    return [p for p in range(a+1,b+1) if p%4 == 3
            and all(p%j for j in range(2,isqrt(p)+1))]

X,E,D = 2**16,2**12,32
K = X//E
ds,es = primes(D,2*D),primes(E,2*E)

def check(R,h):
    P = primes(1,R)
    fac = {}
    for d in range(1,R+1):
        pp = tuple(p for p in P if d%p==0)
        if prod(pp)==d:
            fac[d] = pp
    w = {d:F(1,prod(p-1 for p in pp)) for d,pp in fac.items()}
    mu = {d:(-1)**len(pp) for d,pp in fac.items()}
    V = [sum(z for d,z in w.items() if d<=u) for u in range(R+1)]
    lam = {d:mu[d]*d*w[d]*sum(w[m] for m in fac
           if d*m<=R and not set(pp).intersection(fac[m]))/V[R]
           for d,pp in fac.items()}

    @lru_cache(None)
    def amplitude(k):
        terms = [d for d in fac if k%d==0]
        diff = F()
        for m in range(1,R+1):
            z,c = m,F(1)
            for p in P:
                if k%p==0:
                    while z%p==0:
                        z//=p
                        c*=F(-1,p-1)
            if z==1:
                diff+=c*sum(mu[d]*V[R//(m*d)] for d in terms)
        direct = sum(lam[d] for d in terms)
        assert direct*V[R]==diff
        return direct

    switched=over=repeated=crt=F()
    for e in es:
        for k in range((X+h)//e+1,(2*X+h)//e+1):
            pp = [p for p in P if k%p==0]
            z = amplitude(k)**2*sum((k*e-h)%d==0 for d in ds)
            switched+=z
            if prod(pp)>R:
                over+=z
            if any(k%(p*p)==0 for p in pp):
                repeated+=z
    for d in ds:
        for e in es:
            r = d*(-h*pow(d,-1,e)%e)
            n = r+((X-r)//(d*e)+1)*d*e
            if n<=2*X:
                assert amplitude(n+h)==amplitude((n+h)//e)
                crt+=amplitude(n+h)**2
    assert crt==switched and repeated>0
    assert (over>0) if R==K else (over==0)
    print(R,h,over,repeated,crt)

for R in (K,3*K//2):
    for h in (3**2-3,7**2-7):
        check(R,h)
