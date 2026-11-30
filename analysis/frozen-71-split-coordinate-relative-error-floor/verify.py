from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

def orbit(a,q):
    seen = {}
    x = 1 % q
    while x not in seen:
        seen[x] = len(seen)
        x = x*a % q
    return tuple(seen)[seen[x]:]

def missing(p):
    s = {(x+y)%p for x,y in product(orbit(3,p),orbit(5,p))}
    return set(range(p))-s

assert missing(13)=={3,5,7,12} and missing(109)=={0}

P = (7,19,31,11,71)
n = 71
b = 216*5*prod(P)
Q = b*13*109
eligible = [(c,d) for c,d in product(range(2),range(18))
            if (1,2,2,0,1,2,0,0)[(n-3**c-5**d)%8]
            and ((n-5**d)%3 or (n-5**d)%27 in (9,18))]
def score(c,d):
    return sum(all((pow(3,c+2*u,p)+pow(5,d+18*v,p)-n)%p
                   for p in P) for u,v in product(range(315),range(5)))

winner = min(eligible,key=lambda cd:(-score(*cd),cd))
assert (winner,score(*winner))==((0,0),1344)

mods = (8,27,5)+P
K = {m:Counter((x*x+y*y)%m for x,y in product(range(m),repeat=2))
     for m in mods}
u,v = orbit(3,13*b),orbit(5,13*b)
hits = [0]*13
for x,y in product(u,v):
    s = x+y
    hits[s%13] += prod(K[m][(n-s)%m] for m in mods)

total = sum(hits)
assert F(total,b*len(u)*len(v))==F(11520015104,10867712625)
ratio = [1+F(h,total)-F(1,13) for h in hits]
assert ratio[2]==F(105970357,90000118)

def address(t):
    a = n+b*((t-n)*pow(b,-1,13)%13)
    return Q+a+13*b*((-a)*pow(13*b,-1,109)%109)

def delta(t):
    h = ratio[t]
    return (F(108,109)*h-1)**2-(h-1)**2

assert (address(2),address(3))==(9396659044151,5985066696911)
assert all(Q<address(t)<=2*Q and address(t)%216==71 for t in (2,3))
assert delta(2)==F(-357707363786052965,96236352352605431044)
assert delta(3)==F(2760,2007889)
lam = (1+F(4,1521))*(1+F(1,1283148))-1
assert lam/(1+lam)==F(5134117,1956802225)
