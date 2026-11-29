#!/usr/bin/env python3
"""Exact whole-target audit at n3379129346, Python standard library only.
Norm membership is found by direct square-pointer search rather than factoring.
Factorization of the 15 found norm rows only characterizes restricted certificates.
"""
from math import isqrt,gcd,prod
from pathlib import Path
import json,time
N=3379129346
HERE=Path(__file__).resolve().parent

def powers(b):
    x=1;out=[]
    while x<N:out.append(x);x*=b
    return out

def square_pair(r):
    a=0;b=isqrt(r)
    while a<=b:
        s=a*a+b*b
        if s==r:return a,b
        if s<r:a+=1
        else:b-=1
    return None

def factors(n):
    ans=[];p=2
    while p*p<=n:
        e=0
        while n%p==0:e+=1;n//=p
        if e:ans.append((p,e))
        p=3 if p==2 else p+2
    if n>1:ans.append((n,1))
    return ans

def atom(n):
    ff=factors(n)
    K=[p for p,e in ff if p not in (2,5) and e%2]
    return len(K)<=1 and all(p%4==1 for p in K)

T=time.monotonic()
rr=[(c,d,N-a-b) for c,a in enumerate(powers(3)) for d,b in enumerate(powers(5)) if a+b<N]
assert len(rr)==280
norms=[];allG=[];allF=[]
for c,d,r in rr:
    pair=square_pair(r)
    if pair is None:continue
    ff=factors(r);K=[p for p,e in ff if p not in (2,5) and e%2]
    assert len(K)>1 and all(p%4==1 for p in K)
    edges=[]
    for C,D,R in rr:
        if C==c or D==d:continue
        h=gcd(r,R)
        if not 1<h<min(r,R):continue
        if sum(h%p!=0 for p in K)>1:continue
        record=[c,d,C,D,r,R,h]
        allG.append(record);edges.append(record)
        if atom(h) and atom(r//h):allF.append(record)
    norms.append({'c':c,'d':d,'r':r,'square_pair':pair,'K':K,'factors':ff,'edges':edges})
assert len(norms)==15
assert len(allG)==2 and len(allF)==1
assert min(x[-1] for x in allG)==894
assert min(x[-1] for x in allF)==7858
assert N==26544**2+51716**2+3**6+5**2
assert N==21243**2+53655**2+3**11+5**11
out={'n':N,'labels':len(rr),'distinct_weights':len(set(x[2] for x in rr)),'norms':norms,'G1_edges':allG,'F_edges':allF,'minG1':894,'minF':7858,'elapsed_seconds':time.monotonic()-T}
(HERE/'sharp_double_axis_independent.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
