#!/usr/bin/env python3
"""Here: python3 -I -B -S code/power_psi.py"""
from array import array
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log,lift,G

T=5023
M=200*T
Y=20000000

def tails():
    mu=[0]*(T+1);mu[1]=1
    for d in range(1,T+1):
        if mu[d]:
            for k in range(2*d,T+1,d):mu[k]-=mu[d]
    assert set(mu)=={0,1,-1}
    c=-sum((lift(F(mu[d],d)) for d in range(1,T+1)),lift(0))*(T+1)
    assert c>0 and c<1
    H=-sum((mu[d]*log(d)/d for d in range(1,T+1) if mu[d]),lift(0))-c*log(T+1)/(T+1)
    assert H<F("1.0000")
    step=array('i',[0])*(M+1)
    for j,x in enumerate(mu):
        if x:
            for m in range(j,M+1,j):step[m]+=x
    u=mx=0
    cost=lift(0);changes=0
    for m in range(1,M+1):
        u+=step[m]
        if m<=T:assert u==1
        penalty=(1-u)*G-c.l*(m//(T+1))
        if penalty>mx:
            cost+=lift(F(penalty-mx,m*G))
            mx=penalty
            changes+=1
    last=2+mu.count(1)
    assert mx<last*G
    cost+=lift(F(last*G-mx,(M+1)*G))
    err=(T+1)*(log(Y)+1)/Y
    assert cost<F(".0073") and err<F(".0045")
    assert H+2*cost+err<F("1.02")
    print("T cap changes",T,last,changes,"c",c,"main",H,"cost",cost,"upper",H+2*cost+err)

def small():
    flags=bytearray(b'\1')*(Y+1)
    flags[:2]=b'\0\0'
    powers=[]
    for p in range(2,isqrt(Y)+1):
        if flags[p]:
            flags[p*p::p]=bytes((Y-p*p)//p+1)
            q=p*p
            while q<=Y:
                powers.append((q,p))
                q*=p
    powers.sort(reverse=True)
    n=2;v=lift(0);gap=Y*G;count=0;worst=0;ex=0
    while n<=Y:
        r=min(Y,n+n//400)
        v+=flags.count(1,n,r+1)*log(r)
        while powers and powers[-1][0]<=r:
            t,p=powers.pop()
            assert t>=n
            v+=log(p)
        if r>=1000:
            assert v<F(102*n,100)
            gap=min(gap,102*n*G//100-v.h)
        else:
            ex=max(ex,v.h-102*n*G//100)
        worst=max(worst,-(-v.h*10**8//(n*G)))
        n=r+1;count+=1
    print('bins',count,'small extra',ex/G,'gap',gap/G,
          'worst x1e8',worst)
    assert ex<4*G

if __name__=='__main__':
    tails()
    small()
