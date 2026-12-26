"""Here: python3 -I -B -S code/longratio.py"""
from collections import Counter
from math import gcd,lcm
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors

def book(p,H,f,a,b,X,Y,t):
    x=H//a;y=f//b;s=gcd(x,y)
    hits=Counter()
    val={}
    for r in X:
        if r==1:continue
        inv=pow(r,-1,p)
        key=pow(inv,y,p),pow((1-inv)*t,f,p)
        hits[key]+=1
        assert hits[key]<=s
        n=sum(pow(1-h*inv,f,p)==key[1] for h in Y)
        if key in val:assert val[key]==n
        val[key]=n
    total=sum(m*val[k] for k,m in hits.items())
    assert (total*p-(x-1)*(p+4*y*f))**3<=64*p**3*(x-1)**2*s*y*f
    for j in range(1,max(hits.values(),default=0)+1):
        z=[val[k] for k,m in hits.items() if m>=j]
        m=len(z);c=sum(z)-m
        assert c**3<=64*m*m*y*f or p*c<=4*m*y*f
    return total,len(hits),max(hits.values(),default=0)

def native():
    cnt=Counter()
    for p in fk.inert_primes(7,230):
        h,g=fk.periods(p)
        H,f=max(h,g),min(h,g);D=lcm(h,g);n=gcd(h,g)
        r=D;q=fk.top_prime(p)
        while r%q==0:r//=q
        large,small=(9,25) if H==h else (25,9)
        for parity in fk.CLASSES:
            cv=pow(5,parity[1],p) if H==h else pow(3,parity[0],p)
            hits={}
            for i in range(h):
                z=pow(3,parity[0]+2*i,p)
                for j in range(g):
                    z0=(z+pow(5,parity[1]+2*j,p))%p
                    if z0:hits.setdefault(z0,[]).append((i,j) if H==h else (j,i))
            for d in divisors(r):
                v=gcd(d,n);a=gcd(d,H);b=gcd(d,f)
                assert a*b==d*v and gcd(H//a,f//b)==n//v
                X=[pow(large,a*i,p) for i in range(H//a)]
                Y=[pow(small,b*j,p) for j in range(f//b)]
                for z,pts in hits.items():
                    if p>83 and z not in (1,2,3,(3**parity[0]+5**parity[1])%p):continue
                    cells=Counter((i%a,j%b) for i,j in pts)
                    off=sum(c*(c-1) for c in cells.values())
                    T,k,m=book(p,H,f,a,b,X,Y,z*pow(cv,-1,p)%p)
                    assert off<=T
                    # v/f^2 times all ordered hits is R(d)/d.
                    h0=a//v
                    diff=F(v*(len(pts)+off),f*f)-F(v,f)-F(H,h0*f*f)-F(4*H,p*d)
                    assert diff**3<=F(64*H*H*n,f**4*d*h0)
                    cnt['projections']+=1
                    cnt['off-positive']+=off>0
                    cnt['strict']+=off<T
                    cnt['repeated classes']+=m>1
                    cnt['short fixed']+=f==b
                    cnt['long fixed']+=H==a
    assert cnt['repeated classes'] and cnt['strict']
    print('native',dict(cnt))

def stress():
    # General group parameters, checking the grouping independently of the target.
    num=layers=0
    for p,gen,fs in ((65537,3,[(128,32,256),(256,64,512),(1,32,64),(32,1,64)]),
         (786433,10,[(96,64,512),(256,48,768),(1024,32,384)])):
        assert all(pow(gen,(p-1)//l,p)!=1 for l in divisors(p-1) if l>1)
        for x,y,f in fs:
            assert (p-1)%x==(p-1)%f==f%y==0
            X=[pow(gen,(p-1)//x*i,p) for i in range(x)]
            Y=[pow(gen,(p-1)//y*i,p) for i in range(y)]
            for t in [1,3,11,37]:
                T,k,m=book(p,x,f,1,f//y,X,Y,t)
                num+=1;layers+=m
    print('synthetic coset families',num,'layers',layers)
if __name__=='__main__':native();stress()
