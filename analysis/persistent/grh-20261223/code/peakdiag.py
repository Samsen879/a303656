"""Here: python3 -I -B -S code/peakdiag.py 3072 | cmp - code/receipts/peakdiag3072.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import prod,ceil,isqrt
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rowextra import table,entry,top,cuts,root,price,S
from charged import fk,floorroot
scale=10**18
assert 1<<64==S
assert tuple(top[:10])==(1,3,31,97,997,9973,99991,999983,9999991,99999989)
p=fk.primes_upto(79)
@cache
def wt(x):
    t=F(1)
    for i in range(11):
        for j in range(10):
            d=prod(p[1:1+i])*prod(p[11:11+j])
            if d<=x:t=max(t,F(4,3)**i*2**j)
    assert p[10]==31 and p[11]==37 and prod(p[11:21])>x
    return t
def up(t):
    return F(1+isqrt((t.numerator<<160)//t.denominator),1<<80)
def ceilcube(t):
    return floorroot(t-1,3)+1
def process(a,b,s,c,r):
    n,y,v,p=r
    if n==0:return [F()]*7
    q,h,g,D,C,W,G=entry(p)
    lo,hi=(1,*[z+1 for z in cuts])[c],(*cuts,(b<<30)//300001)[c]
    assert lo<=C<=hi and s>=4 and q>top[s]
    Qmin=top[s]+1;Dmax=(b<<30)//lo
    H=wt(Dmax//Qmin)*hi/((a<<30)*Qmin)
    assert price(s)==F(1,S) and W<=H
    gl=F(G,16)
    new_peak=W*(gl-1)
    old_peak=W*(gl**2-1)
    assert (v-1)<=S*old_peak<v
    m=n-1
    zl=F(y-v-m,S);zu=F(y-v,S)
    U=m*H
    gmax=min(F(ceilcube(41**3*Dmax),16),up(1+F(v*Dmax**2,S)))
    assert gmax>=gl>1
    yl=zl/(1+gmax)
    yh=zu*F(16,33)
    if m:yh=min(yh,up(U**2+U*zu)-U)
    assert 0<=yl<=yh
    return [old_peak+zl,old_peak+zu,new_peak+yl,new_peak+yh,old_peak,new_peak,zu*F(16,33)+new_peak]
def calculate(b):
    assert b in (3072,4096)
    sums=[[F()]*7 for _ in range(10)]
    k=people=0
    for a in range(1024,b,64):
        tab,_,_=table(a,a+64)
        for (s,c),r in tab.items():
            if s<4:
                sums[s][0]+=(r[1]-r[0])*price(s)
                sums[s][1]+=r[1]*price(s)
            else:
                k+=bool(r[0]);people+=r[0]
                for i,x in enumerate(process(a,a+64,s,c,r)):sums[s][i]+=x
    small=[sum(x[i] for x in sums[:4]) for i in range(2)]
    path=root/f'axiscoupon{b}_8.txt'
    data=path.read_text().splitlines()
    num=data.index('x1e18 price and increment (rounded inputs upper), saving (true endpoints)')
    g,*_,ls,us=map(int,data[num+1].split())
    assert g==0 and 0<=ls<=us
    low=small[0]-F(us,scale);high=small[1]-F(ls,scale)
    assert 0<=low<=high
    print('q>997 positive, peak count',people,k)
    print('x1e18 old_bounds new_bounds old_new_peak_down peak_only_up')
    print('low',int(small[0]*scale),ceil(small[1]*scale),int(low*scale),ceil(high*scale))
    tail=[sum(x[i] for x in sums[4:]) for i in range(7)]
    def out(row):
        return [int(x*scale) if i in (0,2,4,5) else ceil(x*scale) for i,x in enumerate(row)]
    for s in range(4,10):print(s,*out(sums[s]))
    print('sum_high',*out(tail))
    oa=small[0]+tail[0];ob=small[1]+tail[1]
    na=low+tail[2];nb=high+tail[3]
    print('total',int(oa*scale),ceil(ob*scale),int(na*scale),ceil(nb*scale))
    print('saved low high',int((oa-nb)*scale),ceil((ob-na)*scale),
          'fraction min x1e6',int(10**6*(1-nb/oa)))
    for r in data:
        f=r.split()
        if f[0]=='saving':smin,smax=map(int,f[1:])
    print('full saving incl low pairs lower',smin+int((tail[0]-tail[3])*scale))
if __name__=='__main__':calculate(int(sys.argv[1]))
