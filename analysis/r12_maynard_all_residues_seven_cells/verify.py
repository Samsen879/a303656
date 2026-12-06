from math import isqrt

X, W = 2**18, 3*7*11*19
labels = [3**c+5**5 for c in (4,6,8,10)]
M = 2*X//9
norms = {u*u+v*v for u in range(isqrt(M)+1)
                 for v in range(u,isqrt(M-u*u)+1)}
out = []
for a in range(7):
    kept = [s for s in labels if s%7 != a]
    r = next(11+216*t for t in range(7) if (11+216*t)%7 == a)
    A = r+1512*((max(kept)+3024-r)//1512+1)
    b = [(A-s)//9 for s in kept]
    assert all(B%24 == 5 and B%7 for B in b)
    good = sum(all((168*j+B)%p for B in b for p in (3,7,11,19))
               for j in range(W))
    n = next(n for n in range(r,2*X+1,1512)
             if n>X and all((n-s)//9 in norms for s in kept))
    assert all((n-s)%216 == 45 for s in kept)
    out.append((a,len(kept),good,n))
print(out)

