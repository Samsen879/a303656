from collections import defaultdict
from fractions import Fraction as F
from math import isqrt

X, U = 2**22, 2**23
norm = bytearray(U+1)
for a in range(isqrt(U)+1):
    for b in range(isqrt(U-a*a)+1):
        norm[a*a+b*b] = 1

def prime(p):
    return all(p%d for d in range(2,isqrt(p)+1))

corr = bytearray(U+1)
for a in range(9, 101, 9):
    if a%27 == 0 or not norm[a] or a**25 < X**7 or a**250 > X**71:
        continue
    for p in range(3,isqrt(U//a)+1,4):
        if p**1000 < X**351 or p**200 > X**71 or not prime(p):
            continue
        for q in range(p+4,U//(a*p)+1,4):
            if prime(q):
                assert corr[a*p*q] == 0
                corr[a*p*q] = 1

for r,d0 in ((10,0),(14,1)):
    H = [[3**c+5**d for c in range(4,X.bit_length(),4)
          for d in range(d0+4*j,X.bit_length(),12)
          if 2*(3**c+5**d) <= X] for j in (0,1)]
    rows = []
    for n in range(X+(r-X)%24,U+1,24):
        a = sum(corr[n-h] for h in H[0])
        b = sum(norm[n-h] for h in H[1])
        c = sum(norm[n-h] for h in H[0] if (n-h)%9 == 0 and (n-h)%27)
        assert a*b == c*b == 0
        rows.append((n,a,b,c))

    def cov(Q):
        groups = defaultdict(list)
        for n,a,b,c in rows:
            groups[n%Q].append((a,b))
        return -sum(F(sum(a for a,b in g)*sum(b for a,b in g),len(g))
                    for g in groups.values())/len(rows)

    assert sum(a for n,a,b,c in rows) > 0
    assert cov(48) < 0 and cov(144) == 0
    print(r,list(map(len,H)),*(sum(row[j] for row in rows)
          for j in (1,2,3)),cov(48))
