from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import isqrt, prod

P = (7,11,13,17,19,23,31,43,47,59,67,71)
J = (11,13,67)
T = tuple(p for p in P if p not in J)
tau = F(421,500)

def row(p):
    x = {pow(3,i,p) for i in range(p-1)}
    y = {pow(5,j,p) for j in range(p-1)}
    h = Counter((a+b)%p for a in x for b in y)
    sign = 1 if p%4 == 1 else -1
    return [sign*(F(h[t],len(x)*len(y))-F(1,p)) for t in range(p)]

f = {p: row(p) for p in P}
mom = {p: [sum(x**j for x in f[p])/p for j in (2,3,4)] for p in T}
v = sum(mom[p][0] for p in T)
ell = sum(min(f[p]) for p in T)

def hist(ps):
    h = Counter({F(0):1})
    for p in ps:
        out = Counter()
        for x,a in h.items():
            for y,b in Counter(f[p]).items():
                out[x+y] += a*b
        h = out
    return h

def coeff(x):
    g = 1+x-tau
    if g+ell > 0:
        return F(0),F(0),F(0)
    if g <= 0:
        return F(1),F(0),F(0)
    z = v/g
    c = 1/(g+z)**2
    return c*z*z,-2*c*z,c

core, tail = hist(J), hist(T)
b, q = prod(J), prod(P)
law = sum(h*k for x,h in core.items() for y,k in tail.items()
          if 1+x+y <= tau)
assert F(law,q) == F(25263630439200,130760811228023977)

def upper_root(x):
    n,d = (x*10**12).as_integer_ratio()
    a = isqrt(n//d)
    return F(a+(a*a*d<n),10**6)

mu = cost = F(0)
for x,k in core.items():
    a,b1,c = coeff(x)
    mean = a+c*v
    mu += k*mean
    local = mean
    for p in T:
        v2,v3,v4 = mom[p]
        local += upper_root(p*p*(b1*b1*v2+2*b1*c*v3+c*c*(v4-v2*v2)))
    for p,s in combinations(T,2):
        local += upper_root(4*(p*s)**2*c*c*mom[p][0]*mom[s][0])
    cost += k*local
mu /= b
assert cost < 13653
assert F(13653,1)/(F(3*10**11,216)-1) < F(1,10**5)

X = 2**22
first = X+1+(11-X-1)%216
W = range(first,2*X+1,216)
hits, active, total = [], 0, F(0)
for n in W:
    x = sum(f[p][n%p] for p in J)
    a,b1,c = coeff(x)
    if not (a or b1 or c):
        continue
    active += 1
    y = sum(f[p][n%p] for p in T)
    value = a+b1*y+c*y*y
    if 1+x+y <= tau:
        assert value >= 1
        hits.append(n)
    total += value

emp = total/len(W)
assert (len(W),active,hits) == (19418,40,[5087243,6100283,7315931])
assert [int(z*10**12//1) for z in (mu,emp,emp-mu)] == [
    547999370,503772815,-44226555]
