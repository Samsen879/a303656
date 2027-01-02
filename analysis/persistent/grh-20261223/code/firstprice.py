"""Here: python3 -I -B -S code/firstprice.py check | cmp - code/receipts/firstprice_check.txt
Here: python3 -I -B -S code/firstprice.py price 105_105_4_43_2_97_40_251"""
from fractions import Fraction as F
from math import ceil,gcd,prod
from pathlib import Path
from array import array
from functools import cache
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radiallead import fk,fac,invI,ds,price,S
def read(tag):
    path=Path('code/receipts')/('firstprice_'+tag+'.csv')
    r,r0,u,z,c,p,j,m=map(int,tag.split('_'))
    if not path.is_file():path=Path('.work')/path.name
    h,*lines=path.read_text().splitlines()
    assert h==','.join(map(str,('first',r,u,c,p,z,u*j,m,S)))
    l=[1]+[f for f in fk.primes_upto(z) if f>=5 and r%f]
    direct={};d={}
    for line in lines:
        name,raw=line.split(',',1)
        if name=='price':
            a,b,*v=map(int,raw.split(','))
            assert (a,b) not in d and len(v)==11 and not v[0]
            d[a,b]=v
        else:
            q,a,b,y=map(int,raw.split(','))
            assert name=='direct' and (q,a,b) not in direct
            direct[q,a,b]=y
    assert set(d)=={(a,b) for a in l for b in l if a<=b}|{(-1,-1)}
    return l,d,direct

def verify():
    source='105_15_4_23_2_23_12'
    L,d,D=read(source+'_137')
    delta=array('I')
    delta.frombytes(Path('.work/firstsieve_'+source+'.bin').read_bytes())
    assert sys.byteorder=='little' and len(delta)==105*49*5
    n=49*105
    I=1<<44
    def cells(p):
        num=(p**4).bit_length()
        return num
    @cache
    def size(e):return sum(cells(p)*h for p,h in fac(e).items())
    small=[(v,min(48,size(v)),list(fac(v))) for v in range(1,2048,2) if max(fac(v),default=1)<=23]
    A=[[0]*105 for _ in range(49)]
    for a in range(105):
        for v,i,fact in small:
            if not (a*v%3) and gcd(2*a*v+1,105)==1:
                value=prod(1/invI(p) for p in fact if gcd(a,105)%p)
                A[i][a]+=int(F(value*I,v))
        for i in reversed(range(48)):A[i][a]+=A[i+1][a]
    def tabs(a,i):
        z=[delta[k*n+105*i+a]<<16 for k in range(5)]
        return [max(0,A[i][a]-sum(z)),*z,A[i][a]]
    k=len(L)
    checks=masks=0
    for q in fk.primes_upto(137)[25:]:
        N=Counter()
        w=[v for v in range(1,402,2) if min(fac(v),default=1000)>23 and max(fac(v),default=1)<=q]
        for e in range(1,4100,2):
            if max(fac(e),default=1)>q:continue
            t=[0]*(k+1)
            for f in w:
                row=tabs(q*e*f%105,max(0,48-size(q*e*f)))
                a=F(1,f*invI(f))
                for j,r in enumerate(row):t[j]+=int(r*a)
            j0=[0]+[i for i,l in enumerate(L) if i and not e%l]
            y=int(F(price(e)*I,(e*invI(e))**2))
            value=0
            for i in j0:
                for j in j0:
                    if i>j:continue
                    N[i,j]+=y*t[i]*t[j]
                    value+=(1+(i!=j))*y*t[i]*t[j]
            N[k,k]+=y*t[k]**2
            assert value==y*sum(t[i] for i in j0)**2
            masks+=1
        assert len(N)==k*(k+1)//2+1
        for (i,j),y in N.items():
            assert 0<y*S<=D[q,i,j]*q*q*I**3,(q,i,j,y,D[q,i,j])
            checks+=1
    print('finite short mass masks',masks,'positive entries',checks)
    for a in range(k+1):
        for b in range(a,k+1):
            if a<k and b==k:continue
            x,y=(-1,-1) if a==k else (L[a],L[b])
            assert sum(p for (q,i,j),p in D.items() if (i,j)==(a,b))<=d[x,y][1]
    # Direct subtable with the actual divisibility test for 2M+1.
    labels=0;w=Counter()
    for y in range(1,4096,2):
        for q in fk.primes_upto(137)[25:]:
            if max(fac(y),default=1)>=q:continue
            for M in (q*y,q*q*y):
                if M<4096 or M%3 or gcd(2*M+1,prod(fk.primes_upto(23)))>1:continue
                for e in ds(y):
                    w[q,e]+=F(1,M*invI(y));labels+=1
    val=sum(price(e)*f**2 for (q,e),f in w.items())
    assert val*S<=sum((1+(a!=b))*d[a,b][1] for a,b in d if a>0)
    print('with integer sieve',labels,'positive',len(w),'lower x1e18',int(val*10**18))

def show(tag):
    l,d,_=read(tag)
    def hi(v):return [ceil(F(z*10**18,S)) for z in v]
    z=d.pop((-1,-1))
    y=d[1,1]
    t=[sum((1+(a!=b))*v[j] for (a,b),v in d.items()) for j in range(11)]
    print(tag,'marks',len(l)-1,'entries',len(d))
    for name,v in [('base',z),('main',y),('refund',[x-w for x,w in zip(t,y)]),('upper',t)]:
        print(name,*hi(v[1:]),'sum to 24,28,40,64',*hi([sum(v[:s+1]) for s in (6,7,9,10)]))
if __name__=='__main__':
    if sys.argv[1]=='check':verify()
    else:
        for tag in sys.argv[2:]:show(tag)
