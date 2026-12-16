#!/usr/bin/env python3
"""Here: python3 -I -B -S code/occupancy_levels.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors
from rms_window import log
U=10000
G=7770

def exact():
    b=10**8-4
    z=log(b)
    assert 4*z/b<F('.000001')
    assert 100*b<2**100
    assert 6*F(1,b)*log(2)<F('.0000001')
    assert 3891*7772*5<10**12
    assert F('.4997')*(1-4*z/b)/2>F('.2498')
    assert F('.4999')*(1-4*z/b)/2>F('.2499')
    assert F(7772,U)<F('.78')
    assert 3*G-2*11660==-10 and G+3890==11660
    assert F('.776')*F('1.000001')<F('.777')
    assert F(1,25000000)+F(1,2**22)+F(5,10**8)<F(1,10**6)
    assert F('.798137')+F('.044')/F('.219')+F('.000017')+F('.089')/256+F('.00019')+F(1,2**88)<F('.99961')
    assert F('.0174231266')+F('.8691062')**2/(4*F('.81415'))==F(203021435241,814150000000)<F('.2499')
    assert F('-.0042383432')+F('.9471336')**2/(4*F('.88695'))==F(24500701729,98550000000)<F('.24862')
    worst=(-1,0,0);num=0
    for i in range(G+2):
        # g=i/U. a=A/(2U), B=C/U; all area comparisons use units of 1/(2 U^2).
        A=3*G-i+16
        C=6*G-4*i+22
        assert A>2*(i+1)
        assert 2*C-A>2*(i+1)
        def yes(t):
            return (2*C-3*t)*t<2*2499*U
        left=0
        right=C//3
        assert not yes(right)
        while right>left+1:
            m=(left+right)//2
            if yes(m):left=m
            else:right=m
        h=left
        assert yes(h) and not yes(h+1)
        v=max(i+1-h,0)
        top=(A-2*h)*v-v*v
        assert top<2*2498*U
        worst=max(worst,(top,i,h))
        num+=1
    print('levels, maximum, index, h*',num,F(worst[0],2*U*U),worst[1],worst[2])

def raw():
    # Sort every active cell and test the C1 tail bound at every distinct threshold.
    st=Counter()
    for p in fk.inert_primes(5,250):
        h,g=fk.periods(p)
        M=(p-1)//2;K=h*g;U0=gcd(h,g)
        for c in fk.CLASSES:
            for z in (1,2,(3**c[0]+5**c[1])%p):
                if not z:continue
                pts=fk.fibre(p,c,z)
                for d in divisors(M):
                    a=gcd(d,h);b=gcd(d,g)
                    v=gcd(d,U0)
                    K0=K//(a*b)
                    C=Counter((i%a,j%b) for i,j in pts)
                    large=sorted((n for n in C.values() if n*p>2*p+8*K0),reverse=True)
                    for n in set(large):
                        N=sum(t for t in large if t>=n)
                        ct=sum(t>=n for t in large)
                        R=F(M*n,d*K0)
                        assert ct*n**3<=512*K0
                        assert N*n**2<=512*K0
                        assert F(M*N,K)*R**2<=512*F(M**3,K**2)
                        st['thresholds']+=1
                    for n in C.values():
                        if n*p<=2*p+8*K0:
                            assert F(M*n,d*K0)<=F(2*M*v,K)+F(8*M,p*d)
                            st['small']+=1
                    st['projections']+=1
    print(st)

def synthetic():
    # An active example can be rare near the origin; use the multiplicative subgroups
    # of two-power order in the same actual prime field.
    st=Counter()
    for p in (65537,786433):
        for h,g in ((8,8),(16,8),(64,16),(128,32),(256,256),(512,128)):
            for t in range(1,p):
                if pow(t,(p-1)//2,p)!=1:break
            A=[pow(t,j*(p-1)//h,p) for j in range(h)]
            B=[pow(t,j*(p-1)//g,p) for j in range(g)]
            counts=Counter((x+y)%p for x in A for y in B)
            T={}
            for z,n in counts.items():
                if z and n*p>2*p+8*h*g:
                    assert n**3<=512*h*g
                    key=(pow(z,h,p),pow(z,g,p))
                    assert T.setdefault(key,n)==n
                    st['active']+=1
            for n in set(T.values()):
                large=[v for v in T.values() if v>=n]
                assert len(large)*n**3<=512*h*g
                assert sum(large)*n**2<=512*h*g
                st['prefix']+=1
                st['multiple']+=len(large)>1
    assert st['active']
    print(st)
if __name__=='__main__':
    assert __debug__
    exact();raw();synthetic()
