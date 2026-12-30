"""Here: python3 -I -B -S code/divisorcover.py | cmp - code/receipts/divisorcover.txt"""
from fractions import Fraction as F
from itertools import product
from math import lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import fk,fac,divisors
from complement import loglo,loghi,ehi,sqrt_hi

def constants():
    H=48; z=ehi(F(-H,2)); z2=z*z
    assert H*H*z*loghi(H)+F(2)/(1-F(4,H))<F('2.2')
    assert H*(F('.45')*sqrt_hi(2)*ehi(F(-H,4))+H*H*2*z/loglo(2))<F('.05')
    assert -F('.05')+(F(1,4)-F('.75')*F('.05')/H)*loglo(2)>F('.1')
    assert H**2*(z2+z)<F('.1')
    u=loghi(1+sqrt_hi(2));u0=loglo(1+F('1.4142'))
    assert F('1.4142')**2<2 and u0>F('.88')
    assert F('1.5')*u+F('2.2')<F('3.53')
    assert 2*u+F('3.53')/H<F('1.84')
    assert F(1,3)-F(1,H)-F(4,3)*(F(1,5)+z2)>F('.04')
    assert F('.41')>H*z2*(1+loghi(4*1200*42**2))
    assert 32*H*z2*z<1 and 1024*H**2*z<F('.5')
    assert (4*H+10)*H**2*z2+(3*H+1)*H**2*z<F('.01')
    E0=F(4,3)*loglo(F(4,3))+loglo(3)/3
    E1=F(4,3)*loghi(F(4,3))+loghi(3)/3
    assert 2*u-E0/2<F('1.388') and E1<F('.75')
    assert F('1.587')**3<4 and F('1.5')*loglo(F('2.587'))>F('1.42')
    assert F('3.53')+F('.01')+F('1.5')*F('.75')<F('4.8')
    assert F('.5')+F('2.888')/H+F(5,H**2)<1
    assert loghi(7)+6*(1+F('1.5')/H)*loghi(F(7,6))+F('13.2')/H<F('3.2')
    assert F('.1')-F(1,6)+F('1.812')/H+(loghi(34)+2+5*H)*z2<-F('.02')
    assert (4*H+4)*z2<min(F('.2')/H**2,F('.02'))
    assert 5*ehi(1)+1<F('2.7')**4
    assert z2**2*2**60<1
    assert sum(F(x,2**j) for x,j in [(6,44),(1,55),(1,79),(1,48),(1,54),(1,60)])<F('.000000000000650')
    print("prime comparisons, height, entropies, shared margin PASS")

def c(e):
    return 1 if e==0 else 2

def coordinate(e,x,z):
    # x and z stand for the two tilt factors at the same prime.
    pi=lambda i:(0 if i<0 else c(i)*x**i*(1-x)/(1+x))
    P=lambda k:(pi(k)-z*pi(k-1))/(1-z)
    u=[P(e-r)*(1-z)*z**r for r in range(e+1)]
    assert min(u)>=0 and sum(u)==pi(e)
    v=[a/pi(e) for a in u]
    tails=[sum(v[r:]) for r in range(e+1)]
    assert all(tails[r]==F(c(e-r),c(e))*(z/x)**r for r in range(e+1))
    assert sum(tails[1:])==sum(i*w for i,w in enumerate(v))
    return v,[P(e-r) for r in range(e+1)],pi(e)/(1-z)

def masses(E,X,Z):
    vec=[coordinate(e,x,z) for e,x,z in zip(E,X,Z)]
    total=whole=0;seen=0
    for R in product(*(range(e+1) for e in E)):
        conditional=prod(V[0][r] for V,r in zip(vec,R))
        unconditional=prod(V[1][r] for V,r in zip(vec,R))
        assert unconditional==conditional*prod(V[2]*z**(-r) for V,z,r in zip(vec,Z,R))
        total+=conditional;whole+=unconditional;seen+=1
    assert total==1 and 0<whole<=1
    return seen

def examples():
    for e in range(35):
        for x in (F(1,2),F(2,3),F(9,10)):
            for k in (1,2,3,5,11):coordinate(e,x,x**k)
    models=cases=0
    for E in product(range(5),range(4),range(4)):
        X=[F(1,2),F(2,3),F(3,4)]
        for c0 in (0,1,4):
            cases+=masses(E,X,[x**(1+c0) for x in X]);models+=1
    print("coordinate tests, joint distributions, vectors",35*3*5,models,cases)
    A={};C={};obs=checks=0
    for p in fk.inert_primes(7,2**16):
        D=lcm(*fk.periods(p));A[D]=A.get(D,0)+p.bit_length()
        obs+=1
    for D,h in A.items():
        for m in divisors(D):
            if (D//m)**3<=D:
                C[m]=C.get(m,F(0))+F(h*h,D*D)
                checks+=1
    # A finite average of rectangular incidence matrices at actual orders.
    P={m:F(1,m) for m in C};Z=sum(P.values())
    left=sum(P[m]*C[m] for m in C)/Z
    right=sum(F(h*h,D*D)*sum(P[m] for m in divisors(D) if (D//m)**3<=D) for D,h in A.items())/Z
    assert left==right
    print("inert primes, orders, common divisors, memberships",obs,len(A),len(C),checks)

if __name__=="__main__":constants();examples()
