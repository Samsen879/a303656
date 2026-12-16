#!/usr/bin/env python3
"""Here: python3 -I -B -S code/tangent_form.py"""
from collections import Counter
from itertools import product
from math import comb,factorial,gcd,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fac
from hankel_box import det
from rms_window import log
from fractions import Fraction as F

def val(n,p):
    if n==0:return 10**8
    k=0
    while n%p==0:k+=1;n//=p
    return k

def slope(a,b,p,e,s):
    k=min(val(a-1,p),val(b-1,p))
    swap=k!=val(a-1,p)
    u,v=(b,a) if swap else (a,b)
    alpha=0
    for n in range(k,s*e):
        z=p**(n+1)
        t=pow(u,alpha,z)
        delta=((v-t)//(p**n)*pow((u-1)//(p**k),-1,p))%p
        alpha+=delta*p**(n-k)
        assert pow(u,alpha,z)==v%z
    assert pow(u,alpha,p**(s*e))==v%(p**(s*e))
    return swap,alpha

def poly(L,R,S,C):
    # D(1,z) by exact integer interpolation.
    a,b=9**L,25**L;N=R*S;m=N*(R-1)//2
    J=isqrt(N-1)+1
    col=[(t%J,t//J) for t in range(N)]
    def at(x,y):
        return det([[(i*x+j*y)**r*(a**i*b**j)**k for i,j in col]
                     for r,k in product(range(R),range(S))])
    v=[at(1,z) for z in range(m+1)]
    f=[0]*(m+1);power=[1]
    for i in range(m+1):
        c,r=divmod(v[0],factorial(i));assert not r
        for j,h in enumerate(power):f[j]+=h*c
        v=[t-w for w,t in zip(v,v[1:])]
        power=[t-i*w for t,w in zip([0]+power,power+[0])]
    assert any(f)
    for x,y in [(0,1),(1,0),(-3,2),(5,-7)]:
        assert at(x,y)==sum(c*x**(m-j)*y**j for j,c in enumerate(f))
    C["forms"]+=1
    for p,e in fac(gcd(a-1,b-1)).items():
        for s in [N,N+2]:
            swap,alpha=slope(a,b,p,e,s)
            C["swap"]+=swap;C[p]+=1
            if swap:F=f[::-1]
            else:F=f
            w=[sum(F[i]*comb(i,k)*alpha**(i-k) for i in range(k,m+1))
                for k in range(m+1)]
            h=(N+3)//4
            for j in range(min(h,m+1)):
                n=N-j
                # 2*v_p bound in units of e.
                z=min(2*t*s+(n-t)*(n-t-1)//2-(n-t)*(R-1)
                      for t in range(n+1))
                assert z==n*(n-1)//2-n*(R-1)
                assert 2*val(w[j],p)>=z*e
                C["Taylor"]+=1
            c=min(val(t,p) for t in w[:h])
            # Res with (z-alpha)^2+p^(se) and (z-alpha)^2+p^(se-1)(z-alpha)+p^se
            for l in (0,p**(s*e-1)):
                q=p**(s*e)
                x=y=0
                for t in reversed(w):x,y=t-y*q,x-l*y
                nr=x*x-l*x*y+q*y*y
                assert val(nr,p)>=min(c,h*s*e)
                C["Res"]+=1
            for i,j in product(range(1,J+1),range(-J,0)):
                if gcd(i,j)>1:continue
                u,v=(alpha,1) if swap else (1,alpha)
                assert val(a**i-b**(-j),p)>=min(s*e,val(i*u+j*v,p))
                C["linear"]+=1

def constants(C):
    for d in (1,5,19):
        for theta in [F(1,23),F(1,1),F(219,100)]:
            for z in (0,1,1000):
                tau=(2**20*d*(z+1))//theta+1
                s=tau*tau
                R=-(int((-2048*d*tau)//theta));S=s//R;N=R*S
                assert 500*R<s and 500*N>499*s
                assert F(9*N*N,64)-F(3*N,16)-F(N*R,2)>F(N*N,8)+1
                assert F(24*d,tau)<theta/1000
                assert F(24*d*tau,R*theta)<F(12,1000)
                assert F(R*z,s)<F(2,1000)
                assert (log(N)*d+2*d*log(d+1)/N)*2/s<F(1,100000)
                C["constants"]+=1

if __name__=="__main__":
    C=Counter()
    for L in (1,3,5,7,9,15,21):
        for R,S in ((2,5),(3,4),(2,12)):
            poly(L,R,S,C)
    constants(C);print(dict(C))
