"""Audit every loaded band using independent slice windows and quadratic comparisons."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
from math import ceil,floor,gcd
from pathlib import Path
import sys

src=Path("sources/2014/replay.py").read_text()
d={}
sys.argv=["factor-independent","sources/2014/protected.py"]
exec(src.split("for c,want in ((1,23),(-1,22)):")[0],d)
old_window,old_decide,old_partition=d["slice_form"],d["decide"],d["partition"]
T=d["T"]
trace=Counter()

def reference_window(line,k,lo,hi,N):
    a,b=line
    if lo==hi:
        n=Q(k,a+b*lo)
        if n<N or n.denominator!=1 or (lo*n).denominator!=1:
            return None
        return int(n),int(lo*n),0,0,0
    assert k>0 and b
    A,B=-Q(a,b),Q(k,b)
    x,y=sorted(((lo-A)/B,(hi-A)/B))  # open window in 1/n
    if y<=0:
        return None
    L=max(N,floor(1/y)+1)
    H=ceil(1/x)-1 if x>0 else None
    h=gcd(a,b)
    if k%h:
        return None
    step=abs(b)//h
    phase=(k//h*pow(a//h,-1,step))%step if step>1 else 0
    L+=(phase-L)%step
    if H is not None and L>H:
        return None
    return L,int(A*L+B),step,int(A*step),None if H is None else (H-L)//step

def window(line,k,lo,hi,N):
    a=old_window(line,k,lo,hi,N)
    assert a==reference_window(line,k,lo,hi,N),(line,k,lo,hi,N,a)
    trace["feasible" if a is not None else "empty"]+=1
    return a

@cache
def power_z(e):
    if e==0:
        return 1,0
    a,b=power_z(e-1)
    return -b,a+b*T

def exact_cmp(terms,boundary):
    a=b=0
    for e,k in terms:
        x,y=power_z(e)
        a+=k*x
        b+=k*y
    A=2*a+b*T-2*boundary
    B=b
    if not B:
        return (A>0)-(A<0)
    # Sign of A-B sqrt(T^2-4), using squared integer comparisons.
    if A>=0>B:
        return 1
    if A<=0<B:
        return -1
    square=A*A-B*B*(T*T-4)
    return ((square>0)-(square<0))*(1 if A>0 else -1)

def decide(terms,error,mode):
    terms=tuple(terms)
    answer=old_decide(terms,error,mode)
    trace[f"{mode} interval"]+=1
    if answer is not None:
        if mode=="unit":
            assert exact_cmp(terms,answer+error)>0
            assert exact_cmp(terms,answer+1-error)<0
        else:
            assert exact_cmp(terms,error if answer>0 else -error)==answer
    return answer

def partition(rows,lo,hi):
    a=old_partition(rows,lo,hi)
    # Generic H91 rows have slopes 1 or 2 and integer intercepts.
    # Crossings of signed absolute lines have denominator at most 4.
    cuts=sorted({lo,hi}|{Q(k,h) for h in range(1,5)
        for k in range(floor(lo*h)+1,ceil(hi*h))})
    assert a==sorted(list(zip(cuts,cuts[1:]))+[(x,x) for x in cuts[1:]])
    trace["cell"]+=len(a)
    return a

d.update(slice_form=window,decide=decide,partition=partition)
for c,want in ((1,23),(-1,22)):
    data=[((0,0),24),((-1,1),-T),((-2,2),1),((1,0),c)]
    assert d["check_slice"]((-1,1),1,Q(1),Q(2),64,data,(2,0),1,"unit")== (want,True)
# Every shipped band and threshold is exercised with the audited checks.
ledger=[]
for l in range(4,129):
    hi=l+1
    for N in (64,128,256):
        try:
            out=d["certify"](Q(l),Q(hi),N)
            break
        except d["Failure"]:
            trace["retry"]+=1
    else:
        raise AssertionError((l,hi))
    ledger.append((hi,N,*out))
assert ledger[-1]==(129,256,12,39,152,76,0)
assert len(ledger)==125 and sum(row[2] for row in ledger)==1500
assert sha256(repr(ledger[:-1]).encode()).hexdigest()=="1409d07c1b83c1138bb351bf5a1ebf25d85d31b02d7d3d7f613ecf2f71091bf8"
print("all",len(ledger),"loaded bands",sorted(Counter(r[1] for r in ledger).items()))
print("low-slice and exact quadratic checks",sorted(trace.items()))
