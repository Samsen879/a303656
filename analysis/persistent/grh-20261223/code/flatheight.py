"""Here: python3 -I -B -S code/flatheight.py | cmp - code/receipts/flatheight.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import prod,gcd
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,expbounds,logbounds,divisors
from linearspectrum import diff,phi
def constants():
    l,u=logbounds(2)
    assert F(2,3)<41*l/42 and 1+42*u<42
    cosh=(expbounds(F(47,48))[1]+expbounds(F(-47,48))[1])/2
    assert cosh*F(48,127)<F('.58')
    assert 20*6*32**2<2**17
    assert 15*F(65,2)*4<2**41 and 32*42+1<2**41
    assert F(2**17*42**2)*2**231*F('.58')**(42*8)<1
    assert F(43,42)**4*2**11*F('.58')**16<1
    assert 16*F('.58')**(42*8)*4<1
    a=F(11*42,2**41-1)
    assert 1/(1-a)<F('1.00001') and (1+F(1,2**41))*F('1.00001')<F('1.001')
    e=expbounds(1,16)[0]
    assert 1/e<F('.37') and 4/e**2<F('.55')
    assert F('1.001')*(1+(23+F(1,28))*F('.37')+F(23,28)*F('.55'))<10
    assert 10*F(1,32)*(1+F(2,4))<F(1,2)
    assert 3*160*F(1,2*2**82)<F(1,2**40)
    for b in range(42,513):
        assert 1+u*b<b and 32*b+1<1<<(b-1)
        assert 2**34*b**4*2**(11*b)*F('.58')**(16*b)<1
        assert F(11*b,(1<<(b-1))-1)<=a
    print('constants 42..512 and ratios PASS')
def inertia():
    checks=tame=wild=0
    for m in (6,10,12,18,30,36,42,50,54,60,70,90):
        u=m//(2**fac(m)[2]);v=u//gcd(u,5)
        for p,k in fac(m).items():
            n=m*p
            def mul(x,y):
                a,b,c=x;r,s,t=y
                return (a*r)%n,(b+a*s)%u,(c+a*t)%v
            def inv(x):
                a,b,c=x;r=pow(a,-1,n)
                return r,(-r*b)%u,(-r*c)%v
            def power(x,k):
                z=(1,0,0)
                while k:
                    if k&1:z=mul(z,x)
                    k>>=1;x=mul(x,x)
                return z
            r=u//p**fac(u).get(p,0)
            a=1 if p==2 else next(w for w in range(2,n+1,p**(k+1)) if (w-1)%(m//p**k)==0)
            for h in range(1,p):
                for i in range(u):
                    for j in range(v):
                        g=(1+m*h,i,j);z=power(g,r)
                        assert z[0]!=1
                        for t in [(a,0,0),(a,(3*i+13)%u,(7*j+5)%v)]:
                            c=mul(mul(t,z),mul(inv(t),inv(z)))
                            y=mul(z,inv(c))
                            assert y==(z[0],0,0)
                            assert power(y,p)==(1,0,0)
                            checks+=1
                            wild+=gcd(p,u*v)>1
                            tame+=p==2
    print('inertia operations odd divisor two',checks,wild,tame)
@lru_cache(None)
def weights(m):
    r=prod(fac(m))
    return [(r//d,mu*(r//d)) for d,mu in diff(r)]
def sieve():
    cyc=ram=non=power=live=0
    for m in range(2,102,2):
        w=weights(m)
        assert sum(F(c,phi(m*d)) for d,c in w)==0
        u=m//2**fac(m)[2];v=u//gcd(u,3)
        for p in fk.primes_upto(1007):
            k=p;a=1
            while k<=10000:
                # Cyclotomic residue degrees and inertia.
                L=0
                for d,z in w:
                    b=m*d
                    P=p**fac(b).get(p,0)
                    if (k-1)%(b//P)==0:
                        L+=F(z,phi(P))
                g=prod(1-q for q in fac(gcd(m,(k-1)//m))) if (k-1)%m==0 else 0
                assert L==g,(m,p,k,L,g)
                cyc+=1;ram+=m%p==0
                if p>5 and m%p and (k-1)%m==0:
                    # Membership at the rational prime, evaluated at power a.
                    def lift(d):
                        b=m*d
                        if (k-1)%b:return 0
                        return pow(9,(k-1)//u,p)==pow(25,(k-1)//v,p)==1
                    x=sum(z*lift(d) for d,z in w)
                    R=lambda y:next(j for j in divisors(p-1) if pow(y,j,p)==1)
                    h=R(9);l=R(25)
                    assert x==g*int((k-1)%(h*u)==(k-1)%(l*v)==0)
                    if a==1 and p%4==3:assert (h,l)==fk.periods(p)
                    non+=1;power+=a>1;live+=x!=0
                k*=p;a+=1
    print('cyclotomic all ram, radical all proper live',cyc,ram,non,power,live)
def inverse():
    # Independent check: finite dense solve versus all multiplicative paths.
    # A positive dominating rational matrix, unrelated to the tested integers.
    for k in (1,2,3):
        R=180
        def value(i):return F(((7*i+9)**5+123)%389,389)
        def w(i,j):
            return F((-1)**(i+j)*10*k,j**(11*k-2))
        a={i:value(i)+sum(w(i,j)*value(i*j) for j in range(2,R//i+1)) for i in range(1,R+1)}
        n=0
        def paths(i,c):
            nonlocal n
            n+=1
            return a[i]*c+sum(paths(i*j,-w(i,j)*c) for j in range(2,R//i+1))
        assert paths(1,F(1))==value(1)
        for i in range(R,0,-1):
            a[i]-=sum(w(i,j)*a[i*j] for j in range(2,R//i+1))
            assert a[i]==value(i)
        print('paths',k,n,R)
if __name__=='__main__':
    constants();inertia();sieve();inverse()
    print('PASS')
