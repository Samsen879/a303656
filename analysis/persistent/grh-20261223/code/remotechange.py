# Replay: OPENBLAS_NUM_THREADS=1 python3 -I -B code/remotechange.py | cmp - code/receipts/remotechange.txt
"""REMOTECHANGE: exact checks and a NumPy 2.3.5 spectral diagnostic."""
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk
from complement import loghi,loglo


def margins():
    J=128
    V=191*J
    assert 23*loghi(2)+2*loghi(V)-F(V,2)<-88*J
    assert F(V,2)-62*J-loghi(4)>30*J
    assert loghi(V)-F(V,2)<-90*J
    assert 16<2**(J//2)
    assert F(9,4)-19+F(1,2)< -15
    assert 1530+1<4096//2
    assert 2*loglo(7)>3
    assert F(18,100)*2**150>4 and F(202,100)*loghi(4)+F(7,10)<4
    assert F(24103,100000)<F(1,4)
    assert F(20,9)>F('.101495495339')
    print("support, norm, interval and price constants PASS")


def seed():
    m=3**162
    p=10*m+1
    assert p.bit_length()==261 and p%12==7
    assert pow(2,p-1,p)==1 and gcd(pow(2,(p-1)//3,p)-1,p)==1
    assert (m+1)**2>p
    # Each possible prime divisor is 1 modulo 3^162.
    M=p//2
    vals=[]
    for g in (9,25):
        d=M
        assert pow(g,d,p)==1
        for q in (3,5):
            while d%q==0 and pow(g,d//q,p)==1:
                d//=q
        assert all(d%q or pow(g,d//q,p)!=1 for q in (3,5))
        vals.append(M//d)
    assert vals==[5,1]
    # 2^((p-1)/3) has exact order 3.
    r=pow(2,(p-1)//3,p)
    assert pow(r*r,3,p)==1 and r*r%p!=1
    assert all(pow((-r if pow(g,M,p)!=1 else r)%p,M,p)==pow(g,M,p) for g in (3,5))
    assert (M//3)**6>2**260
    print("seed",p,"base 2 certificate PASS indices",*vals,"modified common order 3")


def local():
    # Exponents may be modelled on a cyclic group of size p-1.
    count=0
    for p in fk.primes_upto(4000):
        if p<=5 or p%4!=3:continue
        M=p//2
        for l,v in fk.factorize(M).items():
            q=l**v
            r=2*M//q
            for a in range(1,v+1):
                n=l**a
                for x in (0,1,2,l,l*l,q-1,q,p-3,p-2):
                    y=l**(a-1) if x%n==0 else 0
                    z=(x+r*((y-x)*pow(r,-1,q)%q))%(2*M)
                    assert (z-x)%r==0 and (z-y)%q==0
                    assert (M//(M//gcd(z,M))%n==0)!=(x%n==0)
                    count+=1
    print("CRT changes including high powers and unchanged components",count,"PASS")


def overlap():
    checks=0
    for N in (4,8,16,32,64,128):
        for h in (1,3,8,16):
            for U in (12*h,19*h):
                hist=[0]*(2*N*U+1)
                for B in range(U,2*U):
                    for u in range(1,N):
                        hist[B*u-5*h]+=1
                        hist[B*u+5*h+1]-=1
                assert sum(hist)==0
                from itertools import accumulate
                assert max(accumulate(hist))<=N+10*h*(1+loglo(N))
                checks+=1
    print("whole-step overlap tests",checks,"PASS")


def matrix():
    import numpy as np
    # Dimension, signed local rank and phase grid are deliberately small.
    tests=eq=wrong=0
    for N in (12,24,36):
        L=193
        js=np.arange(-L+1,L)
        z=2*np.pi*js/L
        weights=(1-abs(js)/L)/L
        for offset,sign in [(5,1),(13,-1),(29,1)]:
            y=np.arange(1,N//3+1)*0.792827
            col=np.exp(1j*np.outer(np.arange(N),y))
            mult=np.cos(np.outer(z,y))*(np.arange(len(y))+1)
            M=(col[None,:,:]*mult[:,None,:])@col.conj().T
            D=mult.sum(axis=1)
            m=np.arange(N)
            M[:,m,m]=0
            u=np.subtract.outer(m,m)
            v=np.exp(-1j*np.outer(z*67,m))
            C=-2*sign*np.cos(z*offset)
            tmp=np.exp(-1j*np.outer(z,u*67+offset)).reshape(len(z),N,N)
            tmp+=np.exp(-1j*np.outer(z,u*67-offset)).reshape(len(z),N,N)
            tmp[:,m,m]=0
            delta=-sign*tmp
            exact=C[:,None,None]*(v[:,:,None]*np.conj(v[:,None,:])-np.eye(N))
            assert np.max(np.abs(delta-exact))<1e-10
            eig=np.linalg.eigvalsh(M+delta)[:,N//2-1]
            assert np.max(np.abs(eig+D+C))<1e-9
            vals=np.exp(1j*np.outer(np.arange(1,42),z))@((eig+D)*weights)
            target=np.zeros_like(vals)
            target[offset-1]=sign
            assert np.max(np.abs(vals-target))<1e-9
            tests+=len(z)
            eq+=len(vals)
            wrong+=abs(-vals[offset-1]-sign)>1
    print("rank-one identities",tests,"target frequencies",eq,"reversed sign detected",wrong)


if __name__=='__main__':
    margins()
    seed()
    local()
    overlap()
    matrix()
