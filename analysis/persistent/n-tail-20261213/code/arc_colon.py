# OPENBLAS_NUM_THREADS=1 python3 -I -B code/arc_colon.py
"""Exact curtailed arcs, Taylor truncation, integer rounding and a sharp local family."""
from collections import Counter
from fractions import Fraction as Q
from math import comb,lcm
from sympy import Poly,ZZ,QQ,symbols
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from jet_weights import piv
X,Y=symbols('X Y')
C=Counter()
def P(v):return Poly(v,X,Y,domain=ZZ)
def real(F,a,b):
    return P(F.as_expr().subs({X:X-a,Y:Y-b}))
def norm(f):return sum(map(abs,f.coeffs()))
def inverse(F,i):
    return Poly.from_dict({(r-i-1,j):v for (r,j),v in F.terms() if r>i},X,Y,domain=ZZ)
def divy(H,k):
    assert all(j>=k for (i,j),v in H.terms() if v)
    return Poly.from_dict({(i,j-k):v for (i,j),v in H.terms() if j>=k},X,Y,domain=ZZ)
def rank(V,n):
    E=[(i,j) for i in range(n) for j in range(n-i)]
    return len(E)-len(piv(([u.get((i-r,j-t),0) for i,j in E]
             for f in V for u in [f.as_dict()] for r,t in E),1009))
def arc_data(t,k,d,label):
    # T_0 can have nonconstant coefficients.
    T=Poly(t,Y,domain=QQ)
    M=Poly(Y**k,Y,domain=QQ)
    D=Poly(1+label*Y,Y,domain=QQ)
    V=[]
    for i in range(d):
        V.append({j:Q(z) for (j,),z in D.terms() if z})
        D=(D*T).rem(M)
    q=lcm(*(v.denominator for f in V for v in f.values()))
    if q>1:C['nontrivial denominator']+=1
    return [{j:int(q*v) for j,v in f.items()} for f in V]
def local(F,G,t,k,a,b,label):
    d=max(F.total_degree(),G.total_degree());B=abs(b);R=B-1
    M=arc_data(t,k,d,label)
    x=Poly(X-t,X,Y,domain=QQ)
    f=F.rem(x);g=G.rem(x)
    assert f.as_dict().get((0,k),0)
    assert all(j>=k for W in [f,g] for (u,j),v in W.terms() if v)
    exact=((F*g-G*f).exquo(x)).exquo(Poly(Y**k,X,Y,domain=QQ))
    Z=P(0);mult=[]
    for i,L in enumerate(M):
        U=inverse(F,i);V=inverse(G,i)
        A=P(sum(v*Y**j for j,v in L.items()))
        Z+=A*(U*G-V*F);mult.append((real(U,a,b),real(V,a,b)))
    Z=divy(Z,k)
    assert Z.total_degree()<=2*d-2
    L=rank([F,G],14)
    assert L==rank([F,G],15)
    assert rank([F,G,Z],14)==L-k
    if L==k:assert Z.eval({X:0,Y:0})!=0
    diff=Z-exact*P(sum(v*Y**j for j,v in M[0].items()))
    assert rank([F,G,diff.clear_denoms(convert=True)[1]],14)==L
    C['arc colons']+=1
    f,g,z=(real(q,a,b) for q in (F,G,Z))
    N=max(norm(f),norm(g))
    value=sum(abs(v) for p in M for v in p.values())
    bound=2*d*(3*B)**d*N*value
    assert norm(z)<=N*bound
    if label:return
    w=0
    while R**w<bound:w+=1
    U=V=Poly(0,X,Y,domain=QQ)
    for m,(u,v) in zip(M,mult):
        T=Poly.from_dict({(0,r):sum(Q(c*comb(k-j+r-1,r),(-b)**(k-j)*b**r)
                          for j,c in m.items()) for r in range(w)},X,Y,domain=QQ)
        U+=u*T;V+=v*T
    assert norm(z-U*g+V*f)<=N
    def near(W):
        return Poly.from_dict({q:int(round(Q(v))) for q,v in W.terms()},X,Y,domain=ZZ)
    A=z-near(U)*g+near(V)*f
    assert norm(A)<=N*(1+comb(2*d+w+2,2))
    assert A.total_degree()<=2*d+w
    assert A.eval({X:a,Y:b})==z.eval({X:a,Y:b})
    C['full lifts']+=1
def checks():
    for a,b in [(2,3),(9,25),(7,-4)]:
        for r,s,t in [(1,2,2),(2,3,5),(3,5,3),(7,2,4)]:
            m=r*Y+Y**2
            for n in [1,2]:
                F=P(Y**t+(s*X-m)**n);G=P((s*X-m)**n)
                local(F,G,m/s,t,a,b,n-1)
        for k in [2,3,5,7]:
            F=P(Y**k);G=P(X-Y-X**2)
            T=sum(comb(2*j-2,j-1)//j*Y**j for j in range(1,k))
            local(F,G,T,k,a,b,0)
    for q in [3,4,5,7,101,2**20+1]:
        for k in range(2,18):
            M=q**k-1
            assert (q*M)**k-M**k-M**(k+1)==0
            assert (q*M)**k-M**k==M**(k+1)
            F=P(X-q*Y);G=P(X**k-Y**k-Y**(k+1))
            H=G
            assert H.rem(F)==P(M*Y**k-Y**(k+1))
            C['sharp integer fibres']+=1
    for k in [3,5,8,11]:
        for d in [3,7,10]:
            # Sixty-degree arc need not enter if only a k-jet survives.
            for r in [0,1,2]:
                assert arc_data(Y/3+Y**2,k,d,r)==arc_data(Y/3+Y**2+Y**60,k,d,r)
                C['cutoffs']+=1
if __name__=='__main__':
    checks();print(dict(C))
