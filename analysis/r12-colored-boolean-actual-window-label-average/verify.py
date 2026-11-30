from collections import Counter
from fractions import Fraction as F

phases = {4: ((1,3),(3,1)), 220: ((1,1),(3,3))}

def orbit(a,m):
    out = [1]
    x = a % m
    while x != 1:
        out.append(x)
        x = x*a % m
    return out

def collision(m,B):
    u,v = orbit(81,m),orbit(625,m)
    C = Counter()
    for c,d in phases[B]:
        us = [pow(3,c,m)*x % m for x in u]
        vs = [pow(5,d,m)*y % m for y in v]
        for x in us:
            C.update((x+y)%m for y in vs)
    return F(sum(n*n for n in C.values()),(2*len(u)*len(v))**2)

p,q = 11,31
tau,beta = F(p-1,p*p),F(p-2,p*p)
star = 2*tau/(1-2*tau)
g0,g1 = F(2)/(1/tau+beta/tau**2-2),F(1,p-1)
diff = (1+star)*(1/(1+g0)-1/(1+g1))
print("orders",tuple(len(orbit(a,p)) for a in (81,625)),
               tuple(len(orbit(a,p*p)) for a in (81,625)))
print("local difference",diff)
for B in phases:
    hit = collision(p,B)
    exact = hit-collision(p*p,B)
    other = collision(q,B)-collision(q*q,B)
    joint = (collision(p*q,B)-collision(p*p*q,B)
             -collision(p*q*q,B)+collision(p*p*q*q,B))
    assert exact==(1-F(1,p))*hit
    assert joint!=exact*other
    print(B,hit,exact,exact*diff,joint,exact*other)
