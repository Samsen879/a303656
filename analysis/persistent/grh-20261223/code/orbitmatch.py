"""Here: python3 -I -B -S code/orbitmatch.py | cmp - code/receipts/orbitmatch.txt"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk
from complement import loghi,loglo

@lru_cache(None)
def units(n):return tuple(a for a in range(n) if gcd(a,n)==1)
def phi(n):return len(units(n))
@lru_cache(None)
def div(n):return tuple(a for a in range(1,n+1) if n%a==0)
@lru_cache(None)
def mu(n):return prod(0 if j>1 else -1 for j in fk.factorize(n).values())

def constants():
    s=128
    assert 12+loghi(30)+F(s,2)+loghi(4)+s<2*s
    assert 2**21==2**16*2*4**2
    assert 3*loglo(2)>2 and 21*loghi(2)+2*loghi(32)<32
    assert 2<=2**(16*4)
    L=1024**2
    assert 1+21*loghi(2)+2*loghi(L+2)<L
    assert loghi(4)+1<L
    assert 64*F(1,L)+F(1,L**7)<1
    for n in range(3,1000,2):
        assert sum(d*d for d in div(n))<=2*n*n
        assert sum(div(n))<=n*phi(n)
        for d in div(n):assert d*phi(n)<=n*phi(d)
    print("degree, support and coefficient bounds through 999 PASS")

@lru_cache(None)
def orbits(n):
    allv={(i,j) for i in range(n) for j in range(n)}
    rec=[]
    while allv:
        i,j=min(allv)
        o={(i*k%n,j*k%n) for k in units(n)}
        assert o<=allv
        allv-=o
        g=gcd(i,j,n)
        assert len(o)==phi(n//g)
        rec.append((i,j,n//g,i//g,j//g))
    return rec

@lru_cache(None)
def ram(t,y):
    # Integral numerator by a divisor sum and by the elementary
    # prime-power values after CRT.
    a=sum(mu(t//d)*d for d in div(t) if y%d==0)
    b=1
    for p,e in fk.factorize(t).items():
        q=p**e
        b*=phi(q) if y%q==0 else -(q//p) if y%(q//p)==0 else 0
    assert a==b
    return a

def invert():
    pairs=terms=count=0
    for n in [1,3,5,9,15,21,25,27,45,63]:
        O=orbits(n)
        A=[[ram(t,(h*i+k*j)%t) for i,j,*_ in O] for _,_,t,h,k in O]
        # Scaled integer inverse. A[row,column] is the sum, rather
        # than the average, over the row orbit of characters.
        assert sum(phi(r[2]) for r in O)==n**2
        for a in range(len(O)):
            for b in range(len(O)):
                assert sum(A[a][c]*A[c][b] for c in range(len(O)))==n*n*(a==b)
                pairs+=1
        count+=len(O);terms+=len(O)**3
    print("orbits",count,"inverse entries",pairs,"products",terms,"PASS")

def prime_rows():
    checks=both=nonzero=0
    for m in (9,15,21,25,27,45,105):
        for p in fk.primes_upto(6500):
            if p<=5 or (p-1)%m:continue
            for A,B in ((9,25),(pow(9,3,p),pow(25,15,p))):
                for i,j,t,a,b in orbits(m):
                    z=pow(A,a,p)*pow(B,b,p)%p
                    g=(p-1)//fk.order(z,p)
                    raw=sum(mu(t//r)*r*int(pow(z,(p-1)//r,p)==1)
                            for r in div(t))
                    R=ram(t,g%t)
                    assert raw==R
                    # Subtract the i-extension with its degree doubled.
                    assert phi(m)*raw-phi(m)*raw*(p%4==1)==phi(m)*R*(p%4==3)
                    checks+=1
                    both+=int(a*b!=0)
                    nonzero+=int(a*b!=0 and R!=0 and p%4==3)
    print("prime rows",checks,"mixed",both,"inert mixed nonzero",nonzero,"PASS")

if __name__=='__main__':constants();invert();prime_rows()
