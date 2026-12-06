from collections import Counter
from fractions import Fraction as F
from itertools import product

ps = (7, 11, 23)

def law(p, odd):
    units = set(range(1, p))
    a = {x*x % p for x in units}
    b = a if not odd else ({p-1} if p == 7 else units-a)
    count = Counter((x+y) % p for x, y in product(a, b))
    return [F(count[x], len(a)*len(b)) for x in range(p)]

def literal(r):
    count = Counter()
    for c, d in product(range(330), range(990)):
        s8 = pow(3, c+330, 8) + pow(5, d+990, 8)
        if (r-s8) % 8 not in (1, 5):
            continue
        v = (r-pow(5, d+990, 27)) % 27
        w = 1 if v == 0 else (0 if v % 3 == 0 and v % 9 else 4)
        if w:
            key = tuple((pow(3,c,p)+pow(5,d,p)) % p for p in ps)
            count[key] += w
    return count

a, b = law(7, 0), law(7, 1)
c = law(11, 0)
d, e = law(23, 0), law(23, 1)

def mix(x, y):
    return (4*x+y)/5

def factor(p, v):
    return 1+F(1,p)-v

def energy(values):
    return sum(v*v for v in values)/len(values)

for r in (71, 179):
    counts = literal(r)
    mass = sum(counts.values())
    assert F(2*mass, 3*330*990) == F(5,6)
    for x,y,z in product(range(7), range(11), range(23)):
        assert F(counts[x,y,z], mass) == c[y]*mix(a[x]*d[z], b[x]*e[z])
    print(r, mass)

g = [factor(7,mix(x,y)) for x,y in zip(a,b)]
f = [factor(11,x) for x in c]
h = [factor(23,mix(x,y)) for x,y in zip(d,e)]
J = {(x,z): mix(factor(7,a[x])*factor(23,d[z]),
                factor(7,b[x])*factor(23,e[z]))
     for x,z in product(range(7), range(23))}
e7,e11,e23 = [energy([v-1 for v in row]) for row in (g,f,h)]
cross = energy([v-g[x]-h[z]+1 for (x,z),v in J.items()])
depend = energy([v-g[x]*h[z] for (x,z),v in J.items()])
extra = (1+e11)*(e7+e23+cross)
print(e7, e11, e23, cross, depend, extra, e11+extra)
