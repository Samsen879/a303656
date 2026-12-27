#!/usr/bin/env python3
"""Here: python3 -I -B -S code/fejer_triangle.py"""
from collections import Counter
from math import gcd,prod
from itertools import product,combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log,G
from gram_multiple import gram,det


def triangle(n,c):
    M=(n+1)**4
    d=1<<(100*n*M-1).bit_length()
    w=log(9)/log(25)*d
    f=2*(w.l//(2*G))+1
    assert f-1<w<f+1 and gcd(d,f)==1 and 3*d<5*f<4*d
    assert 100*n*M<=d<200*n*M
    shifts=[(3*n,3*n),(-10*n,3*n),(3*n,-10*n)]
    z=[(i,j,(n+1-abs(i))*(n+1-abs(j))) for i,j in product(range(-n,n+1),repeat=2)]
    assert sum(t for i,j,t in z)==M
    for k,(x,y) in enumerate(shifts):
        H=[(i+x,j+y,t) for i,j,t in z]
        assert all((a*f+b*d>0)==(k==0) for a,b,t in H)
        assert sum(t*min(a,0) for a,b,t in H)+(d-1 if k==1 else 0)>=0
        assert sum(t*min(b,0) for a,b,t in H)+(f-1 if k==2 else 0)>=0
        assert sum(t*max(a*f+b*d,0) for a,b,t in H)+(f if k==0 else d*f)<=d*f
        if k==1:assert all(a*log(9)+b*log(25)<0 for a,b,t in H[:2]+H[-2:])
        c['supports']+=1
    if n>7:return
    L=n*n
    a,b=9**L,25**L
    v=[];u=[]
    for x,y in shifts:
        v.append(prod((x+i)**t for i,j,t in z))
        u.append(prod((x+i-y-j)**t for i,j,t in z))
    B=(a-1)*u[1]+(b-1)*u[2]
    D=(a-1)*prod(gcd(3*n+i,3*n+j)**t for i,j,t in z)
    assert not u[0] and B>0 and D>0
    assert log(D)<L*log(9)+32*M
    assert log(B)<log(a+b)+M*log(17*n)
    ranks=[]
    if n<=5:
        # Build each initial univariate polynomial by a balanced product tree.
        def form(x,y):
            F=[[x+i,y+j] for i,j,t in z for _ in range(t)]
            while len(F)>1:
                W=[]
                for P,Q in zip(F[::2],F[1::2]):
                    R=[0]*(len(P)+len(Q)-1)
                    for i,m in enumerate(P):
                        for j,n in enumerate(Q):R[i+j]+=m*n
                    W.append(R)
                if len(F)%2:W.append(F[-1])
                F=W
            return F[0]
        A,X,Y=[form(*t) for t in shifts]
        assert gcd(*A)*(a-1)==D
    for r in range(1,11):
        m=(a-1)*(r*v[0]+v[1])+(b-1)*v[2]
        assert m>=(2*n)**M
        if n<=5:
            R=[(a-1)*(r*i+j)+(b-1)*k for i,j,k in zip(A,X,Y)]
            assert R[0]==m and sum(R[::2])-sum(R[1::2])==B
            z0=gcd(*R)
            assert B%z0==0
            ranks.append(z0)
            c['full initial']+=1
    if ranks:
        q=[m//gcd(m,D) for m in ranks]
        for i,j in combinations(range(10),2):assert (i-j)%gcd(q[i],q[j])==0
        assert prod(q)<=B*9**45 and min(ranks)**10<=D**10*B*9**45
        c['content pairs']+=45
    for X,Y,k in ((1,4,13),(2,7,19),(3,-2,9),(1,0,10)):
        # Exact cyclic convolution underlying the Fejer identity.
        R=Counter()
        for i,j,t in z:R[(i*X+j*Y)%k]+=t
        V=Counter((i*X+j*Y)%k for i,j in product(range(n+1),repeat=2))
        Q=Counter()
        for i in V:
            for j in V:Q[(i-j)%k]+=V[i]*V[j]
        assert Q==R
        c['convolutions']+=1


def volumes(c):
    for r in (1,2,3,4):
        for t in (1,3,6):
            for s in (2*r,2*r+1):
                h={(i,r-i):t*(i+2) for i in range(r+1)}
                h[0,r]=5*t
                h[0,r+1]=1
                h[1,r]=2
                b=[(j,k-j) for k in range(s-r) for j in range(k+1)]
                rows=[{(i+u,j+v):z for (u,v),z in h.items() if i+j+u+v<s} for i,j in b]
                m=len(b)
                assert m*8>=s*s
                assert det(gram(rows))>=(5*t)**(2*m)
                for p in (2,3,5,7):
                    d=next(i for i in range(r+1) if (h[i,r-i]//t)%p)
                    T=[[row.get((i+d,j+r-d),0) for i,j in b] for row in rows]
                    assert det(T)%t**m==0 and det(T)//t**m%p
                    c['minor']+=1
                c['volumes']+=1


if __name__=='__main__':
    c=Counter()
    for n in (3,5,7,9,11,25,51,101):triangle(n,c)
    volumes(c)
    print(c)
