# OPENBLAS_NUM_THREADS=1 python3 -I -B code/cauchy_pair.py
"""Difference grouping, two folded p-adic estimates, and height obstruction."""
from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import product
from math import comb,lcm,factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fold_gap import vp,classes
from energy import fk
from cauchy_rank import harmonic
from sympy import Matrix
C=Counter()

def logunit(a,p,k):
    a=F(a)
    m=p**(k+5)
    assert a.numerator%p and a.denominator%p
    b=pow(a.numerator*pow(a.denominator,-1,m),p-1,m)-1
    s=0
    for t in range(1,4*k+10):
        u=p**vp(t,p)
        s+=(-1)**(t-1)*(pow(b,t,m*u)//u)*pow(t//u,-1,m)
    return s*pow(p-1,-1,m)%m

def lgfloor(n,p):
    z=0
    while n>=p:
        n//=p
        z+=1
    return z

def pairing(z,p,e,M,L):
    assert M>=2*L
    for a in z:
        assert fk.order(a%p,p)%2
    D=2*L-1
    n=len(z)
    k=2*(M-L)*e-lgfloor(2*M,p)
    B=Matrix([[comb(t,h)*a**t if i in block else 0
                for i,a in enumerate(z) for h in range(L+1)]
              for block in classes(z,p,e) for t in range(M)])
    vv=B.nullspace()
    if not vv:return
    C['sets']+=1
    V=[]
    for x in vv[:6]:
        v=lcm(*(int(c.q) for c in x))
        V.append([int(t*v) for t in x])
    def pair(x,y):
        co=defaultdict(int)
        J=F(0)
        lp=0
        for i,a in enumerate(z):
            for j,b in enumerate(z):
                s=a+b
                log=logunit(s,p,k)
                for u,v in product(range(L+1),repeat=2):
                    t=u+v
                    g=x[i*(L+1)+u]*y[j*(L+1)+v]*a**u*b**v*comb(t,u)
                    if not g:continue
                    if t==D+1:
                        J+=F(g,t*s)
                    else:
                        q=g*comb(D,t)*s**(D-t)
                        lp+=q*log
                        co[F(a,b)]+=q
                        J+=q*(harmonic(D)-harmonic(D-t))
        lp2=sum(c*logunit(1+d,p,k) for d,c in co.items())
        assert vp(lp-lp2,p)>=k
        assert vp(lp+J,p)>=k
        de=lcm(*range(1,2*L+1))*lcm(*(a+b for a in z for b in z))
        assert (J*de).denominator==1
        C['pairings']+=1
        C['active']+=int(bool(J))
        return J,co
    res=[pair(x,y) for x in V for y in V]
    ds=sorted(set().union(*(set(c) for j,c in res)))
    a=Matrix([[c[d] for j,c in res] for d in ds])
    R=Matrix([[j for j,c in res]])
    C['independent']+=int(a.rank()<a.col_join(R).rank())
    for v in a.nullspace()[:5]:
        v*=lcm(*(int(u.q) for u in v))
        j=sum(int(u)*J for u,(J,c) in zip(v,res))
        assert vp(j,p)>=k
        C['relations']+=1
        C['nonzero']+=int(bool(j))

def tests():
    for z,p,e in [([1,729,729**2,729**3],7,1),
                  ([1,9**21,9**42],7,2),([1,9,25,729,9**4,25*729],7,1),
                  ([1,12,23,34,45],11,1)]:
        for M,L in [(3,1),(4,2),(6,3),(7,3)]:
            pairing(z,p,e,M,L)
    for n in [16,32,64,100,256]:
        for k in (3,5,10):
            if k>=n:continue
            B=n**(2*k)
            z=range(1,n+1)
            H=[[t**j for t in z] for j in range(k+1)]
            A=[[B*y-x for x,y in zip(H[j],H[j+1])] for j in range(k)]
            assert max(max(a) for a in A)<=n**(3*k)
            assert all(x+sum(B**j*A[j][i] for j in range(k))==B**k*H[-1][i] for i,x in enumerate(H[0]))
            assert n*n**(k*k)<B**k
            C['chain']+=1
    for n in [1,2,3,8,50,100,10**8]:
        for L in (2*n,3*n,n*n+2*n,4*n*n):
            d=L-2*n
            q=L+d+1
            assert 2*(d+n)<q<=2*L+1
            assert n*(d+1)-q==n*(L+1)-2*n*n-q
            C['plateau']+=1
    for n in (3,4,12,100,300,10000,10**12):
        for L in (n*n, n*n*2):
            d=n*(L+1)
            for N in (1,n//2,max(1,n//64)):
                m=4*L
                assert n*(2*n*n+2*L-2*n+1+4*m*N)<=d*(4+16*N)
                C['compression bounds']+=1
    print(C)
if __name__=='__main__':tests()
