#!/usr/bin/env python3
"""From here: python3 -I -B code/stress_sum.py .work/stress_sum .work/coarse20.txt .work/coarse100.txt"""
from collections import Counter,defaultdict
from math import ceil,lcm
from fractions import Fraction as F
from pathlib import Path
from subprocess import check_output
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fac,fk,divisors,fee,multiplier,inflation
from staircap import b
from log_gap import log_int
from ordinary_check import show

U=1<<64


def allow(q):
    bound=next(v for lim,v in [(3,685),(7,342),(13,158),(31,101),(97,70),(251,43),(997,27),(10000,21)] if q<=lim)
    return F(bound,1000)


def reserve():
    P=F(1)
    assert log_int(2,30)[0]>F(69,100) and log_int(3,30)[0]>F(109,100)
    primes=fk.primes_upto(10000)[1:]
    for q in primes:
        x=max(F(109,100),F(69,100)*(q.bit_length()-1))
        # U^8 <= q^3 D / ((64 x)^8 P(q,0)^4); keep a lower binary endpoint for P.
        assert q**3*10**12<(allow(q)*64*x)**8*P**4
        z=P*(1+inflation(q)*F(3*q-1,(q-1)**2))
        P=F(int(z*2**48),2**48)
    print("verified U caps",len(primes),primes[-1])


def parse(txt):
    lines=txt.splitlines()
    typ,count,num,w,x,m,k=lines[0].split()
    assert typ=='input' and (w,x,m,k)==('60','92','64','1023')
    table={}
    for a in lines[1:]:
        typ,q,*values=a.split()
        q=int(q)
        assert typ=='row' and q not in table and 3<=q<=10000 and q in fac(q)
        table[q]=v=tuple(map(int,values))
        assert len(v)==5 and min(v)>=0 and v[0]>=v[1] and v[0]>0
    assert sum(v[0] for v in table.values())==int(num)<=int(count)
    return int(count),int(num),table


def small(exe,lo,hi,B):
    count,num,table=parse(check_output([exe,str(lo),str(hi),str(B)],text=True))
    ps=[p for p in fk.inert_primes(7,hi) if p>lo]
    assert len(ps)==count
    rows=defaultdict(list)
    for p in ps:
        if max(fac((p-1)//2))<=B:rows[fk.top_prime(p)].append(Cell(*fk.periods(p)))
    assert set(rows)==set(table)
    truncated=False
    for q,cells in rows.items():
        diag=real=pairs=F(0)
        cross=Counter()
        weights=defaultdict(list)
        for a in cells:
            w=F(inflation(a.r),a.H)*(1-allow(q)*F(a.H,a.D))
            z=int(w*2**60)
            diag+=int(F((z*z>>28)*a.r*multiplier(q),inflation(a.r)*2**28))
            real+=ceil(U*fee(a,a))
            for d in divisors(a.r):
                if d<=1023:weights[d].append(z)
                else:truncated=True
        for d,values in weights.items():
            t=sum(values)**2-sum(x*x for x in values)
            pairs+=int((t>>28)*multiplier(q)*b(d)/2**28)
        assert table[q]==(len(cells),sum(t.H<t.D for t in cells),diag,pairs,real)
        if hi<=8000:
            direct=sum(multiplier(q)*inflation(lcm(a.r,c.r))*F(1,lcm(a.r,c.r))*
                (F(a.D,a.H)-allow(q))*(F(c.D,c.H)-allow(q))/(a.L*c.L) for a in cells for c in cells)
            assert diag+pairs<=direct*U
    print("verified small",lo,hi,B,count,num,truncated)


def show_results(files):
    total=0
    for file in files:
        count,num,tab=parse(Path(file).read_text())
        n,d,c,a=[sum(z[j] for z in tab.values()) for j in (1,2,3,4)]
        print(Path(file).name,count,num,n,len(tab),'max q',max(tab))
        print("2^-64",d,c,a)
        print("floors diag,pair,sum x10^15",*(v*10**15//U for v in [d,c,d+c]),"B diag upper",show(F(a,U)))
        total+=c+d
    print("sum for disjoint panels x10^15",total*10**15//U,"threshold crossed",F(total,U)>F(97,1000)**2)
    return F(total,U)


if __name__=="__main__":
    assert __debug__
    reserve()
    for p in [(1000,7500,100),(4000,22000,167),(200000,240000,503),(1500000,1515000,10000),(2200000,2210000,1250)]:
        small(sys.argv[1],*p)
    if len(sys.argv)>2:show_results(sys.argv[2:])
