from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod

G = 9796248
P = (7,11,19,31)
m = prod(P)
assert G == 216*m and gcd(G,16) == 8

def order(a,p):
    x,j = a%p,1
    while x != 1:
        x,j = x*a%p,j+1
    return j

assert [(order(3,p),order(5,p)) for p in P] == [
    (6,6),(5,5),(18,9),(30,3)]

# Each label is evaluated with its actual shared exponents.
joint = Counter()
for u in range(90):
    for v in range(90):
        s = pow(3,3+2*u,2*G)+pow(5,1+2*v,2*G)
        z = s%16
        assert z == 8*((u+v)%2)
        joint[s%G,z] += 1
assert all(joint[x,0] == joint[x,8] for x,z in joint)

labels = [(pow(3,3+2*u,m)+pow(5,1+2*v,m))%m
          for u in range(45) for v in range(45)]
N = len(labels)
A = F(0)
coll = {}
nums = [0]*m
for k in range(len(P)+1):
    for S in combinations(P,k):
        d = prod(S)
        T = Counter(s%d for s in labels)
        hit = F(sum(c*c for c in T.values()),N*N)
        coll[S] = hit
        A += F(1,d)*hit*prod(1-F(1,p*p) for p in P if p not in S)

        # Direct coarse-target average from the local numerator expansion.
        cf = prod(-p if p in S else p+1 for p in P)
        for n in range(m):
            nums[n] += cf*T[n%d]

assert F(sum(x*x for x in nums),m*(N*m)**2) == A
assert A == F(314867654725721,312390868741875)
assert A/18 == F(314867654725721,5623035637353750)
assert coll[(11,31)] == F(109,16875)
assert coll[(11,)]*coll[(31,)] == F(377,84375)
print("factor, coefficient",A,A/18)
print("11/31 joint and marginal product",coll[(11,31)],
      coll[(11,)]*coll[(31,)])

def square_witness(t):
    if t < 0:
        return None
    for x in range(isqrt(t)+1):
        y = isqrt(t-x*x)
        if x*x+y*y == t:
            return x,y
    return None

X,b = 2*G,3028
s,t = 3**3+5,3**5+5**5
ns = list(range(b+G*((X-b)//G+1),2*X+1,G))
assert ns == [19595524,29391772]
assert all(n%216 == 4 for n in ns)
assert (s%16,t%16) == (0,8)
witness = [square_witness((n-r)//4) for n,r in zip(ns,(s,t))]
assert witness == [(77,2212),(250,2699)]
live = [[int(square_witness(n-r) is not None) for n in ns]
        for r in (s,t)]
assert live == [[1,0],[0,1]]
res = [[x-F(sum(row),len(row)) for x in row] for row in live]
cov = sum(a*b for a,b in zip(*res))/len(ns)
assert cov == -F(1,4)
print("true fiber, scaled witnesses, coarse covariance",ns,witness,cov)
