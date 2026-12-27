#!/usr/bin/env python3
"""Here: python3 -I -B code/selected.py .work/selected code/receipts/selected.txt"""
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import ceil
from subprocess import check_output
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,Cell,fee,bounds
from compress import proposed2
from compress_check import upper,unpack
from linear import primitive,R,Y,P

def read(text,start,end):
    data=text.splitlines()
    l,h,p=map(int,data[0].split())
    assert (l,h)==(start,end)
    ans=Counter()
    for row in data[1:]:
        q,a,b,n=map(int,row.split())
        x=Cell(a,b)
        assert n>0 and x.ell==q and p>=n and x not in ans
        ans[x]=n
    assert sum(ans.values())<=p
    return p,ans

def small(exe):
    for a,b in ((3,200),(3,2000),(5000,12000),(3,24000),(74000,80500),(1993000,2000000)):
        full=[Cell(*fk.periods(p)) for p in fk.inert_primes(7,b) if p>a]
        qs=sorted(set(x.ell for x in full))[::2]
        w=check_output([exe,str(a),str(b),*map(str,qs)],text=True)
        n,c=read(w,a,b)
        assert n==len(full) and c==Counter(x for x in full if x.ell in qs)
        print('test',a,b,n,len(qs),sum(c.values()))

def main(exe,path):
    small(exe)
    z=primitive(R/'native200.csv',200001)+primitive(R/'native300.csv',300001)
    qs=sorted(x.ell for x in z)
    assert qs==[59,109,701,5801,10663,221707] and sum(z.values())==6
    n,c=read(Path(path).read_text(),P,Y)
    assert n==10336320 and set(x.ell for x in c)==set(qs)
    raw=defaultdict(lambda:[0]*3)
    grid=10**30
    def charge(y,x,count):
        price=fee(y,x)
        k2=proposed2(y,x)
        assert 0<price**2<=k2
        return (count,count*ceil(price*grid),count*upper(k2*grid**2))
    def put(q,t):
        for i,v in enumerate(t):raw[q][i]+=v
    for x,j in z.items():
        put(0,charge(x,x,j*j))
        for y,k in c.items():
            if y.ell==x.ell:put(x.ell,charge(y,x,j*k))
    print('per q: count, (9) upper, K upper x 10^30')
    for q in [0]+qs:print(q,*raw[q])
    assert sum(raw[q][0] for q in qs)==16810
    l,d=[sum(raw[q][i] for q in qs) for i in (1,2)]
    rates=(raw[0][1]+2*l,raw[0][2]+2*l,raw[0][2]+2*d)
    print('additional (9), P, norm^2 x 10^30',*rates)
    print('lower amounts',*[i-2*16810-6 for i in rates])
    assert 16337561241406*10**10<=rates[1]<=16337563631080*10**10
    head=bounds(path=R/'ex400.txt')[0][1]
    header,stat,t,s=unpack((R/'comp400.txt').read_text())
    assert header==(P,Y,10336320)
    norm2=sum(v[1] for v in s.values())+F(rates[2],grid)
    r=upper(norm2*10**30)
    direct=head+F(rates[0],grid)
    exp=F(2790843004144,10**15)+F(rates[1],grid)
    print('norm^2, norm, direct, upper with exp x 10^15',ceil(norm2*10**15),r,ceil(direct*10**15),ceil(exp*10**15))
    threshold=F(4120915,10**8)
    lo,hi=0,30000000
    while hi-lo>1:
        j=(lo+hi)//2
        rr=F(j,10**9)
        val=rr+2*F(r,10**15)*F(upper(rr*10**30),10**15)+F(rates[1],grid)
        if val<=threshold:lo=j
        else:hi=j
    rr=F(lo,10**9)
    radius=F(upper(rr*10**30),10**15)
    cap=rr+2*F(r,10**15)*radius+F(rates[1],grid)
    print('threshold x 1e9, sqrt, total x 1e15',lo,int(radius*10**15),ceil(cap*10**15))
    assert cap<=threshold

if __name__=='__main__':
    assert __debug__
    main(*sys.argv[1:])
