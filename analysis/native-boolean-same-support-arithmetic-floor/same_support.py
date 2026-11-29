from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod

G = 9796248
P = (7,11,19,31)
m = prod(P)
assert G == 216*m and gcd(G,16) == 8

def odd_powers(a,j,q,k):
    return [pow(a,j+2*u,q) for u in range(k)]

cs = odd_powers(3,3,m,45)
ds = odd_powers(5,1,m,45)
labels = [(x+y)%m for x in cs for y in ds]
A = F(0)
for k in range(5):
    for S in combinations(P,k):
        div = prod(S)
        hist = Counter(s%div for s in labels)
        hit = F(sum(z*z for z in hist.values()),len(labels)**2)
        A += F(1,div)*hit*prod(1-F(1,p*p) for p in P if p not in S)
assert A == F(314867654725721,312390868741875)

p = 23
a,b = odd_powers(3,3,p,11),odd_powers(5,1,p,11)
assert len(set(a)) == len(set(b)) == 11
assert pow(9,11,p) == pow(25,11,p) == 1 and gcd(45,11) == 1
hist = Counter((x+y)%p for x in a for y in b)
assert [hist[r] for r in range(p)] == [11]+[5]*22
F23 = [1+F(1,p)-F(hist[r],121) for r in range(p)]
assert F23 == [F(241,253)]+[F(2789,2783)]*22
delta = sum((x-1)**2 for x in F23)/p
assert delta == F(72,704099)

def local_num(q,n):
    return q+1-q*int(n%q==0)

# Replay the literal common period at an actual target residue.
n = 4
def weight(s):
    return prod(local_num(q,n-s) for q in P)
FG = F(sum(weight(s) for s in labels),len(labels)*m)
cs2 = odd_powers(3,3,m*p,495)
ds2 = odd_powers(5,1,m*p,495)
full = F(sum(weight(x+y)*local_num(p,n-x-y) for x in cs2 for y in ds2),
         495**2*m*p)
assert full == FG*F23[n%p]
assert all(sum((u+495*i+v+495*j)%2==h
               for i in range(2) for j in range(2)) == 2
           for u in range(2) for v in range(2) for h in range(2))
surplus = A*delta/9
assert surplus == F(2518941237805768,219954098290285445625)
print("A, delta, raw lower coefficient, surplus",
      A,delta,A*(1+delta)/9,surplus)

def witness(t):
    if t < 0:
        return None
    for x in range(isqrt(t)+1):
        y = isqrt(t-x*x)
        if x*x+y*y == t:
            return x,y
    return None

X,r = 2*G,436
s,t = 3**3+5,3**5+5**3
assert (s,t) == (32,368) and s%16 == t%16 == 0
ns = list(range(r+G*((X-r)//G+1),2*X+1,G))
assert ns == [19592932,29389180] and all(n%216==4 for n in ns)
live = [[int(witness(n-y) is not None) for n in ns] for y in (s,t)]
assert live == [[1,0],[1,0]]
raw = F(sum(x*y for x,y in zip(*live)),len(ns))
cent = raw-prod(F(sum(v),len(v)) for v in live)
assert (raw,cent) == (F(1,2),F(1,4))
w = [witness((ns[0]-y)//4) for y in (s,t)]
assert w == [(232,2201),(430,2171)]
print("whole actual fiber, scaled witnesses, raw and centered",ns,w,raw,cent)
