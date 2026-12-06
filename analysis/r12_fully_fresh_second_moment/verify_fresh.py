from array import array
from collections import Counter
from fractions import Fraction as F
from heapq import heappush, heapreplace
from itertools import product
from math import gcd, isqrt

Y, T, R = 35801, 10**7, 10**24

def up(n, d):
    return (n + d - 1) // d

def scaled(x, scale=R):
    return up(scale*x.numerator, x.denominator)

spf = array("I", range(T+1))
for q in range(2, isqrt(T)+1):
    if spf[q] == q:
        for n in range(q*q, T+1, q):
            if spf[n] == n:
                spf[n] = q

def primes_of(n):
    factors = set()
    while n > 1:
        q = spf[n]
        factors.add(q)
        while n % q == 0:
            n //= q
    return factors

def order(g, p, factors):
    a = p-1
    for q in factors:
        while a % q == 0 and pow(g, a//q, p) == 1:
            a //= q
    return a

left, right, top = set(), set(), []
D = E = rows = 0
inv = R
for p in range(7, T+1, 4):
    if spf[p] != p:
        continue
    fac = primes_of(p-1)
    A, raw = order(9, p, fac), order(5, p, fac)
    B = raw//gcd(raw, 18)
    af, bf = primes_of(A), primes_of(B)
    if p > Y and not (af & left or bf & right):
        rows += 1
        z = max(A, B)
        old = up(inv*p, (p-1)**2*z)
        d = F(p-z, (p-1)**2*z)
        cheap = up(inv*d.numerator, d.denominator)
        direct = scaled(d)
        D += cheap
        E += direct
        row = old, p, A, B, inv, cheap, direct
        if len(top) < 15:
            heappush(top, row)
        elif row > top[0]:
            heapreplace(top, row)
    left.update(af)
    right.update(bf)
    inv = up(inv*p, p-1)

for _, p, a, b, iv, cheap, direct in top:
    assert a == b
    # For t != 0, the H_a difference count depends only on t**a.
    hist = Counter(pow((pow(9,u,p)-1) % p, a, p) for u in range(1,a))
    keys = {pow(pow(5,d,p)*pow(3,-c,p) % p, a, p)
            for c,d in product(range(2),range(18))}
    peak = max(sum(n*hist[t*z % p] for t,n in hist.items()) for z in keys)
    rho = F(a*a + a*peak, a**4)
    # The corrected prior maximum atom is at least (1-1/p)/p.
    assert 0 <= rho-F(1,p) <= F(p-1,p*p)
    if p == 42859:
        assert (a,rho) == (2381,F(322245,13498272341))
    d = F(p,(p-1)**2)*(rho-F(1,p))
    D += min(cheap,up(iv*d.numerator,d.denominator)) - cheap
    E += min(direct,scaled(d)) - direct

assert (rows,D,E) == (38137,759407019371064967,291803558458345998)
print("fresh rows, D, E:",rows,D,E)
C0, C = F(273,10**6), F(271772074279126736580,R)
D,E = F(D,R),F(E,R)
alpha,beta = E/(1-E),(C-D)/(1-E)
assert 0 < beta < C0

def g(q):
    x = alpha+(beta/C0)*q/(1-q)
    return x/(1+x)

avg, mx = F(227803047565269,10**18), F(230534015944024,10**18)
upper = g(0)+(g(mx)-g(0))*avg/mx
out = scaled(upper,10**18),scaled(g(mx),10**18)
assert out == (226436847965759,229147939726336)
print("overall, worst slice at 10^18:",*out)

P, targets = (7,19,31,11,71), (5,3,3,3,3)
assert tuple(169283315 % q for q in (216,)+P) == (11,)+targets
J = [(c,d) for c,d in product(range(2),range(18))
     if (11-3**c-5**d)%8 in (0,1,2,4,5)
     and ((11-5**d)%3 or (11-5**d)%27 in (9,18))]
seed = {(c,d):Counter(u%9 for u,v in product(range(315),range(5))
        if all((pow(3,c+2*u,q)+pow(5,d+18*v,q))%q != t
               for q,t in zip(P,targets))) for c,d in J}
phase = min(J,key=lambda z:(-sum(seed[z].values()),z))
assert phase == (0,4)
weights = seed[phase]
assert [weights[i] for i in range(9)] == [158,158,0,158,158,158,158,158,158]

p = 45127
prior, post = Counter(), Counter()
ys = [pow(5,4+18*v,p) for v in range(109)]
for u in range(981):
    x = pow(9,u,p)
    for y in ys:
        t = (x+y)%p
        prior[t] += 1
        post[t] += weights[u%9]

def energy(hist):
    return F(sum(n*n for n in hist.values()),sum(hist.values())**2)

before, after = energy(prior), energy(post)
assert (before,after,after-before) == (
    F(3395,104897349), F(677,20720464), F(517,1678357584)
)
print("prior, seed, increase:",before,after,after-before)
