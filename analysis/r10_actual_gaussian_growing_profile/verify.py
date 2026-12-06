from collections import Counter
from fractions import Fraction as F

def cycle(a,q):
    x=1%q;seen={}
    while x not in seen:
        seen[x]=len(seen)
        x=a*x%q
    return tuple(seen)[seen[x]:]

def law(a,b,q):
    n=Counter((x+y)%q for x in cycle(a,q) for y in cycle(b,q))
    return [F(n[j],sum(n.values())) for j in range(q)]

def divs(q):
    return [d for d in range(1,q+1) if q%d==0]

def conv(x,y):
    q=len(x)
    return [sum(x[j]*y[(k-j)%q] for j in range(q)) for k in range(q)]

def direct(a,b,q):
    G=Counter((x*x+y*y)%q for x in range(q) for y in range(q))
    H=conv([F(G[j],q) for j in range(q)],law(a,b,q))
    return sum(z*z for z in H)/q

def primitive_energy(a,b,q):
    E={}
    for d in divs(q):
        E[d]=d*sum(z*z for z in law(a,b,d))-sum(E[k] for k in divs(d) if k<d)
        assert E[d]>=0
    return E

for a,b,want in [(3,5,F(11,288)),(7,13,F(319,57600))]:
    for q in [1,4,7,8,12,21,24,56,120]:
        E=primitive_energy(a,b,q)
        assert direct(a,b,q)==sum(E[d]*F(1 if d%2 else 4 if d%4==0 else 0,d*d) for d in E)
    got=direct(a,b,120)-direct(a,b,24)
    assert got==want
    print((a,b),got)

