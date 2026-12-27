# OPENBLAS_NUM_THREADS=1 python3 -I -B code/product_lift.py
"""Exact local product lattice, simultaneous torsion data, and the separator denominator."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from local_quotient import (Matrix,Counter,mk,eligible,smith,indices,fac,piv,make_arc,
                            root_data,gcd,ZZ,S,hermite_normal_form)
from sympy import symbols,sqrt,cancel
from decimal import Decimal,localcontext
C=Counter()

def matrix(L,A,arc,r,G=None):
    a,b=A
    P,d,rows=mk(L)
    if G is None:G=eligible(L,*A)
    for w in range(1,2*len(P)+1):
        if len(piv(rows(w),1000003))==len(P):break
    alpha=smith(rows(w))[1]
    s=arc[0];n=s+r;j=w+n
    W,K,h,_=make_arc(*arc)
    J=indices(j);I=indices(n-1)
    # Local coordinates x=X-a,y=Y-b. Explicit inverse Taylor transform.
    Z=root_data(Matrix.eye(len(J)),(-a,-b),j,1,j+1)
    R=Matrix(rows(j))*Z
    D=Matrix.eye(len(J))
    T=Matrix.eye(len(I))
    M=Matrix.hstack(K.col_join(Matrix.zeros(len(I)-K.rows,K.cols)),T[:,K.rows:])
    assert W*M[:K.rows,:]==Matrix.zeros(W.rows,M.cols)
    blocks=[]
    for i in range(r+1):
        B=Matrix.zeros(len(J),len(I))
        for k,(u,v) in enumerate(I):
            if u+v<s+w:B[J.index((u+i,v+r-i)),k]=1
        B=B*M
        blocks.append(B)
    H=D[:,len(I):]
    B=Matrix.hstack(*blocks,H)
    E=R*B
    # Kernel after evaluation equals products with multipliers already zero on the table.
    rank=B.to_DM().rank()-len(P)
    assert E.to_DM().rank()==len(P)
    C['nonunit exponent']+=alpha>1
    # Product with every corrected factor using deg <= w+s (not w+s-1).
    f=indices(s+w)
    L0=Matrix.hstack(K.col_join(Matrix.zeros(len(f)-K.rows,K.cols)),
                     Matrix.eye(len(f))[:,K.rows:])
    V=(R[:,:len(f)]*L0).nullspace()
    V=L0*Matrix.hstack(*V)
    Sps=[]
    for i in range(r+1):
        Sps.append(D[:,[J.index((u+i,v+r-i)) for u,v in f]]*V)
    Cmat=Matrix.hstack(*Sps)
    assert R*Cmat==Matrix.zeros(len(P),Cmat.cols)
    assert Cmat.to_DM().rank()==rank
    C['kernel comparisons']+=1
    # Saturate the truncated product ideal explicitly and compute the true gluing modulus.
    from sympy.matrices.normalforms import smith_normal_decomp
    B0=B[:len(I),:]
    nonzero=[i for i in range(B0.cols) if any(B0[:,i])]
    B0=B0[:,nonzero]
    if B0.cols:
        sm,U,_=smith_normal_decomp(B0,domain=ZZ)
        Z0=U.inv()[:,:B0.to_DM().rank()]
        C['unsaturated products']+=int(any(abs(z)>1 for z in sm.diagonal()))
    else:Z0=Matrix.zeros(len(I),0)
    X=Matrix.hstack(Z0.col_join(Matrix.zeros(len(J)-len(I),Z0.cols)),H)
    Y=hermite_normal_form(R*X)
    data=[]
    for p,e in fac(G).items():
        m=p**(n*e)
        x,y=[(pow(z,p**(n*e),m)-z)%m for z in A]
        q=Matrix([[pow(x,u,m)*pow(y,v,m)%m for u,v in I]])
        g=gcd(m,*map(int,q*Z0));g0=gcd(m,*map(int,q*M))
        assert (g0*p**(r*e))%g==0 and g0<=p**(s*e)
        C['strict savings from saturation']+=int(g<g0*p**(r*e))
        data.append((q,g))
    for col in M.columnspace():
        d0=1
        for q,g in data:d0*=g//gcd(g,int((q*col)[0]))
        U=Y.inv()*(alpha*d0*R[:,:len(I)]*col)
        assert all(v.is_integer for v in U)
        C['integer lifts']+=1
        C['nonunit factor']+=int(d0>1)

def projectors():
    X,Y=symbols('X Y')
    for t in [3,5,7,10]:
        a,b=9,25;u,v=a-t,b-2*t
        for l in [1,2]:
            for r in [1,2,3]:
                f=(X-a)**(l-1)*(Y-b)
                for z in (sqrt(2),-sqrt(2)):
                    h=(X-u+z*(Y-v))**(l+1)
                    h0=h.subs({X:a,Y:b})
                    p=1-(1-h/h0)**r
                    def deriv(x,y):
                        import sympy as sp
                        return cancel(sp.diff(f*p,Y,1,X,l-1).subs({X:x,Y:y}))
                    c=deriv(a,b);e=deriv(u,v)
                    val=cancel((c-e)/t)
                    assert c==1 and e==0
                    assert val==S(1)/t and (val*t**((l+1)*r)).is_integer
                    C['conjugate projector tests']+=1

def scale():
    with localcontext() as ctx:
        ctx.prec=70;ctx.Emax=2000000000;ctx.Emin=-ctx.Emax
        for x in (100,200,300):
            U=Decimal(10)**x;K=U**100000;D=U**2000000
            for B in [U**100/2,U**100]:
                for q in [U**8000,5*U**8000]:
                    J=D/(q*B**3*U**20)
                    w=64*U**103*D/(q*K).sqrt()
                    s=K**12;r=U**30;n=s+r
                    he=40*B**3*2*D/(q*U**387)
                    ht=D/U**76+4*q*he
                    assert w+3*n+2*r*he<J*B**3/1000
                    assert r*ht+2*r<D/U**44
                    assert D/U**90000+4*n*q+12*K<D/U**1000
                    assert 2*D/U**44+D/U**1000+60*K+4*q*r<D/U**40
                    assert 4*D/U**40+60*K<D/U**38
                    C['scaled bounds']+=1
if __name__=='__main__':
    scale()
    for L in [[(1,0,0)],[(3,2,1)],[(1,0,0),(3,2,1)],[(3,2,1),(5,3,4)]]:
        for arc in [(1,1,0,1,1),(2,1,2,1,3),(3,3,1,1,1),(3,1,2,3,7),(4,2,1,2,5)]:
            for r in (1,2):matrix(L,(9,25),arc,r)
    matrix([(9,1,1),(15,1,13)],(2,2),(2,1,1,2,3),2,G=73)
    projectors()
    print(C)
