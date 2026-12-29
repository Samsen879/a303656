"""Here: python3 -I -B -S code/colorcheck.py small | cmp - code/receipts/colorsmall.txt"""
from fractions import Fraction as F
from math import ceil,isqrt,prod,lcm
from itertools import product
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from earlycaps import R,fk
from divcheck import divisors
from moments import fac
def sample():
    X=1<<23;T=X*23//16
    a=[0]*9;b=a.copy();n=0
    for p in range(10000003,10500001,4):
        if not fk.is_inert(p):continue
        n+=1
        M=p//2;ds=divisors(M)
        h,g=fk.periods(p)
        A=[i for i in ds if pow(9,M//i,p)==1]
        B=[i for i in ds if pow(25,M//i,p)==1]
        assert sorted(A)==sorted(divisors(M//h)) and sorted(B)==sorted(divisors(M//g))
        w=(X<<32)//p
        def push(t,low,units):
            if not low:return
            t[5]+=1;t[6]+=len(low);t[7]+=sum(low)*w
            t[8]+=(sum(low)+len(low)*units)*(w+1)
        lo=[]
        for u in set(A)&set(B):
            if u**6<=X:continue
            a[0]+=1
            if 300001*u>X:continue
            a[1]+=1;cnt=len(lo)
            for s in ds:
                if s%u==0 and u*u*s>T and s*3<=X:
                    k=sum(q>31 for q in fk.factorize(s//u))
                    lo.append(3**(9-k)*4**k*u)
                    a[3]+=s==u
            a[2]+=len(lo)>cnt
            a[4]+=len(lo)==cnt
        push(a,lo,0)
        lo=[]
        for u,v in product(A,B):
            if 20000*(u*v)**2<=X:continue
            m=lcm(u,v);b[0]+=1;b[1]+=1;cnt=len(lo)
            for s in ds:
                if s%m or u*v*s<=T:continue
                if (m*u*v>T and m==s) or (m*u*v<=T and 3*s<=X):
                    lo.append(isqrt((u*v)<<40))
                    b[3]+=s==m
            b[2]+=len(lo)>cnt
            b[4]+=len(lo)==cnt
        push(b,lo,1)
    data=[23,n]+a+b
    assert data==list(map(int,(R/'colorrows_0_1_10500000.txt').read_text().split()))
    print('direct power tests PASS',*data)
def combinatorial():
    # Exhaustively test the proper-quotient bound at all odd D through 32767.
    # Complementary factors <= max(second-largest prime with multiplicity, D^(1/3))
    # always suffice under the strict hypotheses.
    tested=0;least=None
    for d in range(3,32768,2):
        f=fac(d);A=[q for q in f for _ in range(f[q])]
        if len(A)<2:continue
        A.sort()
        emax=A[-2]**3
        h=max(d,emax)
        weight=prod(F(4,3) if l<=31 else 2 for l in f)
        cost=F()
        for e in divisors(d):
            if e<d and (d//e)**3<=h:
                cost+=F(4,3)**sum(l>31 for l in f if not e%l)
        assert 3*cost>=weight
        least=min(least or (3*cost/weight,d),(3*cost/weight,d))
        tested+=1
    print('proper quotients',tested,'min',*least)
    n=0;best=None
    # Partitions of 40/48 into multiples of 1/48 at most 11/48. Keep the critical
    # interval [1/32,.33). For each part one out of three colours is omitted.
    def rec(total,maxi,weights,poly):
        nonlocal n,best
        if not total:
            n+=1
            v=F(sum(poly[2:16]),3**len(weights))
            assert v>=F(1,12)
            if not best or v<best[0]:best=(v,weights)
            return
        for i in range(1,min(total,maxi)+1):
            rec(total-i,i,weights+(i,),[2*x+y for x,y in zip(poly+[0]*i,[0]*i+poly)])
    rec(40,11,(),[1])
    print('partitions, min',n,*best)
def inverse(H,T,m):
    # Odds d in (T/m,H]. The logarithmic integral begins at the first odd.
    n=(H*m)//(T+2*m)
    return max(0,n.bit_length()-1)*693
def mainlow(j):
    X=1<<j;T=X*j//16
    S=1<<64
    U=V=0
    # Partial main terms, J(ck)>=J(k). 1/phi(md)>=1/(d phi(m)).
    for u in range(3,min(4001,X//300001+1),2):
        if u**6>X:
            fact=fk.factorize(u)
            phi=u
            for l in fact:phi=phi//l*(l-1)
            hh=inverse(X//(3*u),T,u**3)
            U+=S*hh//(2000*u*phi)
    for k in range(1,65536,2):
        a=fac(k)
        phi=k
        for p in a:phi=phi//p*(p-1)
        w=(1<<len(a))*(1<<20)*S
        z=(1+isqrt(k<<40))*phi
        for c in (1,3,5,7):
            if c*k>X or 20000*(c*c*k)**2<=X:continue
            m=c**3*k**2
            hh=2000 if m>T else inverse(X//(3*c*k),T,m)
            V+=w*hh//(z*c*c*2000)
    return F(3*U,2*j*S),F(1664*V,2000*j*S)
def full():
    total=0;best=[F()]*3;num=0
    print('j n U,V terms and empty lifts; values ceil x1e12, partial main floor x1e12, ratios ceil x1e6')
    for i,k in [(0,32),(32,256)]:
        old=(R/f'dualrows_{i}_{k}_0.txt').read_text().splitlines()
        new=(R/f'colorrows_{i}_{k}_0.txt').read_text().splitlines()
        for row,base in zip(new,old,strict=True):
            j,n,*r=map(int,row.split())
            p,z,*d=map(int,base.split())
            assert (j,n)==(p,z) and len(r)==18 and j==23+num
            total+=n;num+=1
            a,b=r[:9],r[9:]
            assert a[0]==d[1]+d[5] and b[0]==d[9]
            assert b[1]==b[0] and b[5]<=d[8] and a[5]<=d[0]+d[4]
            for x in (a,b):
                assert x[0]>=x[1]==x[2]+x[4] and x[6]>=x[2]>=x[5]>0
                assert x[3]<=x[6] and 0<x[7]<x[8]
            u=F(3*a[8],19683<< (j+32));v=F(1664*b[8],1000<< (j+52))
            l,h=mainlow(j)
            assert l*h>0
            ratios=[u/l,v/h,(u+v)/(l+h)]
            best=[max(s,t)for s,t in zip(ratios,best)]
            assert all(t**10<1<<j for t in ratios)
            print(j,n,a[6],b[6],a[4],b[4],ceil(u*10**12),ceil(v*10**12),
                  int(l*10**12),int(h*10**12),*(ceil(10**6*t) for t in ratios))
    assert num==16 and total==10575634156
    print('total',total,'max ratios ceil x1e6',*(ceil(10**6*t)for t in best))
if __name__=='__main__':
    if sys.argv[1]=='small':sample();combinatorial()
    else:full()
