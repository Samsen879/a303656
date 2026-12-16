#!/usr/bin/env python3
"""Here: python3 -I -B -S code/windows.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from math import comb,gcd,prod,isqrt
from pathlib import Path
from resource import RLIMIT_AS,setrlimit
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from native_height import divisors

def mu(d):
    a=fk.factorize(d)
    return 0 if max(a.values(),default=0)>1 else (-1)**len(a)

def phi(d):
    return prod(q**(i-1)*(q-1) for q,i in fk.factorize(d).items())

def large_sieve():
    # Sum over primitive characters using orthogonality and conductor inversion.
    count=0
    for n in (1,3,11,37,71,108):
        a=[(i*i+7*i+1)%23-11 for i in range(n+1)]
        A=sum(i*i for i in a[1:])
        left=0
        for f in range(1,45):
            t=0
            for d in divisors(f):
                cell=Counter()
                for i in range(1,n+1):
                    if gcd(i,f)==1:cell[i%d]+=a[i]
                t+=mu(f//d)*phi(d)*sum(v*v for v in cell.values())
            assert t>=0
            left+=t
            assert left<=A*(n+10*f**2*F(2*((2*f).bit_length()-1),3))
            count+=1
    # Exact inversion at all prefix lengths.  Each complex root below is
    # encoded by its exponent: sum of all characters at a residue is known.
    cuts=0
    for M in [1,2,4,8,16,32,64]:
        for h in range(M+1):
            for v in range(M):
                assert sum(M if not (j-v)%M else 0 for j in range(h))==M*(v<h)
                cuts+=1
    print('squared large sieve/finite Fourier prefixes',count,cuts)

def euler(x,r,w):
    n=r*(r-1) if r!=1 else 1
    a=[0]+[1]*x;b=a[:]
    ell=[None]*(x+1)
    for p in fk.primes_upto(x):
        if p<=5:
            for u in range(p,x+1,p):a[u]=b[u]=0
            continue
        if r==1:f=1
        elif p%r==1:f=1 if pow(w,(p-1)//r,p)==1 else r
        else:f=next(i for i in range(2,r) if pow(p,i,r)==1)
        assert n%f==0
        if r>1:
            roots=sum(pow(t,r,p)==w%p for t in range(p))
            assert n*(f==1)==(r-1)*(p%r==1)*roots
        j=1
        while p**j<=x:
            if not j%f:ell[p**j]=(p,n)
            for v in range(p**j,x+1,p**j):
                if not (v//p**j)%p:continue
                k=j//f
                a[v]*=0 if j%f else comb(k+n//f-1,k)
                b[v]*=0 if j%f else (-1)**k*comb(n//f,k)
            j+=1
    return a,b,ell

def vaughan():
    total=0
    for r,w in [(1,1),(3,3),(3,5),(5,3),(5,5)]:
        x=900
        a,b,ell=euler(x,r,w)
        divs=[[]]+[divisors(i) for i in range(1,x+1)]
        for U in [1,3,7,20,33,77]:
            def clipped(n):
                return sum(b[u]*a[n//u] for u in divs[n] if u<=U)
            BA=[0]+[clipped(n) for n in range(1,x+1)]
            for i in range(1,x+1):
                assert sum(b[u]*a[i//u] for u in divs[i])==(i==1)
                word=Counter()
                if ell[i] and i<=U:word[ell[i][0]]+=ell[i][1]
                for d in divs[i]:
                    if d<=U:
                        for p,j in fk.factorize(i//d).items():word[p]+=j*b[d]*a[i//d]
                    if ell[d]:
                        p,q=ell[d]
                        e=i//d
                        word[p]+=q*((d>U)*(e==1)-BA[e])
                if ell[i]:word[ell[i][0]]-=ell[i][1]
                assert not any(word.values())
                total+=1
    for k in (1,2,7,20,40):
        for v in range(100):
            assert comb(k+v-1,v)**2<=comb(k*k+v-1,v)
    print('Vaughan convolution (exact formal logs)',total)

def arithmetic_edges():
    # Bounds at a much smaller exponent parameter: compare exponents only.
    for j in (1024,2048,10240,22222):
        assert j>=2*(j+1).bit_length()+8
        assert 4097*j<2**j
        # Comparisons of the exponents, with y=2^t and T<=t<2T.
        assert 2**(j//2)>2**(7*j//100+20)
        # Gamma lower and upper endpoint, N=2^16 T and T<=t<=2T.
        assert (16+j-3)*2**16>2*(50000+4)
        assert 2**j>100*(2**16+50000)
        assert (4100*2+1)-50000<-2000
        assert 3*2**j<2**(2**10+j)
        assert (2**(j+1))**3 < 2**(4*j)
        assert F(11,1000)<F(98,100)-F(96,100)-F(21,10000)
    for m in range(1,10000):
        fs=fk.factorize(m)
        assert F(m,phi(m))<=len(fs)+1<=m.bit_length()
    terms=0
    for u in (F(1,2),F(1),F(2),F(3,2)):
        for j in (1,3,7,15,33):
            for v in (F(0),F(1,2),F(3,5)):
                # Taylor weight for the exceptional zero contribution.
                assert 0<= (u/(1+u-v))**(j+1)<=1
                terms+=1
    print('endpoint groups',terms)

def gamma():
    # Auxiliary floating checks only. Exact proof uses integration by parts.
    from math import log,exp,factorial
    tests=0
    for j in (1,2,7,23,64,100):
        def tail(v):
            return exp(-v)*sum(v**i/factorial(i) for i in range(j+1))
        for u in (log(19),log(10619071),89,690,1200):
            w=0
            for t in range(1,25):
                v=u/2**t
                z=tail(v)-tail(2*v)
                assert -1e-12<z<1+1e-12
                w+=z
                tests+=1
            assert -1e-12<w<1+1e-12 and abs(w-tail(u/2**24)+tail(u))<1e-12
    print('gamma bands (floating check only)',tests)

if __name__=='__main__':
    assert __debug__
    setrlimit(RLIMIT_AS,(192<<20,192<<20))
    large_sieve();vaughan();arithmetic_edges();gamma()
