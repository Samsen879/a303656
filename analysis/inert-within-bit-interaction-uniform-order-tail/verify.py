from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

P, q, r = (11, 19, 31), 216, 71
m = prod(P)
sets = [s for j in range(4) for s in combinations(P, j)]
mod = {s: prod(s) for s in sets}

def orbit(a, M):
    seen = {}
    x = 1
    while x not in seen:
        seen[x] = len(seen)
        x = x*a % M
    return list(seen)[seen[x]:]

sq = Counter(x*x % q for x in range(q))
norm = Counter()
for x, y in product(sq, repeat=2):
    norm[(x+y) % q] += sq[x]*sq[y]

u, v = orbit(3, q*m), orbit(5, q*m)
w = Counter()
for x, y in product(u, v):
    s = x+y
    mass = norm[(r-s) % q]
    if mass:
        assert all(s % p for p in P)
        w[s % m] += mass
total = sum(w.values())
assert F(total, q*len(u)*len(v)) == F(5, 6)

a = {p: 1-F(1, p*(p-1)) for p in P}
b = {p: 1+F(1, p) for p in P}
hist = {s: Counter() for s in sets}
for s in sets:
    for t, mass in w.items():
        hist[s][t % mod[s]] += mass

def term(s, t):
    if any(t % p == 0 for p in s):
        return F(0)
    return sum((-1)**len(j)*F(hist[j][t % mod[j]], total)
               *prod(F(1, p-1) for p in s if p not in j)
               for j in sets if set(j) <= set(s))/prod(a[p] for p in s)

f = {s: [term(s, t) for t in range(mod[s])] for s in sets}

def bit(t):
    return prod(b[p] if t % p == 0 else a[p] for p in P)

def G(t, k):
    return bit(t)*sum(f[s][t % mod[s]] for s in sets if len(s) <= k)

energy = [sum(sum(x*x for x in f[s])/mod[s]
              for s in sets if len(s) == j) for j in range(4)]
assert sum((G(t, 3)/bit(t)-1)**2 for t in range(m))/m == sum(energy[1:])

for t in (0, 1, 111, 221, 1000, 6478):
    direct = sum(mass*prod(1+F(1, p)-int((t-s) % p == 0)
                           for p in P) for s, mass in w.items())/total
    assert G(t, 3) == direct

ticks = lambda x: x*10**12//1
print([ticks(e) for e in energy])
X = F(65537, 2)
W = range(r+q*((X-r)//q+1), int(2*X)+1, q)
for k in (1, 2):
    first = sum(G(t, k) for t in W)/len(W)-1
    second = (sum(G(t, k)**2 for t in W)/len(W)
              -sum(G(t, k)**2 for t in range(m))/m)
    budget = prod(b.values())*sum(2**len(s) for s in sets if len(s) <= k)
    assert sum(G(t, k) for t in range(m))/m == 1
    assert abs(first)*len(W) <= budget
    assert abs(second)*len(W) <= budget**2
    print(k, len(W), ticks(first), ticks(second))
