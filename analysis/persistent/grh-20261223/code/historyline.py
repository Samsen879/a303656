"""Here: python3 -I -B -S code/historyline.py | cmp - code/receipts/historyline.txt"""
from collections import defaultdict
from fractions import Fraction as F
from math import prod,gcd,lcm,factorial
from pathlib import Path
from functools import lru_cache
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from selector import params,fk,fac
from moments import divisors,logbounds
from zerocells import direction

def bounds():
    l,h=logbounds(2)
    assert h<F(7,10) and l>F(69,100)
    assert 2*4096**2>2048*20*2
    assert 24*h<17
    assert 2048-128-40>100
    assert 100000-1000-50-2048*h>96000
    assert F(1,3)-F(1,8)==F(5,24)
    assert F(8,7)**8<3 and 1+512**2*F(3,2)<2**20
    assert 32**8<100**7
    assert F(7,16)*2/3>F(1,4)
    assert F(6,1)<2**27
    # For U >= exp(1e6), log(a) >= 999999. Use U >= 10^16 where only powers occur.
    assert F(999999-2-1,2)-10>400000
    for U in (10**16,10**30,10**60):
        assert F(U,10)**20/factorial(20)>U**10
        assert U**3>10**6*(U+12)
        for b in (0,h):
            a=F(U)-b
            assert 1-F(1,U)*((1-h)+100000*F(1,U)) >= (a-1-200000/a)/(a-h)
            assert a+2<(a-h)**2*(1+10/a)/a
        assert (1-F(2048,U))*U>128
        assert F(1,8)*U+40<F(1,3)*U-100
    print("support lines and marker factors PASS")

def euler():
    n=0
    for l in (3,5,7,11,13,31,37,97,101,1009):
        for S,W,Y in product((F(1),F(9,8)),(F(7,6),F(16,15)),(F(1,7),F(1),F(2))):
            t=Y*W/l
            a=t/S
            assert 0<t<1 and 0<a<1 and Y*S<l
            y=0
            for j in range(8):
                y+=t**j*sum(S**(-i) for i in range(j+1))
                z=sum(t**i*a**k for i in range(j+1) for k in range(j-i+1))
                assert y==z<1/((1-t)*(1-a));n+=1
    print("two-variable Euler factors",n,"PASS")

@lru_cache(None)
def line(p,d):
    return direction(p,d)
def Y(l,test):
    return [F(1),F(2),F(1,4),F(8,5) if l==3 else F(7,11)][test]
@lru_cache(None)
def z(n,test):
    return prod((Y(l,test)**a for l,a in fac(n).items()),start=F(1))
def before(n,l):
    return prod(p**a for p,a in fac(n).items() if p<l)

def tables():
    byq=defaultdict(list)
    for p in fk.inert_primes(7,1400):
        _,q,h,g,n,D,m,l,r=params(p)
        if 5<=q<=23 and r<=60 and pow(3,D,p)==p-1:
            byq[q].append((p,r,D))
    n=ng=ns=nm=nj=nr=0
    for q,rows in sorted(byq.items()):
        assert q>3
        levels=sorted({l for p,r,d in rows for l in fac(r)})
        mod={l:max(l**fac(r).get(l,0) for p,r,d in rows) for l in levels}
        @lru_cache(None)
        def layer(p,r,l):
            m=mod[l]
            d=l**fac(r).get(l,0)
            vals=line(p,d)
            return {(i,j) for i in range(m) for j in range(m) if (i%d,j%d) in vals}
        ab=[]
        for (p,r,D),(t,s,G) in product(rows,repeat=2):
            d=gcd(r,s);b=len(line(p,d)&line(t,d))
            M=r*s//b
            cells={l:layer(p,r,l)&layer(t,s,l) for l in levels}
            assert all(len(cells[l])*l**fac(M).get(l,0)==mod[l]**2 for l in levels)
            assert M*prod(len(x) for x in cells.values())==prod(m*m for m in mod.values())
            assert all((b%u==0)==(line(p,u)==line(t,u)) for u in divisors(d))
            mass=F(1,M*(D//r)*(G//s))
            ab.append((M,mass,cells))
            n+=1;nm+=int(b!=d and lcm(r,s)!=M)
        for test in range(4):
            vec=defaultdict(F)
            for p,r,D in rows:
                for u in divisors(r):
                    vec[u,line(p,u)]+=z(r,test)/D
            def J(u):
                return prod(((p/Y(p,test))**a-(p/Y(p,test))**(a-1) for p,a in fac(u).items()),start=F(1))
            direct=sum(m*z(M,test) for M,m,c in ab)
            assert sum(J(u)*v*v for (u,c),v in vec.items())==direct;ng+=1
        # (2438) without inflation, both distinct and repeated pairs.
        for l in levels:
            elig=[A for A in ab if A[0]%l==0]
            if not elig: continue
            g=F(1,5)
            def mult(M):
                return prod((F(2)*g if p<l else F(2) for p,a in fac(M).items() for j in range(a)),start=F(1))
            b=max(sum(a for p,a in fac(M).items() if p<l) for M,m,c in elig)
            L=R=0
            for (M,m,c),(N,u,v) in product(elig,repeat=2):
                past=prod((F(len(c[p]&v[p]),mod[p]**2) for p in levels if p<l),start=F(1))
                A=before(M,l);B=before(N,l)
                assert past*A*B<=gcd(A,B)
                nj+=1
                L+=m*u*past*A*B
                R+=m*u*mult(M)*mult(N)*gcd(A,B)
            V=defaultdict(F)
            for M,m,c in ab:
                if M%l==0:
                    for d in divisors(before(M,l)):V[d]+=m*mult(M)
            def phi(d):
                return prod((p-1)*p**(a-1) for p,a in fac(d).items())
            assert R==sum(phi(d)*v*v for d,v in V.items()) and L<=g**(-2*b)*R
            ns+=1;nr+=int(b>0)
    print("actual zero pairs, nontrivial M, tilts, four-label projections, (2447), with past",
          n,nm,ng,nj,ns,nr)
    assert n and nm and ng and ns and nr
if __name__=="__main__":
    bounds();euler();tables();print("PASS")
