#!/usr/bin/env python3
"""Here: python3 -I -B code/abc_cost.py      # Python 3.12, SymPy 1.14.0"""
from fractions import Fraction
from itertools import combinations
from math import comb,lcm
from pathlib import Path
import sys
from sympy import Poly,QQ,symbols,cyclotomic_poly
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
X,Y,T=symbols('X Y T')
def poly(a):
    return Poly(a,X,Y,domain=QQ)
def mon(p):
    ex=p.monoms()
    return poly(X**min(a for a,b in ex)*Y**min(b for a,b in ex))
def geom(s):
    u,v=min(i for i,j in s),min(j for i,j in s)
    return max(3**(i-u)*5**(j-v) for i,j in s)
def checkpoly(a,b):
    A,B=map(poly,(a,b));G=A.gcd(B)
    A,B=A.exquo(G),B.exquo(G)
    C=A+B
    assert C and A and B and A.gcd(B).total_degree()==0
    F=A*B*C
    R=F.sqf_part();R=R.exquo(mon(R))
    W=[(R*poly(t)*(A.diff(t)*B-A*B.diff(t))).exquo(F) for t in (X,Y)]
    W=[z for z in W if z]
    assert W
    S=set(A.monoms()+B.monoms()+C.monoms())
    price=Fraction(geom(R.monoms()),geom(S))
    for z in W:
        assert price>=geom(z.monoms())
        for v in [(-1,0),(0,-1),(1,1)]:
            def h(E):
                return max(i*v[0]+j*v[1] for i,j in E)
            assert h(z.monoms())+h(S)<=h(R.monoms())
        # Test every pair direction, hence every outward normal to a polygon edge.
        V=R.monoms()
        for (a,b),(c,d) in combinations(V,2):
            for v in [(b-d,c-a),(d-b,a-c)]:
                assert h(z.monoms())+h(S)<=h(V)
    return [p.terms() for p in (A,B,C,R,*W)],price
def root(n,u,v):
    # table[s] represents zeta^s as an integral vector in Q(zeta).
    pol=Poly(cyclotomic_poly(n,T),T)
    vec=[Poly(T**a,T).rem(pol).all_coeffs() for a in range(n)]
    vec=[tuple([0]*(pol.degree()-len(z))+list(map(int,z))) for z in vec]
    def nu(terms):
        e=max(a+b for (a,b),c in terms)
        for m in range(e+1):
            for i in range(m+1):
                j=m-i
                value=[0]*pol.degree()
                for (a,b),c in terms:
                    if a<i or b<j:continue
                    k=c*comb(a,i)*comb(b,j)
                    for t,y in enumerate(vec[(a*u+b*v)%n]):value[t]+=k*y
                if any(value):return m
        raise AssertionError("zero")
    return nu
def reverse():
    # P=X*Y^a+f(Y) has degree 1 over Q(Y), with monomial leading
    # coefficient, hence irreducible as a Laurent polynomial.
    n=0
    for power in [0,1,2,3]:
        for d in (1,3,5,7,9):
            for t in (2,3):
                f=X*Y**power-Y+(Y**d-1)*t
                P=poly(f)
                P2=poly(f.subs({X:X**2,Y:Y**2}))
                assert not P2.rem(P).is_zero
                assert (P*P2).sqf_part().monic()==(P*P2).monic()
                A,B,C,R,*W=checkpoly(1,(P*P2).as_expr())[0]
                nu=root(d,(1-power)%d,1)
                assert nu(P.terms())==1
                assert nu(P2.terms())==1 and nu(B)==nu(R)==2
                assert nu(A)==nu(C)==0
                n+=1
    print("reverse",n)
def main():
    assert __debug__
    reverse()
    pairs=[]
    for x,y in [(X,Y),(X*Y,Y),(Y**2,X),(X**2,Y**2),(X**3,Y**3),
                (X**2,Y**3),(X**3,Y**2),(X**2*Y,Y**2*X),(X**5,Y)]:
        a=x-1;b=y-1
        pairs.extend([(a,b),(a**2,b**2),(a**3,b**3),(a*b+2,b**2),
                       (y*a,-x*b),(x*a**2,y*b),(a**2,a**2+b**3),
                       (x**2-y**2,y**2-1),(x,1-x)])
    data=[checkpoly(a,b) for a,b in pairs]
    n=cnt=eql=bonus=0
    for d in (1,3,5,7,9):
        for u,v in [(1,j) for j in range(d)]+[(0,1)]*(d>1):
            nu=root(d,u,v)
            for terms,gap in data:
                a,b,c,r,*w=map(nu,terms)
                n+=1
                e=min(a,b,c)
                k=max(a,b,c)
                s=max(0,r-e-1,r-k)
                assert all(2*t>=s and t>=r-e-1 for t in w)
                assert gap**2>=5**s
                cnt+=s>0
                eql+=s>0 and gap**2==5**s
                bonus+=s>max(0,r-e-1)
    print("triples,point-tests,positive,equality,extra",len(pairs),n,cnt,eql,bonus)
    for p in (86093443,258280327):
        h,g=fk.periods(p)
        D=lcm(h,g)
        assert D==p//2
        u,v=pow(-3,D,p*p)-1,pow(-5,D,p*p)-1
        assert u%p==v%p==0 and u and v and u!=v
        print("native,h,g,D,units",p,h,g,D,u//p,v//p)
    assert Fraction(2*37**2*30000,344373768)<Fraction(49,100)**2
    assert Fraction(37,81)<Fraction(49,100)
    assert Fraction(16*30000**2,45*645700815)>Fraction(4955,10000)
    print("projection prices PASS")
if __name__=='__main__':main()
