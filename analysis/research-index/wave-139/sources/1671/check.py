from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm, prod

ps = (7, 19)
bits = list(product((0, 1), repeat=2))

def order(a, p):
    return next(i for i in range(1, p) if pow(a, i, p) == 1)

I = lcm(*(order(9, p) for p in ps))
J = lcm(*(order(25, p) for p in ps))
C = Counter(tuple((pow(9,i,p)+pow(25,j,p)) % p for p in ps)
            for i,j in product(range(I), range(J)))
assert all(all(s) for s in C)
assert len(C) == 63 < 7*19  # 保留联合标签分布

def local(p, t):
    return F(1,p) if t % p == 0 else 1+F(1,p)

def mean(values):
    return sum(values)/len(values)

for z in bits:
    grid = [(0,) if e else range(1,p) for p,e in zip(ps,z)]
    A = prod(1+F(1,p) if e else 1-F(1,p*(p-1))
             for p,e in zip(ps,z))
    values = [sum(w*prod(local(p,x-y) for p,x,y in zip(ps,t,s))
                  for s,w in C.items())/(I*J) for t in product(*grid)]
    assert mean(values) == A
    print(z, A, mean([(v/A-1)**2 for v in values]))

N = 2**18+1
b = bytearray(N+1)
sq = [i*i for i in range(isqrt(N)+1)]
for i,a in enumerate(sq):
    for j in range(i,isqrt(N-a)+1):
        b[a+sq[j]] = 1

def powers(p):
    v = 1
    while v <= N:
        yield v
        v *= p

labels = [a+b for a in powers(9) for b in powers(25) if a+b <= N]
for r in (71,179):
    stats = {z:[0,0] for z in bits}
    lo = N//2
    for n in range(lo+1+(r-lo-1)%216,N+1,216):
        row = stats[tuple(int(n%p == 0) for p in ps)]
        row[0] += 1
        row[1] += sum(max(0,2*N-2*s)-max(0,N-2*s)
                      for s in labels if s<n and b[n-s])
    print(r, tuple(tuple(v) for v in stats.values()))
