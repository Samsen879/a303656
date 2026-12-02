from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import prod

marks = (43,127,883,211)
pre = (7,19,31,11,71)
panel = (43,127,211,631,883)
seed = 566731091
dims = tuple(range(4))

def tags(p):
    a = [pow(3,2*u,p) for u in range(315)]
    b = [pow(5,5+18*v,p) for v in range(35)]
    return [(x+y)%p for x,y in product(a,b)]

histories = {p:tags(p) for p in pre+panel}
active = [j for j,values in enumerate(zip(*(histories[p] for p in pre)))
          if all(x!=seed%p for x,p in zip(values,pre))]
H = Counter(tuple(histories[p][j] for p in marks) for j in active)
n = len(active)
assert n==9387 and len(H)==9105
peaks = [max(Counter(histories[p]).values()) for p in panel]
ell = (1-sum(min(F(1,7),F(h,n)) for h in peaks))/prod(F(p-1,p) for p in panel)
assert ell==F(5407686363684509,5796623360354400)
b = 1+F(85488999,10**12)/(1-ell)
U = prod(F(p,p-1) for p in marks)
u = U/n
scale,zero,den = u.numerator*b.denominator,b.numerator*u.denominator,u.denominator*b.denominator
pairs = tuple(combinations(dims,2))
triples = tuple(combinations(dims,3))
owner = dict(zip(triples,((0,1),(0,3),(0,2),(1,2))))
assert len(set(owner.values()))==len(triples) and all(set(P)<set(I) for I,P in owner.items())

@cache
def intersection(I):
    s = Counter()
    for t,w in H.items():
        s[tuple(t[i] for i in I)] += w
    return s

A = [[intersection((i,))[(r,)] for r in range(p)] for i,p in enumerate(marks)]

@cache
def residual(I):
    # Fully convolve multiplicity histograms in unscaled hit-count units.
    out = Counter({0:1})
    for i in I:
        nxt = Counter()
        for a,b in product(out.items(),Counter(A[i]).items()):
            nxt[a[0]+b[0]] += a[1]*b[1]
        out = nxt
    return tuple(sorted(out.items()))

@cache
def phi(mass,I):
    positive = [(max(0,(mass-t)*scale-zero),w) for t,w in residual(I)]
    return sum(w*x*x for x,w in positive),sum(w*x*x*x for x,w in positive)

parts = list(phi(n,dims))
def update(mass,shift0,shift1,missing):
    lo,hi = phi(mass+shift0,missing),phi(mass+shift1,missing)
    for k in range(2):
        parts[k] += hi[k]-lo[k]

for I in pairs:
    for t,w in intersection(I).items():
        mass = n-sum(A[i][r] for i,r in zip(I,t))
        update(mass,0,w,tuple(i for i in dims if i not in I))
for I,P in owner.items():
    for t,w in intersection(I).items():
        e = intersection(P)[tuple(t[I.index(i)] for i in P)]
        assert w<=e
        mass = n-sum(A[i][r] for i,r in zip(I,t))
        update(mass,e,e-w,tuple(i for i in dims if i not in I))
for t,w in H.items():
    mass = n-sum(A[i][r] for i,r in enumerate(t))
    update(mass,0,w,())
x2,x3 = [F(val,prod(marks)*den**d) for d,val in zip((2,3),parts)]
L4 = (1-ell/b)*x2/(ell*b*b)+x3/(b**3*U)
# Pin the exact triple baseline, including the signed triple-overlap correction.
from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path
with redirect_stdout(StringIO()):
    L3 = run_path("sources/pr-1448/verify.py")["L3"]
assert (L4*10**15//1,(L4-L3)*10**15//1)==(2334244403,30836647)
assert L4>L3
print("Direct literal four-marker support, lower deficit, gain floor",n,len(H),L4*10**15//1,
      (L4-L3)*10**15//1)
