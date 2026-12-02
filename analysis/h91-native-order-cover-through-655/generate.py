from itertools import combinations
from math import prod
from stock_values import stock

d,g=map(int,input().split())
assert g==600836544 and len(set(stock))==89 and prod(stock)==d
B=(2**20-4)//1600
assert B==655 and prod(sorted(stock)[:3])>689
A={1:1}
A.update({q:q-1 for q in stock if q<=B})
A.update({p*q:(p-1)*(q-1)
          for p,q in combinations(stock,2) if p*q<=B})
H=[h for h in sorted(A) if not any(r!=h and r%h==0 for r in A)]
assert (len(A),len(H),max(H))==(71,63,643)
print(d,g)
for h in H:
    print(h,A[h])

from fractions import Fraction as F
assert prod(F(q-1,q) for q in stock)>F(1,2)
small = {q:q-1 for q in stock if 655 < q <=1248}
small.update({p*q:(p-1)*(q-1) for p,q in combinations(stock,2) if 655<p*q<=1248})
assert prod(sorted(stock)[:3])>1248
assert min(small)==689 and min(small.values())==624 and min(q for q in stock if q>655)==739
