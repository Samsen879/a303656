#!/usr/bin/env python3
"""Here: python3 -I -B -S code/power_relation.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial,gcd,comb,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hankel_box import det
from rms_window import log,lift

def cluster():
    out=Counter()
    for d in range(1,301):
        for k in range(1,4*d+1):
            u=round(k*.6826061944859854)
            if abs(k*.6826061944859854-u)*4*d>1.01:continue
            if not u or gcd(k,u)>1:continue
            # exact comparison (9^k/25^u)^(4d)
            if 25**((4*d)*u-1)<=9**((4*d)*k)<=25**((4*d)*u+1):break
        else:raise ArithmeticError(d)
        out["approximations"]+=1
        # Test extremes of gaps, allowing signs in the exponent differences.
        # Reduce the comparison to the more extreme exponent d, once.
        # (9^b*25^j)^(4*k)=(9^k/25^u)^(4*b)*25^(4*(u*b+k*j)).
        r=max(9**k,25**u)
        s=min(9**k,25**u)
        assert r**(4*d)<=25*s**(4*d)
        for b in range(-d,d+1):
            j=((-1-u*b)//k)
            assert abs(b)<=d and 4*(u*b+k*j)+1<=-3
            if d<=16:assert (F(9)**b*F(25)**j)**(4*k)<=F(1,25**3)
            out["gaps"]+=1
        if k<=d:out["nontrivial cluster"]+=1
    print(out)

def interp(vals):
    v=list(vals);T=[0]*len(v);Q=[1]
    for i in range(len(vals)):
        val,r=divmod(v[0],factorial(i));assert r==0
        for j,c in enumerate(Q):T[j]+=c*val
        v=[b-a for a,b in zip(v,v[1:])]
        Q=[x-i*y for x,y in zip([0]+Q,Q+[0])]
    return T

def resultant(f,g):
    df=len(f)-1;dg=len(g)-1
    A=[[0]*i+f+[0]*(dg-i-1) for i in range(dg)]
    A.extend([0]*i+g+[0]*(df-i-1) for i in range(df))
    return det(A)

def matrices():
    C=Counter()
    for k,u in ((1,1),(3,2),(22,15)):
        A=9**k;B=25**u
        for L in (5,8,19):
            for T,U in ((2,2),(3,2),(3,3),(4,3)):
                N=T*U
                cols=list(product(range(T),range(U)))
                H=5*L*U
                def value(z):
                    return det([[(i+L*j)**s*H**(T-1-s)*A**(i*m)*B**(T*U-i*m)*z**(j*m)
                                 for i,j in cols] for s,m in product(range(T),range(U))])
                g=interp([value(z) for z in range((U-1)*sum(j for i,j in cols)+1)])
                assert any(g)
                while g and not g[-1]:g.pop()
                for z in (-1,-3,7):
                    assert value(z)==sum(v*z**i for i,v in enumerate(g))
                C['minors']+=1
                for a,b in ((2,1),(7,3),(11,13)):
                    # P(Z)=b Z²-a. Norm of the resultant at conjugate roots.
                    v,w=F(0),F(0)
                    for i,n in enumerate(g):
                        if i%2:w+=n*F(a,b)**(i//2)
                        else:v+=n*F(a,b)**(i//2)
                    norm=b**(len(g)-1)*(v*v-F(a,b)*w*w)
                    assert norm and abs(norm)==abs(resultant([-a,0,b],g))
                    C['norms']+=1
    print(C)

def constants():
    C=Counter()
    for z,h,e,k in product((100,300,800,1000),(1,7,120),(1,2,9,100),(1,11,100)):
        # z is an upper bound on log(2L), h on H.
        U=10000*e*z;I=10000*h*U;J=10000*e*k*U;N=I*J;T=N//U
        if not log(N)<z:continue
        assert 4*e*N*T*z+16*N*U*I*e*k+4*N*U*J*h<F(".003")*N*N
        assert T+20*J*U*h<F(".0021")*N
        assert 8*J*U*h+8*I*U<F(".002")*N
        assert 8*k+10*h+10*log(N)<N
        n=3*N//4
        for a in (F(".0021")-F(".99")/4,
                  F(".0021")-F(69,100)*n*(n-1)/(2*N*N)):
            # fixed rational lower bound on log 2, no tiny reciprocal needed
            assert (2*N+2*N*log(N))+a*N*N < -F(".18")*N*N
        C["constants"]+=1
    print(C)

if __name__=='__main__':
    cluster()
    matrices()
    constants()
