from fractions import Fraction as F
from functools import lru_cache
from math import isqrt

P, H, D = (13, 17), 215444, 4096
trial = [p for p in range(2, 10001)
         if all(p%d for d in range(2, isqrt(p)+1))]

@lru_cache(None)
def fac(n):
    out = {}
    for p in trial:
        if p*p > n:
            break
        while n%p == 0:
            out[p] = out.get(p, 0)+1
            n //= p
    if n > 1:
        out[n] = 1
    return out

def h(n):
    w = F(1)
    for p,a in fac(n).items():
        if p%4 == 3 and a%2:
            return F(0)
        if p%4 == 1:
            w *= a+1
            if p == 5:
                w *= F(1,3)
    return w

for alpha,Z in ((73,97406569),(181,94989637)):
    S, C = F(0), [F(0)]*2
    delta, positive = [F(0)]*2, [F(0)]*2
    first = Z+1+(alpha-Z-1)%216
    for m in range(first,Z+H+D+1,216):
        u,w = h(m),h(m+24)
        weight = u*w
        if m <= Z+H:
            S += weight
        for j,p in enumerate(P):
            a,b = fac(m).get(p,0),fac(m+24).get(p,0)
            assert not (a and b)
            direct = (h(m//p)*w if a else 0) + (u*h((m+24)//p) if b else 0)
            assert direct == weight*(F(a,a+1)+F(b,b+1))
            center = F(2,p+1)*weight
            if m <= Z+H:
                C[j] += direct-center
            else:
                delta[j] += direct-center
                positive[j] += direct+center
                assert abs(delta[j]) <= positive[j]
    print(alpha,S,tuple(C))
assert -1+2*F(1,8)+3*F(1,8) == F(-3,8)
