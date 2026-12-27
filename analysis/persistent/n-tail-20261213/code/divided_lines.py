# OPENBLAS_NUM_THREADS=1 python3 -I -B code/divided_lines.py
"""Exact checks of simultaneous line denominators, including multiple bad factors."""
from collections import Counter
from pathlib import Path
from math import prod, gcd, lcm
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from angular_edge import table
from torus_interpolant import mk,eligible,piv,indices,smith,fac
from full_lift import hnf,root_data
from sympy import Matrix,Poly,symbols,ZZ
from sympy.matrices.normalforms import smith_normal_decomp
from sympy.ntheory.modular import crt
C=Counter()
X,Y=symbols('X Y')

def evaluate(P,x):
    A=0*x
    for u in P.all_coeffs():
        A=x*A+u*Matrix.eye(x.rows)
    return A
def ven(a,p):
    assert a
    k=0
    while a%p==0:
        a//=p;k+=1
    return k

def test(L,q,choices):
    r=len(choices);s=2
    a,b=9**q,25**q
    A=table(L,a,b);G=eligible(L,a,b)
    z,Q,rows=mk(L)
    B=[];U=[];V=[];E=[]
    for (d,j,k),(nx,y) in A.items():
        I=Matrix.eye(y.rows)
        x=-nx;u=x+a*I;v=y+b*I
        R=I
        for lam,i,l in choices:
            assert (b-1)>lam*(a+1)+1
            R=R*(lam*x+y*u**(i%d)*v**(l%d))
        B.append(R);U.append(u);V.append(v);E.append(I[:,0])
    R=Matrix.diag(*B)
    u=Matrix.diag(*U);v=Matrix.diag(*V)
    I=Matrix.eye(u.rows);x=u-a*I;y=v-b*I
    e0=Matrix.vstack(*E)
    det=abs(int(R.det()))
    assert 0<det<=prod(l*(a+1)+b+1 for l,i,j in choices)**len(z)
    # Exact excess at each p, with enough precision from the total norm.
    bad={}
    delta={}
    matched=1
    for p,e in fac(G).items():
        prec=ven(det,p)+s*e+2;mod=p**prec
        hx,hy=[pow(t,p**prec,mod) for t in (a,b)]
        assert pow(hx,Q,mod)==pow(hy,Q,mod)==1
        dx=hx-a;dy=hy-b
        vals=[ven((l*dx+dy*pow(hx,i,mod)*pow(hy,j,mod))%mod,p)
              for l,i,j in choices]
        assert min(vals)>=e
        for i,j in {(i,j) for l,i,j in choices}:
            Z=[l for l in range(1,p+1)
             if (l*dx+dy*pow(hx,i,mod)*pow(hy,j,mod))%p**(e+1)==0]
            assert len(Z)<=1
            C['exception lists']+=1
        t=sum(vals)-r*e
        matched*=p**sum(vals)
        if t:
            assert ven(dx,p)==e
            bad[p]=(e,t,dx)
            C['excess primes']+=1
            C['multiple hits']+=int(sum(t1>e for t1 in vals)>1)
        delta[p]=(e,dx,dy)
    assert det%matched==0
    g0=prod(p**e for p,(e,t,dx) in bad.items())
    g=g0
    T=max(((t+e-1)//e for e,t,dx in bad.values()),default=0)
    for i in range(1,T+1):
        residues=[]
        for p,(e,t,dx) in bad.items():
            m=p**e
            assert int(Poly(g,X).eval(dx))%m**i==0
            h=int(Poly(g,X).eval(dx))//m**i
            residues.append(-h*pow(dx//m,-i,m)%m)
        g+=int(crt([p**e for p,(e,t,dx) in bad.items()],residues)[0])*X**i
    g=Poly(g,X)
    assert g.eval(0)==g0
    for p,(e,t,dx) in bad.items():
        assert g.eval(dx)%p**(t+e)==0
    # Nonspecial components via multiplication by x^k in the finite ring.
    # A power above its length kills just the nilpotent part.
    Z=(x**det.bit_length()).applyfunc(lambda a:a%det)
    J=hnf(R.row_join(Z))
    assert abs(J.det())==matched
    order=det//matched
    f=Poly(order,X)
    h=2
    # Small examples also try a genuine short one-variable numerator.
    cols=Matrix.hstack(*(Z*u**j*e0 for j in range(h+1)))
    B1=Matrix.eye(h+1)
    for row in (R.inv()*cols).tolist():
        w0=Matrix([row])*B1
        m0=lcm(*(int(s0.q) for s0 in w0))
        if m0==1:continue
        _,_,B0=smith_normal_decomp((m0*w0).row_join(Matrix([[m0]])),domain=ZZ)
        B1=hnf(B1*B0[:h+1,1:])
    assert order%abs(B1.det())==0
    for c in B1.T.tolist():
        f1=Poly(sum(v*X**j for j,v in enumerate(c)),X)
        while f1.eval(a)==0:
            f1=f1.exquo(Poly(X-a,X))
            C['divisions']+=1
        if not any(evaluate(f1,u)*e0):continue
        if sum(map(abs,f1.all_coeffs()))<sum(map(abs,f.all_coeffs())):f=f1
    assert f.eval(a) and all(v0.is_integer for v0 in R.inv()*Z*evaluate(f,u)*e0)
    assert all(v0.is_integer for v0 in order*R.inv()*Z)
    if f.degree():C['nonconstant f']+=1
    # Exact homogeneous angular numerator by a congruence kernel.
    mods=[];powers=[]
    for p,(e,dx,dy) in delta.items():
        m=p**e
        powers.append([pow(dx//m,r-j,m**s)*pow(dy//m,j,m**s)%(m**s)
                   for j in range(r+1)])
        mods.append(m**s)
    if mods:
        mat=Matrix(powers).row_join(Matrix.diag(*mods))
        _,_,K=smith_normal_decomp(mat,domain=ZZ)
        W=hnf(K[:r+1,len(mods):])
        assert abs(W.det())==G**s
    else:W=Matrix.eye(r+1)
    eta=W.T.lll().tolist()[0]
    U0=sum((coef*x**(r-j)*y**j for j,coef in enumerate(eta)),0*x)
    C['nonvanishing initial sections']+=int(all(sum(coef*(-l)**j*(a**i*b**k)**(r-j) for j,coef in enumerate(eta))!=0
                           for l,i,k in choices))
    if not any(i or k for l,i,k in choices):
        tangent=Poly(sum(coef*Y**j for j,coef in enumerate(eta)),Y)
        assert sum(tangent.eval(-l)==0 for l in range(1,11))<=r
    for (d,j,k),(nx,y0) in A.items():
        from sympy import totient
        if totient(d)>2*r:
            assert (sum((c*(-nx)**(r-l)*y0**l for l,c in enumerate(eta)),0*y0)).det()
            C['slope exclusion']+=1
    fi=f*Poly(X-a,X)
    assert fi.exquo(Poly(X-a,X))==f
    C['forced divisions']+=1
    if not mods:assert G==1
    H=evaluate(f,u)*evaluate(g,x)
    for mu in (x**(s+r)*u**3,U0):
        v1=R.inv()*H*mu*e0
        assert all(w0.is_integer for w0 in v1)
        C['nonzero data']+=int(any(v1))
        for w in range(len(z)+1):
            if len(piv(rows(w),1000003))==len(z):break
        aw=smith(rows(w))[1]
        J=root_data(Matrix.eye(len(indices(s-1))),(a,b),w+s,1,s)
        N=hnf(Matrix(rows(w+s)).col_join(J))
        assert all(t.is_integer for t in N.inv()*(aw*v1).col_join(Matrix.zeros(J.rows,1)))
        C['integral lifts']+=1
    C['systems']+=1

if __name__=='__main__':
    for q in [3,5]:
        for L in [[(1,0,0)],[(3,2,1)],[(3,2,1),(3,1,1)],
                  [(1,0,0),(5,1,3)],[(9,1,1)],[(15,2,1)]]:
            for factors in [[(1,0,0)],[(1,0,0)]*3,[(2,0,0),(3,0,0)],
                 [(1,2019,111),(1,4,5),(1,0,0)],[(7,0,0)]*2]:
                test(L,q,factors)
    # Exact powers for the scale comparisons, without computing exp(K).
    for U in [10**100,10**120,10**160,10**200]:
        for d in [1,5]:
            assert 5*d<U**(100000-8000-90000-30-1900)
            assert 4*d*10<U**(100000-8000-90000-1900)
            assert 12<U and 90000+100000+1900+1<10*100000
            assert U>8 and 10*100000>2*90000+1
            assert 4*U**29<U**30
            C['scale endpoints']+=1
    print(C)
