#!/usr/bin/env python3
"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/contact_length.py"""
from collections import Counter
from math import gcd,isqrt,comb
from itertools import product
from fractions import Fraction as Q
from sympy import Matrix, Poly, symbols, eye, gcd as poly_gcd
X,Y=symbols("X Y")
cnt=Counter()


def N(n):return (n+1)*(n+2)//2
def idx(s):return [(i,k-i) for k in range(s) for i in range(k+1)]


def cols(T,f):
    P=Poly(f,X,Y).as_dict()
    w=min(map(sum,P))
    return Matrix([[P.get((i-a,j-b),0) for a,b in T if a+b+w<=sum(T[-1])]
                   for i,j in T])


def codim(B):return B.rows-len(B.rref()[1])


def table(C,s,A):
    T=idx(s);B=cols(T,C)
    if not B.cols:return
    L=codim(B)
    assert L==len(T)-N(s-1-min(map(sum,Poly(C,X,Y).monoms())))
    S=eye(len(T))
    for n in range(1,s-1):
        W=[]
        for v in B[N(n):,:].nullspace():
            p=B[:N(n),:]*v
            W.append(Poly(sum(u*X**i*Y**j for u,(i,j) in zip(p,T)),X,Y))
        if not W:continue
        U=W[0]
        for f in W[1:]:
            U=poly_gcd(U,f)
        a=U.total_degree()
        cnt["nonempty"]+=1
        if not a:continue
        assert N(n)-len(W)<=L
        assert a*(n+2)<=2*L
        P=cols(T,U)
        delta=codim(B.row_join(P))
        assert delta*N(n-a)>=(N(n)-N(n-a))*len(W)
        w=min(map(sum,U.monoms()))
        assert delta<=len(T)-N(s-1-w)
        cnt["fixed factors"]+=1
        cnt["strict"]+=int(delta*N(n-a)>(N(n)-N(n-a))*len(W))
        cnt["smaller than truncation"]+=int(delta<len(T)-N(s-1-w))
        if not poly_gcd(U,Poly(C,X,Y)).total_degree():
            assert delta<=a*Poly(C,X,Y).total_degree()
            cnt['no common factor']+=1
        ph=[0]+[N(j)-codim(B.row_join(P[:,:min(N(j),P.cols)]))+L-N(j) for j in range(n+1)]
        for j in range(1,n+1):
            assert ph[j]*N(j)>=ph[j+1]*N(j-1)
            cnt["Hilbert ratios"]+=1
        u,v=A
        J=next(k for k in range(s) if len(B[N(k):,:].nullspace())>0)
        if J+n>=s:continue
        vanish=all(sum(a*u**i*v**j for a,(i,j) in zip(B[:N(J+n),:]*z,T))==0
                   for z in B[N(J+n):,:].nullspace())
        if vanish:
            assert U.eval({X:u,Y:v})==0
            cnt["forced at test point"]+=1
            cnt["asymmetric"]+=int(J<n)


def cases():
    for d in range(3,10):
        for r in (1,2):
            for S in (Y-X,Y-X**2,Y**2-X**2):
                A=(1,1)
                for T in (X**d*(1-X), X**d*(Y-1)):
                    C=(S**r)*(1+2*X+Y)+T
                    for s in (d,d+1,d+2):
                        table(C,s,A)
    for l in (1,2,3):
        u=9**l-1;v=25**l-1
        for S in (u*Y-v*X, u*u*Y-v*X*X):
            for d in (4,6,8):
                C=(X+Y+1)*S+X**d*(Y-v)
                table(C,d,(u,v))
                table(C,d+1,(u,v))
                q=gcd(u,v)
                T=idx(d+1);B=cols(T,C)
                for n in range(1,d+1):
                    for z in B[N(n):,:].nullspace():
                        v1=B[:N(n),:]*z
                        db=1
                        for w in v1:db*=int(w.q)
                        c=gcd(u,v) if S==u*Y-v*X else u*u
                        aa=sum(int(db*w)*u**i*v**j for w,(i,j) in zip(v1,T))
                        assert (aa*c**d)%(q**(d+1))==0
                        cnt['true jets']+=1
                        cnt['nonzero values']+=int(aa!=0)


def constants():
    for g,ep,r,H,p in product([Q(1,2),Q(1,100),Q(1,10**18)],
                    [Q(1,8),Q(1,10**3),Q(1,10**8)],[1,37,10**50],
                    [4,10**8],[1,10**18]):
        B0=10**6*H*r*r*p/(ep**3*g**5)
        h=H*r
        s=int(ep*g*B0/(10*h))
        n=int((1-2*ep)*g*s)
        j=isqrt(2*r*s)+1
        assert s>=10**4*r/(g*g*ep*ep)
        assert j<=ep*g*s/4 and N(j)>r*s
        assert n>=(1-3*ep)*g*s and 2*n<s*2
        assert h*s*s+(n+j)*B0+2*(n+j)<s*(g*B0-h)
        assert r*s*100<ep*n*n
        assert 2*r*s/(n+2)<4*r/g
        assert h*s*s/(N(n)-r*s)<6*h/g**2
        assert 100*(4*r/g)*(20*h/g**2)<ep**2*g**2*B0
        for a in (1,int(3*r/g),int(4*r/g)):
            assert a<n and a<=ep*n/10
            assert (N(n)-N(n-a))*(N(n)-r*s)>=(1-4*ep)*g*s*a*N(n-a)
        cnt['parameters']+=1


if __name__=='__main__':
    cases();constants();print(dict(cnt))
