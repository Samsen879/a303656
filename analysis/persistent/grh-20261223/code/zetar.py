"""Here: python3 -I -B -S code/zetar.py after bash code/zetar.sh 18, 30 and 31
All arithmetic defining the enclosures uses integers and directed rationals.
"""
from pathlib import Path
from fractions import Fraction as F
from math import lcm,gcd,prod,factorial,ceil,isqrt,floor
from functools import lru_cache
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,expbounds,logbounds
from marginal import phi
root=Path(__file__).resolve().parent/'receipts'
q=1<<64
nlog=1<<52
def down(x,b=1<<160):return F(floor(b*x),b)
def up(x,b=1<<160):return F(ceil(b*x),b)
@lru_cache(None)
def lo(x):return down(logbounds(x,56)[0])
@lru_cache(None)
def hi(x):return up(logbounds(x,56)[1])
li,ls=lo(2),hi(2)
grid=(16,20,23,25)
def fixed():
    # 17 odd terms, floor divisions at each multiplication.
    assert 2*F(1,3)**35/(35*(1-F(1,9)))<F(1,nlog)
    err=1
    tot=0
    for n in range(1,34,2):
        assert err<=3
        tot+=2*(F(err,n)+1)
        for _ in range(2):err=(err+2)//3+2
    assert 32*(tot+1)<2**12
    assert F(2**31,q)+F(2*2**12,nlog)<F(1,10**9)
    assert (1+32)*nlog*2**(12+25)<2**128
    assert 11**15<=10**16 and F(3,2)*F(5,4)*F(7,6)<3
    assert 30*2**40<2**64 and 2**59>2**57
    assert 2*6*3*5*8<2000 and F(2000,2**200)<F(1,10**40)
    assert F(105,2)*(F(3,10**12)+F(1,10**40))<F('.00000000017')
    assert hi(960)<7 and hi(4)<2
    assert F(1,1-F(1,40))**2<2
    print('log unit & maximum absolute cost x1e12',nlog,ceil(10**12*(F(2**31,q)+F(2*2**12,nlog))))
def read(n):
    with open(root/f'zetar{n}.csv') as f:
        inp=csv.reader(f)
        t,k,allp,count,w=next(inp)
        assert t=='range' and int(k)==n and F(int(w),nlog)<=li<=ls<=F(int(w)+128,nlog)
        tab={}
        for row in inp:
            m,u,v,c,*V=map(int,row)
            assert (m,u,v) not in tab and len(V)==4
            assert all(x<=y for x,y in zip(V,V[1:]))
            tab[m,u,v]=(c,V)
    need={(m,u,v) for m in range(3,42,2) for u in range(1,m+1) if m%u==0 for v in range(1,m+1)
          if m%v==0 and (m==lcm(u,v) or u==v==1)}
    assert set(tab)==need
    print('read',k,allp,count,len(tab))
    return int(allp),int(count),tab
def direct():
    pa,pi,T=read(18)
    P=fk.primes_upto(1<<18)
    assert pa==len(P) and pi==sum(t%4==3 for t in P)
    full={i:[0,0,0] for i in T}
    # Independent orders on every prime, new real bounds for each price.
    D=1<<80
    for p in P:
        if p<=5 or p%4!=3:continue
        h,g=fk.periods(p)
        M=p//2
        a,b=M//h,M//g
        # Natural log at p/2^16, in [1,4) when needed. Fast fixed point integers.
        if p<2**16:f=D//p
        else:
            z=((p-2**16)*D)//(p+2**16)
            val,t=0,z
            for i in range(1,112,2):
                val+=2*(t//i)
                t=t*z*z//(D*D)
            assert t<=16
            f=((D+val)<<16)//(p*p)
        for (m,u,v),r in full.items():
            if M%m==a%u==b%v==0:
                r[0]+=1;r[1]+=f;r[2]+=D//p
    for key,(c,v) in T.items():
        k,h,plain=full[key]
        assert c==k
        for i,x in enumerate(v):
            assert abs(F(x,q)-F(h if i==0 else plain,D))<F(1,10**10)
    print('all short labels',sum(u[0] for u in full.values()))
@lru_cache(None)
def integral(j):
    # Compute E(y) by polynomial integration. I_n=int_0^1 t^(n-1)/(1+t)^2 dt.
    a,b=j*li,j*ls
    low=li+F(1,2);high=ls+F(1,2)
    da=db=F(1)
    J0,J1=li,ls
    for i in range(1,97):
        if i==1:r=s=F(1,2)
        else:
            r=(i-1)*J0-F(1,2);s=(i-1)*J1-F(1,2)
            J0,J1=F(1,i-1)-J1,F(1,i-1)-J0
        assert 0<r<=s<=F(1,i)
        da*=a/i;db*=b/i
        if i%2:low+=da*r;high+=db*s
        else:low-=db*s;high-=da*r
    gap=db*b/97**2
    assert gap<F(1,10**28)
    low=down(low-F(1,4*(1<<j)*a))
    high=up(high+gap)
    assert 0<low<high<hi(b)+2
    return low,high
def sqrtlo(x):
    return F(isqrt((x.numerator<<160)//x.denominator),2**80)
def enclosure(n,key,v,i):
    m,u,w=key;d=phi(m)*u*w
    assert d>=2
    y=1<<grid[i];limit=1<<n
    assert 65536<=y<=limit and n*li>=20
    a,b=integral(grid[i])
    P=F(v[i],q)
    H=hi(960*d)
    tail=F(y,limit)*(2+2*(1+n-grid[i])*ls)/(n*li)*(F('.507')/d+F('3.141')*H/sqrtlo(F(limit)))
    zeros=H/(sqrtlo(F(y))*grid[i]*li)
    # unramified powers are odd and >=3.
    powers=F(2*len(fac(30*m)),y)+F(4,1<<((grid[i]*2)//3))
    pole=1/(8*d*y*grid[i]*li)
    return (P-b/(2*d)-powers-zeros,P+F(1,10**9)+tail-a/(2*d)+zeros+pole)
def independent():
    # S={2,3,5}. p=7 mod 12 prime zeta constant via three Dirichlet series.
    N=200000
    X=[0]*3
    for t in range(1,60,2):
        if gcd(60,t)!=1:continue
        s=sum(q//i for i in range(t,60*N,60))
        f,g=1 if t%3==1 else -1,1 if t%4==1 else -1
        X[0]+=s*f;X[1]+=s*g;X[2]+=s*f*g
    err=F(16,60*N)+F(16*N,q)
    lower=lo(F(4,15));upper=hi(F(4,15))
    for a,sgn in zip(X,(1,-1,-1)):
        x=F(a,q)
        assert x>err
        if sgn==1:lower+=lo(x-err);upper+=hi(x+err)
        else:lower-=hi(x+err);upper-=lo(x-err)
    assert N>0
    W=0;E=F(1,2**32)
    for p in fk.primes_upto(1<<16):
        if p%12!=7:continue
        for k in range(3,23,2):
            W+=q//(k*p**k)
        E+=F(10,q)+F(2,p**23)
    return down(lower/4-F(W,q)-E),up(upper/4-F(W,q))
def endpoint():
    T=read(30)[2];U=read(31)[2]
    A=independent()
    print('abelian independent x1e9',floor(A[0]*10**9),ceil(A[1]*10**9))
    out={}
    ok=Counter()
    for key in sorted(T):
        c,W=T[key];d,V=U[key]
        assert d>=c and all(x<=y for x,y in zip(W,V))
        sub=[enclosure(n,key,v,i) for n,v in ((30,W),(31,V)) for i in range(4)]
        a=max(lo for lo,hi in sub);b=min(hi for lo,hi in sub)
        assert a<b
        if key==(3,1,1):assert a<A[0]<A[1]<b
        if b<0:ok['neg']+=1
        elif a>0:ok['pos']+=1
        else:ok['mix']+=1
        out[key]=a,b
        print('interval x1e9',*key,floor(a*10**9),ceil(b*10**9))
    print('overlaps',len(out),*sorted(ok.items()))
if __name__=='__main__':
    from collections import Counter
    fixed()
    direct()
    endpoint()
