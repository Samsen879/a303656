# OPENBLAS_NUM_THREADS=1 python3 -I -B code/high_jet_pair.py
"""Exact small specializations, derivative avoidance, truncation and endpoint checks."""
from collections import Counter
from math import comb, factorial, gcd, prod
from itertools import product
import sympy as s
X,Y,Z=s.symbols("X Y Z")
A={X:9,Y:25}
C=Counter()

def gap():
    # Use bivariate resultants before specializing X.
    for f in (Y-25,3*Y-X-66,(X-7)*(Y-24)-2,Y**2-X-616,
              (X-8)*Y**2-2*Y+X-584,Y**3-X-15616):
        assert f.subs(A)==0 and s.Poly(f,X,Y).is_irreducible
        n=s.degree(f,Y)
        for p in (5,7,11,13):
            D=s.resultant(Z**p-Y,f.subs(Y,Z),Z)
            # Here p is odd and >= n. Force the larger degree first.
            assert s.degree(D,Y)==n
            E=f.subs(X,X**p)
            assert all(v%p==0 for v in s.Poly(D-E,X,Y).coeffs())
            R=s.resultant(D,E,Y)
            assert R and all(v%(p**n)==0 for v in s.Poly(R,X).coeffs())
            for x in (1,2,4,11):
                a,b=D.subs(X,x),E.subs(X,x)
                disc=s.discriminant(a*b,Y)
                assert disc==s.discriminant(a,Y)*s.discriminant(b,Y)*R.subs(X,x)**2
                assert disc%(p**(2*n))==0
                if disc:
                    C['disc']+=1
            C['resultants']+=1

def avoid():
    factors=[Y-25,X-9,X+Y-34,(X-7)*(Y-24)-2]
    witnesses=[(2,25),(9,1),(31,3),(6,22)]
    Z=s.Poly(X-9+2*(Y-25),X,Y)
    P=[s.Poly(b,X,Y) for b in factors]
    for m in product(range(4),repeat=len(factors)):
        f=Z**4
        for b,a in zip(P,m):
            f*=b**a
        L=sum(abs(c) for c in f.coeffs())
        for k,(b,a,T) in enumerate(zip(P,m,witnesses)):
            z=X if b.degree(X) else Y
            assert not b(*T)
            v=Z(*T)**4*b.diff(z)(*T)**a
            for i in range(4):
                if i!=k:
                    v*=P[i](*T)**m[i]
            g=f.diff((z,a)).exquo_ground(factorial(a))
            assert g(*T)==v and v and g(9,25)==0
            assert sum(abs(c) for c in g.coeffs())<=L*comb(f.degree(z),a)
            C['explicit derivatives']+=1

def jet(x,y,i,j,u,v):
    return 0 if i<u or j<v else comb(i,u)*x**(i-u)*comb(j,v)*y**(j-v)

def projection():
    # Exact factored image with both a kernel and a surviving larger local jet.
    G=X+Y-2
    for t in (1,2,3):
        a=2*t-1
        B=s.Poly(G**t*((X+1)*(Y-1))**a,X,Y)
        w=max(B.degree(X),B.degree(Y))
        # P1=(X-9)(X+1), P2=(Y-25)(Y-1)
        j=w+3*t+1
        src=[(9,25,u,v) for u,v in product(range(t),repeat=2)]
        src.extend([(1,1,0,0),(-1,25,0,0),(9,1,0,0),(-1,1,0,0)])
        src+= [(1,1,i,0) for i in range(1,t)]
        h=j-w
        row=lambda q,i,l:jet(*q[:2],i,l,*q[2:])
        full=s.Matrix([[row(q,i,l) for i,l in product(range(j),repeat=2)] for q in src])
        out=s.Matrix([[sum(int(c)*row(q,i+u,l+v) for (u,v),c in B.terms())
                       for i,l in product(range(h),repeat=2)] for q in src])
        r=t*t
        assert not any(out[r:,:])
        assert out[:r,:r].rows==r
        first=[h*i+l for i,l in product(range(t),repeat=2)]
        last=[h*i+l for i,l in product(range(h-t,h),repeat=2)]
        assert out[:r,first].det()==B.eval(A)**r
        assert abs(out[:r,last].det())==abs(B.eval(A))**r*225**((h-t)*r)
        assert all(n%225**(h-2*t)==0 for n in out[:,last])
        H=sum(abs(n) for n in B.coeffs())
        assert 0<(out[:r,:]*out[:r,:].T).det()<=H**(2*r)*(full*full.T).det()
        for u,v in product(range(t),repeat=2):
            if u+v>=t:continue
            z=sum(9**i*25**l*comb(j-1-i,u)*comb(j-1-l,v) for i,l in product(range(j),repeat=2))
            assert z*8**u*24**v<2*225**(j-1)
            C['reverse binomial']+=1
        C['truncations']+=1

def endpoints():
    for H in (10**6,10**7,10**16):
        n0=H**2
        n=2*H**26
        for m in (n0,n):
            D=100*m*m
            l=D.bit_length()
            assert 2*D*D>m*(m+1)*(8*D+2*(m+1)*l+1)
            assert 2*l*100*H<=m
        D0=100*n0**2
        assert 4*((D0**2+4*D0)**2+1)<H**20
        D=100*n*n
        u=2*D.bit_length()*H**20
        assert u<=n//2
        assert ((u+2)*D.bit_length()+2*(2*D0+1).bit_length())*200*H<=n
        assert D<=H**53
        for k in (H**500,H**512,H**700):
            j=k**3
            B=H**130
            assert 10*B*k<j
            assert (j-3*B*k)*5>B*k
            assert k*(k+1)//2*(1+40*H*B)<j
            assert (64*j**6).bit_length()*2*H<k
            C['endpoints']+=1

if __name__=='__main__':
    gap();avoid();projection();endpoints()
    print(C)
