#!/usr/bin/env python3
"""From this folder: python3 -I -B -S code/mahler_reduction.py"""
from collections import Counter
from math import gcd
from itertools import product
from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log

def mul(A,B):
    z=Counter()
    for (i,j),x in A.items():
        for (u,v),y in B.items():
            z[i+u,j+v]+=x*y
    return {p:t for p,t in z.items() if t}

def face(A,u,k):
    top=max(u*i+k*j for i,j in A)
    return {p:v for p,v in A.items() if p[0]*u+p[1]*k==top}

def power_faces():
    c=Counter()
    for d in range(1,9):
        for k in range(1,d+1):
            for u in range(1,k+1):
                if gcd(u,k)>1:continue
                v=[{(0,0):1}]
                H=1
                for l in range(1,d//k+1):
                    r=l%3+1;s=l%5+1
                    v.append({(k,0):r,(0,u):-s});H*=max(r,s)
                    f={(0,0):1}
                    for A in v:f=mul(f,A)
                    P=mul(f,{(0,0):1,(0,1):-1,(1,2):2,(2,0):-4})
                    assert face(P,u,k)==mul(face(f,u,k),face({(0,0):1,(0,1):-1,
                                                              (1,2):2,(2,0):-4},u,k))
                    assert sum(map(abs,f.values()))<=2**(2*d)*H
                    for x in [F(1,2*H),2*H]:
                        z=sum(a*x**(i//k) for (i,j),a in f.items())
                        assert 2**l*abs(z)>=1
                        c['endpoints']+=1
                    c['products']+=1
    for h in (0,1,10,10**10,10**60):
        for d,k in product((1,100,10**5),(1,3,4)):
            assert F(2*100*d*d*(1+h),k*d)>h+3*d
            assert F(16*30,17)*log(10)+F(1010,17)<55*log(10)
    print(c)

if __name__=='__main__':power_faces()
