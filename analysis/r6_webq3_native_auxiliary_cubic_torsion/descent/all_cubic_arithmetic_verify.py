#!/usr/bin/env python3
"""Independent standard-library arithmetic replay for the all-cubic gate.

The algebraic-geometric implications are proved in the accompanying markdown;
this script checks every finite arithmetic premise, without importing any
previous descent/factorization program or certificate.
"""
from fractions import Fraction as Q
from math import gcd, isqrt

P=39929
N=3**540+5**270+7986363-3**113-5**200
assert N%(441*P)==0
C=N//(441*P)
T=P*C
r=isqrt(T)
M=T-r*r
assert C.bit_length()==832 and M>0
for p in (1327,2287):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert M%p==0 and (M//p)%p!=0
print('Literal prerequisites: v1327(M)=v2287(M)=1; both primes certified by trial division')

# Six rational isogeny-class models y²=x(x²+a x+b).
models=[(-5,4),(10,9),(-14,1),(4,16),(-14,81),(34,1)]
roots=[]
for a,b in models:
    vals={Q(0)}
    disc=a*a-4*b
    if disc>=0 and isqrt(disc)**2==disc:
        vals|={Q(-a+isqrt(disc),2),Q(-a-isqrt(disc),2)}
    roots.append(vals)
    c4=16*(a*a-3*b)
    assert c4!=0 and (c4<0 or isqrt(c4)**2!=c4)
    delta=16*b*b*(a*a-4*b)
    assert delta and all(delta%p for p in (1327,2287))
edges=[(0,0,1,1,0),(0,1,3,1,0),(0,4,2,1,0),
       (1,0,0,2,0),(1,-1,4,1,0),(1,-9,5,1,0),
       (2,0,0,2,-16),(3,0,0,2,-4),
       (4,0,1,2,4),(5,0,1,2,36)]
assert {(i,r) for i,rs in enumerate(roots) for r in rs}=={(i,Q(r)) for i,r,j,u,s in edges}
for i,r,j,u,s in edges:
    a,b=models[i]; ar,br=models[j]
    aa=a+3*r;bb=3*r*r+2*a*r+b
    aq=-2*aa;bq=aa*aa-4*bb
    assert 3*s+aq==u*u*ar
    assert 3*s*s+2*aq*s+bq==u**4*br
    assert s**3+aq*s*s+bq*s==0
print('All rational2-isogeny edges close on six models, each with nonsquare nonzero c4')

# Exhaustively count pairs, avoiding a shared Legendre-count implementation.
counts={q:1+sum((y*y-x*(x+1)*(x+9))%q==0
               for x in range(q) for y in range(q)) for q in (5,7,19)}
assert counts=={5:8,7:8,19:16}
certificates={3:5,5:7,7:5,11:5,13:7,17:7,19:5,37:19,43:5,67:5,163:5}
for ell,q in certificates.items():
    trace=q+1-counts[q]
    discriminant=trace*trace-4*q
    assert q!=ell and discriminant%ell not in {a*a%ell for a in range(ell)}
assert (-16)%3==2
print('Frobenius excludes every odd prime in Mazur list; in particular E[3] is irreducible')

# Actual SAME-M fiber control: r(t)=t³+3M/4 has only generic 2-torsion,
# but its t=1 fiber has an explicit nontorsion rational point.
L=(M+4)*(9*M+4)
r0=Q(3*M+4,4)
d0=M*(r0*r0+M)
U0=Q(L,4);W0=Q(L*L,32)
assert d0==Q(M*L,16)
assert W0*W0==U0*(U0+d0)*(U0+9*d0)
# Scale by u=4 to an integral model d'=16d, U'=16U, W'=64W.
dd=M*L; U=4*L;W=2*L*L
assert W*W==U*(U+dd)*(U+9*dd)
assert all((2*3*dd)%q for q in (7,37))
counts_twist={q:1+sum((y*y-x*(x+dd)*(x+9*dd))%q==0
                     for x in range(q) for y in range(q)) for q in (7,37)}
assert counts_twist=={7:8,37:44}
assert gcd(*counts_twist.values())==4 and W!=0
assert (W+1)**2!=U*(U+dd)*(U+9*dd)
assert r0!=r and r0*r0+M!=T
print('SAME-M actual positive fiber point is nontorsion: good-reduction counts7→8,37→44; ordinate+1 rejected')
print('Control anchor differs from original isqrt(T), so it is not a certificate for original C')
print('PASS — arithmetic premises verified. This is not a Gaussian norm certificate or an odd inert valuation certificate for C; C remains UNKNOWN.')
