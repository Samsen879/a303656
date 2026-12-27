# OPENBLAS_NUM_THREADS=1 python3 -I -B code/arch_window.py
"""Local moments, line masks, determinants and obstructions. Floats are diagnostic."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product,permutations
from math import gcd,log,ceil,pi,sin,prod,comb,exp
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from skew import dirs,fac,dot
from hankel_box import det
from quiet_torsion import subgroup
import numpy as np
from numpy.linalg import svd
from sympy import isprime
from cmath import exp as ce
C=Counter()
rng=Random(179)

def bez(u,v):
    r=max(abs(u),abs(v))
    return next((i,j) for i,j in product(range(-r,r+1),repeat=2) if v*i-u*j==1)

def line_masks():
    for D in [3,5,9,15,25,27,45,75,81,125]:
        p=next(1+i*D for i in range(1,5000) if isprime(1+i*D));g=subgroup(p,D)
        units=[i for i in range(D) if gcd(i,D)==1]
        B=list(dirs(D))
        for a in range(15):
            u,v=rng.choice([(u,v) for u,v in product(range(-6,7),repeat=2) if gcd(u,v)==1])
            w=bez(u,v)
            r=max(abs(u),abs(v))
            lines=defaultdict(list);orbits=rng.sample(B,min(len(B),rng.randint(2,12)))
            for ab,j in product(orbits,units):
                lines[dot((u,v),ab)*j%D].append((dot(w,ab)*j%D,ab))
            for z0,L in lines.items():
                k=D//gcd(z0,D);J=D//k
                R={s%k for s,_ in L}
                assert len(R)<=len(orbits) and len({s for s,_ in L})==len(L)
                assert len({(s%k,ab) for s,ab in L})==len({ab for _,ab in L})
                s0,_=rng.choice(L);y0=pow(g,J*s0,p)
                for s,_ in L:
                    x=pow(g,s-s0,p);y=pow(g,J*s,p)
                    m=sum(pow(x,i,p) for i in range(J))*pow(J,-1,p)
                    for t in R-{s0%k}:
                        h=pow(g,J*t,p)
                        m=m*(y-h)*pow(y0-h,-1,p)%p
                    assert m%p==int(s==s0)
                    C["mask values"]+=1
                C["coset masks"]+=1
                for j in {0,J*len(R)-1,rng.randrange(J*len(R))}:
                    # Lift z^j to a small frequency.
                    x,y=w[0]*j,w[1]*j
                    if abs(v)==r:
                        a=((y+r//2)//r)*(1 if v>0 else -1)
                    else:a=((x+r//2)//r)*(1 if u>0 else -1)
                    x-=a*u;y-=a*v
                    assert v*x-u*y==j and max(abs(x),abs(y))<=j/r+r
                    C["frequency lifts"]+=1

def resolvent():
    for u,h in product(range(1,10),range(1,5)):
        Z=[rng.randrange(2,20) for _ in range(u)]
        V=[[rng.randrange(-4,5) for j in range(u)] for i in range(h)]
        B=[[rng.randrange(-6,7) for j in range(h)] for i in range(u)]
        def scalar(i,j,t):return sum(V[i][k]*B[k][j]*Z[k]**t for k in range(u))
        # det(I-(1-x)V(I-xZ)^-1 B) times prod(1-xZ)
        def mul(a,b):
            y=[0]*(u+1)
            for i,x in enumerate(a):
                for j,w in enumerate(b):
                    if i+j<=u:y[i+j]+=x*w
            return y
        q=[1]
        for z in Z:q=mul(q,[1,-z])
        R=[[[int(i==j)-scalar(i,j,0)]+[scalar(i,j,t-1)-scalar(i,j,t) for t in range(1,u+1)]
            for j in range(h)] for i in range(h)]
        P=[0]*(u+1)
        for v in permutations(range(h)):
            s=(-1)**sum(x>y for i,x in enumerate(v) for y in v[i+1:])
            A=q
            for i,j in enumerate(v):A=mul(A,R[i][j])
            P=[x+s*y for x,y in zip(P,A)]
        assert sum(P)==prod(1-z for z in Z)
        for t in range(u+2):
            M=[[int(i==j)*(1-t*Z[i]) for j in range(u)]+B[i] for i in range(u)]+[
               [(1-t)*x for x in V[i]]+[int(i==j) for j in range(h)] for i in range(h)]
            assert det(M)==sum(x*t**k for k,x in enumerate(P))
            C['resolvent determinants']+=1
        for n in range(1,10):
            if 2*u<=n*h:
                assert h-u//n>=h/2
                C['small factor counts']+=1

def local():
    for level in range(3,9):
        n=2*level;T=100*n
        # Exact truncated log coefficients in z-1. The evaluations are diagnostics.
        A=[F(1)]+[F(0)]*n
        for j in range(1,level+1):
            A=[sum(((-1)**(r+1)*A[k-r]/r for r in range(1,k+1)),F(0)) for k in range(n+1)]
            assert sum(abs(a)*2**i for i,a in enumerate(A))<=4**n
            for D in (10**6,10**7):
                for x in range(-15,16,3):
                    z=ce(2j*pi*x/D)-1
                    b=sum(float(a)*z**i for i,a in enumerate(A))*(D/(2j*pi))**j
                    assert abs(b-x**j)<1.e-7*(1+abs(x**j))
                    C['log coordinates']+=1
        for D in (10007,30011):
            for x in range(ceil(8*n*D/T),D//2,49):
                assert abs(sin(pi*(T//n)*x/D)/((T//n)*sin(pi*x/D)))<=1/8
                C['window tails']+=1
    for W in [30,100,200,500]:
        s=ceil(W**(1/3))
        for c0 in [1,2,6,30,120]:
            for typ in range(3):
                B=defaultdict(list)
                for x in range(-W,W+1):
                    if typ==0:y=x*x-c0
                    if typ==1:
                        if not x or c0%x:continue
                        y=c0//x
                    if typ==2:y=x**3-c0*x
                    if abs(y)<=W:B[(x//s,y//s)].append((x,y))
                count=Counter((a-x,b-y) for T0 in B.values() for x,y in T0 for a,b in T0 if (x,y)!=(a,b))
                c=2+(typ==2)
                assert max(count.values(),default=0)<=c*c
                assert sum(map(len,B.values()))<=len(B)+sum(count.values())
                assert len(B)<=40*c*W**(2/3)+c*c
                C['curve grids']+=1
    for d in range(2,7):
        # Initial rank, integer minors, and row multiplication on small sets.
        v=[(i,j) for i in range(d+1) for j in range(d+1-i)]
        for _ in range(6):
            S=rng.sample(list(product(range(-12,13),repeat=2)),len(v))
            V=[[x**i*y**j for i,j in v] for x,y in S]
            if not det(V):continue
            z=[rng.randrange(1,6) for _ in v]
            h=rng.randint(1,d+1)
            A=[V[j][:] for j in range(len(v))]
            for i in range(h):
                L=[]
                for x,y in S:
                    p=prod(x-a if S[i][0]!=a else y-b for j,(a,b) in enumerate(S[:h]) if j!=i)
                    L.append(p)
                assert L[i] and sum(l!=0 for l in L[:h])==1
                A[i]=[sum(z[j]*L[j]*V[j][k] for j in range(len(v))) for k in range(len(v))]
            assert det(A)==det(V)*prod(z[i]*prod(x-a if x!=a else y-b for j,(a,b) in enumerate(S[:h]) if j!=i) for i,(x,y) in enumerate(S[:h]))
            C['integer replacements']+=1

def svd_tests():
    # Test paired singular spaces, using a cluster of increasing orders.
    for D,t,b in product([103,509,4093,65537],[3,7,11],[1,2,3]):
        j=np.arange(2*t+2)
        w=np.array([(-1)**int(i)*comb(len(j)-1,int(i)) for i in j],dtype=float)
        w/=max(abs(w))
        B=lambda t:np.exp(2j*pi*j[:,None]*np.arange(-t,t+1)[None,:]/D)
        for k in range(-t,t+1):
            approx=(1-ce(2j*pi*k/D))**(len(j)-1)/comb(len(j)-1,t)
            assert abs(approx-w@B(t)[:,k+t])<1e-12
            C["consecutive slope moments"]+=1
        X=w[:,None]*B(b);Y=B(t-b)
        U,S,_=svd(X,full_matrices=False)
        V,T,_=svd(Y,full_matrices=False)
        for a in (1e-2,1e-4,1e-6):
            h=sum(S>a);l=sum(T>a)
            if np.linalg.norm(X.T@Y)<a*a:
                assert h+l<=len(j)
                C["paired rank"]+=1
            M=V[:,:l].T
            if l<len(j):
                x=svd(M[:,:l+1],full_matrices=True)[2][-1].conj()
                assert max(abs(x@Y[:l+1,:]))<=a+1e-10
                C["sparse rows"]+=1

def probes():
    for D in (5,9,15,25,27,45,75,81):
        # A two-variable interpolation probe on the graph (z,z^s).
        s=2;v=[(i,j) for j in range(D//2+1) for i in range(2)]
        z=np.exp(2j*pi*np.arange(D)/D)
        B=np.array([z**(i+s*j) for i,j in v]).T
        for a,j in product([2,9,25,81],[1,3,8,10]):
            y=z**j/(z-a)
            w=np.linalg.lstsq(B,y,rcond=None)[0]
            assert max(abs(B@w-y))<1.e-12
            assert max(abs(z**j-(z-a)*(B@w)))<1.e-10
            assert sum(abs(w))<=2*D/(a-1)
            assert log(1+(1+a)*sum(abs(w)))<=6*log(D)
            C['external probes']+=1
    for k in [10**10,10**20,10**40]:
        assert 10**6*(1+2*log(k))/k<0.01
        C['exterior thresholds']+=1

def constants():
    # Check the exponents in H at the small endpoint, with rounding buffers.
    for H in [2**100,2**150,2**200,2**500]:
        k=ceil(10**5*log(H))
        # Divide all large scales by H^99800. Here m=D/H^20 and t=D/H^100.
        m=H**180;t=H**100;r=H**208;q=H**150
        assert k*k<=H and 2*m*H**4<H**198 and 10*(2*q)*k<m//1000
        assert 8*r*t*k<q*m//10 and q*(2*k+10)<m//100
        assert 40*H**108<H**110 and 2*110+66667+1 < 99900
        assert 1000*H**8*H**2*H**86 < H**200
        C['scales']+=1

if __name__=='__main__':
    line_masks();resolvent();local();svd_tests();probes();constants()
    print(C)
