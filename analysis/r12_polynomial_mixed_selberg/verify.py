from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm

X, D, E = 2**15, 2**5, 2**12
prime = bytearray(b"\1")*(4*X+1)
prime[0] = prime[1] = 0
for p in range(2,isqrt(4*X)+1):
    if prime[p]:
        prime[p*p::p] = b"\0"*((4*X-p*p)//p+1)

def ps(a,b):
    return [p for p in range(a+1,b+1) if p%4 == 3 and prime[p]]

def check(h,Q,r,es,old):
    roots = {p:{0,-h%p} for p in old}
    g = {p:F(len(roots[p]),p) for p in old}
    V = 1+sum(z/(1-z) for z in g.values())
    lam = {1:F(1), **{p:-1/((1-g[p])*V) for p in old}}
    coeff = {}
    for u,v in product(lam,repeat=2):
        q = lcm(u,v)
        coeff[q] = coeff.get(q,F())+lam[u]*lam[v]
    ds = ps(D,2*D)
    switched = 0
    for e in es:
        for k in range((X+h)//e+1,(2*X+h)//e+1):
            n = k*e-h
            if n%Q == r:
                w = (1+sum(lam[p] for p in old if n%p in roots[p]))**2
                switched += w*sum(n%d == 0 for d in ds)

    crt = 0
    for d,e in product(ds,es):
        m = d*e
        x = d*((-h)*pow(d,-1,e)%e)
        if Q > 1:
            x += m*((r-x)*pow(m,-1,Q)%Q)
        m *= Q
        for q,c in coeff.items():
            used = [p for p in old if q%p == 0]
            for a in product(*(roots[p] for p in used)):
                y,mod = x,m
                for p,t in zip(used,a):
                    y += mod*((t-y)*pow(mod,-1,p)%p)
                    mod *= p
                hit = (2*X-y)//mod-(X-y)//mod
                assert h%d or hit == 0
                crt += c*hit
    assert crt == switched
    main = F(X,Q)/V*sum(F(1,d) for d in ds)*sum(F(1,e) for e in es)
    return str(crt),str(1/V),int(10**6*main)

for A,B,lo,hi in [(3,5,(1,0),(2,0)), (7,13,(1,0),(2,0)),
                  (3,5,(6,1),(9,6)), (7,13,(3,3),(5,4))]:
    label = lambda cd: A**cd[0]+B**cd[1]
    h = label(hi)-label(lo)
    print("bulk",h,check(h,12,6,ps(E,2*E),(7,11)))
    if h in (6,42):
        print("end",h,check(h,1,0,ps(X+h,2*X+h),(7,)))

from math import log, pi
al, au, bl, bu, gam=F(41,200),F(21,100),F(4,5),F(81,100),F(9,100)
assert al+bl>1 and gam<al and au+2*gam<bl/2 and bu+2*gam<1
nu=log(42/41)*log(81/80)/4
base=pi/(4*gam)
new=base*(1-nu/4)
assert pi/2<new<base
print('constants',nu,base,new)
for h,Q,r in ((1,5,3),(2*X,15,12)):
    print('uniform extra control',h,Q,r,check(h,Q,r,ps(E,2*E),(7,11)))
