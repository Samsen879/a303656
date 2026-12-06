from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from itertools import accumulate, product
from math import prod

P = (7,19,31,11,71)
Q = (43,127,211,631,883)
phases = list(product(range(2),range(18)))
rows = [tuple(j for j in range(5) if m>>j&1) for m in range(32)]

def order(a,p):
    return next(j for j in range(1,p) if pow(a,j,p)==1)

assert [(order(9,p),order(5**18,p)) for p in Q] == [
    (21,7),(63,7),(105,35),(315,35),(63,7)]

def label(c,d,u,v,p):
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p

def profile(c,d):
    cols = []
    for p in Q:
        a = [pow(3,c+2*u,p) for u in range(315)]
        b = [pow(5,d+18*v,p) for v in range(35)]
        cols.append([(x+y)%p for x in a for y in b])
    tab = list(zip(*cols))
    return [tuple(sorted(Counter(tuple(x[i] for i in D)
                                 for x in tab).values())) for D in rows]

def curve(a):
    S = (0,*accumulate(reversed(a)))
    T = (0,*accumulate(x*x for x in reversed(a)))
    level = mass = sq = 0
    live = len(a)
    points = [(0,0,0,live)]
    for x,n in sorted(Counter(a).items()):
        mass += live*(x-level)
        sq += live*(x*x-level*level)
        live -= n
        points.append((mass,sq,x,live))
        level = x
    return S,T,points,[x[0] for x in points]

def interval(t,C):
    S,T,points,breaks = C
    j = bisect_right(S,t)-1
    hi = T[j]+(t-S[j])**2
    mass,sq,z,live = points[bisect_right(breaks,t)-1]
    if not live:
        return sq,hi
    a,b = divmod(t-mass,live)
    lo = sq+live*((z+a)**2-z*z)+b*(2*(z+a)+1)
    return lo,hi

delta = [prod(F(p-1,p) for p in Q[:j]) for j in range(6)]
eta = [prod(F(p,(p-1)**2) for p in Q[:j]) for j in range(6)]
weights = [[(d,prod(Q[i]-2 for i in range(j) if not d>>i&1))
            for d in range(1<<j)] for j in range(6)]

def bounds(peaks,cs,k):
    t = 7*k
    L,U = zip(*(interval(t,c) for c in cs))
    V = eta[5]*F(sum(w*U[d] for d,w in weights[5]),t*t)-1
    used = F(0)
    box = []
    for j,p in enumerate(Q):
        b = min(F(1,7),F(peaks[j],t))
        q = min(F(1,7-j),b/(1-used))
        rho = (p*q-1)/(p-1)
        ell = (1-used)/delta[j]
        a = 3-(3-rho)*ell
        c = F(eta[j])/(t*t*(p-1)**2)
        lo = max(F(0),c*sum(w*(p*L[d|1<<j]-U[d]) for d,w in weights[j]))
        hi = c*sum(w*(p*U[d|1<<j]-L[d]) for d,w in weights[j])
        assert lo<=hi
        box.append((a,lo,hi))
        used += b
    ell,u = (1-used)/delta[5],1/delta[5]
    c = ell+u-1
    left = V-sum(lo for _,lo,_ in box)
    assert left>=0
    total = sum((a+c)*lo for a,lo,_ in box)
    for a,lo,hi in sorted(box,reverse=True):
        add = min(left,hi-lo)
        total += (a+c)*add
        left -= add
    return 1+V/ell,1+total/(ell*u)

def up(x):
    return (10**15*x.numerator+x.denominator-1)//x.denominator

best = None
checked = 0
for phi in phases:
    H = profile(*phi)
    peaks,cs = [H[1<<j][-1] for j in range(5)],[curve(a) for a in H]
    for k in range(1095,1576):
        old,new = bounds(peaks,cs,k)
        assert new<old
        checked += 1
        row = ((old-new)/(old-1),phi,k)
        best = row if best is None else min(best,row)
    if phi==(0,5):
        print("baseline capacity bounds at 1e15:",
              *map(up,bounds(peaks,cs,1341)))

v,phi,k = best
floor = 10**6*v.numerator//v.denominator
assert (checked,floor,phi,k)==(17316,4952,(0,10),1575)
print("summaries, saving floor /1e6, argmin:",checked,floor,(phi,k))

n = 566731091
assert n%216==11 and all(n%p==3 for p in P)
eligible = [(c,d) for c,d in phases
            if (1,2,2,0,1,2,0,0)[(n-3**c-5**d)%8]
            and ((n-5**d)%3 or (n-5**d)%27 in (9,18))]
seed = {x:[(u,v) for u,v in product(range(315),range(5))
           if all(label(*x,u,v,p)!=3 for p in P)] for x in eligible}
phi = min(eligible,key=lambda x:(-len(seed[x]),x))
assert (phi,len(seed[phi]))==((0,5),1341)
T = [tuple(label(*phi,u,v+5*j,p) for p in Q[:2])
     for u,v in seed[phi] for j in range(7)]
t = len(T)
X,Y = (Counter(z[i] for z in T) for i in (0,1))
XY = Counter(T)
r1 = [F(t-X[x],t)/delta[1] for x in range(43)]
r2 = [F(t-X[x]-Y[y]+XY[x,y],t)/delta[2]
      for x,y in product(range(43),range(127))]
v1 = sum((z-1)**2 for z in r1)/43
v2 = sum((z-1)**2 for z in r2)/(43*127)-v1
true = sum((z-1)**3 for z in r2)/(43*127)
H = profile(*phi)
b1,b2 = [min(F(1,7),F(H[1<<j][-1],t)) for j in (0,1)]
ell1 = (1-b1)/delta[1]
a1 = (43*b1-1)/42
a2 = (127*min(F(1,6),b2/(1-b1))-1)/126
lower = -a1*v1+v1*v1/a1-(3-(3-a2)*ell1)*v2+v2*v2/a2
assert lower<=true
def down(x):
    return 10**15*x.numerator//x.denominator
print("two-row third moment lower, exact, floor at 1e15:",
      down(lower),down(true))
