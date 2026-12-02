from itertools import product
from math import isqrt

X, z = 4096, 32
U = 2*X
norms = {a*a+b*b for a in range(isqrt(U)+1)
         for b in range(isqrt(U-a*a)+1)}
P = [p for p in range(3,U+1,4)
     if all(p%d for d in range(2,isqrt(p)+1))]
C, T = [0]*(U+1), [0]*(U+1)
for m in range(2,U+1,2):
    u = m
    while u%2 == 0:
        u //= 2
    ok = u%4 == 1
    n, big = m, []
    for p in P:
        if p > n:
            break
        v = 0
        while n%p == 0:
            n //= p
            v += 1
        if p <= z and v%2:
            ok = False
        if p > z and v:
            big.append(p)
    T[m] = int(ok)
    if len(big) == 2:
        p,q = big
        C[m] = int(m//(p*q) in norms)
    assert T[m] == int(m in norms)+C[m]

H = [3**c+5**d for c,d in product(range(X.bit_length()),repeat=2)
     if 2*(3**c+5**d) <= X]
for r in (10,14):
    rows = [(sum(C[n-h] for h in H), sum(T[n-h] for h in H))
            for n in range(X+(r-X)%24,U+1,24)]
    print(r,len(H),len(rows),*(sum(e**k for e,t in rows) for k in (1,2,3)),
          sum(t**3 for e,t in rows))
