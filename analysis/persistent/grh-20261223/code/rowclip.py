"""Here: python3 -I -B -S code/rowclip.py check | cmp - code/receipts/rowclip.txt"""
from collections import Counter
from functools import cache
from fractions import Fraction as F
from math import gcd,prod,ceil,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from splitvariance import load, fk, fac, phi, divisors, logbounds, up, geom, R, floorroot
S=1<<24

def constants():
    j=256
    lo,hi=logbounds(2)
    assert F('.69')<lo<hi<F('.7') and j*lo>177
    assert F('2.1')*up(1,3)<3
    assert logbounds(225)[1]*(F(1,177)+F(1,2))<F('2.75')
    assert F('3.141')*(3+logbounds(960)[1]/177)+F(1,354)<10
    assert (1+j*hi/2)*F('1.296')<F('.459')*j
    assert (10+F('.507')/177)*F('.459')**3<1
    assert (1+j*hi/2)*F('1.296')<F('.46')*j
    assert F(9,2)*(1+F(8,25)*j*hi)**2<j*j/4
    assert F(6,7)-F(16,25)==F(38,175)
    assert F(25,21)-F(16,15)==F(13,105)
    def total(a,b,p):return up(-a*j,b)*j**p/(1-F(257,256)**p*up(-a,b))
    costs=[F(3157665900535,10**15),7*total(38,175,2),120*total(13,105,1),
           F(55,4*255**2),F(1,20*255),10*geom(256,1,12)]
    print('x1e15 up',*(ceil(x*10**15) for x in costs+[sum(costs)]))
    assert sum(costs)<F('.00375')
    nums=(Path(__file__).parent/'rowclip.hpp').read_text().split('bound[]={')[1].split('}')[0]
    a=list(map(int,nums.split(',')))
    assert len(a)==16
    for j,n in enumerate(a,23):
        assert n**25<=1<<(j*16)<(n+1)**25
    assert prod(fk.primes_upto(73)[11:])>1<<38
    print('integer tables and constants PASS')

@cache
def K(L):
    ps=fk.primes_upto(73)
    assert ps[11]==37 and L<=1<<38
    return max(F(4,3)**i*2**max(0,k-1)
               for i in range(11) for k in range(11)
               if prod(ps[1:1+i])*prod(ps[11:11+k])<=L)

def direct(j,u,v,n):
    X=1<<j;c=gcd(u,v);P=u*v;m=lcm(u,v)
    f=floorroot(1<<(16*j),25)//P
    B=F(4*X,5*j*P*phi(m)) if m<=1<<(2*j//5) else F(5*X,4*m*P)
    G=sum(min(d*e,(1<<(j//2))//lcm(d,e)) for d in divisors(u) for e in divisors(v))
    T=min(u,v,max(c,1+floorroot((27*P*P-1)//X,3)))
    r=max(0,K(X//c)*T-F(u*u+v*v,j**3*X)-F(G,200*j**5))
    t=max(0,n-B-f)
    a=P*t*t;b=(1<<((j+2)//3))*r*t
    return min(f,n),t,a,b,min(a,b)

def data(a,b):
    d={}
    for l in (R/f'rowclip_{a}_{b}.txt').read_text().splitlines():
        j,i,*r=map(int,l.split())
        assert (j,i) not in d and i in (0,1) and len(r)==17
        d[j,i]=r
    return d

def first():
    j=23;X=2**j
    count=Counter()
    ps=fk.inert_primes(10**7+1,2*X)
    for z,p in enumerate(ps):
        if not z%4096:fk.periods.cache_clear()
        M=p//2;h,g=fk.periods(p)
        if 2*(M//h*(M//g))**3<=p:continue
        for u in divisors(M//h):
            for v in divisors(M//g):
                if 2*(u*v)**3>p:count[u,v]+=1
    assert len(ps)==206709
    D=data(0,32)
    for i in [0,1]:
        r=D[j,i];terms=0;row=0;f=pos=linear=0;old=price=0;ma=(0,0,0,0)
        for (u,v),n in count.items():
            if (n>1)!=bool(i):continue
            row+=1;terms+=n
            z,t,a,b,c=direct(j,u,v,n)
            f+=z;pos+=t>0;linear+=b<a
            old+=a;price+=c
            if c>ma[0]:ma=(c,u,v,n)
        assert r[:5]==[row,terms,f,row-pos,pos] and r[7]<=linear<=r[7]+r[8]
        assert r[9]<=S*old<=r[10] and r[11]<=S*price<=r[12]
        assert ma[0]*S<=r[13] and ma[1:]==tuple(r[14:])
        print('direct',j,i,row,terms,f,pos,linear,ceil(S*price),ma[1:],'PASS')

def samples(a,b):
    D=data(a,b);t=load(a,b)
    assert set(D)=={(j,i) for (j,k) in t for i in (0,1)}
    tot=0
    for j in sorted({j for j,i in D}):
        rr=[D[j,i] for i in (0,1)]
        old=t[j,0];tot+=old[0]
        for i,r in enumerate(rr):
            rows,vis,f,base,n,z,w,lin,ties,l0,h0,l1,h1,ma,u,v,n0=r
            assert base+n==rows and w<=n and z<=n and lin+ties<=n and f<=vis
            assert 0<=l1<=h1<=h0 and 0<=l1<=l0<=h0 and ma<=h1
            assert (vis==rows if not i else vis>=2*rows)
            if ma:
                assert (n0==1)==(not i)
                _,_,_,_,val=direct(j,u,v,n0)
                assert ma>=val*S>0
        a1,b1=rr
        r=[a+b for a,b in zip(*rr)]
        assert (r[0],r[1])==(old[3],old[2])
        assert (r[0]<<100)<1<<128
        # Upper endpoint even against the old lower endpoint.
        assert r[12]<old[7]<<6
        assert r[12]**4<1<<(96+5*j)
        assert r[11]>0
        print(j,r[2],a1[4],b1[4],r[5],r[7],r[8],
              ceil(F(r[12],S)*up(-5*j,4)*10**9),
              ceil(F(r[12],old[7]<<6)*10**6),
              a1[11]*10**6//r[12],
              ceil(F(a1[12]*10**6,r[11])))
    return tot

if __name__=='__main__':
    mode,=sys.argv[1:]
    if mode=='first':first()
    else:
        assert mode in ('constants','short','check')
        constants()
        if mode!='constants':
            print('j freehits active1 active2 cleared linear ties ratio up x1e9 new/old up x1e6 singleton share lo hi x1e6')
            x=samples(0,32)
            if mode=='check':
                x+=samples(32,256)
                assert x==10575634156
            print('positions',x,'PASS')
