from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod

@lru_cache(None)
def orbit(a, m):
    seen = {}
    x = 1 % m
    while x not in seen:
        seen[x] = len(seen)
        x = x*a % m
    return list(seen)[seen[x]:]

@lru_cache(None)
def law(m):
    a, b = orbit(3,m), orbit(5,m)
    h = Counter((x+y)%m for x,y in product(a,b))
    return tuple(F(h[t],len(a)*len(b)) for t in range(m))

def sign(p):
    return 1 if p%4 == 1 else -1

def one(p):
    return [sign(p)*(x-F(1,p)) for x in law(p)]

def edge(p,q):
    return [sign(p)*sign(q)*(x-law(p)[t%p]/q-law(q)[t%q]/p+F(1,p*q))
            for t,x in enumerate(law(p*q))]

def primitive(ps):
    d = prod(ps)
    return sum((-1)**(len(ps)-k)*m*sum(x*x for x in law(m))
               for k in range(len(ps)+1) for ss in combinations(ps,k)
               for m in [prod(ss)])/d**2

P = (7,11,13,17,19,23,31,43,47,59,67,71)
J = (11,13,67)
E = ((7,19),(19,31),(13,67))
T = tuple(p for p in P if p not in J)
f = {p:one(p) for p in P}
g = {p*q:edge(p,q) for p,q in E}
for p,q in E:
    row = g[p*q]
    assert all(sum(row[t::p])==0 for t in range(p))
    assert all(sum(row[t::q])==0 for t in range(q))
    assert sum(x*x for x in row)/(p*q)==primitive((p,q))>0
assert primitive((7,19,31))==F(119941,1858854756150)

nu = Counter((x*x+y*y)%120 for x,y in product(range(120),repeat=2))
H = [sum(w*nu[(t-s)%120] for s,w in enumerate(law(120)))/120
     for t in range(120)]
assert sum(x*x for x in H)/120==F(107,96)

S = lcm(500,*(x.denominator for r in [*f.values(),*g.values()] for x in r))
for table in (f,g):
    for m,row in table.items():
        table[m] = [int(x*S) for x in row]

def value(table,m,n):
    return table[m][n%m]

def core(n):
    return sum(value(f,p,n) for p in J)+value(g,871,n)

def tail(n):
    return sum(value(f,p,n) for p in T)+value(g,133,n)+value(g,589,n)

chain = Counter(sum(value(f,p,n) for p in (7,19,31))
                +value(g,133,n)+value(g,589,n) for n in range(4123))
tree_min = min(f[19][i]+min(f[7][n%7]+g[133][n] for n in range(i,133,19))
              +min(f[31][n%31]+g[589][n] for n in range(i,589,19))
              for i in range(19))
assert F(tree_min,S)==F(min(chain),S)==F(-352,10773)

def join(a,b):
    h = Counter()
    for x,u in a.items():
        for y,v in b.items():
            h[x+y] += u*v
    return h

C = Counter(core(n) for n in range(prod(J)))
D = chain
for p in T:
    if p not in (7,19,31):
        D = join(D,Counter(f[p]))
v = F(sum(x*x*w for x,w in D.items()),prod(T))
assert v/S**2==sum(primitive((p,)) for p in T)+primitive((7,19))+primitive((19,31))

def coeff(x):
    t = S+x-421*S//500
    if t+min(D)>0:
        return F(0),F(0),F(0)
    if t<=0:
        return F(1),F(0),F(0)
    z = v/t
    c = 1/(t+z)**2
    return c*z*z,-2*c*z,c

mu = sum(w*(a+c*v) for x,w in C.items() for a,b,c in [coeff(x)])/prod(J)
law_low = sum(w*u for x,w in C.items() for y,u in D.items()
              if S+x+y<=421*S//500)
assert F(law_low,prod(P))==F(1563001634300,10058523940617229)

G = {**{p:f[p] for p in T},133:g[133],589:g[589]}
mom = {m:[F(sum(x**j for x in row),m) for j in (2,3,4)] for m,row in G.items()}
def cross(m,n):
    d = gcd(m,n)
    a,b = [0]*d,[0]*d
    for i,x in enumerate(G[m]): a[i%d] += x*x
    for i,x in enumerate(G[n]): b[i%d] += x*x
    return F(sum(x*y for x,y in zip(a,b)),lcm(m,n))

def root(x):
    a,b = (x*10**12).as_integer_ratio()
    j = isqrt(a//b)
    return F(j+(j*j*b<a),10**6)

budget = F(0)
for x,w in C.items():
    a,b,c = coeff(x)
    if not c:
        budget += w*a
        continue
    cost = a+c*v
    for m,(i,j,k) in mom.items():
        cost += root(m*m*(b*b*i+2*b*c*j+c*c*(k-i*i)))
    for m,n in combinations(G,2):
        cost += root(4*c*c*lcm(m,n)**2*cross(m,n))
    budget += w*cost
assert budget < 51548

X = 2**22
W = range(X+1+(11-X-1)%216,2*X+1,216)
hits, active, total = [], 0, F(0)
for n in W:
    x = core(n)
    a,b,c = coeff(x)
    if not (a or b or c):
        continue
    active += 1
    y = tail(n)
    z = a+b*y+c*y*y
    if S+x+y<=421*S//500:
        assert z>=1
        hits.append(n)
    total += z
assert (len(W),active,hits)==(19418,40,[6100283,6404195,6708107,7315931])
assert [x*10**12//1 for x in (mu,total/len(W),total/len(W)-mu)] == [
    507173403,526019068,18845664]
