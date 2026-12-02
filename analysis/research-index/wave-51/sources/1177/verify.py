from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
from itertools import accumulate
from math import prod

P = (7, 19, 31, 11, 71)
block = (43, 127, 211, 631, 883)
p, q = block[:2]
seed = 566731091
r = seed % 216
assert r == 11 and all(seed % l == 3 for l in P)

def label(c, d, u, v, l):
    return (pow(3, c+2*u, l) + pow(5, d+18*v, l)) % l

def live(c, d):
    return [(u,v) for u in range(315) for v in range(5)
            if all(label(c,d,u,v,l) != 3 for l in P)]

eligible = [(c,d) for c in range(2) for d in range(18)
            if (1,2,2,0,1,2,0,0)[(r-3**c-5**d)%8]
            and ((r-5**d)%3 or (r-5**d)%27 in (9,18))]
c,d = max(eligible, key=lambda phase: len(live(*phase)))
old = live(c,d)
assert (len(eligible), c, d, len(old)) == (11,0,5,1341)
n = 7*len(old)
state = Counter(u%63 for u,v in old)
H = Counter()
for l, orders in [(p,(21,7)), (q,(63,7))]:
    assert tuple(next(j for j in range(1,l) if pow(a,j,l)==1)
                 for a in (9,5**18)) == orders
for u,k in state.items():
    for v in range(7):
        H[label(c,d,u,v,p),label(c,d,u,v,q)] += k
literal = Counter((label(c,d,u,v+5*i,p),label(c,d,u,v+5*i,q))
                  for u,v in old for i in range(7))
assert H == literal and len(H) == 429
A = [sum(H[x,y] for y in range(q)) for x in range(p)]
B = [sum(H[x,y] for x in range(p)) for y in range(q)]
assert sum(A) == sum(B) == n

ell = F(5407686363684509,5796623360354400)
peaks = [max(Counter(label(c,d,u,v,l) for u in range(315)
                     for v in range(35)).values()) for l in block]
assert ell == ((1-sum(min(F(1,7),F(k,n)) for k in peaks))
               / prod(F(l-1,l) for l in block))
V = F(6596538701637223364875576721456129,
      77162428309189300957372500000000000000)
b = 1+V/(1-ell)
gamma = F(p*q,n*(p-1)*(q-1))
weight = (1-ell/b)/(ell*b*b)
single = [F(p*(n-a),n*(p-1)) for a in A]
joint = [[gamma*(n-A[x]-B[y]+H[x,y]) for y in range(q)]
         for x in range(p)]
assert all(sum(row) == q*single[x] for x,row in enumerate(joint))
assert (single[3],joint[3][0],joint[3][94]) == (
    F(301,298),F(922909,919926),F(169291,166698))

def quad(z):
    return weight*max(z-b,0)**2

def convex(z):
    return (z-ell)*(z-b)**2/(ell*b*b*z) if z>b else F(0)

cuts = [F(0)]
cuts += [sum(map(f,single))/p for f in (quad,convex)]
cuts += [sum(f(z) for row in joint for z in row)/(p*q)
         for f in (quad,convex)]
ys = sorted(B)
s1 = [0]+list(accumulate(ys))
s2 = [0]+list(accumulate(y*y for y in ys))
cheap = []
for x,a in enumerate(A):
    t = n-a-b/gamma
    j = bisect_left(ys,t)
    h = weight*gamma**2*(j*t*t-2*t*s1[j]+s2[j])/q
    assert h == sum(quad(gamma*max(0,n-a-y)) for y in B)/q
    cheap.append(h)
assert sum(h>quad(z) for h,z in zip(cheap,single)) == 21
cuts.append(sum(max(h,quad(z)) for h,z in zip(cheap,single))/p)

K5 = F(15007470831624601,14371504259765625)/prod(
    1+F(l-(7-j),l*l*(6-j)) for j,l in enumerate(block))
C,D,E = [F(z,10**24) for z in
         (271772074279126736580,759407019371064967,291803558458345998)]
alpha,beta = E/(1-E),(C-D)/(1-E)
m = F(len(old),1575)/F(2268000,3220063)

def score(cut):
    J = K5*(1+V/(ell*b)-cut)/m
    U = 7*m/4
    a = (U-m)/(U*J-1)
    w = (U-m)/(U-a)
    f = lambda z: (alpha*z+beta)/((1+alpha)*z+beta)
    v = 10**20*(w*f(a)+(1-w)*f(U))
    return -(-v.numerator//v.denominator)

out = [(g*10**15//1,score(g)) for g in cuts]
assert out == [
    (0,23274134290731460), (1689550674,23274095035629925),
    (1883402847,23274090531659224), (1948517982,23274089018771053),
    (2208908624,23274082968842353), (1896295354,23274090232114101),
]
for row in out:
    print(*row)
