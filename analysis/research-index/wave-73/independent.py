from fractions import Fraction as F
from itertools import combinations,product
from math import lcm,prod
A=11920928998128131
ss=[[3**(4+6*i)+5**d for i in range(3)] for d in (5,23)]
b=[[(A-s)//9 for s in row] for row in ss]
ps=(11,19,47,59)
def hit(m,p):
    return m%p==0 and m%(p*p)!=0
def masks(seq):
    return [frozenset(s) for k in range(len(seq)+1) for s in combinations(seq,k)]
counts={}
for p in ps:
    pairs=[(u,v) for u,v in product(b[0]+b[1],repeat=2) if u!=v]
    for u,v in pairs:
        got=sum(hit(168*t+u,p) or hit(168*t+v,p) for t in range(p*p))
        h=u-v
        assert got==(2*(p-1) if h%p else p-1 if h%(p*p)==0 else p)
    counts[p]=len(pairs)
orders={}
for group in masks(ps)[1:]:
    d=prod(group)
    order=lcm(*(next(i for i in range(1,p) if pow(3**6,i,p)==1) for p in group))
    for left,right in product((5,23),repeat=2):
        for j in range(32):
            hits=[i for i in range(32) if (3**(4+6*i)+5**left-3**(4+6*j)-5**right)%d==0]
            assert len({i%order for i in hits})<=1 and len(hits)<=1+31//order
    orders[d]=order
u,v,panel=next((u,v,good[:3]) for u,v in combinations(b[0]+b[1],2)
               if len(good:=tuple(p for p in ps if (u-v)%p))>=3)
g={p:F(2*(p-1),p*p) for p in panel}
h={p:g[p]/(1-g[p]) for p in panel}
R=1200
support=[s for s in masks(panel) if prod(s)<R]
H=lambda s:prod(h[p] for p in s)
den=sum(H(s) for s in support)
L={d:(-1)**len(d)*sum(H(e) for e in support if not d&e and prod(d)*prod(e)<R)
     /den/prod(1-g[p] for p in d) for d in support}
assert L[frozenset()]==1 and all(abs(w)<=1 for w in L.values())
assert sum(a*b*prod(g[p] for p in d|e) for d,a in L.items() for e,b in L.items())==1/den
lo,hi=7777777777777,7777777786258
assert 2*10**16 < A+1512*(lo+1) < A+1512*hi <= 4*10**16
bad={p:[t for t in range(p*p) if hit(168*t+u,p) or hit(168*t+v,p)] for p in panel}
def cn(classes):
    mod,r=1,[0]
    for q,base in classes:
        inv=pow(mod,-1,q)
        r=[a+mod*((b-a)*inv%q) for a,b in product(r,base)]
        mod*=q
    return sum((hi-a)//mod-(lo-a)//mod for a in r)
joint={s:cn([(p*p,bad[p]) for p in s]) for s in masks(panel)}
for s,val in joint.items():
    assert abs(val-(hi-lo)*prod(g[p] for p in s))<=prod(len(bad[p]) for p in s)
sifted=square_sum=0
for j in range(lo+1,hi+1):
    hits=frozenset(p for p in panel if hit(168*j+u,p) or hit(168*j+v,p))
    sifted+=not hits
    square_sum+=sum(w for d,w in L.items() if d<=hits)**2
assert sifted<=square_sum
assert square_sum==sum(a*b*joint[d|e] for d,a in L.items() for e,b in L.items())
roots={p:[j for j in range(p) if any((168*j+c)%p==0 for row in b for c in row)] for p in ps}
for which in (None,*ps):
    remaining=tuple(p for p in ps if p!=which)
    pinned=[] if which is None else [(which,roots[which])]
    for theta in (F(1,4),F(7,16)):
        direct=sum((1-theta)**sum(j%p in roots[p] for p in remaining)
                   for j in range(lo+1,hi+1) if which is None or j%which in roots[which])
        upper=sum((-theta)**len(s)*cn(pinned+[(p,roots[p]) for p in s])
                  for s in masks(remaining) if len(s)<=2)
        err=theta**3*sum(cn(pinned+[(p,roots[p]) for p in s]) for s in combinations(remaining,3))
        assert upper-err<=direct<=upper
print("Independent",counts,"order_moduli",len(orders),"window",hi-lo,
      "sifted",sifted,"G",den,"soft_pinned_unpinned_brackets",10)
