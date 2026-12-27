# python3 -I -B -S code/common_branch.py
"""Verify the two-column bound and common branch iterations over Q and on lifted periods."""
from collections import Counter
from itertools import product
from fractions import Fraction as F
from math import gcd,comb,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from unit_determinant import gauss,norm,det,fk
from tangent import shift as binary
from branch_height import mul,x,y,pw,add,scale,shift,weight
C=Counter()

def factor(a,b,n):
    return [comb(n,k)*a**(n-k)*b**k for k in range(n+1)]

def convolution(U,V):
    return [sum(U[i]*V[k-i] for i in range(len(U)) if 0<=k-i<len(V))
            for k in range(len(U)+len(V)-1)]

def pair():
    P=fk.inert_primes(7,4000)
    P=list(P)
    for size in (1,4,9,20,50,100,200):
        for a,b in ((1,1),(2,-9),(8,25),(22,33)):
            ps=[p for p in P if b%p][:size]
            M=prod(ps);t=-a*pow(b,-1,M)%M
            u,v=gauss((1,t),(0,M))
            assert abs(det(u,v))==M and norm(u)<=2*M and norm(u)*norm(v)<=4*M*M
            for m in range(1,9):
                for d in range(m):
                    H=convolution(factor(a,b,m),factor(3,1,d));r=m+d
                    Q=binary(H,u[0],u[1],v[0],v[1])
                    assert all(z%M**m==0 for z in Q)
                    A=sum(map(abs,H))*8**r
                    assert all(z*z<=A*A*M**max(r,2*j) for j,z in enumerate(Q))
                    if A**8<M**(m-d):
                        assert all(z==0 for j,z in enumerate(Q) if 8*j<=8*m-(m-d))
                        assert a*u[0]+b*u[1]==0
                        C['forced lines']+=1
                    C['binary forms']+=1
            for m in (1,3,7):
                # Force exceptions at a prescribed prime by the content.
                p=ps[0]
                H=convolution(factor(a,b,m),factor(1,0,m-1))
                H=[p**m*z for z in H]
                bad=binary(H,0,1,p,0)
                assert all(z%p**m==0 for z in bad)
                assert b%p and gcd(*H)%p**m==0
                C['paid by content']+=1

def chart(P,c):
    r=min(i+j for i,j in P)
    V=Counter()
    for (i,j),a in P.items():
        for l in range(j+1):
            V[i+j-r,l]+=a*comb(j,l)*c**(j-l)
    return {z:t for z,t in V.items() if t}

def evaluate(B,z):
    return sum(v*z**i for (i,j),v in B.items())

def order_at(P,a,b):
    d=max(i+j for i,j in P)
    for l in range(d+1):
        for u in range(l+1):
            v=l-u
            if sum(t*comb(i,u)*comb(j,v)*a**(i-u)*b**(j-v)
                    for (i,j),t in P.items() if i>=u and j>=v):
                return l
    raise AssertionError

def transforms():
    for cs in ((2,3,-7,5),(F(7,3),F(-9,5),9,F(11,3)),(0,2,-3,1)):
        b={(i+1,0):c for i,c in enumerate(cs) if c}
        for m in (1,2,4):
            P=scale(mul(pw(add(y,b,-1),m),pw(add(y,x),m-1)))
            Q=P;B={};R=0
            for l in range(5):
                r=order_at(Q,0,0);H={z:t for z,t in Q.items() if sum(z)==r}
                G=shift(P,B)
                assert weight(G,1,l+1)[0]==R+r
                assert {(i+l*j-R,j):w for (i,j),w in G.items() if i+(l+1)*j==R+r}==H
                assert r==(2*m-1 if l==0 else m)
                D=lcm(*(z.denominator for z in B.values()))
                D0=D**((l+2)*(2*m-1))
                assert all((v*D0).denominator==1 for z,v in Q.items() if sum(z)<=2*(2*m-1))
                C['leading forms']+=1
                for p,e in ((7,1),(11,2),(13,3),(19,1)):
                    t=p**e;a=F(t);u=evaluate(b,a);c=(u-evaluate(B,a))/a**l
                    assert c.denominator%p and c.numerator%t==0
                    assert order_at(Q,a,c)>=m
                    C['charts']+=1
                    C['deeper inputs']+=int(e>1)
                if l==4:break
                c=cs[l];Q=chart(Q,c)
                if c:B[l+1,0]=c
                R+=r
    for m in range(1,6):
        P=pw(add(pw(y,2),pw(x,3),-1),m)
        assert order_at(P,0,0)==2*m
        Q=chart(P,0)
        assert order_at(Q,0,0)==m and Q[m,0]!=0
        for p in (2,3,5,7,11):
            assert order_at(P,p*p,p**3)==m==order_at(Q,p*p,p)
            assert (p**3)%p**4
            C['cusps']+=1

def lift():
    for p in (7,11,19,31,43,127):
        h,g=fk.periods(p)
        X,Y=9,25
        if (X**h-1)%p**2==0:X,Y,h,g=Y,X,g,h
        assert (X**h-1)%p**2 and (Y**g-1)%p==0
        for j in (1,2,3):
            n=h*j;l=g*j;A=X**n;B=Y**l
            # b solves (1+y)^l=1+d((1+x)^n-1)
            d=F(A*(B-1),B*(A-1));D=[F(1)]
            assert d.denominator%p
            for a in range(1,7):
                # (1+y)H' = l H y', H=(1+y)^l
                v=sum((l*i-(a-i))*D[i]*d*comb(n,a-i) for i in range(1,a))
                D.append((a*d*comb(n,a)-v)/(l*a))
                assert D[-1].denominator%p
                q=p**(a+1)
                u=(pow(X,p**a,q)*pow(X,-1,q)-1)%q
                v=(pow(Y,p**a,q)*pow(Y,-1,q)-1)%q
                z=sum(w*u**i for i,w in enumerate(D) if i)
                assert (z.numerator-v*z.denominator)%q==0
                C['Teich digits']+=1
            if j==1:prev=D[1]
            else:
                assert D[1]!=prev and (D[1]-prev).numerator%p==0
                C['unequal rational lines']+=1

def constants():
    for s in (1,2,3,7,50,2000):
        J=s+4
        for D in (1,2,5,11,101):
            for b in (1,113,10**12):
                A=10**4*J**3*D**3*b;T=32*J**2*A
                assert 32*J**2*(4*D)**3*(2*b+J)+2*(15+2*J)<=A
                assert b+2*J*(A+J)<=5*J*A
                assert b+2*J*(10*J*A+J)<=T
                assert 2*A+2<T and 4*J*T*D*2<1000*J*T*D
                C['endpoints']+=1

if __name__=='__main__':
    pair();transforms();lift();constants();print(C)
