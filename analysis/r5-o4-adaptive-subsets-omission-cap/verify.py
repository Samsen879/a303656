from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt

X, H, P = 10**8, 215444, (13, 17)
assert (H-1)**3 < X**2 < H**3
primes = [p for p in range(2,isqrt(X+24)+1)
          if all(p%d for d in range(2,isqrt(p)+1))]

@lru_cache(None)
def h(n):
    w = F(1)
    for p in primes:
        if p*p > n:
            break
        j = 0
        while n%p == 0:
            n //= p
            j += 1
        if p%4 == 3 and j%2:
            return F(0)
        if p%4 == 1 and j:
            w *= F(j+1,3) if p==5 else j+1
    if n > 1:
        if n%4 == 3:
            return F(0)
        if n%4 == 1:
            w *= F(2,3) if n==5 else 2
    return w

for alpha,a,b in ((73,97342109,97894853),(181,94755185,94974301)):
    ev = defaultdict(lambda: [F(0)]*4)
    ev[a]
    ev[b]
    for m in range(a+1+(alpha-a-1)%216,b+H+1,216):
        U = h(m)*h(m+24)
        I = [(h(m//p)*h(m+24) if m%p==0 else 0) +
             (h(m)*h((m+24)//p) if (m+24)%p==0 else 0) for p in P]
        if not U:
            assert I == [0,0]
            continue
        row = [U, *(i-F(2,p+1)*U for i,p in zip(I,P)), 1]
        lo,hi = max(a,m-H),min(b,m)
        if lo < hi:
            for j,r in enumerate(row):
                ev[lo][j] += r
                ev[hi][j] -= r
    active, common, failures, best, boolean = [F(0)]*4,{1,2,3},{},[],[]
    for z in sorted(ev):
        if z == b:
            break
        active = [s+d for s,d in zip(active,ev[z])]
        S,c13,c17,B = active
        assert S > 0 and B > 0
        ratios = [c13/S,c17/S,(c13+c17)/S]
        good = {j for j,r in enumerate(ratios,1) if r > F(1,300)}
        assert good
        common &= good
        for j in {1,2,3}-good:
            failures.setdefault(j,z)
        best.append(max(ratios))
        boolean.append(B)
    assert not common
    print(alpha,b-a,len(best),min(best),min(boolean),
          [failures[j] for j in (1,2,3)])
