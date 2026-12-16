# OPENBLAS_NUM_THREADS=1 python3 -I -B code/line_slice.py
"""Integral generic-line quotients, rounding, colon lengths, and width obstructions."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb
from sympy import Poly,symbols,ZZ,QQ
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from jet_weights import piv
X,Y,U=symbols('X Y U')
C=Counter()

def poly(q):
    return Poly(q,X,Y,U,domain=ZZ)
def norm(t):return sum(map(abs,t.coeffs()))
def coeff(t,j):return Poly.from_dict({(a,b,0):v for (a,b,c),v in t.terms() if c==j},
                                    X,Y,U,domain=ZZ)
def split(F,a,b,m):
    f=poly(
           sum(c*(a+U*(Y-b))**i*Y**j for (i,j,k),c in F.terms()))
    return (F-f).exquo(poly(X-a-U*(Y-b))),f.exquo(poly((Y-b)**m))
def data():
    for a,b in [(2,2),(-2,3),(9,25)]:
        x,y=X-a,Y-b
        for s in [1,2,3]:
            yield a,b,s,[x**s*(X-1),y**(s+1)*(Y-1),x*y**(s-1)*(Y-X)]
            yield a,b,s,[x**i*y**(s-i) for i in range(s+1)]
        yield a,b,1,[y-x**2,x**5]
        yield a,b,2,[y**2-x**3,x**4,x**2*y]
def rounded(D,P,Q,H,T,a,b,m,t,d):
    # D,F,G and U_F,U_G have had their relevant U coefficient extracted.
    w=24*d;y=poly(Y-b);k=m-t
    R=(poly(Y)**w).set_domain(QQ).mul_ground(Fraction(1,b**w))*sum(
        (y**j).set_domain(QQ).mul_ground(Fraction((-1)**j*comb(w+j-1,j),b**j)) for j in range(k))
    V=(poly(1).set_domain(QQ)-R).exquo((y**k).set_domain(QQ))
    def near(f):
        return Poly.from_dict({z:int(round(Fraction(c))) for z,c in f.terms()},X,Y,U,domain=ZZ)
    U1=H*V;U2=T*V
    assert D*(1-R)==Q*U1-P*U2
    E=D-Q*near(U1)+P*near(U2)
    assert (E-D).eval({X:a,Y:b}).is_zero
    A=max(norm(P),norm(Q),1)
    assert norm(D*R)<=A
    assert norm(E)<=(1+comb(26*d+2,2))*A
    assert E.total_degree()<=26*d
    C['rounded lifts']+=1
    if norm(E)<norm(D):C['norm drops']+=1

def digits(F,a,b,m,d):
    # Evaluate on Y=b, remove common (X-a)^m, and encode.
    g=Poly(F.as_expr().subs(Y,b),X,domain=ZZ).exquo(Poly((X-a)**m,X,domain=ZZ))
    Z={}
    for (i,),c in g.terms():
        c=int(c)
        for j in range(d-i+1):
            if j==d-i:e=c;c=0
            else:
                e=c%abs(b);c=(c-e)//b
            Z[i,j,0]=e
    H=Poly.from_dict(Z,X,Y,U,domain=ZZ)
    assert H.eval(Y,b).as_expr()==g.as_expr()
    assert H.total_degree()<=d
    assert norm(H)<=comb(d+2,2)*(abs(b)+2*norm(F)+2)
    return H,g

def rank(fs,a,b,t):
    E=[(i,j) for i in range(t) for j in range(t-i)]
    P=[Poly(f.as_expr().subs({X:X+a,Y:Y+b}),X,Y,domain=ZZ).as_dict() for f in fs]
    return len(E)-len(piv(([f.get((i-u,j-v),0) for i,j in E] for f in P for u,v in E),1009))

def checks():
    for a,b,m,fs in data():
        S=list(map(poly,fs));d=max(f.total_degree() for f in S);P=S[0]
        H,f=split(P,a,b,m)
        x=poly(X-a-U*(Y-b));y=poly(Y-b)
        L=rank(S,a,b,8)
        assert rank(S,a,b,9)==L
        k=min(min(i for (i,),c in Poly(q.as_expr().subs({Y:b,X:X+a}),X).terms() if c)
              for q in S if not q.eval(Y,b).is_zero)
        lifts=[digits(q,a,b,k,d) for q in S]
        j=next(j for j,(_,g) in enumerate(lifts) if g.eval(a)!=0)
        A=lifts[j][0];extra=[]
        for i,(D,g) in enumerate(lifts):
            V=(A*S[i]-D*S[j]).exquo(poly(Y-b))
            assert V.total_degree()<2*d
            extra.append(V)
        assert rank(S+extra,a,b,8)==L-k
        C['digit colons']+=1
        for z in range(-3,4):
            if f.eval({Y:b,U:z}).is_zero:continue
            extra=[]
            for Q in S[1:]:
                T,g=split(Q,a,b,m)
                V=H*g-T*f
                assert x*V==P*g-Q*f and V*y**m==Q*H-P*T
                extra.append(poly(V.as_expr().subs(U,z)))
                C['quotient identities']+=1
            assert rank(S+extra,a,b,8)==L-m
            C['colon lengths']+=1
            if m>1:C['multiple layers']+=1
        for Q in S[1:]:
            T,g=split(Q,a,b,m);V=H*g-T*f
            for j in range(2*d):
                W=coeff(V,j)
                if W.is_zero:continue
                for t in {0,m-1}:
                    D=W*y**t;A=max(norm(P),norm(Q))
                    assert norm(D)<=2*d*A*A*(3*b)**(3*d)
                    C['coefficient bounds']+=1
                    if j==0 or (t==0 and d<4 and a==9):
                        rounded(D,P,Q,coeff(H,j),coeff(T,j),a,b,m,t,d)
    for d in range(1,101):
        # e < 3. Remaining terms monotone in |b| >= 2.
        for k in {1,d,(d+1)//2}:
            assert 2*d*3**d*6**(3*d)*sum(Fraction(comb(24*d+j-1,j)*3**j,2**j)
                                        for j in range(k))<2**(24*d)
            C['shift bounds']+=1
    for d in range(2,16):
        # Delta on a grid and antidiagonal rank of the local pairing on (x,y)^d.
        p=211
        def r(n):return len(piv(([pow(i,a,p)*pow(j,b,p)
                         for a in range(n+1) for b in range(n+1-a)]
                         for i,j in product(range(d),repeat=2)),p))
        assert r(2*d-3)==d*d-1 and r(2*d-2)==d*d
        Z=[(a,b) for a in range(d) for b in range(d-a)]
        assert len(piv(([int(i+u==d-1 and j+v==d-1) for i,j in Z] for u,v in Z),p))==d
        C['grid and dual ranks']+=1
if __name__=='__main__':
    checks();print(dict(C))
