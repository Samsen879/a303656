from collections import Counter
from fractions import Fraction as F
from math import isqrt

X,Q,D = F(1801,3),24,8

def powers(b):
    v = 1
    while (4*v)**100 <= X**99:
        yield v
        v *= b

def orbit(b):
    v, row = 1, []
    while v not in row:
        row.append(v)
        v = v*b % Q
    return row[row.index(v):]

S = [a+b for a in powers(3) for b in powers(5)]
assert len(S) == 20 and S.count(28) == 2
A,B = orbit(3),orbit(5)
nu = Counter((i*i+j*j)%Q for i in range(Q) for j in range(Q))
H = [F(sum(nu[(n-a-b)%Q] for a in A for b in B),Q*len(A)*len(B))
     for n in range(Q)]
J = [F(sum(nu[(n-s)%Q] for s in S),Q*len(S)) for n in range(Q)]

lo,hi = int(X)+1,int(2*X)
assert (lo,hi,hi-lo+1) == (601,1200,600)
z = isqrt(hi)
r2 = Counter(i*i+j*j for i in range(-z,z+1) for j in range(-z,z+1))
positive,lower,upper,haar = [],F(),F(),F()
for r in range(D):
    I = [n for n in range(lo,hi+1) if n%D == r]
    assert len(I) == 75
    avg = F(sum(r2[n-s] for n in I for s in S),len(I)*len(S))
    hx = sum(H[n%Q] for n in I)/len(I)
    x = 1-min(H[r::D])
    d0,d1 = avg/F(355,113)-hx,avg/F(333,106)-hx
    dh = (sum(J[r::D])-sum(H[r::D]))/(Q//D)
    assert x >= 0
    if d0 > x:
        positive.append(r)
    else:
        assert d1 < x
    lower += max(F(),d0-x)**2/D
    upper += max(F(),d1-x)**2/D
    haar += max(F(),dh-x)**2/D
assert positive == [3,7] and haar == F(1,3600)
assert F(27203,10**8) < lower < upper < F(27255,10**8)
from itertools import product
for x,v,w in product(range(-8,9),repeat=3):
    g,u,uu=max(0,x),max(x,v),max(x,w)
    refund=(g-v)**2-(u-v)**2
    assert (max(0,v)**2 if x<=0 else 0) <= refund <= v*v
    assert 0 <= (uu-v)**2-(u-v)**2 <= (w-v)**2
print('PASS exact integer-window and projection controls')
