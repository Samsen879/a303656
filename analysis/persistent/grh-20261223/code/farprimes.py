# Replay: OPENBLAS_NUM_THREADS=1 python3 -I -B code/farprimes.py | cmp - code/receipts/farprimes.txt
"""Exact finite checks, plus a synthetic matrix diagnostic (NumPy 2.3.5)."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors
from orbitmatch import phi,div,mu
from complement import loghi,loglo


def margins():
    J=128
    assert loghi(900)<J and loghi(4096*J)<J/4
    assert loghi(8*16*J)<J/2 and loghi(20*16*J+5*J)<J*2
    assert F(5,2)+(12+loghi(5))/J+40<45
    assert 17*45*2==1530<4096//2 and 4096*12*16<2**20
    assert loghi(4096)-13*J+F(9,4)*J< -10*J
    # 4 N n sum j^-h (45J+ln(j+1)).
    assert loghi(4*2*4*(45*J+1))+F(13,4)*J-16*J*loglo(4)<-14*J
    assert loghi(4*10)+(43+2-80)*J<-33*J
    assert 2*24**2<2**11
    assert 2**3*7**8>8**8
    assert 8*(1+8**2)<2**12
    print("rank, modulus, kernel, tail and inversion margins PASS")


def projections():
    cases=0
    for n in range(3,202,2):
        # Test the identity on every possible index, including non-units.
        for x in range(n):
            y=0
            for t in div(n):
                if t==1:
                    continue
                j=t//gcd(t,x)
                f=mu(j)*phi(t)//phi(j)
                assert f==sum(v*mu(t//v) for v in div(gcd(t,x)))
                y+=f
                cases+=1
            assert y==n*(x==0)-1
        assert sum(phi(t) for t in div(n))==n
        for t in div(n):
            assert sum(1 for x in range(1,n,t) if gcd(x,n)==1)==phi(n)//phi(t)
    print("nontrivial additive orders",cases,"PASS")
    # Square and first-power multipliers of the norm twist.
    for r,f,j in product((1,3),(1,2),range(1,20)):
        eps=(1 if r==1 else -1)**(f*j)
        assert (1-eps)//2==(r==3 and f*j%2==1)
    checks=hit=axes=comp=0
    for p in fk.primes_upto(24000):
        if p<=5 or p%4!=3:continue
        M=p//2
        per=fk.periods(p)
        for n in divisors(M):
            if n==1 or n>199:continue
            for i,(a,b) in enumerate(((1,0),(0,1),(-1,1),(2,-3),(1,2))):
                assert gcd(gcd(a,b),n)==1
                base=pow(3,a,p)*pow(5,b,p)%p
                val=0
                for t in div(n):
                    if t>1:
                        j=fk.order(pow(base,(p-1)//t,p),p)
                        assert t%j==0
                        val+=mu(j)*phi(t)//phi(j)
                bit=pow(base,(p-1)//n,p)==1
                assert val==n*bit-1
                if i<2:
                    assert bit==(M//per[i]%n==0)
                    axes+=1
                hit+=bit
                comp+=len(fk.factorize(n))>1
                checks+=1
    print("true prime-direction tests",checks,"axes",axes,"multi-prime n",comp,"hit",hit)


def rank():
    # Exact integer circulant tests. v_j = (1,z,z^2,...) for z in the fourth roots.
    # Coordinates are pairs for Gaussian integers, computed in the frequency basis.
    def mul(x,y):
        return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]
    roots=[(1,0),(0,1),(-1,0),(0,-1)]
    checks=bad=dist=0
    for n in (12,16,20):
        for s in product(range(-2,3),repeat=4):
            diag=sum(s)
            a=[tuple(sum(s[b]*roots[(r*b)%4][u] for b in range(4))
                     for u in range(2)) if r else (0,0) for r in range(n)]
            ev=[-diag]*(n-4)
            for j in range(4):
                y=[mul(c,roots[-r*j%4]) for r,c in enumerate(a)]
                assert sum(w[1] for w in y)==0
                e=sum(w[0] for w in y)
                assert e==n*s[j]-diag
                ev.append(e)
            ev.sort()
            assert ev[n//2-1]==-diag
            bad+=ev[0]!=-diag
            checks+=1
            changed=[v+(-1)**i*F(i,n*20) for i,v in enumerate(ev)]
            assert abs(sorted(changed)[n//2-1]+diag)<F(1,20)
            dist+=1
    print("Gaussian integer matrices",checks,"wrong if minimum",bad,
          "bounded perturbations",dist)


def simulation():
    # Small signed measures, phases not pairwise orthogonal.
    # Use an artificial rational-frequency grid for (3555), no zeta zeros needed.
    import numpy as np
    N=18
    freq=np.arange(1,24)
    K=512
    j=np.arange(-K+1,K)
    q=2*np.pi*j/K
    e=np.exp(-1j*np.outer(q,freq))
    label=((17*freq)%13-5)+1j*((11*freq)%17-7)
    true=10-2*np.real(e@label)
    t=np.arange(7)
    z=np.exp(1j*np.outer(np.arange(N),t*0.34+0.0035*t*t))
    w=np.cos(np.outer(q,t+1))*(t+3)-0.2
    w[:,0]+=true-w.sum(axis=1)
    mat=(z[None,:,:]*w[:,None,:])@np.conj(z.T)
    mat[:,np.arange(N),np.arange(N)]=0
    eig=np.linalg.eigvalsh(mat)[:,N//2-1]
    assert np.max(np.abs(eig+true))<1e-9
    weight=(1-abs(j)/K)/K
    got=np.conj(e.T)@(eig*weight)
    assert np.max(np.abs(got-label))<1e-9
    reverse=np.abs(e.T@(eig*weight)-label)
    assert np.count_nonzero(reverse>1e-5)==np.count_nonzero(label.imag)
    print("numerical nonorthogonal nodes",len(t),"matrices",len(j),"recoveries",len(got),
          "frequency sign detected",np.count_nonzero(reverse>1e-5))


if __name__=='__main__':
    margins()
    projections()
    rank()
    simulation()
