#!/usr/bin/env python3
"""Here: python3 -I -B -S code/dual_spectrum.py"""
from collections import Counter
from itertools import product
from fractions import Fraction as F
from math import comb,gcd,pi,exp
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hankel_box import det
from shift_space import near,C

def dot(x,y):return sum(i*j for i,j in zip(x,y))
def euc(x):return dot(x,x)
def project(v,a):
    d=F(dot(v,a),euc(a))
    return tuple(x-d*y for x,y in zip(v,a))

def theta(counters):
    # Small Euclidean lattices; finite floating point diagnostic, not a tail bound.
    for u,v,w in product([1,2,3],[1,2,4],[0,1,2]):
        for s in [F(1,2),F(2),F(3)]:
            dual=lambda i,j:(i/u,(j-w*i/u)/v)
            primal=lambda i,j:(i*u+j*w,j*v)
            A=[exp(-pi*float(s)**2*euc(primal(i,j))) for i,j in product(range(-30,31),repeat=2)]
            y=sum(A)*float(s)**2*u*v
            z=sum(exp(-pi*euc(dual(i,j))/float(s)**2) for i,j in product(range(-70,71),repeat=2))
            assert abs(y-z)<1e-9*max(y,z)
            counters['gauss']+=1
    for n in range(1,101):
        assert exp(-2*pi*n)*2**(n/2)<F(1,20)
        assert exp(-pi*n)*2**(n/2)<F(1,10)
        assert 2*F(n-1,4*n)+F(1,2*n)==F(1,2)
        counters['tail']+=1

def dual(counters):
    # Projection and anchoring for actual grids with a top edge.
    for L in [1,2,3]:
        a=9**L;b=25**L;q=gcd(a-1,b-1)
        for I in [1,2,3,5,9,14]:
            E=list(C(a,b,I));x=[a**(I-r)*b**j for r,j in E];A=a**I
            assert x[0]==A and gcd(*x)==1
            for k in [-2,-1,0,1,2]:
                h=(-k*pow(q,-1,A))%A
                z=[near(F(h*t,A)) for t in x]
                v=project(z,x);u=[w-F(h*t,A) for w,t in zip(z,x)]
                assert all(w.denominator==1 for w in u) and project(u,x)==v
                assert all(w-v[0]*F(t,A)==zz for w,t,zz in zip(v,x,z))
                assert all(w==F(k,q)*(1-F(t,A)) for t,w in zip(x,z))
                counters["project"]+=1
    # Inhomogeneous transfer test via all primitive one dimensional kernels.
    for p,r in product(range(1,13),repeat=2):
        if gcd(p,r)!=1:continue
        E=(p,r);z=(r,-p);le=euc(z)
        for Y in [1,3,5,11,25]:
            for x in [(2,3),(0,1),(p,r)]:
                if le<=Y**2 and dot(z,x):continue
                for k in range(1,8):
                    # distance in dual of Z z, exact
                    d2=near(F(dot(x,z),k))**2/le
                    assert d2<=(F(4,Y))**2
                    counters['distance']+=1

def multiply(A,B):
    C=[0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        for j,b in enumerate(B):C[i+j]+=a*b
    return C

def power(A,k):
    Z=[1]
    for _ in range(k):Z=multiply(Z,A)
    return Z

def gluing(counters):
    for p,m,t in product([2,3,5,7,11],range(1,6),range(1,5)):
        s=0
        for j in range(min(m,t)):
            a=m-j;b=t-j;A=power([-1,1],a);B=power([1]*p,b)
            n=len(A)+len(B)-2
            R=[[0]*l+V+[0]*(n-l-len(V)) for V in (A,B) for l in range(n-len(V)+1)]
            assert abs(det(R))==p**(a*b)
            s+=a*b;counters['layers']+=1
        l=min(m,t);r=max(m,t)
        assert s==r*l*(l+1)//2-(l-1)*l*(l+1)//6
        counters['glue']+=1
    for p,q in [(2,3),(2,11),(3,5),(3,7),(5,11)]:
        A=power([1]*p,2);B=power([1]*q,3)
        n=len(A)+len(B)-2
        R=[[0]*l+V+[0]*(n-l-len(V)) for V in (A,B) for l in range(n-len(V)+1)]
        assert abs(det(R))==1
        counters["independent"]+=1
    # Traces of {zeta^i/p^k} have an integer-valued m-th forward difference.
    for p,k in product([2,3,5,7,11],range(1,7)):
        m=k*(p-1)
        values=[F(p*int(i%p==0)-1,p**k) for i in range(m+p)]
        levels=[values]
        for j in range(m):
            v=levels[-1];levels.append([b-a for a,b in zip(v,v[1:])])
        assert all(x.denominator==1 for x in levels[m])
        for i,z in enumerate(values):
            assert (z-sum(comb(i,j)*levels[j][0] for j in range(m))).denominator==1
            counters["trace"]+=1

def matrices(counters):
    for A in [[[1,0],[0,-1]],[[1,3],[2,5]],[[0,1,0],[0,0,1],[1,2,1]],[[1,0,0],[2,1,0],[1,1,1]]]:
        n=len(A)
        I=[[int(i==j) for j in range(n)] for i in range(n)]
        B=I
        for k in range(1,6):
            B=[[dot(u,v) for v in zip(*A)] for u in B]
            s=[0]*(n+1)
            for bits in product([0,1],repeat=n):
                s[sum(bits)]+=det([B[i] if b else I[i] for i,b in enumerate(bits)])
            for t in range(-3,4):
                assert det([[r+t*x for r,x in zip(u,v)] for u,v in zip(I,B)])==sum(z*t**j for j,z in enumerate(s))
                counters['mixed']+=1

if __name__=="__main__":
    Cn=Counter();theta(Cn);dual(Cn);gluing(Cn);matrices(Cn);print(dict(Cn))
