"""Here: python3 -I -B -S code/twocheck.py"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from twosides import weights,sieved,marginal,S,bins,top,F,u,topp,linear,norm2prime,L,powers
from math import gcd,prod
from fractions import Fraction
from edgeweight import fk

def candidates():
    A={i:weights(i) for i in range(3,16)}
    p=[3,5,7,11,13,17];L0=prod(p)
    # For each possible status and three multipliers prime to L0.
    count=0
    for mask in range(64):
        for k in (1,47,349):
            d=k*prod(r for i,r in enumerate(p) if mask>>i&1)
            assert gcd(k,L0)==1
            h=[0]*3
            for n in range(1,11001):
                t=2*(2*n-1)*d+1
                if gcd(t,L0)==1:
                    z=int(t%3==1);v=int(t%5 in (2,3))
                    h[0]+=z;h[1]+=v;h[2]+=int(z!=v)
                if n<60 or n%197==0 or n in (8191,8192,8193):
                    for y,a in A.items():
                        assert max(h)*2*S<=max(2*n,2**y+1)*a[mask]
                        count+=1
    print('sieve sample comparisons',count)
    n=0
    for p0 in fk.inert_primes(19,2**18):
        z,g=fk.periods(p0)
        D=z*g//gcd(z,g);C=(p0-1)//(2*D)
        assert p0==2*C*D+1 and gcd(p0,L0)==1 and C%2==1
        for b,f in ((3,p0%3==1),(5,p0%5 in (2,3)),(15,(p0%3==1)^(p0%5 in (2,3)))):
            assert f==(pow(b,D,p0)==p0-1)
            n+=1
    print('real candidate tests',n)

def compare():
    # At logarithmic position zero compare full rational masses.
    B=list(bins())
    n=0
    cells=80
    t=[S]+[0]*cells
    for k,w,p,j in B[:6]:t=marginal(t,p,k)
    v=sieved(B,0,cells)
    for i,j in zip(t,v):
        assert abs(i-j)<50000
        n+=1
    for y in (0,3,6,9,12,15):
        v=sieved(B,y,cells)
        a=weights(y)
        # z=0 and z=1 are the two transforms: total and no powers on the first side.
        for h in (0,1):
            full=F()
            for s in range(64 if h else 1):
                for j in range(64):
                    w=a[s]*a[j]
                    for i,(b,m,p,f) in enumerate(B[:6]):
                        g=(s>>i&1)+(j>>i&1)
                        if g==2:w*=F(4*(p+1),3*(p-1)**2)
                        if g==1:w*=F(4,3*(p-1))
                    full+=w
            if h:assert 0<=v[0]-full/S<100000
            else:assert abs(v[0]-v[1]-full/S)<100000
            n+=1
    print('marginal comparisons',n)

def gridcheck():
    A=[0]*177
    p=[r for r in fk.primes_upto(2**22) if r>2**18]
    for r in p:A[(r**8).bit_length()]+=top(S,r*r)
    low=high=0
    z=0
    # Right endpoint is 2^80. Keep only actual primes through 2^22.
    for b in reversed(range(145,641)):
        if b<=176:low+=A[b]
        high+=topp(b)*S
        assert low<=high
        z+=1
    print('outer cumulative tests',z)
    # Small integer arrays compare both orders of summation.
    T=[0]*(L+1);W=T.copy()
    A=[(0,15),(4,7),(7,11),(24,8),(L,3)]
    B=[(0,21),(12,9),(15,8),(26,1),(L,2)]
    for X,E in ((A,T),(B,W)):
        for i,w in X:
            for j in range(i+1):E[j]+=w
    count=0
    for m in (28,40,56):
        M=powers(m)
        R,Z=norm2prime(M,T,W,0)
        for s in range(1,78):
            x=linear(R,Z,M,s,m)
            d=sum(a*b*c*M[i]*M[i]*M[j]*M[k] for i,a in B for j,b in A for k,c in A if i+min(j,k)>=s)
            w=(m-1)*u
            n=x*S**7/d
            assert n**w*2**(2*s)>=1
            assert n**w*2**(2*s)<1+F(1,2**60)
            count+=1
    print('dot products',count,'PASS')

if __name__=='__main__':
    candidates()
    compare()
    gridcheck()
