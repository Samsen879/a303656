from collections import Counter
from math import isqrt

X = 442368
cut = X//8                           # 有限复验用的实际标签高度
C = [(c,3**c) for c in range(3,21,2) if 3**c<=cut]
D = [(d,5**d) for d in range(1,21,2) if 5**d<=cut]
tags = [(c,d,x+y) for c,x in C for d,y in D if x+y<=cut]

for ell in (73,97):
    d,z = 1,81%ell
    while z != 1:
        d += 1
        z = z*81%ell
    direct,interval = Counter(),Counter()
    for c,d0,t in tags:
        if t%432 != 368:
            continue
        for c1,d1,s in tags:
            if s<t and s%16==t%16 and c1!=c and d1!=d0:
                direct[((t-s)//4)%ell] += 2
        for d1,y in D:
            if d1==d0:
                continue
            for c1,x in C:
                if x+y>=t:
                    break
                if c1!=c and (x+y)%16==t%16:
                    interval[((t-x-y)//4)%ell] += 2
    assert direct == interval
    print(ell,d,len(tags),sum(direct.values()),
          sum(a*n for a,n in direct.items()))

p = 5881
assert p%4==1 and X**2<p**3 and p**4<=X**3
assert all(p%d for d in range(2,isqrt(p)+1))
hits = [(k,p*k) for k in range(1,X//(2*p)+1)
        if X//4<p*k and p*k%108==((4-368)//4)%108
        and any(isqrt(k-a*a)**2==k-a*a for a in range(isqrt(k)+1))]
print(hits)
