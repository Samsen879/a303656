from collections import defaultdict
from fractions import Fraction as F
from math import isqrt

X, U = 4096, 8192
norms = {a*a+b*b for a in range(isqrt(U)+1)
         for b in range(isqrt(U-a*a)+1)}
P = [p for p in range(3,U+1,4)
     if p**5 > X**2 and all(p%d for d in range(2,isqrt(p)+1))]
C, A = [0]*(U+1), [0]*(U+1)
for i,p in enumerate(P):
    for q in P[i+1:]:
        if p*q > U:
            break
        for a in range(1,U//(p*q)+1):
            if a in norms:
                C[a*p*q] += 1
                A[a*p*q] += q <= 2*p
assert max(C) <= 1 and all(not C[m] for m in norms)
print(sum(C), sum(A))

H = [3**c+5**d for c in range(X.bit_length())
     for d in range(X.bit_length()) if 2*(3**c+5**d) <= X]
for r in (10,14):
    rows = [(n, sum(A[n-h] for h in H), sum(C[n-h] for h in H),
             sum(n-h in norms for h in H))
            for n in range(X+(r-X)%24,U+1,24)]
    raw = sum(a*b for n,a,c,b in rows)
    result = []
    for Q in (48,336):
        groups = defaultdict(list)
        for row in rows:
            groups[row[0]%Q].append(row)
        bg = sum(F(sum(a for n,a,c,b in g)*sum(b for n,a,c,b in g),len(g))
                 for g in groups.values())
        result.append(str((raw-bg)/len(rows)))
    print(r,len(H),len(rows),sum(a for n,a,c,b in rows),raw,
          sum(c*b for n,a,c,b in rows),*result)
