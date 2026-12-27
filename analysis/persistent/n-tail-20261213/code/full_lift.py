# OPENBLAS_NUM_THREADS=1 python3 -I -B code/full_lift.py
"""Test rational descent, product-ring data, simultaneous local jets, and rounding."""
from collections import Counter
from decimal import Decimal,localcontext
from itertools import product
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from local_quotient import (mk,indices,piv,make_arc,eligible,root_data,collisions,
                            Matrix,ZZ,smith,smith_normal_decomp,hermite_normal_form)
from sympy import sqrt,S,floor
from math import prod,gcd
C=Counter()
rng=Random(412681)
def descent():
    # Saturated kernels of integer equations.  Quadratic algebraic vectors.
    for k in range(32):
        d=(2,3,5,6)[k%4]
        t=2+k%4
        m=2+k%2
        U=Matrix(m,t+m,lambda i,j:rng.randint(-9,9) if j<t else int(j==i+t))
        M=Matrix.eye(t).col_join(-U[:,:t])
        c=Matrix(t,1,lambda i,j:rng.randint(-7,7))
        v=Matrix(t,1,lambda i,j:rng.randint(-7,7))
        x,y=M*c,M*v
        assert x!=y or x!=Matrix.zeros(x.rows,1)
        for h in (x+sqrt(d)*y,x-sqrt(d)*y):
            assert U*h==Matrix.zeros(m,1)
        # For nonzero algebraic numbers the two real conjugate norms
        # have positive product.  Here the test height omits nonpositive
        # finite terms. Use rational squares throughout.
        a=x.dot(x)+d*y.dot(y)
        b=2*x.dot(y)
        L4=int(a*a-d*b*b)
        assert L4>=1
        # A quadratic vector can be quite skew.  Use explicit unit multiples.
        A,B=(3,2) if d==2 else (2,1) if d==3 else (9,4) if d==5 else (5,2)
        assert A*A-d*B*B==1
        for _ in range(4):
            if b>0:x,y=A*x-d*B*y,A*y-B*x
            else:x,y=A*x+d*B*y,A*y+B*x
            a=x.dot(x)+d*y.dot(y)
            b=2*x.dot(y)
            assert a*a-d*b*b==L4
            C['unit changes']+=1
        C['quadratic spans']+=1
        # Exhaust the coefficient box dual of these small lattices.
        z=M*(M.T*M).inv()
        for i in product(range(-1,2),repeat=t):
            V=z*Matrix(i)
            assert all(q.is_integer for q in M.T*V)
            if V.dot(V)**2*L4<1:
                assert V.dot(x)==V.dot(y)==0
                C['annihilation']+=1
            C['dual pairings']+=1
    # A skew example with nonzero short dual vectors.
    for k in range(1,15):
        a=2**(k+4)
        E=Matrix([[1,0,0],[0,1,0],[0,0,1],[1,2,a]])
        # A short dual row measuring only the last basis coefficient.
        z=E*(E.T*E).inv()*Matrix([0,0,1])
        assert z.dot(z)<S(1)/32
        assert z.dot(E*Matrix([1,sqrt(3),0]))==0
        C['skew nonzero']+=1

def hnf(T):
    os=list(piv(T.tolist(),1000003))
    assert len(os)==T.rows
    d=abs(int(T[:,os].det()))
    assert d
    return hermite_normal_form(T,D=d)

def run(L,A,arc):
    P,Q,rows=mk(L)
    n=len(P)
    a,b=A
    G=eligible(L,*A)
    for w in range(n+2):
        if len(piv(rows(w),1000003))==n:break
    al=smith(rows(w))[1]
    s,t,r,u,c=arc
    W,K,_,cost=make_arc(*arc)
    xi=collisions(G,A,Q,*arc[:4],K,cost)
    j=w+s
    F=Matrix(rows(j))
    J=root_data(W,A,j,1,s)
    R=F.col_join(J)
    # The simultaneous image is computed by an independent integral normal form.
    H=hnf(R)
    assert H.rows==H.cols
    N=H.inv()
    # Columns generate the kernel of the single cyclic compatibility constraint.
    # Generate the residual ideal inside the full product ring using the ideal
    # generators from the saturated local arc and x,y monomials of degree s.
    R0=root_data(Matrix.eye(len(indices(s))),(-a,-b),s,1,s+1)
    C0=Matrix.diag(K,Matrix.eye(s+1))
    Z=Matrix(rows(s))*R0*C0
    I=Matrix.zeros(n,0)
    from torus_interpolant import basis
    start=0
    for e,_,_ in L:
        B=basis(e);h=len(B[0])
        for d in range(h):
            T=Matrix([B[(i+d)%e] for i in range(h)]).T*Z[start:start+h,:]
            E=Matrix.zeros(n,T.cols)
            E[start:start+h,:]=T
            I=I.row_join(E)
        start+=h
    gen=hnf(I)
    assert gen.rows==gen.cols and abs(gen.det())==xi
    # Add integral local columns simultaneously in both components.
    V=gen.col_join(Matrix.zeros(J.rows,n))
    V=V.row_join(R[:,:len(indices(s-1))])
    idx=abs(hnf(V).det())
    assert idx==xi
    coords=N*(al*V)
    assert all(z.is_integer for z in coords)
    C['admissible columns']+=V.cols
    C['nontrivial index']+=int(xi!=1)
    C['nonunit multiplier']+=int(any(not z.is_integer for z in N*V))
    C['systems']+=1
    # Independent rounding from huge integer representatives to short real data.
    if n>7 or s>3:return
    S0,U,V0=smith_normal_decomp(R,domain=ZZ)
    ell=R.rows
    K0=V0[:,ell:]
    assert not any(R*K0)
    W0=R.T*(R*R.T).inv()
    for k in range(3):
        data=al*V*Matrix(V.cols,1,lambda i,j:rng.randint(-4,4))
        p0=V0[:,:ell]*S0[:ell,:ell].inv()*U*data
        assert all(z.is_integer for z in p0)
        p0+=K0*Matrix(K0.cols,1,lambda i,j:rng.randint(-2**30,2**30))
        real=W0*data
        y=(V0.inv()*(p0-real))[ell:,:]
        p=p0-K0*y.applyfunc(lambda z:floor(z+S.Half))
        assert R*p==data
        assert sum(map(abs,p-real))<=sum(map(abs,K0))*S.Half
        C['roundings']+=1
def line_test():
    from torus_interpolant import basis
    from math import lcm
    from sympy import symbols,Poly,expand
    X,Y=symbols('X Y')
    a,b=9,25
    for e,u,v in [(1,0,0),(3,2,1),(5,3,4),(9,4,7),(15,1,5)]:
        B=basis(e);n=len(B[0]);I=Matrix.eye(n)
        x=Matrix([B[(u+j)%e] for j in range(n)]).T
        y=Matrix([B[(v+j)%e] for j in range(n)]).T
        P,Q,rows=mk([(e,u,v)])
        for w in range(n+2):
            if len(piv(rows(w),1000003))==n:break
        alpha=smith(rows(w))[1]
        for k in [0,1,3,4]:
            for r in (0,1,2):
                # Minimal multiple for (X-a) times the candidate to have integral quotient.
                inv=(y-b*I).inv(); U=inv*(x**k+2*I)[:,0]
                den=lcm(*(int(z.q) for z in U))
                z=(x-a*I)*U
                den1=lcm(*(int(t.q) for t in z))
                assert den%den1==0
                data=(x-a*I)**r*(den1*z)
                C['strict axis gain']+=int(den1<den)
                J=indices(w+r)
                R=Matrix(rows(w+r))
                if r:
                    W,*_=make_arc(r,r,0,1,1)
                    V=root_data(W,(a,b),w+r,1,r)
                    M=R.col_join(V)
                    data2=data.col_join(Matrix.zeros(V.rows,1))
                else:M,data2=R,data
                assert all(t.is_integer for t in hnf(M).inv()*(alpha*data2))
                # A rational lift verifies the exact section and all values.
                os=list(piv(M.tolist(),1000003))
                sol=M[:,os].inv()*(alpha*data2)
                H=(X-2*Y)**2
                L=expand(H*(alpha*(X-a)**(r+1)*den1*(X**k+2)-
                    (Y-b)*sum(t*X**J[j][0]*Y**J[j][1] for t,j in zip(sol,os))))
                assert expand(L.subs(Y,b)-alpha*H.subs(Y,b)*(X-a)**(r+1)*den1*(X**k+2))==0
                F=Poly(L,X,Y)
                assert not any(sum((t*(x**i)*(y**j) for (i,j),t in F.terms()),Matrix.zeros(n)))
                C['line sections']+=1

def scale():
    with localcontext() as ctx:
        ctx.prec=65;ctx.Emax=2000000000;ctx.Emin=-ctx.Emax
        for m in [100,120,190,270]:
            u=Decimal(10)**m
            K=u**100000;D=u**2000000
            for B in [u**100/2,u**100]:
                for q in [u**8000,u**8000*5]:
                    J=D/(2*q*B**3*u**20)
                    w=64*u**103*D/(q*K).sqrt()
                    h=80*B**3*D/(q*u**387);s=K**12
                    assert h+w+3*s<J*B**3/1000
                    assert D/u**76+30*K<D/u**75
                    assert 4*q*h+D/u**75+D/u**90000<D/u**74
                    assert 12*q*s+D/u**90000+30*K<D/u**1000
                    assert D/u**75+D/u**1000+30*K<D/u**73
                    assert 600*D/u**20+D/u**73+30*K<D/u**19
                    C['scaled endpoints']+=1
if __name__=='__main__':
    scale()
    descent()
    line_test()
    for L in [[(1,0,0)],[(3,1,2)],[(1,0,0),(3,1,2)],[(5,3,4),(3,1,2)],
              [(9,1,1),(3,2,1)],[(15,1,4),(5,1,4),(3,1,1)]]:
        for arc in [(1,1,0,1,1),(2,1,2,1,3),(3,2,1,1,1),(3,1,2,3,7),(4,2,1,2,5)]:
            run(L,(9,25),arc)
    print(C)
