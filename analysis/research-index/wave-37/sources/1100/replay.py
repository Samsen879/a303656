from fractions import Fraction as F
from itertools import product
from math import isqrt

X = 2**16
norms = {a*a+b*b for a in range(isqrt(2*X)+1)
         for b in range(isqrt(2*X-a*a)+1)}
H = [(c,d,3**c+5**d) for c,d in product(range(X.bit_length()), repeat=2)
     if 2*(3**c+5**d) <= X]
beta = [sum((a*a+b*b)%16 == t for a,b in product(range(16),repeat=2))//16
        for t in range(16)]

for r, ks, h0 in ((10,(2,10),10), (14,(6,14),14)):
    def mask(h):
        return sum((1 << j) for j,k in enumerate(ks) if beta[(k-h)%16])
    labels, hits, fine = [0]*4, [0]*4, [0]*2
    rows = [(c,d,h,mask(h)) for c,d,h in H]
    for c,d,h,m in rows:
        labels[m] += 1
    for n in range(X+(r-X)%24,2*X+1,24):
        j = ks.index(n%16)
        v = [0,0]
        for c,d,h,m in rows:
            if n-h in norms:
                assert m & (1 << j)
                hits[m] += 1
                if j == 0 and c and d and h%16 == h0:
                    assert (n-h)%32 == 8
                    v[((h-h0)%32)//16] += 1
        assert v[0]*v[1] == 0
        fine = [a+b for a,b in zip(fine,v)]

    energies = []
    for k in ks:
        bins = [0]*7
        for c,d in product(range(12),repeat=2):
            h = (pow(3,c,16)+pow(5,d,16))%16
            if mask(h) == 3:
                t = (pow(3,c,7)+pow(5,d,7))%7
                bins[t] += beta[(k-h)%16]*(1 if (r-pow(5,d,3))%3==0 else 4)
        S = sum(bins)
        energies.append(F(sum((7*a-S)**2 for a in bins),7*(21*12**2)**2))
    print(r, labels, sum(not c or not d for c,d,h in H), hits, fine,
          list(map(str,energies)))
