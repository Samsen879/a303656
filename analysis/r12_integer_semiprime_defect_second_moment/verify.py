from itertools import combinations
from math import isqrt

X, Y = 2**18, 128
M = 2*X//9
P = [p for p in range(Y+1, M//(Y+1)+1)
     if p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))]
pairs = {p*q:(p,q) for p,q in combinations(P,2) if p*q <= M}
labels = [3**c+5**d for c in range(4,X.bit_length()+1,2)
                   for d in range(5,X.bit_length()+1,18)
                   if 3**c+5**d < 2*X]
total, overlaps = 0, []
for n in range(11,2*X+1,216):
    if n <= X:
        continue
    hits = [(s,*pairs[(n-s)//9]) for s in labels
            if (n-s)%9 == 0 and (n-s)//9 in pairs]
    total += len(hits)
    overlaps.extend((n,a,b) for a,b in combinations(hits,2))
assert (total,len(overlaps)) == (121,3)
assert all(len(set(a[1:]+b[1:])) == 4 for _,a,b in overlaps)
assert overlaps[0] == (458795,(3206,223,227),(9686,139,359))
print(total, len(overlaps), overlaps[0])
