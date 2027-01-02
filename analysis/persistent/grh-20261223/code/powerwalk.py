"""Here: python3 -I -B -S code/powerwalk.py
Tail masses for the multiplicative weight on all odd numbers and its first power derivative.
"""
import sys
from pathlib import Path
from functools import lru_cache
from fractions import Fraction as F
from math import ceil,prod
sys.path.insert(0,str(Path(__file__).resolve().parent))
from edgeweight import fk,S,top,bins,mass,step,last
from transferbit import V0,V1
from linegrid import pw
levels=(10,14,18,22,26)
def lg(p):return F((p**64).bit_length(),64)
def g(p):return F(1,3) if p<=31 else F(1)
def up(x):return ceil(x*S)
@lru_cache(1)
def constants():
    # pi(2^b) by dyadic summation, b>=18.
    small=fk.primes_upto(2**18)
    assert len(small)==23000
    D=sum((p**64).bit_length()-1 for p in small)
    def hi(k):return 2**k*(1+F('.45')*pw(-k,4))/V0
    worst=F(0)
    for b in range(18,65):
        n=len(small) if b==18 else len(small)-F(D,64*18)+hi(b)/(b-1)+sum(hi(k)/(k*(k-1)) for k in range(19,b))
        worst=max(worst,n*b/2**b)
    assert worst<F('1.623')
    Q=1+F(1,1<<220)
    assert Q*F('2.221')/F('.3691')<F('6.02')
    assert Q*F('.35056')/F('.3691')<F('.95')-F(1,2**200)
    assert V0*224>155
    # Prime powers over the common threshold.
    n=1<<16
    primes=[p for p in small[1:] if p<n]
    tail=(F(n+1,n)**2*(16+1/V0))/n
    assert tail<F('.00027')
    assert sum((1+g(p))*lg(p)/(p-1)**2 for p in primes[:100])+sum(
            ceil((1+g(p))*lg(p)*10**14/(p-1)**2) for p in primes[100:])/F(10**14)+2*tail<F('1.06')
    J={}
    c=10**15
    for b in range(18,65):
        total=ceil(c*tail)
        for p in primes:
            a=p*p
            while a<=1<<b:a*=p
            total+=top(c*((p**64).bit_length())*p*p,64*a*(p-1)**2)
        J[b]=top(total*S,c)
    L=[(1,F(1),F(1),F(0))]
    for p in primes[:10]:
        x=g(p)/(p-1)
        a=x*p/(p-1)
        w=(1+g(p))*lg(p)/(p-1)**2
        L.extend((k*p,r*x,s*a,t+w/a) for k,r,s,t in L[:])
    delta={}
    for m in levels:
        d=sum(r*max(0,2*lg(k)-m) for k,r,s,t in L)
        e=sum(s*(t+F('1.06'))*max(0,2*lg(k)-m) for k,r,s,t in L)
        delta[m]=(up(d),up(e))
    return J,delta,worst
def extra(V,k,a,b,W):
    # Add a*z^(2k)/(1-b*z^k) times V to W.
    h,f=a.numerator,a.denominator
    c,d=b.numerator,b.denominator
    A=[top(h*V[0]*d,f*(d-c))]
    for i in range(1,len(V)):
        A.append(top(h*d*V[max(0,i-2*k)]+c*f*A[max(0,i-k)],d*f))
    for i,z in enumerate(A):W[i]+=z
def one(V,W,k,a,p,single=False):
    if single:
        b=F(1,p)
        step(k,g(p)*a,b,W)
        extra(V,k,(1+g(p))*lg(p)*a*b,b,W)
        step(k,g(p)*a,b,V)
    else:
        b=F(1,p)
        y=b+a/2
        assert y<1
        step(k,a,y,V);step(k,a,y,W)
        m=F(k,8) if k<=144 else 64
        extra(V,k,2*m*a*b,b,W)
@lru_cache(1)
def series():
    V=[S]+[0]*(8*last)
    W=[0]*len(V)
    for j,a,p,flag in bins():one(V,W,j,a,p,flag)
    out={18:(V[0],tuple(W[::8]))}
    for j in range(145,513):
        if j%8==0:
            v=V[:];w=W[:]
            one(v,w,j,mass(j,1,True),1<<18)
            out[j//8]=(v[0],tuple(w[::8]))
        one(V,W,j,mass(j,1,False),1<<18)
    return out
if __name__=='__main__':
    J,L,worst=constants()
    print('pi x1e12',ceil(worst*10**12))
    for m,d in L.items():print('penalty',m,'x1e12',*(top(x*10**12,S) for x in d))
    for b,(v,w) in series().items():
        assert len(w)==last+1 and all(x>=y>=0 for x,y in zip(w,w[1:]))
        print('bits',b,'x1e12 excess total and tails',*(top(x*10**12,S) for x in (J[b],v,*w[::20])))
