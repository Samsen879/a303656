from collections import Counter
from fractions import Fraction as F
from math import ceil, isqrt

X, cut, b0, eta, Q = 2**15, 8, 3, 12, 216
R = [0]*(2*X+1)
for a in range(isqrt(2*X)+1):
    for b in range(isqrt(2*X-a*a)+1):
        if a or b:
            R[a*a+b*b] += (1+(a>0))*(1+(b>0))
assert all(v%4 == 0 for v in R)
R = [v//4 for v in R]

def powers(base):
    v = 1
    while v <= 2*X:
        yield v
        v *= base

tags = [a+b for a in powers(3) for b in powers(5) if a+b <= 2*X]
assert Counter(tags)[28] == 2
stats = [[0,0,0] for _ in range(Q)]
low = gauss_low = heavy = tail = 0
threshold = cut*b0 + eta

for n in range(X+1,2*X+1):
    vals = [R[n-h] for h in tags if h < n]
    B = sum(v > 0 for v in vals) + tags.count(n)
    G = sum(vals)
    H = sum(v for v in vals if v > cut)
    assert G <= cut*B+H
    assert B > b0 or H > eta or G <= threshold
    low += B <= b0
    gauss_low += G <= threshold
    heavy += H > eta
    tail += H
    z = stats[n%Q]
    z[0] += 1
    z[1] += G
    z[2] += G*G

bound = F(0)
for k,s,s2 in stats:
    v, a = k*s2-s*s, s-k*threshold
    bound += k if a <= 0 else F(k*v,v+a*a)
assert low <= gauss_low+heavy and gauss_low <= bound
print(len(tags), tail, low, gauss_low, heavy, ceil(bound))
