#!/usr/bin/env python3
"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/jet_lifting.py"""
from collections import Counter
from itertools import product
from math import gcd,prod,comb
from sympy import Matrix, ZZ, Poly, symbols
from sympy.matrices.normalforms import hermite_normal_form
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hankel_box import det


def idx(s):
    return [(i,k-i) for k in range(s) for i in range(k+1)]


def matrix(C,s,l):
    r=min(sum(e) for e in C)
    X=idx(s-r);Y=idx(s)
    rows=[(i,j) for i,j in Y if i+j>l]
    return Matrix([[C.get((h-i,k-j),0) for i,j in X] for h,k in rows])


def elementary(M):
    if not M.rows:return 1,1
    cols=M.rref()[1]
    D=abs(det(M[:,cols].tolist()))
    H=hermite_normal_form(M,D=D)
    J=H.inv()
    from math import lcm
    return lcm(*(int(e.q) for e in J)),prod(int(H[i,i]) for i in range(M.rows))


def curve(C,s,c):
    r=min(sum(e) for e in C)
    d=max(sum(e) for e in C)
    H=sum(abs(v) for v in C.values())
    l0=2*d-2+s*r//d
    # Find the actual regularity, possibly much smaller than the upper bound.
    l1=s-1
    for i in range(r-1,s):
        if i==s-1:break
        B=matrix(C,s,i)
        if B.rows<=B.cols and len(B.rref()[1])==B.rows:
            l1=i;break
    assert l1<=l0
    c['regularity']+=1;c['inside']+=l0<s-1
    for m in sorted(set((l1,min(s-2,l0)))):
        if m>=s-2 or m<l1:continue
        G=matrix(C,s,m)
        E0,V=elementary(G)
        I=G.rref()[1]
        D=abs(det(G[:,I].tolist()))
        assert D and D%V==0
        for t in sorted(set((1,max(1,(s-2-m)//2),s-2-m))):
            B=matrix(C,s,m+t)
            E,W=elementary(B)
            assert V%(E**(t+1))==0 and E0%E==0 and V%W==0
            # Independent upper bound for E times the norm of the inverse.
            T=B*B.T
            Tinv=T.inv()
            assert (E**2*Tinv.trace())**(t+1)<=H**(2*G.cols)*2**(24*s*(t+1))
            if T.rows<=12:
                lhs=matrix(C,s,-1)
                rows=lhs.rows-T.rows
                W=lhs.row_join(Matrix.eye(lhs.rows)[:,:rows])
                rhs=Matrix([E if i==rows else 0 for i in range(W.rows)])
                sol0=B.T*Tinv*rhs[rows:,:]
                sol=sol0.col_join(-lhs[:rows,:]*sol0)
                assert W*sol==rhs
                assert (sol.dot(sol))**(t+1)<=H**(2*G.cols)*2**(24*s*(t+1))
                if W.rows<=40:
                    Q=(W*W.T).inv()
                    assert (E**2*Q.trace())**(t+1)<=H**(2*G.cols)*2**(24*s*(t+1))
                    c['whole Gram']+=1
                c['real lifts']+=1
            c['lifts']+=1;c['nontrivial']+=E>1
            c['wide']+=t>=2


def true_case(c):
    for L in (1,2,3,5,11,15):
        u=9**L-1;v=25**L-1;q=gcd(u,v)
        # Smooth branches through the origin and the true point.
        for d in (2,3,4):
            h=gcd(v,u**d)
            C={(0,1):u**d//h,(d,0):-v//h}
            for s in (5,8,11):
                k=s//2
                t=max(1,k//2)
                z=[(u**i*v**j)%q**s for i,j in idx(s)]
                M=matrix(C,s,-1)
                assert not any(u0%q**s for u0 in (M.T*Matrix(z)))
                for a,b in ((u,v),(v,u)):
                    qt=prod(p**j for p,j in terms(q) if a//q%p)
                    assert gcd(a//q,qt)==1
                    for m in (1,t,q,q**2,qt**(s-k),q**s):
                        if (m*a**k)%(q**s)==0:
                            assert m%(qt**(s-k))==0
                            c['pivot tests']+=1
                c['true']+=1


def terms(g):
    p=2
    while p*p<=g:
        j=0
        while not g%p:g//=p;j+=1
        if j:yield p,j
        p+=1
    if g>1:yield g,1


def lift_check(c):
    for L in (1,2,3,5,11,15):
        u=9**L-1;v=25**L-1;q=gcd(u,v)
        # On the curve y=u0*x^2/v0, v0=u^2/gcd(u^2,v), pure
        # y^h is a low-degree representative of x^(2h) up to scaling.
        g=gcd(v,u*u);u0=v//g;v0=u*u//g
        for h in range(1,7):
            for s in (2*h+1,4*h,12*h):
                k=2*h
                qt=prod(p**j for p,j in terms(q) if u//q%p)
                E=u0**h
                value=v0**h*v**h
                assert value==E*u**k
                assert value%q**k==0
                if E<qt**(s-k):
                    assert value%q**s!=0
                    assert v0**h*v**h>=q**k
                    c['integer cosets']+=1


def main(c):
    x,y=symbols('x y')
    for f in [2*y-3*x**2, 6*y+3*x**2+5*x**3, 2*y-x**2+x*y,
              3*x+y-y**2+x*y**3, 5*x**2+5*y**2-2*x**3,
              6*x**2-9*y**2+x**3+y**4, 4*x+2*y+x**2*y+x**4, x**2+2*y**3]:
        P=Poly(f,x,y)
        assert P.is_irreducible
        for s in (6,8,10,12):
            curve({i:int(z) for i,z in P.terms()},s,c)
    true_case(c);lift_check(c)


if __name__=='__main__':
    c=Counter()
    main(c)
    print(c)
