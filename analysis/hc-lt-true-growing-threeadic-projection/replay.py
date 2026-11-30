from collections import defaultdict
from fractions import Fraction as F
from math import isqrt

for M,t,s in ((1,1,4), (7,2,12)):
    Q0 = 16*M*3**t
    assert pow(5,s,Q0) == 1
    for k in range(t,t+4):
        Q = 16*M*3**k
        J = 3**(k-t)
        for c,d in ((0,0),(1,1),(3,2)):
            h = 3**c + 5**d
            orbit = {(3**c + pow(5,d+s*j,Q)) % Q for j in range(J)}
            assert orbit == set(range(h % Q0,Q,Q0))

X = 2**16
norms = {a*a+b*b for a in range(isqrt(2*X)+1)
         for b in range(isqrt(2*X-a*a)+1)}
shifts = [3**c+5**d
          for c in range(X.bit_length()) for d in range(X.bit_length())
          if 2*(3**c+5**d) <= X]

for r,mask in ((10,{0,2,8,10}), (14,{4,6,12,14})):
    H = [h for h in shifts if h % 16 in mask]
    vals = [(n,sum(n-h in norms for h in H))
            for n in range(X+(r-X)%24,2*X+1,24)]
    def energy(Q):
        bins = defaultdict(list)
        for n,v in vals:
            bins[n%Q].append(v)
        return sum(F(sum(a)**2,len(a)) for a in bins.values())/len(vals)
    print(r,len(H),len(vals),*(energy(Q)-energy(48) for Q in (144,432)))
