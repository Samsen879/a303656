"""Find the shortest panel-safe step and direct quadratic and f-adic checks."""
from itertools import product
from math import prod
from pathlib import Path

raw=Path("sources/2043/protected.py").read_text()
d=dict(l.split(" = ") for l in raw.splitlines() if l.startswith(("E = ","S = ")))
E,S=(int(d[k]) for k in "ES")

def ring(n,p):
    a,b=1,0
    for digit in bin(n)[2:]:
        a,b=(a*a+250*b*b)%p,2*a*b%p
        if digit=="1":
            a,b=(a*39480499+250*b*2496966)%p,(a*2496966+b*39480499)%p
    return a,b

def read(i,p,m):
    z=ring(E+S*i,p**m)[1]
    return (100*z**4+36*z*z+5)%p**m

periods=(
    (5483,(2741,),(1790,2695)),
    (14551883,(1327,5483),(1605464,5766729)),
    (20298067,(617,5483),(2449029,2927352)),
    (65267,(32633,),(8118,24010)),
    (20493839,(157,65267),(2925984,4478217)),
)
units=sorted(set(q for _,choices,_ in periods for q in choices))
steps=[]
for selectors in product((0,1),repeat=len(units)):
    picked={q for q,j in zip(units,selectors) if j}
    if all(picked.intersection(choices) for _,choices,_ in periods):
        steps.append(prod(picked))
assert min(steps)==76998796081043
# Project each forbidden root onto a factor of its period, then enumerate squares.
for (p,choices,roots),q in zip(periods,(2741,5483,5483,32633,157)):
    blocked={r%q for r in roots}
    quadratic={(489+n*n)%q for n in range(q)}
    assert q in choices and not blocked&quadratic and 0 not in blocked
    d=prod(choices)
    assert ring(S*d,p)==(1,0)
    # Independently recover both lifted projections from the first derivative.
    cube=p*p
    u,v=ring(S*d,cube)
    lifted=[]
    for a in roots:
        x,z=ring(E+S*a,cube)
        step=((x*v+z*(u-1))//p)*(400*z**3+72*z)%p
        assert read(a,p,1)==0 and step
        root=a+d*(-(read(a,p,2)//p)*pow(step,-1,p)%p)
        assert read(root,p,2)==0
        lifted.append(root%p)
    assert len(set(lifted))==2
    print("direct lifts",p,lifted)
assert read(26089,1439,2)==145*1439
x,z=ring(E+1790*S,5483)
for r in (1335,5483-1335):
    T=(x+r*z)%5483
    assert r*r%5483==250
    coefficients=[1,0,356,0,49286,0,356,0,1]
    assert sum(c*T**i for i,c in enumerate(coefficients))%5483==0
    v=sum(i*c*T**(i-1) for i,c in enumerate(coefficients) if i)%5483
    assert v
    if r==1335:
        assert (T,v)==(1932,3084)
print("minimum step",min(steps),"quadratic exit control",26089,1439)
