from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict
from itertools import product
from math import prod, isqrt
import json
import numpy as np
import sys
pkg=Path(__file__).resolve().parent;P=(7,19,31,11,71);M=prod(P)
phases=list(product(range(2),range(18)));assert M==3220063
vals=np.zeros((len(phases),M),dtype=np.uint16)
base_shape=P
# A shifted label contributes to exactly those physical addresses differing in every coordinate:
# accumulate the 1575 label positions first, then apply the exact complement operator.
for j,(c,d) in enumerate(phases):
    pts=tuple(np.array([((3**(c+2*u)+5**(d+18*v))%p) for u,v in product(range(315),range(5))]) for p in P)
    y=np.zeros(P,dtype=np.uint16)
    np.add.at(y,pts,1)
    for k in range(len(P)):
        y=y.sum(axis=k,dtype=np.uint16,keepdims=True)-y
    assert y.max()<=1575
    vals[j]=y.reshape(M)*len(phases)+(len(phases)-1-j)
elig=defaultdict(list)
for r in range(216):
    js=tuple(j for j,(c,d) in enumerate(phases)
             if (r-3**c-5**d)%8 in (0,1,2,4,5)
             and ((r-5**d)%3 or (r-5**d)%27 in (9,18)))
    elig[js].append(r)
ev=[None]*216; hist={}
for js,rr in elig.items():
    a=vals[js[0]].copy()
    for j in js[1:]:
        np.maximum(a,vals[j],out=a)
    phase=len(phases)-1-a%len(phases)
    k=a//len(phases)
    assert min(k)>=1095
    bc=np.bincount(phase.astype(np.int64)*1576+k,minlength=36*1576)
    ev_n=sum(int(bc[j*1576:(j+1)*1576].sum()) for j,(c,d) in enumerate(phases) if (c+d)%2==0)
    for r in rr: ev[r]=ev_n; hist[r]=bc
want=json.loads((pkg/'winner-counts.json').read_text())
assert ev==want and sum(ev)==356478558
inputs=json.loads((pkg/'slice-totals.json').read_text())
assert [r['slice'] for r in inputs]==list(range(216)) and all(r['addresses']==M for r in inputs)
# Derive the two strictly rounded refund ticks from the universal envelope derivative.
tick=10**18
c,d,e=[F(n,10**24) for n in (271772074279126736580,759407019371064967,291803558458345998)]
u=F(7,4); a0=1/(1-e); beta=(c-d)/(1-e)
K7=F(5599846886281208898725427468173385767431556053,5417061162504744415522843213079608981933593750)
r0=beta*F(2268000,M)/a0;r1=r0*F(1575,1095)
top=K7*(1+F(926977884,10**12))
low=r0*u*(u-1)**2/(a0*(r1+u)*(u-1+r1*(u*top-1))**2)
ref=[int(F(m,10**9)*K7*low*tick) for m in (759,1285)]
assert ref==[149656799,253371525]
a=[1000*int(s['score'])-ref[0]*p-ref[1]*(M-p) for s,p in zip(inputs,ev)]
base=(sum(a)//(216*M)+1,max(a[0::2])//M+1,max(a[1::2])//M+1)
assert base==(224201827084073,225001625411569,226886806759915)
assert [i for i,v in enumerate(a) if v==max(a)]==[71,179]
print("216 physical refunds and strict asymptotic ceilings",sum(ev),base,flush=True)
