#!/usr/bin/env python3
"""Here: python3 -I -B code/not_psd.py"""
from fractions import Fraction as F
from math import gcd,isqrt,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,fee,Cell,inflation,multiplier


def validate():
    q=1019
    h=749*q
    P,Q=16791083,22896931
    for p,hg in [(P,(h,h)),(Q,(h,5*749))]:
        assert p>10**7 and p%4==3 and all(p%j for j in range(2,isqrt(p)+1))
        assert fk.periods(p)==hg
        for b,n in zip([9,25],hg):
            assert pow(b,n,p)==1 and all(pow(b,n//l,p)!=1 for l in fac(n))
    x,y=[Cell(*fk.periods(p)) for p in [P,Q]]
    assert x.ell==y.ell==q and fac(x.r)=={7:1,107:1} and y.r==x.r*5
    a,b,c=fee(x,x),fee(y,y),fee(x,y)
    assert a==F(8,3*q*h) and b==c==F(32,9*q*h)
    assert c*c/(a*b)==F(4,3)
    assert a+b+2*c>a+b and c*c>a*b
    print("actual Gram",a,c,c,b,"ratio",c*c/(a*b))


def same():
    ps=[11835847,130194307,35507539]
    m=52371
    D=113*m
    v=[]
    for p,h in zip(ps,[D//3,D//113,D]):
        assert p%4==3 and all(p%a for a in range(2,isqrt(p)+1))
        assert fk.periods(p)==(h,D)
        for b,n in [(9,h),(25,D)]:
            assert pow(b,n,p)==1 and all(pow(b,n//l,p)!=1 for l in fac(n))
        x=Cell(h,D)
        assert x.ell==113 and x.r==m
        v.append(x)
    c=fee(v[0],v[0])
    assert c==F(64,18055583073)
    a,b,z=v
    assert [[fee(x,y)/c for y in v] for x in v]==[[1,1,F(1,3)],[1,1,1],[F(1,3),1,1]]
    assert (fee(a,b)+fee(z,b))**2==F(3,2)*fee(b,b)*(fee(a,a)+fee(z,z)+2*fee(a,z))
    print("same joint order",D,c,"cross ratio squared 3/2")


def leaves():
    for k in (1,2,3,4,5,6,8):
        n=k*k
        us=[a for a in fk.primes_upto(15000) if a>n*n][:n+1]
        assert len(us)==n+1
        q=us.pop()
        m=prod(us)
        # Work with the exact formal normalized kernel, without factoring huge m.
        def K(g,t):
            return F(min(m,gcd(g//q if g%q==0 else g,t//q if t%q==0 else t)
                         *min(m*q//g,m*q//t)),m)
        w=[m*q//u for u in us]
        A=sum(K(i,j) for i in w for j in w)
        assert n<=A<n+1 and K(m,m)==1
        assert all(K(m,i)==1 for i in w)
        assert all(K(i,j)==F(1,max(u,v)) for u,i in zip(us,w) for v,j in zip(us,w) if i!=j)
        assert k*k+A+2*k*n>=2*k*n and A<=2*n
        if k<=2:
            rows=[Cell(i,m*q) for i in w+[m]]
            c=fee(rows[0],rows[0])
            assert all(fee(x,y)==c*K(x.h,y.h) for x in rows for y in rows)
    print("fixed support amplification PASS")


def good():
    from energy import divisors
    for q,L,r in [(3,27,1),(5,125,81),(7,49,225),(13,13,3*5*7*11)]:
        D=r*L
        rows=[(Cell(D//u,D) if i==0 else Cell(D,D//u),i,u) for i in range(2) for u in divisors(r)]
        def phi(t):
            return sum(gcd(k,t)==1 for k in range(1,t+1))
        z={d:phi(d) for d in divisors(r)}
        c=fee(rows[0][0],rows[0][0])
        for x,i,u in rows:
            for y,j,v in rows:
                a=(1+sum(z[d] for d in divisors(gcd(u,v)) if i==j and d>1))
                assert fee(x,y)==c*F(a,max(u,v))
        print("same-D positive expansion",q,L,r,len(rows)**2)


def model():
    for j in (1,2,3,8,15,30):
        l=fk.primes_upto(200)[1:j+1]
        u=prod(l)
        # Small prime q>u unnecessary for the algebra. Use a prime divisor
        # of u!+1 in the proof, and verify the comparison on small examples.
        if j<=3:
            q=next(p for p in fk.primes_upto(500) if p>u)
            x,y=Cell(q,q),Cell(q,u)
            assert fee(x,y)**2==inflation(u)*fee(x,x)*fee(y,y)
        assert inflation(u)>=F(4,3)**j
    print("formal amplification PASS")


if __name__=="__main__":
    assert __debug__
    validate();same();model();leaves();good()
