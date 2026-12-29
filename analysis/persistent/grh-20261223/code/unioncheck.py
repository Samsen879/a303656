"""Here: python3 -I -B -S code/unioncheck.py | cmp - code/receipts/unioncheck.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import prod,gcd,lcm
from random import Random
from collections import defaultdict,Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diagcheck import root,fk,inflate
from functools import lru_cache

def parameters():
    x=(root/'bare4096.txt').read_text().splitlines()[0]
    y=(root/'front_1024_4_12.txt').read_text().splitlines()[1:]
    A=F(int((root/'cellprice_16_64.txt').read_text().splitlines()[-2].split()[3]),10**15)
    assert A==F('.002711200935855')
    ts=[int(z)*10000+623090000-652790895 for z in x.split()[-4:]]
    assert min(ts)==94337679105
    us=[int(r.split()[2])*10000 for r in y]
    for i,c in enumerate([ts,us]):
        print('t x1e12',*c)
        for d in range(1,2+2*i):
            Z=[(F(t,10**12)**2-d*d*A)*10**8 for t in c]
            assert min(Z)>0 and all(z>int(z) for z in Z)
            print('Z x1e8',d,*map(int,Z))
    p=F('3.176615e-9')/(F('.02316964')-F('.004552321'))**2
    assert p<F('.0000092')
    print('probability upper x1e12',int(10**12*p)+1)
    for d,a,b,v in [(100,515,515,265),(100,515,718,515),(30,548,849,720),(20,571,1000,1000)]:
        assert (a-500)*d>=1416 and b*b>=v*1000
    assert F(1,1<<40)+2<F('1.416')**2
@lru_cache(None)
def divs(u):
    w=[1]
    for l,b in fk.factorize(u).items():w=[v*l**k for v in w for k in range(b+1)]
    return sorted(w)
@lru_cache(None)
def I(d):return inflate(d)
@lru_cache(None)
def J(d):return d/I(d)-sum((J(v) for v in divs(d) if v<d),F(0))

def compare(q,rows):
    T=defaultdict(F)
    for r,m,b in rows:
        for u in divs(r):
            for d in divs(u):assert b[d]>=b[u]
            T[u]+=F(u,r)*I(r)/I(u)*b[u]
    nclip=nrow=0;Y=F(0);L=F(0)
    for r,m,b in rows:
        c=d=F(0)
        for u in divs(r):
            a=J(u)*I(u)/u;z=b[u]*T[u]
            c+=a*z;d+=a*min(q*m,z)
            nclip+=int(z>q*m)
            assert sum((J(v) for v in divs(u)),F(0))==u/I(u)
        nrow+=int(c>q*m)
        assert min(q*m,c)<=d<=c
        Y+=I(r)*d/(q*q*r);L+=I(r)*min(q*m,c)/(q*q*r)
    X=sum(J(u)*(I(u)/u)**2*z*z for u,z in T.items())/(q*q)
    assert L<=Y<=X
    return nclip,nrow,X,Y,L
def algebra():
    R=Random(2213);total=sat=clip=0
    for q in [3,5,7,11,37,41,43]:
        primes=[p for p in (3,5,7,37,41) if p<q]
        for repeat in range(12):
            rows=[]
            for k in range(5+3*repeat):
                r=prod(R.choices(primes,k=R.randrange(1,5))) if primes else 1
                m=F(R.randrange(1,9),R.randrange(1,5))
                d=R.choice(divs(r));e=R.randrange(1,12)
                b={v:F(e,1+gcd(v,d)) for v in divs(r)}
                rows.append((r,m,b))
            a,b,_,_,_=compare(q,rows)
            total+=len(rows);sat+=a;clip+=b
    assert sat and clip
    print('formal rows, capped terms, capped rows',total,sat,clip)
    for q,r in [(3,1),(5,81),(7,75),(41,3*5*37**2)]:
        for n in (q-1,q,q+1,3*q):
            a,b,x,y,l=compare(q,[(r,1,{d:1 for d in divs(r)})]*n)
            g=F(n,q)*I(r)/r
            assert x==g*n/q and l==min(g,x) and (x==y if n<=q else y<x)
            if n==q:assert a==b==0
    a,b,x,y,l=compare(3,[(1,1,{1:1})]*300)
    assert x==10000 and y==l==100
    print('equal base tests 16, linear example',x,y)
def project():
    counts=Counter();near=Counter()
    for p in fk.primes_upto(50000):
        if p<801 or p%4!=3:continue
        M=p//2;h,g=fk.periods(p);D=lcm(h,g);n=gcd(h,g)
        C=M//D;P=M**2//(h*g);q=fk.top_prime(p);r=D
        while r%q==0:r//=q
        for t,a,b in [(100,515,515 if n%q==0 else 718),(30,548,849),(20,571,1000)]:
            if P**2*t*t<=M:break
        else:continue
        key=(t,C>1,q==n or n%q==0)
        if near[key]>=2:continue
        near[key]+=1
        for c1,c2 in [(0,0),(0,1),(1,0),(1,1)]:
            U={3**c1*pow(9,i,p)%p:i for i in range(h)}
            V={5**c2*pow(25,i,p)%p:i for i in range(g)}
            assert len(U)==h and len(V)==g
            for z in (0,1,17):
                hits=[(i,V[(z-x)%p]) for x,i in U.items() if (z-x)%p in V]
                if z==0:
                    assert len(hits)==n*int(pow(3**c1*5**c2,M,p)==p-1)
                    counts['zero']+=1;continue
                assert len(hits)*C*1000<=a*n
                counts['nonzero']+=1
                for d in divs(r):
                    cell=Counter((i%gcd(d,h),k%gcd(d,g)) for i,k in hits)
                    # Haar conditional square (791).
                    assert sum(x*x for x in cell.values())*gcd(d,n)*C*10**6<=n*n*b*b
                    counts['project']+=1
    assert set(k[0] for k in near)=={20,30,100}
    print('branches',len(near),*sorted(counts.items()))
if __name__=='__main__':parameters();algebra();project()
