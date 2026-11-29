"""Literal finite differences for the stated canonical carry obstruction."""
from math import isqrt
for p in (5,13,17,29,37,41,53,73,89,97):
    assert p%4==1 and all(p%i for i in range(2,isqrt(p)+1))
    t=[((s*s)%p-s*s)//p%p for s in range(p)]
    rows=[]
    assert sum(t)%p==-2*pow(3,-1,p)%p
    while t:
        rows.append(t[0])
        t=[(b-a)%p for a,b in zip(t,t[1:])]
    assert len(rows)==p and rows[-1]==-2*pow(3,-1,p)%p
    assert all(p*p*(p*s*s)-p*(p*s)**2==0 for s in range(p))
print("PASS exact top finite differences and noncanonical cancellation")
