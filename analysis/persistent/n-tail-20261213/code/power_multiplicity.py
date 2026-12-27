#!/usr/bin/env python3
"""Replay here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/power_multiplicity.py"""
from collections import Counter
from math import comb, gcd, lcm, prod, factorial
from pathlib import Path
import sys
import sympy as sp
sys.path.insert(0, str(Path(__file__).resolve().parent))
from inverse_jets import neg, tri, basis, fk
from rms_window import G, log

C = Counter()


def singular():
    X, Y = sp.symbols("X Y")
    for L in (1, 2, 3, 9):
        a, b = 9**L, 25**L
        x, y = X-a, Y-b
        for t in range(2, 6):
            for u in (0, 1, 2):
                # At X=a the leading Y coefficient may vanish.
                for poly in (y**t+(u+1)*x**(t+1),
                             (x**u+1)*y**t+x**t*(1+y),
                             x**(u+1)*y**(t+1)+x**t+y**t,
                             x*y**(t+1)+x**t+y**(t-1)*x):
                    P = sp.Poly(poly, X, Y)
                    e, n = P.total_degree(), P.degree(Y)
                    R = sp.Poly(sp.resultant(P.as_expr(), sp.diff(poly, Y), Y), X)
                    assert R and R.rem(sp.Poly(x**(t*(t-1)), X)).is_zero
                    h = sum(abs(c) for c in P.coeffs())
                    assert a**(t*(t-1)) <= sum(abs(c) for c in R.all_coeffs()) <= (e*h)**(2*n-1)
                    C["singular resultants"] += 1
                    C["degree drops"] += bool(sp.degree(poly.subs(X,a),Y)<n)


def mul(f, g, s):
    h = Counter()
    for (i,j), a in f.items():
        for (l,t), b in g.items():
            if i+j+l+t<s:
                h[i+l,j+t] += a*b
    return h


def coeff(p, x, y, r, t):
    return sum(c*comb(i,r)*comb(j,t)*x**(i-r)*y**(j-t)
               for (i,j),c in p.items() if i>=r and j>=t)


def vp(n,p):
    t = 0
    while n and n%p == 0:
        t += 1
        n //= p
    return t


def inverse(L, m, s, k, kind):
    # True torsion zeros from 9^L(1+U)^L = 25^L(1+V)^L = 1.
    a, b = 9**L, 25**L
    P = [p for p in fk.inert_primes(5, 1000) if L%lcm(*fk.periods(p))==0]
    if not P:
        return
    q = prod(p**(min(vp(a-1,p),vp(b-1,p))-vp(L,p)) for p in P)
    assert q==prod(p**min(vp(9**lcm(*fk.periods(p))-1,p),vp(25**lcm(*fk.periods(p))-1,p)) for p in P)
    E, O = tri(s-1), tri(k-1)
    f = Counter({(0,0):1})
    for z in range(m):
        g = Counter()
        c, d = ((1,1) if z>=kind else (b-1,1-a))
        for l in range(s):
            g[l,0] += c*a*comb(L,l)
            g[0,l] += d*b*comb(L,l)
        g[0,0] -= c+d
        f = mul(f,g,s)
    r = min(i+j for (i,j),c in f.items() if c)
    assert r == kind
    T = tri(s-r-1)
    A = [[neg(i*L,u)*neg(j*L,v) for i,j in O]+
         [f[u-i,v-j] for i,j in T] for u,v in E]
    assert max(sum(map(abs,row)) for row in A) <= len(O)*comb(L*k+s,s)+sum(map(abs,f.values()))
    B = basis(A)
    assert len(B) >= len(O)+len(T)-len(E)>0
    C["systems"] += 1
    for w in B[:4]:
        assert any(w[:len(O)])
        assert all(sum(c*d for c,d in zip(row,w))==0 for row in A)
        poly = dict(zip(O,w))
        for u,v in tri(m-1):
            j = u+v
            x = coeff(poly,a,b,u,v)
            loss = L**j*prod(p**vp(factorial(j),p) for p in P if L%p==0)
            assert loss<=L**(2*j)
            assert (loss*x) % q**(s-j) == 0, (P,L,m,s,k,kind,u,v,q,loss)
            C["Hasse rows"] += 1
            C["positive order"] += j>0
            C["p divides L and j>0"] += j>0 and gcd(q,L)>1
            C["loss needed"] += x%q**(s-j)!=0
            C["nonzero reading"] += x!=0


def strip():
    # Finite check by integer powers. No floating point choice of a top line.
    for m in range(1,24):
        for k in range(m,5*m+1, max(1,m//2)):
            alpha=log(9)/log(25)
            for u in range(max(1,(4*k+m-1)//m),10000):
                a = (u*alpha).l
                a = (a+G//2)//G
                if gcd(a,u)>1 or abs(u*alpha.l-a*G)*4*k>m*G: continue
                z = 9**(4*k*u)
                if 25**(4*k*a-m)<=z<=25**(4*k*a+m):break
            else: raise AssertionError
            C["Euler parameters"] += 1
            top = k*u
            b = m//2
            # All possible offsets, including support only on an oblique face.
            assert b+k//u<m
            for i in range(-k,k+1):
                j = (-(b+1)-a*i)//u
                if j < -k: continue
                assert a*i+u*j <= -b-1
                assert 9**(4*u*max(i,0))*25**(4*u*max(j,0)+m) <= 9**(4*u*max(0,-i))*25**(4*u*max(0,-j))
                C["Euler gaps"] += 1
            for z in range(1,min(k//u,10)+1):
                assert k**z <= 3**m*u**z*factorial(z)
                C["other top terms"] += 1


def normchecks():
    X,Y,Z = sp.symbols("X Y Z")
    for b in (1,3,5):
        for j in (1,2,3):
            if gcd(b,j)!=1: continue
            for t in (1,2):
                F = (X**b+Y**b-9**j-25**j)**t*(X+Y+1)
                # Sequential monic resultants, so the individual roots are never rounded.
                V = sp.resultant(Z**b-X,F.subs(X,Z),Z)
                V0 = sp.rem(V.subs(Y,Z),Z**b-Y,Z)
                U = sp.Poly(sp.resultant(Z**b-Y,V0,Z),X,Y)
                H = sp.Poly(F,X,Y)
                assert U.total_degree()<=b*H.total_degree()
                assert sum(map(abs,U.coeffs()))<=sum(map(abs,H.coeffs()))**(b*b)
                expected = (X+Y-9**j-25**j)**(b*b*t)
                Q = U.exquo(sp.Poly(expected,X,Y))
                assert Q.as_expr().subs({X:9**j,Y:25**j})!=0
                C["root norms"]+=1
    for L in (3,5,7,9,15,21,35):
        for p in fk.inert_primes(5,1000):
            d = lcm(*fk.periods(p))
            if L%d: continue
            for b in (1,3,5,7,9,11):
                for j in range(1,13):
                    if gcd(b,j)>1 or gcd(b*j,d)>1: continue
                    a = (j*pow(b,-1,d))%d
                    assert gcd(a,d)==1
                    assert all(pow(z,a*b,p)==pow(z,j,p) for z in (9,25))
                    C["torsion branches"]+=1
                    C["p divides b"]+=int(b%p==0)


def params():
    for v in (1,2,10,10000):
        for M in (1,3,1000,10**26):
            for m in (1,10,10**36,10**600):
                k=24*v*M*m
                s=6*v*k
                r=M*m-1
                n=lambda t:t*(t+1)//2
                R=n(k)+n(s-r)-n(s)
                assert 4*R>=k*k and n(s)<=144*v*v*R
                assert 2*m+4*k+m < 6*k
                assert (10**64*24**3*301)**11 < 10**(72*11)
                assert 2**3*10**61*2 < 10**64
                C["constant checks"] += 1


if __name__ == "__main__":
    singular()
    for L in (3,5,7,9,15,21,35,45,77,105):
        for m,s,k in ((1,4,4),(2,6,5),(3,6,6),(3,7,6)):
            for kind in sorted({0,1,m}):
                inverse(L,m,s,k,kind)
    strip()
    normchecks()
    params()
    print(C)
