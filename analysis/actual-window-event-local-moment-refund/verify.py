from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

def orbit(a, q):
    seen = {}
    x = 1 % q
    while x not in seen:
        seen[x] = len(seen)
        x = x*a % q
    return tuple(seen)[seen[x]:]

@lru_cache(None)
def profile(q):
    squares = Counter(x*x % q for x in range(q))
    nu = Counter()
    for x,y in product(squares, repeat=2):
        nu[(x+y) % q] += squares[x]*squares[y]
    labels = Counter((x+y) % q for x,y in product(orbit(3,q),orbit(5,q)))
    den = q*sum(labels.values())
    return tuple(F(sum(c*nu[(t-s) % q] for s,c in labels.items()),den)
                 for t in range(q))

b, q1, q2, Q = 24, 840, 1320, 9240
H0,H1,H2,G = map(profile,(b,q1,q2,Q))
h1 = lambda n: H1[n%q1]
h2 = lambda n: H2[n%q2]

def gain(H):
    return [sum((x-H0[a])**2 for x in H[a::b])/len(H[a::b])
            for a in range(b)]

e1,e2 = map(gain,(H1,H2))
win = tuple(a for a in range(b) if e2[a]>e1[a])
assert win == (3,9,12,15,18,21)
assert (sum(map(max,zip(e1,e2)))-max(sum(e1),sum(e2)))/b \
    == F(4909939,27014006250)

def adaptive(n):
    return h2(n) if n%b in win else h1(n)

def branch_cost(h,a):
    cost = F(0)
    for n in range(a,Q,b):
        x = h(n)
        cost += 1 if x<=F(1,2) else ((G[n]-x)/x)**2
    return cost/(Q//b)

c1,c2,ca = ([branch_cost(h,a) for a in range(b)] for h in (h1,h2,adaptive))
tick = lambda z: z*10**12//1
assert [tick(sum(c)/b) for c in (c1,c2,ca)] == [
    36861865407,32162731251,36763307341]
assert tuple(a for a in range(b) if c2[a]<c1[a]) == (
    3,8,9,10,12,15,18,20,21,22)
assert tick(sum(min(x,y) for x,y in zip(c1,c2))/b)==30648521541

refund = sum((4-(0 if x<=F(1,2) else 1/x**2))*(G[n]-x)**2
             for n in range(Q) for x in [adaptive(n)])/Q
assert tick(refund)==3538261849
