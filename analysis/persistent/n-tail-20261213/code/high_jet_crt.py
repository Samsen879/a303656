# OPENBLAS_NUM_THREADS=1 python3 -I -B code/high_jet_crt.py
"""Exact finite tests of the integral image and the rational projector."""
from collections import Counter
from itertools import product
from math import comb, gcd, isqrt
from fractions import Fraction as F
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form as hnf
X=s.Symbol('X')
cnt=Counter()

def us(T,r):
    n=T*r
    U=s.zeros(n,T)
    for i in range(T):
        a=F(1)
        for h in range(r):
            if h:
                a*=F(-i-T*(h-1),T*h)
            assert T**(2*h)%a.denominator==0
            for l in range(h+1):
                U[i+T*l,i]+=a*comb(h,l)*(-1)**(h-l)
    # U here denotes the coefficient matrix of [1,U,U^2,...,U^{T-1}].
    for i in range(T):
        for l in range(r):
            for t in range(T):
                v=sum(U[j,i]*comb(j,l) for j in range(n) if j%T==t)
                # Multiply the lth derivative by X^l and evaluate on all T-th roots.
                assert v==int(not l and i==t)
                cnt['root jets']+=1
    return U

def mat(T,r):
    f=s.Poly((X**T-1)**r,X)
    n=T*r
    Z=s.zeros(n)
    for i in range(1,n):Z[i,i-1]=1
    for i in range(n):Z[i,-1]=-f.nth(i)
    return Z

def short(d,q,h):
    if q==1:
        return (1,)
    if d==1:
        return (8**h,)
    assert (d,q)==(3,7)
    # a=(ζ−2), all integral multiples of (ζ−2)^h. Try a unit rotation.
    w=(1,0)
    for _ in range(h):
        a,b=w
        w=(-2*a-b,a-3*b)
    for _ in range(3):
        a,b=w
        assert a*a-a*b+b*b==7**h
        if max(abs(a),abs(b))<=isqrt(7**h):
            return w
        w=(-b,a-b)
    raise AssertionError()

def trial(T,r,k,d,a,b,q):
    n=T*r
    units=[i for i in range(d) if gcd(i,d)==1]
    assert d==1 or s.isprime(d)
    trace=lambda j:len(units) if j%d==0 else -1
    z=short(d,q,k+2*r)
    Z=mat(T,r)
    U=us(T,r)
    table=s.Matrix(T,T,lambda i,j:sum(t*trace(l-a*int(i)-b*int(j)) for l,t in enumerate(z)))
    # Fourier idempotent after substitution on every orbit in the grid.
    mod=s.Poly(s.cyclotomic_poly(T,X),X)
    for u,v in product(range(T),repeat=2):
        f=s.Poly(sum(table[i,j]*X**((i*u+j*v)%T)
                     for i,j in product(range(T),repeat=2)),X)
        g=s.Poly(0,X)
        for w in units:
            if (w*a*T//d%T,w*b*T//d%T)==(u,v):
                g=s.Poly(T**2*sum(t*X**(w*l*T//d) for l,t in enumerate(z)),X)
        assert (f-g).rem(mod).is_zero
        cnt['Fourier values']+=1
    L=U*table*U.T*T**(4*r)
    assert all(s.sympify(x).is_Integer for x in L)
    assert 0<sum(map(abs,L))<=max(map(abs,z))*max(2,T)**(20*r)
    # Directly form the lattice image of I^k in the monic quotient.
    P=Z-9*s.eye(n)
    Q=Z-25*s.eye(n)
    J=s.Matrix.hstack(*(s.kronecker_product(P**i,Q**(k-i)) for i in range(k+1)))
    # The last square block has determinant det(P)^(n*k).
    H=hnf(J,D=(9**T-1)**(r*n*k))
    assert H.rows==H.cols==n*n
    V=L.reshape(n*n,1)
    y=H.upper_triangular_solve(V)
    assert H*y==V and all(s.sympify(t).is_Integer for t in y)
    cnt['integral images']+=1
    A=s.Poly((X**T-1)/(9**T-1),X,domain=s.QQ)
    P=(1-A)**k*sum(comb(k+i-1,i)*A**i for i in range(r))
    assert P.rem(s.Poly((X-9)**k,X)).is_zero
    assert (P-1).rem(s.Poly((X**T-1)**r,X)).is_zero
    bound=F(9**T+1,9**T-3)**k
    assert sum(abs(t) for t in P.all_coeffs())<=bound
    cnt['projectors']+=1

if __name__=='__main__':
    for T,rmax in [(1,4),(2,3),(3,3),(5,1),(6,1)]:
        for r in range(1,rmax+1):
            for d,a,b,q in [(1,0,0,8),(3,1,2,7),(3,2,0,1),(5,1,4,1)]:
                if T%d:continue
                for k in (1,2,3):
                    trial(T,r,k,d,a,b,q)
    print(cnt)
