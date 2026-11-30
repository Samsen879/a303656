from collections import Counter
from fractions import Fraction as F

P = (7,19,31,11,71)
Q = (43,127,211,631,883)

def eligible(r,c,d):
    k = (1,2,2,0,1,2,0,0)
    return k[(r-3**c-5**d)%8] and (
        (r-5**d)%3 != 0 or (r-5**d)%27 in (9,18))

J = [[(c,d) for c in range(2) for d in range(18) if eligible(r,c,d)]
     for r in range(216)]
assert all(J)
print("coverage",sorted(Counter(map(len,J)).items()),len({tuple(j) for j in J}))
orders = [tuple(next(k for k in range(1,p) if pow(a,k,p)==1)
                for a in (9,5**18)) for p in P]
assert orders == [(3,1),(9,1),(15,1),(5,5),(35,5)]
print("seed mass floor",1-sum(min(F(1,a),F(1,b)) for a,b in orders))

assert len({pow(9,j,64) for j in range(8)}) == 8
C = Counter((a*a+b*b)%64 for a in range(64) for b in range(64))
assert all(C[r]==128 for r in range(64) if r%8 in (1,2,5) or r in (4,8))
checks = 0
for z in range(64*27):
    for c,d in J[z%216]:
        r = (z-3**c-5**d)%8
        for v in range(8):
            if r in (0,4):
                assert sum(
                    (z-pow(3,c+2*u,64)-pow(5,d+18*v,64))%64
                    == (8 if not r else 4) for u in range(8)) == 1
            checks += 1
print("dyadic eligible checks",checks)

seed = 566731091
assert seed%216 == 11 and all(seed%p == 3 for p in P)
def tag(c,d,u,v,p):
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p
def live(c,d):
    return [(u,v) for u in range(315) for v in range(5)
            if all(tag(c,d,u,v,p)!=3 for p in P)]

c,d = max(J[11],key=lambda z:len(live(*z)))
old = live(c,d)
assert (c,d,len(old)) == (0,5,1341)
grid = [(u,v+5*j) for u,v in old for j in range(7)]
R, budget = F(1), F(0)
for p in Q:
    n = len(grid)
    hits = Counter(tag(c,d,u,v,p) for u,v in grid)
    K = [F(n-hits[y],n)*F(p,p-1) for y in range(p)]
    eta = F(p,(p-1)**2)*(F(sum(z*z for z in hits.values()),n*n)-F(1,p))
    assert sum(K)==p and eta==sum((z-1)**2 for z in K)/p
    grid = [(u,v) for u,v in grid if tag(c,d,u,v,p)!=3]
    assert len(grid)==n-hits[3]>0
    budget += eta
    R *= K[3]
    print(p,n,len(grid),eta*10**12//1)
print("budget, R",budget*10**12//1,R*10**12//1)
