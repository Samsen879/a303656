from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt

X, Q = 2**16, 48
P = [p for p in range(7, X, 4)
     if p**5 > X**3 and p**3 <= X**2
     and all(p % d for d in range(2, isqrt(p)+1))]
mark = [0]*(2*X+1)
for p in P:
    for m in range(p, 2*X+1, p):
        assert mark[m] == 0
        mark[m] = p

windows = ((9,11),(13,15))
def read(n,h,w):
    m = n-h
    lo,hi = windows[w]
    return mark[m] if lo*X <= 8*m < hi*X else 0

print(len(P), min(P), max(P))
for r,d0 in ((10,1),(14,0)):
    H = [3**c+5**d for c in range(1,X.bit_length(),2)
         for d in range(d0,X.bit_length(),2)
         if (3**c+5**d)**20 <= X**9]
    fibers = defaultdict(list)
    for n in range(X+(r-X)%24,2*X+1,24):
        fibers[n%Q].append(n)
    size = sum(map(len,fibers.values()))
    out = []
    for i,j in ((0,1),(1,1)):
        raw, val = 0, F(0)
        for I in fibers.values():
            for h,k in product(H,repeat=2):
                if h == k:
                    continue
                x = [read(n,h,i) for n in I]
                y = [read(n,k,j) for n in I]
                A, B = Counter(p for p in x if p), Counter(q for q in y if q)
                hit = sum(p != 0 and q != 0 and p != q for p,q in zip(x,y))
                bg = sum(A.values())*sum(B.values())-sum(
                    count*B[p] for p,count in A.items())
                raw += hit
                val += hit-F(bg,len(I))
        out.append((raw,str(val/size)))
    assert out[0][0] == 0 and F(out[0][1]) < 0 < F(out[1][1])
    print(r,H,size,out)
