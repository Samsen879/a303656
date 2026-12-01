from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm, prod

def orbit(a, q):
    x, vals, seen = 1 % q, [], {}
    while x not in seen:
        seen[x] = len(vals)
        vals.append(x)
        x = a*x % q
    return vals[seen[x]:]

S = B = 0
primes = (2,3,7,11,19,31,71)
for es in product(range(4), range(4), *([range(2)]*5)):
    factors = [p**e for p,e in zip(primes,es)]
    k3,k5 = [lcm(*(len(orbit(a,f)) for f in factors)) for a in (3,5)]
    e = es[1]
    w = isqrt((k3+4*e+4*e*e)*k5)+1
    S += (1,0,2,2)[es[0]]*w
    B += (es[0] == 0)*w
assert (S,B) == (67252,13206)
Z, C0 = 2**94, F(2,3)*2**98
N0 = F(27,50)*C0**2
phi = F(193,100)*F(25,36)*94*(F(25,3)/C0+F(1475,216)/C0**2)
bound = (F(3,4)*S*Z*2**24+B*Z)/N0
assert bound**2 < phi/10**10

def convolution(a,b,q):
    out = Counter()
    for x,u in a.items():
        for y,v in b.items():
            out[(x+y)%q] += u*v
    return +out if False else out  # Keep signed coefficients.

def top_layer(q,p,X):
    period, prefix, delta = [], [], []
    for a in (3,5):
        L,v = 1,a
        while 4*v <= X:
            L,v = L+1,v*a
        cyc = orbit(a,q)
        h = {x:F(1,len(cyc)) for x in cyc}
        j = {x:F(n,L) for x,n in Counter(pow(a,i,q) for i in range(L)).items()}
        period.append(h)
        prefix.append(j)
        delta.append({x:j.get(x,0)-h.get(x,0) for x in h.keys()|j.keys()})
    sq = Counter(x*x%q for x in range(q))
    nu = convolution(sq,sq,q)
    nu = {x:F(v,q) for x,v in nu.items()}
    low = q//p
    def layer(pair):
        v = convolution(convolution(*pair,q),nu,q)
        means = [sum(v[j] for j in range(i,q,low))/p for i in range(low)]
        return [v[i]-means[i%low] for i in range(q)]
    h,j,d = map(layer,(period,prefix,delta))
    return h,[x-y for x,y in zip(j,h)],d

h,e,d = top_layer(7*13**2,13,10**6)
assert not any(h) and e == d and min(e) == -F(4,273)
h,e,d = top_layer(43*7**2,7,10**6)
assert min(h) == -F(1,294) and e != d
