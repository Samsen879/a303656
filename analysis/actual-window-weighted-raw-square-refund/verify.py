from collections import Counter
from fractions import Fraction as F
from math import prod

X, r, n = 10**6, 1512, 179
L = [sum(4*a**j <= X for j in range(30)) for a in (3, 5)]
assert L == [12, 8]
labels = [3**i + 5**j for i in range(L[0]) for j in range(L[1])]
parts = (8, 27, 7)
counts = [Counter((x*x+y*y) % m for x in range(m) for y in range(m))
          for m in parts]
weights = [F(prod(c[(n-h) % m] for m,c in zip(parts,counts)), r*len(labels))
           for h in labels]
xs, ys, zs = [], [], []
for u in range(11):
    for v in range(13):
        x = [F(1,11)-int((u-h) % 11 == 0) for h in labels]
        y = [int((v-h) % 13 == 0)-F(1,13) for h in labels]
        xs.append(sum(w*a for w,a in zip(weights,x)))
        ys.append(sum(w*a for w,a in zip(weights,y)))
        zs.append(sum(w*a*b for w,a,b in zip(weights,x,y)))
assert [sum(t*t for t in z)/143 for z in (xs,ys,zs)] == [
    F(305,213444), F(218,51597), F(245,1656369)]
assert all(sum(a*b for a,b in zip(x,y)) == 0
           for x,y in ((xs,ys),(xs,zs),(ys,zs)))
