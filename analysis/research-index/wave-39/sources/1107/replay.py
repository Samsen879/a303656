from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

X, Q, D, W = 1024, 48, 7, 100
norms = {a*a+b*b for a in range(isqrt(2*X)+1)
         for b in range(isqrt(2*X-a*a)+1)}
H = [3**c+5**d for c,d in product(range(X.bit_length()), repeat=2)
     if 2*(3**c+5**d) <= X]
divs = [[] for _ in range(2*X+1)]
for d in range(1,2*X+1):
    m, sign = d, 1
    for p in range(2,d+1):
        if m % p == 0:
            if p % 4 != 3:
                sign = 0
                break
            while m % p == 0:
                m //= p
                sign = -sign
        if m == 1:
            break
    if sign:
        for u in range(d,2*X+1,d):
            divs[u].append((d,sign))

for r, mask in ((10,{0,2,8,10}), (14,{4,6,12,14})):
    shifts = [h for h in H if h%16 in mask]
    fibers = defaultdict(list)
    for n in range(X+(r-X)%24,2*X+1,24):
        fibers[n%Q].append(n)
    ans = [F(0),F(0),F(0)]
    size = sum(map(len,fibers.values()))
    for I in fibers.values():
        M = len(I)
        data = {}
        for n,h in product(I,shifts):
            a = divs[n-h]
            assert sum(s for d,s in a) == int(n-h in norms)
            data[n,h] = [(d,s,d//gcd(d,Q)) for d,s in a if Q%d]
        for h,k in product(shifts,repeat=2):
            if h == k:
                continue
            for n,z in product(I,repeat=2):
                w = F(M*int(n == z)-1,M*size)
                ans[0] += w*int(n-h in norms and z-k in norms)
                for d,s,u in data[n,h]:
                    for e,t,v in data[z,k]:
                        if gcd(d,e) >= D:
                            ans[1] += w*s*t
                        if gcd(u,v) == 1 and u*v <= W:
                            ans[2] += w*s*t
    print(r,len(shifts),size,*map(str,ans))
