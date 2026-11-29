from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod

def ps(a,b):
    return [p for p in range(a+1,b+1) if p%4 == 3
            and all(p%j for j in range(2,isqrt(p)+1))]

K,E,D,R = 16,4096,32,8
X = K*E
assert R**4 == K**3
P = ps(1,4*K)
S = {}
for d in range(1,R+1):
    pp = tuple(p for p in P if d%p == 0)
    if prod(pp) == d:
        S[d] = pp
w = {d:F(1,prod(p-1 for p in pp)) for d,pp in S.items()}
V = sum(w.values())
lam = {d:(-1)**len(pp)*d*w[d]*sum(w[m] for m in S
       if d*m<=R and not set(pp).intersection(S[m]))/V for d,pp in S.items()}

@lru_cache(None)
def amp(k):
    a = sum(v for d,v in lam.items() if k%d == 0)
    assert a*V == sum(w[d]*prod(1-p for p in pp if k%p == 0)
                      for d,pp in S.items())
    return a

def kind(k):
    pp = [p for p in P if k%p == 0]
    if any(k%(p*p) == 0 for p in pp):
        return "repeat"
    if prod(pp) <= R:
        return "light"
    if len(pp) == 1:
        assert pp[0]>R and amp(k)==1
        return "one-heavy"
    if len(pp)==2 and max(pp)<=R:
        return "two-cross"
    return "other-heavy"

ds,es = ps(D,2*D),ps(E,2*E)
for h in (3**2-3,7**2-7):
    layer,crt = defaultdict(F),defaultdict(F)
    for e in es:
        for k in range((X+h)//e+1,(2*X+h)//e+1):
            layer[kind(k)] += amp(k)**2*sum((k*e-h)%d == 0 for d in ds)
    for d in ds:
        for e in es:
            x = d*(-h*pow(d,-1,e)%e)
            n = x+((X-x)//(d*e)+1)*d*e
            if n<=2*X:
                k = (n+h)//e
                assert amp(n+h)==amp(k)
                crt[kind(k)] += amp(n+h)**2
    assert dict(crt)=={j:x for j,x in layer.items() if x}
    assert layer["one-heavy"]>0 and layer["two-cross"]>0
    print(h,layer["one-heavy"],layer["two-cross"],sum(layer.values()))
