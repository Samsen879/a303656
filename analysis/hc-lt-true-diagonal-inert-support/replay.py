from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod

X = 4096
b = {u*u+v*v for u in range(isqrt(2*X)+1)
     for v in range(isqrt(2*X-u*u)+1)}
H = [3**c+5**d for c,d in product(range(X.bit_length()), repeat=2)
     if 2*(3**c+5**d) <= X]
B = sum(n in b for n in range(X,2*X+1))
beta16 = (1,2,2,0,2,2,0,0,1,2,2,0,0,2,0,0)

for primes in ((3,), (3,7), (3,7,11)):
    D = prod(primes)
    Q = 16*D
    A = [0]*Q
    for n in range(X,2*X+1):
        A[n%Q] += n in b
    err = max(abs(Q*A[a]*D - B*beta16[a%16]*
                  prod(1 if a%p == 0 else p+1 for p in primes))
              for a in range(Q))
    ans = []
    for r,mask in ((10,{0,2,8,10}), (14,{4,6,12,14})):
        shifts = [h for h in H if h%16 in mask]
        groups = defaultdict(list)
        for n in range(X+(r-X)%24,2*X+1,24):
            groups[n%Q].append(sum(n-h in b for h in shifts))
        count = sum(map(len,groups.values()))
        raw = sum(sum(v*v for v in g)-F(sum(g)**2,len(g))
                  for g in groups.values())/count
        centered = sum((v-F(sum(g),len(g)))**2
                       for g in groups.values() for v in g)/count
        assert raw == centered
        ans.append(str(raw))
    print(Q, F(err,B*D), *ans)
print(B)
