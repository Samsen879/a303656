from collections import Counter
from fractions import Fraction as F
from functools import cache

def cycle(base, q):
    seen, x = {}, 1 % q
    while x not in seen:
        seen[x] = len(seen)
        x = x * base % q
    return tuple(seen)[seen[x]:]

def law(q):
    return Counter((a+b) % q for a in cycle(3,q) for b in cycle(5,q))

def profile(q):
    p = law(q)
    g = Counter((x*x+y*y) % q for x in range(q) for y in range(q))
    return [F(sum(w*g[(r-a)%q] for a,w in p.items()), q*sum(p.values()))
            for r in range(q)]

def divisors(q):
    return [d for d in range(1,q+1) if q % d == 0]

@cache
def primitive(q):
    p = law(q)
    return F(q*sum(w*w for w in p.values()), sum(p.values())**2) - sum(
        primitive(d) for d in divisors(q)[:-1])

def extra_energy(p):
    return sum(F(4 if d%4 == 0 else 1, (d*p)**2)*primitive(d*p)
               for d in divisors(216) if d%4 != 2)

assert Counter(profile(216)) == {
    F(7,12):36, F(5,6):72, F(13,12):36, F(4,3):72}
assert profile(216)[71] == F(5,6) and profile(8)[71%8] == 1
a,b = extra_energy(23),extra_energy(67)
assert (a,b)==(F(13,384054), F(7033,143396616))
eps = F(224202027299178,10**18)
cost = eps * F(7,12)**2 / (1-6*eps)
assert cost < a+b
print(a,b)
print(cost,a+b, float(cost),float(a+b))
