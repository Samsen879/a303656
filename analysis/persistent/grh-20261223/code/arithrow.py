"""Here: python3 -I -B -S code/arithrow.py"""
from pathlib import Path
import sys
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm,prod,ceil
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from axiscut import record,sigma
from rays import price,invI,ds,fk,mu
from cost39 import cap,inflate
@lru_cache(None)
def H(x,b,z):
    # count odd n with x/2 <= bn < x and (2bn+1,z)=1
    assert x%2==0 and b%2 and z%2
    L=(x//2-1)//b;R=(x-1)//b
    total=0
    for t in ds(z):
        if gcd(t,b)!=1:continue
        a=-pow(2*b,-1,t)%t
        if a%2==0:a+=t
        total+=mu(t)*((R-a)//(2*t)-(L-a)//(2*t))
    return total
def masses(x,Q,r,z):
    assert x>z and x%2==0
    h={u:H(x,Q*u,z) for u in ds(r)}
    rr={s:sum(mu(t)*h[t*s] for t in ds(r//s)) for s in ds(r)}
    assert sum(rr.values())==h[1] and min(rr.values())>=0
    return rr
def row(v,x,z):
    p,q,h,g,D,r=v
    assert x<p<2*x
    Q=D//r
    C=(p//2)//D
    n=gcd(h,g)
    B=F(cap(D,h,g))**2
    S=masses(x,Q,r,z)
    L=sum(F(price(e),e) for e in ds(r))
    unit=F(Q,x)
    values=[]
    for u in (0,1):
        w=B if u else F(1)
        h0={d:min(w,cap(D,h,g)*sigma(v,d)) if u else F(1) for d in ds(r)}
        m={s:max(d*invI(d)*h0[d] for d in ds(s)) for s in ds(r)}
        A=sum(S[s]*m[s] for s in S)*unit
        assert A<=w*L and A<=w*(L/4+F(invI(r),C))
        assert A<=sum(h0[d]*invI(d) for d in ds(r))
        assert w>0
        values.append((A,w*L))
    return values
def test():
    tests=0
    for x in (128,256,512,1024):
        for q in (3,5,7,11,17):
            for r in range(1,x//q+1,2):
                if r%q==0:continue
                for z in (1,3,15,105):
                    h=masses(x,q,r,z);direct=Counter()
                    for k in range(1,(x-1)//q+1,2):
                        if q*k>=x//2 and gcd(2*q*k+1,z)==1:
                            direct[gcd(k,r)]+=1
                    assert all(v==direct[s] for s,v in h.items())
                    tests+=1
    print('exact residue masses',tests,'PASS')
    checked=0
    for j in range(9,15):
        x=1<<j
        rows=[record(p) for p in fk.inert_primes(x,2*x)]
        for v in rows:
            p,q,h,g,D,r=v
            Q=D//r
            a=row(v,x,105)
            z=0;u=0
            for p1,q1,h1,g1,D1,r1 in rows:
                if Q==D1//r1:
                    e=gcd(r,r1);w=e*invI(e)
                    z+=w
                    u+=w*min(cap(D,h,g)**2,cap(D,h,g)*sigma(v,e))
                    checked+=1
            assert F(Q,x)*z<=a[0][0] and F(Q,x)*u<=a[1][0]
    print('all ordered pairs in each small Q group',checked,'PASS')
def sample():
    x=1<<39;R=0
    counters=[0]*6
    for p in range(x+3,x+32768,4):
        if not fk.is_inert(p):continue
        v=record(p);R+=1
        prev=None
        for h,z in enumerate((1,105,15015)):
            c=row(v,x,z)
            if prev is not None:assert all(c[i][0]<=prev[i][0] for i in (0,1))
            prev=c
            for i,(a,b) in enumerate(c):
                counters[h*2+i]+=ceil(10**9*a/b)
    print('samples right of 2^39',R,'mean price ratios up x1e9',*(ceil(F(t,R)) for t in counters))
def analytic():
    # log 2 in (.69,.694), upper log 3<1.1
    z=F(1,3)
    assert F('.69')<2*(z+z**3/3+z**5/5)
    assert 2*(z+z**3/3+z**5/5+z**7/(7*(1-z*z)))<F('.694')
    a=F(1);s=F(1)
    for k in range(1,10):
        a*=F(11,10*k);s+=a
    assert s>3
    logj=F('.694')*11
    assert (1+logj)/2048<=F('.005')
    assert F('.69')*(F(127,128)-F(7,2048))>F('.681')
    assert F(11,60)+F(21,40)<F('.709')
    assert -1+F('.005')+F('.70')-F('.681')+F('.709')<F(-1,4)
    for j,c in zip((2048,4096,65536,1<<32),('2.74','3.74','13.26','2484')):
        logjup=F('.694')*(j.bit_length()-1)
        m=4*(logjup+F(7,4))/(1+F('.138')*j)
        assert ceil(m*10**9)*F(c)**2<10**9
        print('C>=X^.2, j>=',j,'factor up x1e9',ceil(m*10**9))
        if j>65536:continue
        P=1;J=F(1)
        for l in fk.primes_upto(65536)[1:]:
            if P*l>=1<<j:break
            P*=l;J*=F(l,l-1)
        assert J<=F('.69')*(j.bit_length()-1)+F(7,4)
        assert P*l>=1<<j
    print('constants and odd initial prime products to 65536 bits PASS')
if __name__=='__main__':
    analytic();test();sample()
