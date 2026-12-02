"""Direct Gaussian convolution by CRT; no primitive-energy subtraction."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product

q=216
def cycle(a,m):
    out={}
    n=1
    while n not in out:
        out[n]=len(out)
        n=n*a%m
    return tuple(out)[out[n]:]

def law(m):
    return Counter((u+v)%m for u in cycle(3,m) for v in cycle(5,m))

sq=Counter(i*i%q for i in range(q))
kern=Counter()
for a,u in sq.items():
    for b,v in sq.items():
        kern[(a+b)%q]+=u*v

def profile(m):
    c=law(m)
    norms=Counter()
    for x,y in product(range(m),repeat=2):
        norms[(x*x+y*y)%m]+=1
    d=m*sum(c.values())
    return [F(sum(w*norms[(r-a)%m] for a,w in c.items()),d) for r in range(m)]

H=profile(q)
assert Counter(H)=={F(7,12):36,F(5,6):72,F(13,12):36,F(4,3):72}
assert H[71]==F(5,6) and profile(8)[7]==1
assert 2*(H[71]-1)==F(-1,3)

def delta_energy(p):
    # Inert norm modulo p has 1 way at zero and p+1 elsewhere.
    c=law(q*p)
    den=q*p*sum(c.values())
    energy=F(0)
    for r in range(q):
        by_p=[0]*p
        for s,w in c.items():
            by_p[s%p]+=w*kern[(r-s)%q]
        t=sum(by_p)
        assert F(t,q*sum(c.values()))==H[r]
        energy+=sum((F((p+1)*t-p*v,den)-H[r])**2 for v in by_p)
    return energy/(q*p)

a,b=map(delta_energy,(23,67))
assert (a,b)==(F(13,384054),F(7033,143396616))
eps=F(224202027299178,10**18)
cost=eps*F(7,12)**2/(1-6*eps)
assert cost==F(1830983222943287,23967714908068918368)
assert cost<a+b
print("direct CRT energies",a,b,a+b,"replacement cost upper",cost)

# Independently test the threshold allocation including prescribed zero atoms.
count=0
for hs in combinations_with_replacement(range(7),5):
    if not any(hs): continue
    z=hs.count(0)
    m=F(sum(hs),5)
    for i in range(1,15):
        p=F(i,15)
        if p<=F(z,5): continue
        for k in range(z+1,6):
            t=F(sum(hs[:k]),k-5*p) if k>5*p else -1
            if t>0 and hs[k-1]<t and (k==5 or hs[k]>=t): break
        else: raise AssertionError((hs,p))
        ps=[1 if not h else max(F(0),1-F(h)/t) for h in hs]
        assert sum(ps)/5==p
        used=sum(h*h*u/(1-u) for h,u in zip(hs,ps) if h)/5
        assert used<=m*m*p/(1-p)
        count+=1
print("rational threshold controls including forced zeros",count)
