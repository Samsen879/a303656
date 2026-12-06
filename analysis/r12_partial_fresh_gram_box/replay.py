from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))

def order(g, p):
    n = d = p-1
    for q in range(2, isqrt(n)+1):
        if n % q == 0:
            while d % q == 0 and pow(g, d//q, p) == 1:
                d //= q
            while n % q == 0:
                n //= q
    while n > 1 and d % n == 0 and pow(g, d//n, p) == 1:
        d //= n
    return d

p, h, q = 42787, 2377, 45127
orders = {r: (order(9,r), order(5**18,r))
          for r in range(7,q+1,4) if prime(r)}

def shared(r):
    return tuple(lcm(*(gcd(x,y[axis]) for t,y in orders.items() if t < r))
                 for axis,x in enumerate(orders[r]))

assert (orders[p], shared(p)) == ((7131,2377), (3,1))
assert (orders[q], shared(q)) == ((981,109), (981,109))
print("orders and shared:", p, orders[p], shared(p), q, orders[q], shared(q))

H = [pow(9,3*u,p) for u in range(h)]
phases = tuple(product(range(2),range(18)))

def gram(c,d):
    y = pow(5,d,p)
    tables = []
    for r in range(3):
        x = pow(3,c+2*r,p)
        a = Counter()
        for z in H:
            t = (x*z+y) % p
            a[pow(t,h,p)] += 1 if t else h
        assert a[0] + h*(sum(a.values())-a[0]) == h*h
        tables.append(a)
    return tuple(tuple(sum(n*b[t]*(h if t else 1) for t,n in a.items())
                       for b in tables) for a in tables)

G = {phi: gram(*phi) for phi in phases}

def box(g,caps):
    bound = F(0)
    for v in product((0,1),repeat=3):
        x = [a*b for a,b in zip(caps,v)]
        m = sum(x)
        if m:
            t = sum(g[i][j]*x[i]*x[j] for i,j in product(range(3),repeat=2))
            bound = max(bound, t/(h**4*m)-m/p)
    return bound

old = max(F(sum(g[i][i] for i in range(3)),3*h**4)-F(1,p)
          for g in G.values())
new = max(box(g,[F(1,3)]*3) for g in G.values())
assert (old,new) == (F(107321806,574644669256171),
                     F(58650718,574644669256171))
print("42787 old, box, ratio:", old, new, new/old)

def up(x):
    return (x.numerator+x.denominator-1)//x.denominator

inv = 10**24
for r in orders:
    if r < p:
        inv = up(F(inv*r,r-1))
rounded = tuple(up(F(inv*p,(p-1)**2)*x) for x in (old,new))
assert rounded == (10939508986631,5978375509572)
print("42787 rounded row upper bounds:", *rounded)

P = (7,19,31,11,71)
J = [(c,d) for c,d in phases if (11-3**c-5**d)%8 in (0,1,2,4,5)
     and ((11-5**d)%3 or (11-5**d)%27 in (9,18))]

def seed(n,k):
    assert n % 216 == 11
    counts = {(c,d): Counter(u%k for u,v in product(range(315),range(5))
              if all((pow(3,c+2*u,r)+pow(5,d+18*v,r))%r != n%r for r in P))
              for c,d in J}
    phi = min(J,key=lambda z: (-sum(counts[z].values()),z))
    return phi,counts[phi]

phi,b = seed(566731091,3)
assert (phi,[b[i] for i in range(3)]) == ((0,5),[474,393,474])
caps = [F(b[i],1575) for i in range(3)]
seed_cap = box(G[phi],caps)
assert seed_cap == F(5535102452,100562817119829925)
print("seed shared masses, box:", caps, seed_cap)

phi,b = seed(169283315,9)
assert (phi,[b[i] for i in range(9)]) == ((0,4),[158,158,0,158,158,158,158,158,158])
prior,post = Counter(),Counter()
ys = [pow(5,4+18*v,q) for v in range(109)]
for u in range(981):
    x = pow(9,u,q)
    for y in ys:
        t = (x+y)%q
        prior[t] += 1
        post[t] += b[u%9]

def energy(x):
    return F(sum(n*n for n in x.values()),sum(x.values())**2)

before,after = energy(prior),energy(post)
assert (before,after,after-before) == (
    F(3395,104897349), F(677,20720464), F(517,1678357584))
print("45127 prior, seed, increase:", before, after, after-before)
