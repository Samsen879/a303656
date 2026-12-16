#!/usr/bin/env python3
"""Replay: python3 -I -B code/triangle.py"""
from fractions import Fraction as F
from math import ceil,gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from head3 import DENS,fk

X=F(69337,10**5)
Y=F(20801,10000)
U=F(97,200)
V=F(123,125)
W=F(41,20)
C=[W*Y**(m+1)/(2*d) for m,d in DENS.items()]
R=[F(2)/d for d in DENS.values()]


def constants():
    assert X**3>F(1,3) and Y**3>9
    assert 2*(U-F(1,300))>V*U+V**2/2
    assert 2*U+U/17<1 and 17**2<300
    assert 2+U/300<F(201,100)
    assert F(201,100)**3<9
    assert (2+U/300)<W*(V-F(1,300))
    assert sum(C)/4<F(472,5) and sum(R)/4<12
    # Formula at T=300 and the rounding transitions.
    for n in range(30000,95001,7):
        t=F(n,100)
        i,r=int(U*t),int(V*t)
        assert 2*i*t>r*i+F(r*(r-1),2)
        assert (2*t**2+i)<W*r*t
    print("coef x1e9 up",ceil(sum(C)/4*10**9),ceil(sum(R)/4*10**9))


def check_all(p,base,a,b):
    assert fk.factorize(p)=={p:1}
    H=fk.order(base,p)
    assert H%a==0 and H%b==0 and a*b>=300**3
    A=[pow(base,i*H//a,p) for i in range(a)]
    B=[pow(base,i*H//b,p) for i in range(b)]
    assert len(set(A))==a and len(set(B))==b
    for scale in (1,p-1):
        freq=[0]*p
        cols=[(scale*y)%p for y in B]
        for x in A:
            for y in cols:
                z=x+y
                if z>=p:z-=p
                freq[z]+=1
        assert freq[0]==(gcd(a,b) if -scale%p==1 or (a*b//gcd(a,b))%2==0 else 0)
        t=max(freq[1:])
        if (p*100)**3>=201**3*(a*b)**2:
            assert (t*20)**3<=41**3*a*b
            how="polynomial"
        else:
            assert t*p<=4*a*b
            how="variance"
        print(p,a,b,scale,how,freq[0],t)


def ternary():
    excess=F(0)
    for k in range(20,100):
        for i,j in [(k,v) for v in range(1,k)]+[(v,k) for v in range(1,k+1)]:
            assert 3**(i+j-5)>=300**3
            t=F(472,5)*X**(2*(i+j))
            if i>=16:t=max(F(0),t-F(3,8*3**i))
            excess+=min(2*3**(i-1),2*3**j)*t/k
    assert excess<F(124,10000)
    print('ternary excess x1e12 up',ceil(excess*10**12))
    # Use HEAD3's two unrounded upper bounds for the main term.
    total=F(862272508792,10**12)+excess+F(2,10**6)+F(1,10**12)
    assert total<F(875,1000)
    print('ternary total x1e12 up',ceil(total*10**12))


def wedge():
    # Umax=3^((k-27)/9), residual R>=5.
    assert 3**13<5**9<3**14
    z=F(9602,10000)
    assert z**27>F(1,3)
    main=F(190,3*41)*(1+X)/(1-X)*F(1,3**9)*z**14/(1-z)
    extra=F(6*(1+2*42)*2,2**41)
    assert 3**7>2**9 and extra<F(1,10**8)
    assert main+extra<F(65,10000)
    print("wedge main,extra x1e12 up",ceil(main*10**12),ceil(extra*10**12))


if __name__=="__main__":
    assert __debug__
    constants()
    ternary()
    wedge()
    for p,base,a,b in [(65537,3,8192,4096),(786433,10,8192,4096),(196831,9,6561,10935)]:
        check_all(p,base,a,b)
