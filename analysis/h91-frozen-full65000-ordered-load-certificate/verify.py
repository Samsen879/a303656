from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt, prod
from runpy import run_path

v = run_path("base_plane_verify.py")
R, M, pell = (v[x] for x in ("R", "M", "pell"))

def W(z):
    return 100*z**4 + 36*z*z + 5

def prime_powers(n):
    d = 2
    while d*d <= n:
        if n%d == 0:
            q = 1
            while n%d == 0:
                n //= d
                q *= d
            yield d,q
        d += 1
    if n > 1:
        yield n,n

def orbit(p):
    base = (u,z) = pell(2*R,p)
    g,h = pell(2*M,p)
    roots = []
    for k in range(p+1):
        if W(z)%p == 0:
            roots.append(k)
        u,z = (u*g+250*z*h)%p, (u*h+z*g)%p
        if (u,z) == base:
            return k+1,roots
    raise AssertionError(p)

def digest(obj):
    return sha256(repr(obj).encode()).hexdigest()

active, powers = {}, {}
panel = [p for p in range(3,65001,4)
         if all(p%d for d in range(2,isqrt(p)+1))]
for p in panel:
    T,S = orbit(p)
    if not S:
        continue
    q = p*p
    g,h = pell(2*M*T,q)
    assert (g%p,h%p) == (1,0) and (g,h) != (1,0)
    lifts = []
    for k in S:
        u,z = pell(2*(R+M*k),q)
        D = (400*z**3+72*z)*(((g-1)*z+u*h)//p)%p
        j = -(W(z)%q//p)*pow(D,-1,p)%p
        b = k+T*j
        assert W(pell(2*(R+M*b),q)[1])%q == 0
        lifts.append(b%p)
    active[p] = T,S,lifts
    for l,d in prime_powers(T):
        powers[l] = max(powers.get(l,1),d)

assert (len(panel),len(active),sum(len(S) for _,S,_ in active.values()),
        len(powers)) == (3257,103,221,102)
assert digest(sorted(active.items())) == (
    "24f8fbebc48ace5bfd5039f3df403ef8ddb58f1c1a8ad6ce81b346d8da756f3a")
assert sorted((p,powers[p]) for p in active if p in powers) == [
    (839,839),(25799,25799)]

weights = {}
for p,(T,S,_) in active.items():
    assert T > 1 and gcd(p,T) == 1
    beta = F(p,p+1)
    shared = p in powers
    assert not shared or (powers[p] == p and len(S) < p)
    weights[p] = {
        l: F(max(Counter(s%(T//d) for s in S).values()),d)
           * (1 if shared else beta)
        for l,d in prime_powers(T)
    }
    if shared:
        weights[p][p] = beta

remaining, variables = set(weights), set(powers)
steps = []
greedy = F(1)
while variables:
    load,l = min((sum((weights[p].get(l,F(0)) for p in remaining),F(0)),l)
                 for l in variables)
    assert load < 1
    drop = sorted(p for p in remaining if l in weights[p])
    steps.append((l,str(load),drop))
    greedy *= 1-load
    variables.remove(l)
    remaining.difference_update(drop)
assert not remaining
assert digest(steps) == (
    "0fe52bba5cfcb2562ce8b539df0c75613f07695b9fc06b0c4077f9f1dfe4b677")
assert F("0.8290010") < greedy < F("0.8290011")

components = []
unseen = set(powers)
while unseen:
    C = {min(unseen)}
    while True:
        expanded = C | set().union(*(set(S) for S in weights.values()
                                      if C.intersection(S)))
        if expanded == C:
            break
        C = expanded
    unseen -= C
    P = sorted(p for p in weights if C.intersection(weights[p]))
    load = sum(F(len(active[p][1])*p,active[p][0]*(p+1)) for p in P)
    assert load < 1
    components.append((sorted(C),P,load))

assert len(components) == 92 and max(len(C) for C,_,_ in components) == 3
assert digest([(C,P,str(t)) for C,P,t in components]) == (
    "46a7176bc503e57e303a9cfdf65e4a982a90e94cdd825d2261afb885cefc54a0")
grouped = prod(1-t for _,_,t in components)
assert F("0.88059588") < grouped < F("0.88059589")
print(float(greedy), float(grouped))
