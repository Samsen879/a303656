"""Here: python3 -I -B -S code/sharedpart.py code/receipts 15015 251 8"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil,gcd,prod
from itertools import groupby
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mainterm import fk
B=1<<100
C=1<<144
def up(x,y):
    assert x>=0 and y>0
    return (x+y-1)//y
def read(root,R,P,u):
    f=root/f'sharedpart_{R}_{P}_{u}.txt'
    k,*r=f.read_text().splitlines()
    t,m,p,w,z,n=k.split()
    assert t=='table' and list(map(int,(m,p,w,z,n)))==[R,P,u,40*u+1,len(r)//2]
    assert R%15==255255%R==0 and 31<=P<=5000 and len(r)%2==0
    d={}
    for a,b in zip(r[::2],r[1::2]):
        g,*v=map(int,a.split());h,*y=map(int,b.split())
        assert g==h and len(y)==len(v)==40*u+1
        for col,bits in [(v,123),(y,64)]:
            assert all(0<=b<=a<1<<bits for a,b in zip(col,col[1:]))
        d[g]=(v,y)
    assert list(d)==[g for g in range(1,R+1) if R%g==0]
    return d

def groups(P,u,E=20):
    assert 16<=E<23 and P<1<<E
    primes=fk.primes_upto(1<<E)
    for b,seq in groupby((p for p in primes if p>P),lambda p:(p**u).bit_length()):
        v=list(seq)
        s=sum(up(2*B,p) for p in v)
        assert s<B
        yield b,s,up(s+up(B,v[0]),2),sum(up(B,p*p) for p in v),v[0]
    for j in range(E,255):
        t=1<<j
        h=1<<min(10,j//4)
        s=up(2*B*(100*h+162),j*100*h)
        y=up(s+up(B,t),2)
        w=up(B*(722*h+1530),j*t*h*1000)
        assert y<=s<B
        yield (j+1)*u,s,y,w,t

def price(v,a,gs):
    t=[x<<56 for x in a]
    m=[up(x<<56,3) for x in v]
    n=len(a)
    for b,s,y,w,z in gs:
        # delta = shift(s*T + y*delta), saturating the lower end.
        step=[up(s*t[0],B-y)]*min(n,b+1)
        for i in range(1,n-b):
            step.append(up(s*t[i]+y*step[i],B))
        t=[x+a for x,a in zip(t,step,strict=True)]
        # q^a in D contributes no inflation. Bound positive powers 1,2 and >=3.
        r=up(t[0],z*(z-1))
        U=up(w*(t[0]+up(t[0],z)+r)**2,1<<156)
        for i in range(min(b+1,n)):m[i]+=U
        for i in range(b+1,n):
            a=t[i-b]+up(t[max(0,i-2*b)],z)+r
            m[i]+=up(w*a*a,1<<156)
    assert len(m)==n and len(t)==n
    return m
def dist(g,u):
    n=u*40;x={0:B}
    k=1
    for p in [3,5,7,11,13,17]:
        if g%p:continue
        k*=p
        b=(p**u).bit_length()
        I=F(4,3)
        v={b:I*(p-I)/(p*p)}
        a=2
        while a*b<n:
            v[a*b]=I*(p-1)/p**(a+1)
            a+=1
        v[n]=I/p**a
        assert sum(v.values())==v[b]+I/p**2
        y={}
        for i,r in x.items():
            for j,s in v.items():
                z=min(n,i+j)
                y[z]=y.get(z,0)+ceil(r*s)
        x=y
    assert k==g
    return x

def calc(root,R,P,u):
    gs=list(groups(P,u))
    d=read(root,R,P,u)
    fees={}
    print('wheel',R,P,u,'groups',len(gs),'units 1e-18')
    for g,(v,a) in d.items():
        z=price(v,a,gs)
        t=dist(g,u)
        fees[g]=up(sum(w*z[u*40-i] for i,w in t.items())*10**18,B*C)
        print('rad',g,fees[g])
    for h in fees:
        y=sum(v for g,v in fees.items() if not h%g)
        print('all divisors of',h,y)
    return fees
if __name__=='__main__':
    root=Path(sys.argv[1])
    calc(root,*map(int,sys.argv[2:]))
