# OPENBLAS_NUM_THREADS=1 python3 -I -B code/angular_edge.py
"""Newton prefixes on slope charts. Tests use exact cyclotomic bases."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from torus_interpolant import basis,indices,mk,smith,piv
from sympy import Matrix,Poly,symbols,expand,cyclotomic_poly,ZZ
from math import gcd,lcm,prod
from collections import Counter
S,Y,Z,T=symbols("S Y Z T")
C=Counter()
def norm(P,*v):
    return sum(abs(int(t)) for t in Poly(P,*v,domain=ZZ).coeffs())

def table(L,a,b):
    A={}
    for d,u,v in L:
        B=basis(d);n=len(B[0]);I=Matrix.eye(n)
        x=Matrix([B[(u+j)%d] for j in range(n)]).T
        y=Matrix([B[(v+j)%d] for j in range(n)]).T
        A[(d,u,v)]=(a*I-x,y-b*I)
    return A

def exposure(P,b):
    P=Poly(P,S,Y,domain=ZZ)
    T0=Poly(P.as_expr().subs(Y,T+b),S,T,domain=ZZ)
    k=max(j-u for (j,u),c in T0.terms())
    assert k>=0
    B=expand(sum(c*Z**j*T**(k+u-j) for (j,u),c in T0.terms()))
    E=[sum(c*Z**(j-k+h) for (j,u),c in T0.terms() if k+u-j==h) for h in range(k+1)]
    assert E[0] and expand(B.subs(T,Y-b).subs(Z,(Y-b)*S)-(Y-b)**k*P.as_expr())==0
    return P,k,B,E

def mat(P,x,y):
    return sum((c*x**i*y**j for (i,j),c in Poly(P,Z,T,domain=ZZ).terms()),0*x)

def check(expr,b,A):
    P,k,B,E=exposure(expr,b)
    for x,y in A.values():
        assert not any(mat(B,x,y))
        for i in range(k+1):
            F=sum(T**h*Z**(i-h)*E[h] for h in range(i+1))
            val=mat(F,x,y)
            V=y.inv()**(i+1)*val
            C['loss needed']+=int(any(not r.is_integer for r in V))
            if i<k: V=x*V
            assert all(r.is_integer for r in V)
            C['prefix divisibility']+=1
    C['slope expressions']+=1
    # Leading term root multiplicity gives a genuine archimedean lower bound.
    for j in range(P.degree(S)+1):
        p=expand(P.as_expr()).coeff(S,j)
        if p:
            t=min(i for (i,),c in Poly(p.subs(Y,T+b),T,domain=ZZ).terms())
            assert norm(p,Y)>=b**t
            C['coefficient checks']+=1
    return k,E

def family(L,a,b):
    A=table(L,a,b)
    n,Qd,rows=mk(L)
    for w in range(len(n)+1):
        os=list(piv(rows(w),1000003))
        if len(os)==len(n):break
    M=Matrix(rows(w))[:,os]
    imult=abs(int(M.det()))
    def transform(vec):
        c=imult*M.inv()*vec
        assert all(z.is_integer for z in c)
        return sum(z*(a-(Y-b)*S)**indices(w)[u][0]*Y**indices(w)[u][1] for z,u in zip(c,os))
    def lift(F,t,den):
        W=Matrix.vstack(*[(x*y.inv()**(t+1)*mat(F,x,y))[:,0] for x,y in A.values()])
        h=lcm(*(int(z.q) for z in W))
        if not den:assert h==1
        U=transform(h*W)
        V=sum(c*(Y-b)**(i+j-t)*S**(i+1) for (i,j),c in Poly(F,Z,T).terms())
        return expand(h*imult*V-U),h
    for F0 in (1,Z+2):
        src,h=lift(F0,0,True)
        C['shortened denominator']+=int(h<lcm(*(abs(int(y.det())) for x,y in A.values())))
        alt=expand(src*S**3+src*S+src*Y)
        k,E=check(alt,b,A)
        assert k==4
        for t in [0,1,2,3]:
            F=sum(T**i*Z**(t-i)*E[i] for i in range(t+1))
            H,_=lift(F,t,False)
            P,k2,B,E2=exposure(H,b)
            assert k2==t+1 and not any(expand(E2[i]-imult*E[i]) for i in range(t+1))
            check(H,b,A)
            C['reverse prefixes']+=1

def cart(d,S0,a,b):
    # For fixed eta, zeta=eta^lambda over a set of directions.
    M=abs(int(cyclotomic_poly(d,Y).subs(Y,b)))
    G=gcd(M,prod(a-b**s for s in S0))
    A=table([(d,s,1) for s in S0],a,b)
    Q=prod((Y-b)*S-(a-Y**s) for s in S0)
    F=cyclotomic_poly(d,Y)
    for k in [1,2,4]:
        P=expand((1+S**k)*Q+F*(S**(k+len(S0))+1))
        P,m,_,E=exposure(P,b)
        r=len(S0)
        for j in range(P.degree(S)+1):
            p=P.as_expr().coeff(S,j)
            if not p:continue
            z=min(i for (i,),c in Poly(p.subs(Y,T+b),T,domain=ZZ).terms())
            l=r-P.degree(S)+j-z
            if l>0:
                val=int(expand(p.subs(Y,T+b)).coeff(T,z))
                assert val*(G if l==1 else 1)%M==0
                C['false stronger claim']+=int(val*G%M**l!=0)
                from sympy import resultant
                h=expand(p.subs(Y,T+b)).coeff(T,z)
                assert h==val
                P0=Poly(p,Y).exquo(Poly((Y-b)**z,Y))
                N=abs(int(resultant(F,P0.as_expr(),Y)))
                assert N*G%M**l==0
                assert N*M**z<=norm(p,Y)**Poly(F,Y).degree()
                C['high powers']+=1
        check(P.as_expr(),b,A)
        for s in S0:
            beta=a-b**s
            assert int(E[0].subs(Z,beta))*G%M==0
    C['fibres']+=1

if __name__=="__main__":
    for q in (1,3):
        a,b=9**q,25**q
        for L in [[(1,0,0)],[(3,2,1)],[(3,1,1),(3,2,1)],[(3,2,1),(5,3,4)],
                  [(9,4,7)],[(15,1,5)]]:
            family(L,a,b)
        for d,S0 in [(1,[0]),(3,[1,2]),(5,[1,2,3]),(9,[1,2,3]),(15,[1,2])]:
            cart(d,S0,a,b)
    P=((Y-25)*S-(9-Y))*((Y-25)*S-(9-Y**2))+(Y**2+Y+1)*S**2
    check(expand(P),25,table([(3,1,1),(3,2,1)],9,25))
    assert int(expand(P).coeff(S,2).subs(Y,25))==651
    assert 651%31==0 and 651%(31**2) and pow(9,3,31)!=1
    print(C)
