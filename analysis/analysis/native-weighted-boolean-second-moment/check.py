from collections import Counter
from fractions import Fraction as F
from math import isqrt

for A,B in ((3,5),(7,13)):
    P = Counter()
    first = F(0)
    for c in range(4,40,2):
        for d in range(18):
            assert all((r-pow(A,c,8)-pow(B,d,8))%8 in (1,5)
                       for r in (71,179))
            u = (71-pow(A,c,27)-pow(B,d,27))%27
            if u%3 or u in (9,18):
                f = F(4,3)
            elif u==0:
                f = F(1,3)
            else:
                continue
            first += f
            P[(pow(A,c,7)+pow(B,d,7))%7] += 1
    z = sum(P.values())
    print(A,B,first/324,F(z,648),F(sum(v*v for v in P.values()),z*z))

N = [0,2,3,2,2,2,3,3,3,2,3]
assert sum((F(1,11)-F(v,25))**2 for v in N)/11 == F(18,15125)

Y = 65537
def powers(a):
    t = 1
    while t<=Y:
        yield t
        t *= a

norm = {a*a+b*b for a in range(isqrt(Y)+1)
        for b in range(a,isqrt(Y)+1) if a*a+b*b<=Y}
for A,B in ((3,5),(7,13)):
    tags = Counter(a+b for a in powers(A) for b in powers(B) if a+b<=Y)
    for r in ((71,179,29) if A==3 else (71,179)):
        total = equal = identical = 0
        for n in range(r+216*((Y-2*r)//432+1),Y+1,216):
            z = 0
            for s,k in tags.items():
                if n-s in norm:
                    w = min(Y,2*(Y-s))
                    z += k*w
                    equal += (k*w)**2
                    identical += k*w*w
            total += z*z
        assert total >= equal >= identical
        print(A,B,r,total,equal,identical)
