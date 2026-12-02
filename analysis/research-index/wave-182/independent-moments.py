"""Direct physical scan, in centered coordinates and exact rationals."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

X = 5**2880
s,t = 3**1000 + 5**224, 3**2000 + 5**296
M,D = 1512,1900
marks = tuple(product((11,19),(31,43)))
primes = [p for p in range(7,D+1,4) if gcd(p,M)==1
          and all(p%j for j in range(2,isqrt(p)+1))]
roots = {p: len({s%p,t%p}) for p in primes}
terms=[(1,(),F(1))]
for p in primes:
    w=F(roots[p],p-roots[p])
    terms.extend((d*p,factors+(p,),weight*w)
                 for d,factors,weight in terms[:] if d*p<=D)
G=sum(w for _,_,w in terms)
bands={(p,q):[(d,fs) for d,fs,_ in terms if D//(p*q)<d<=D//q and d%(p*q)
              and d%p and d%q] for p,q in marks}
left=3*X//5+5
expected={287%(216):(341,27113633,34842647,24999623,54607133),
          1043%(216):(344,23210656,31988059,21025314,46375756)}
for r in (287,1043):
    mixed=full=diagonal=base_mass=0
    hits=0
    first=left+1+(r-left-1)%M
    for n in range(first,first+50000*M,M):
        active=[(p,q) for p,q in marks if (n-s)%p==0 and (n-s)%(p*p)
                and (n-t)%q==0 and (n-t)%(q*q)]
        if not active:
            continue
        hits+=1
        u=n-s
        v=n-t
        Z={p: -1 if not u%p or not v%p else F(roots[p],p-roots[p])
           for p in primes}
        def val(fs):
            out=1
            for p in fs:
                out*=Z[p]
            return out
        L=sum(val(fs) for _,fs,_ in terms)/G
        tests=[-sum(val(fs) for _,fs in bands[key])/G for key in active]
        H=sum(tests)
        mixed+=L*H
        full+=H*H
        diagonal+=sum(v*v for v in tests)
        base_mass+=L*L
    assert full>diagonal and 0<mixed*mixed<=full*base_mass
    row=(hits,*(int(y*1000000) for y in (mixed,full,diagonal,base_mass)))
    assert row==expected[r%216]
    print(r%216,*row)
