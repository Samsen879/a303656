"""From here: python3 -I -B -S code/atoms.py"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import gcd,lcm,prod
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from centering import local,phi,ds,mu,shapes,fk,fac
from complement import loglo,loghi

def constants():
    lo,hi=loglo(2),loghi(2)
    root=F('1.414214');r=F('.707107')
    assert root**2>2 and 2*r*r>1
    t=root+r
    assert 4*(t-2)/lo<F('.701') and (t+2)/lo<F('5.95')
    assert (F('5.95')+F(35,4)*F('.701'))/6<F('2.02')
    assert loghi(F(35,62))+F(2,7)+F(2,5)<F('.12')
    assert F('2.02')*F('.12')+F('.44')<F('.70')
    assert F(1,4)/hi>F('.36')
    X=1<<38
    assert (39*hi/F('.425'))**3*2<2**19
    assert (loghi(30*X)+39*hi+1)/2**19<F('.001')
    assert hi<F('.7') and lo>F('.69')
    print('tent constants PASS')

def feasible(j,m,u,v):
    assert m%2 and m%u==m%v==0
    b=m*u*v
    k=F(4,3) if m%3==0 and m%9!=0 and u*v%3!=0 else 1
    # squaring avoids any use of a rounded sqrt X
    h=F('2.02')*F('.7')*(30*b).bit_length()+F('.70')
    return m<=2**j and (k*b*(h+F('10.04')))**2<=F('.00144')**2*2**j

def bases(j):
    u=a=1
    for b in range(3,j*j+1,2):
        v=lcm(u,b)
        if not feasible(j,v,v,v):break
        a=b;u=v
    assert u>=3
    return u,a

def pi(K,d):
    return prod((1-F(1,l if d%l==0 else l-1) for l in fac(K//d)),start=F(1))
def prob(d,a):
    return prod((1-F(1,l) for l in fac(d//a)),start=F(1))

def counts():
    cells=0;nonzero=0
    for m in range(1,62,2):
        for u,v in product(ds(m),repeat=2):
            total=F()
            for d in ds(m):
                du=gcd(u,d);dv=gcd(v,d)
                for a,b in product(ds(du),ds(dv)):
                    n=0;q=F()
                    for r,x,y in product(ds(m//d),ds(du//a),ds(dv//b)):
                        k=mu(r)*mu(x)*mu(y)
                        if not k:continue
                        n+=1;nonzero+=1
                        assert d*r%(a*x)==d*r%(b*y)==0
                        q+=F(k,phi(d*r)*a*x*b*y)
                    assert q==pi(m,d)*prob(du,a)*prob(dv,b)/phi(d)/a/b
                    k=F(4,3) if m%3==0 and m%9!=0 and u*v%3!=0 else 1
                    assert n<=k*m*u*v*q,(m,u,v,d,a,b,n,q)
                    cells+=1;total+=q
            assert total==1
    print("m<=61 cells",cells,"nonzero summands",nonzero)

def toy():
    # Check the two independent valuations of the model, then all real prime atoms.
    trials=real=0
    for m,u,v in ((3,3,3),(15,3,5),(45,9,15),(27,3,1),(35,5,7),(105,7,35)):
        for M in range(3,1025,2):
            d=gcd(M,m);A=gcd(d,u);B=gcd(d,v)
            S=Counter()
            for D in ds(M):
                for x,y,w in shapes(D):
                    S[gcd(M//D*x,A),gcd(M//D*y,B)]+=w
            for a,b in product(ds(A),ds(B)):
                assert F(S[a,b],M*M)==prob(A,a)*prob(B,b)/a/b
                trials+=1
            p=2*M+1
            if not fk.is_prime(p):continue
            h,g=fk.periods(p)
            targets=(gcd(m,M),gcd(u,M//h),gcd(v,M//g))
            for t in ds(m):
                L=gcd(t,u);R=gcd(t,v)
                for a,b in product(ds(L),ds(R)):
                    r=sum(mu(l)*mu(i)*mu(j) for l,i,j in product(ds(m//t),ds(L//a),ds(R//b))
                      if M%(t*l)==0 and pow(9,M//(a*i),p)==1 and pow(25,M//(b*j),p)==1)
                    assert r==int(targets==(t,a,b))
                    real+=1
    print("model and real atoms",trials,real)

def test_growth():
    prev=1
    for j in range(38,2100):
        v,a=bases(j)
        assert v%prev==0 and feasible(j,v,v,v) and not feasible(j,lcm(v,a+2),lcm(v,a+2),lcm(v,a+2))
        if j in (38,48,56,64,96,128,256,512,1024,2048):print(j,a,v)
        prev=v
    assert feasible(38,3,3,3)
if __name__=='__main__':constants();counts();toy();test_growth()
