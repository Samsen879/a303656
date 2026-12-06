from fractions import Fraction as F
from math import isqrt, prod

S = (11, 19)
def order(a, p):
    return next(j for j in range(1, p) if pow(a,j,p) == 1)

for p in S:
    A = {pow(9,i,p) for i in range(order(9,p))}
    B = {pow(5,d,p) for d in range(order(5,p))}
    assert all((a+b) % p for a in A for b in B)
    print(p, len(A), len(B))

g = prod(S)
q = 216*g
H = prod(F(p+1,p) for p in S)
T = 2**22+1
b = bytearray(T+1)
sq = [a*a for a in range(isqrt(T)+1)]
for i,a in enumerate(sq):
    for j in range(i,isqrt(T-a)+1):
        b[a+sq[j]] = 1
b[0] = 0

def powers(p):
    v = 1
    while v <= T:
        yield v
        v *= p

labels = [a+d for a in powers(3) for d in powers(5) if a+d <= T]
for r in (71,179):
    a = g*(r*pow(g,-1,216) % 216)
    lo = T//2
    n0 = lo+1+(a-lo-1) % q
    targets = range(n0,T+1,q)
    score = sum(max(0,2*T-2*s)-max(0,T-2*s)
                for n in targets for s in labels if s<n and b[n-s])
    print(r, a, len(targets), score)

s = 3**6+5**3
assert s%7 == 0 and s%49 != 0
print(H, q, s, s%49)
