"""Directly enumerate shared-modulus projections and the three density cases."""
from fractions import Fraction
from math import gcd, lcm

for p,w in ((5,2),(13,5),(17,4)):
    assert w*w%p==p-1
    for a,J in ((1,1),(1,0),(0,1)):
        if a:
            pairs=[(b,v) for b in range(p) for v in range(p)]
            marked=[(b,v) for b,v in pairs if
                    any((b+a*w)*(v+eps*a*w)%p==J for eps in (-1,1))]
            want=Fraction(2*(p-1) if J else 3*p-2,p*p)
        else:
            pairs=[(b,u) for b in range(1,p) for u in range(p)]
            marked=[(b,u) for b,u in pairs if any(
                u==(eps*w*J*pow(b,-1,p))%p for eps in (-1,1))]
            want=Fraction(2,p)
        assert Fraction(len(marked),len(pairs))==want
print("three conditional densities by enumeration")

def phi(n):
    return sum(gcd(j,n)==1 for j in range(n))

for a,d,D,J in ((25,5,13,3),(49,7,5,2),(12,5,13,7)):
    g=gcd(a,d)
    Q=a*g*D
    w=next(x for x in range(D) if (x*x+1)%D==0)
    assert gcd(a*D,J)==1
    for b0 in range(g):
        if gcd(b0,g)>1:
            continue
        v0=J*pow(b0,-1,g)%g
        for u0 in range(g):
            Jp=next(J+k*a*D for k in range(g) if
                    (k*a*D+a*u0-a*w*(b0+v0)-a*a*w*w)%(a*g)==0)
            admissible=0
            for b in range(b0,Q,g):
                x=(b+a*w)%Q
                if gcd(x,Q)>1:
                    continue
                v=(Jp*pow(x,-1,Q)-a*w)%Q
                assert v%g==v0 and (J-b*v)%a==0
                u=(J-b*v)//a
                assert u%g==u0 and (u+a-w*(v+b))%D==0
                admissible+=1
            assert admissible==phi(Q)//phi(g)
            assert Fraction(g*g*admissible,Q*Q)==(
                Fraction(phi(a),a*a)*Fraction(phi(D),D*D)*Fraction(g,phi(g)))
print("shared-lift count and u-read retained at noncoprime addresses")
