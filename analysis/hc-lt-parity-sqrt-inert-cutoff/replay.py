from collections import defaultdict
from fractions import Fraction as F
from math import isqrt

X, z = 4096, 32
U = 2*X
norms = {a*a+b*b for a in range(isqrt(U)+1)
         for b in range(isqrt(U-a*a)+1)}
P = [p for p in range(3,U+1,4)
     if all(p%d for d in range(2,isqrt(p)+1))]
assert z**3 > U
low, high, correction = [0]*(U+1), [0]*(U+1), [0]*(U+1)

for m in range(1,U+1):
    odd = m
    while odd%2 == 0:
        odd //= 2
    gate = odd%4 == 1
    n, bad_low, bad_high, large = m, False, False, []
    for p in P:
        if p > n:
            break
        v = 0
        while n%p == 0:
            n //= p
            v += 1
        bad_low |= p <= z and v%2 == 1
        bad_high |= p*p <= (X if m%2 == 0 else U) and v%2 == 1
        if p > z and v:
            large.append(p)
    low[m] = int(gate and not bad_low)
    high[m] = int(gate and not bad_high)
    if len(large) == 2:
        p,q = large
        correction[m] = int(m//(p*q) in norms)
    assert high[m] == low[m]-correction[m] == int(m in norms)

assert sum(correction) == 60
assert correction[5554-8] == correction[5078-4] == 1

def energy(v, Q):
    groups = defaultdict(list)
    for n,x in v:
        groups[n%Q].append(x)
    return sum(sum(x*x for x in a)-F(sum(a)**2,len(a))
               for a in groups.values())/len(v)

for r,d0 in ((10,1),(14,0)):
    H = [3**c+5**d for c in range(1,X.bit_length(),2)
         for d in range(d0,X.bit_length(),2)
         if 2*(3**c+5**d) <= X]
    rows = [(n, sum(n-h in norms for h in H),
             sum(correction[n-h] for h in H),
             sum(low[n-h] for h in H))
            for n in range(X+(r-X)%24,U+1,24)]
    for Q in (48,336,1008,100000):
        assert energy([(n,b) for n,b,c,s in rows],Q) == energy(
            [(n,s-c) for n,b,c,s in rows],Q)
    print(r,len(H),*(sum(row[j] for row in rows) for j in (1,2,3)))
