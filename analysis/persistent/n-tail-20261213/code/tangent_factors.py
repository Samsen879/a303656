#!/usr/bin/env python3
"""Here: python3 -I -B -S code/tangent_factors.py .work/flogs code/receipts/flogs.txt"""
import sys
from math import gcd
from pathlib import Path
from subprocess import check_output
from random import Random
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from tangent import shift,resultant,val

def check_log(exe,receipt):
    gen=Random(773)
    cases=list(range(2,151))+[i for k in range(2,32) for i in (2**k-1,2**k,2**k+1)]+[gen.randrange(10**7,2*10**9) for j in range(1000)]
    z=check_output([exe,'test'],text=True,input='\n'.join(map(str,cases)))
    assert len(z.splitlines())==len(cases)
    for p,s in zip(cases,z.splitlines()):
        r,y=map(int,s.split());assert r==p
        a=p.bit_length()-1
        x=p<<(130-a)
        for k in range(40):
            z=x*x; b=int(z>=2**261)
            a=2*a+b;x=z>>(130+b)
        assert y<=a<=y+1
    n,S,T,L,U=map(int,Path(receipt).read_text().split()[1:])
    assert n==48780228 and T-S==2*n and S>>40==L==T>>40==U==1435482333
    print('logs',len(cases),'PASS',L)
    return L

def mul(A,B):
    C=[0]*(len(A)+len(B)-1)
    for i,x in enumerate(A):
        for j,y in enumerate(B):C[i+j]+=x*y
    return C
def disc(A):
    if A[-1]==0:
        # Swap to a nonzero leading coefficient. This may also be needed after another shift.
        for k in range(1,len(A)+1):
            T=shift(A,1,0,k,1)
            if T[-1]:return disc(T)
        assert False
    return abs(resultant(A,[k*y for k,y in enumerate(A) if k])//A[-1])
def w(A,p,r):
    return val(gcd(*shift(A,1,r,0,p)),p)
def local():
    gen=Random(1811)
    tests=positive=equal=pairs=0
    for p in (7,11,17,31):
        for d in range(1,7):
            for k in range(40):
                r=gen.randrange(p)
                j=gen.randrange(d+1)
                A=[gen.randrange(-p,p)*p**max(j-i,0) for i in range(d+1)]
                A[j]=1
                A=shift(A,1,-r,0,1)
                c=gcd(*A);A=[a//c for a in A]
                assert w(A,p,r)==j
                B=shift([p,1,2,p+2],1,-r,0,1)
                b=w(B,p,r)
                assert w(mul(A,B),p,r)==j+b
                R=resultant(A,B)
                if R:
                    assert val(R,p)>=j*b
                    pairs+=1
                if d==1:continue
                t=disc(A)
                if not t:continue
                v=val(t,p)
                assert v>=j*(j-1) and t<=2**(d*(d-1))*sum(map(abs,A))**(2*d-2)
                assert t==disc(shift(A,1,0,gen.randrange(1,20),1))
                tests+=1;positive+=j>=2;equal+=v==j*(j-1)
    print('discriminants',tests,positive,equal,'resultants',pairs,'PASS')

def table(L):
    H=594372000000
    assert 9**100000<2**316993 and 25**250<2**1161
    assert 316993*250*47>=1161*32*100000
    assert F(6*10**12*316993,3200000)+10**7+80+38*1210<=H
    h=F(H,L);m=1000
    print('height per log',float(h))
    for N in (1172,1173,1174,1180,1185,1190,1195,1200,1205,1206,1207):
        assert m<=N<=2*m and m-F(N,2)<=h
        E=int((m*m-2*N*h-F(N*N,L))/(m-2*h))
        assert 0<=E<=N-m and (m-E)*m>(2*N-2*E)*h+F(N*N,L)
        assert (m-E-1)*m<=(2*N-2*(E+1))*h+F(N*N,L)
        dmax=N//(E+1)
        # Necessary discriminant constraint at the adjusted weights.
        good=[1];a=m-E;b=N-2*E
        for d in range(2,dmax+1):
            j=(a*(d-1)+b-1)//b
            def bound(j):
                return F(a*j,d)-F(b*j*(j-1),2*d*(d-1))
            v=bound(j)
            assert v==max(map(bound,range(d+1)))
            if v+F(b,2*L)>=F(m*a,N)-b*h/N:
                good.append(d)
        print(N,E+1,dmax,max(good))
    assert m*m<=2*1208*h+F(1208**2,L)

if __name__=='__main__':
    L=check_log(*sys.argv[1:3])
    local()
    table(L)
