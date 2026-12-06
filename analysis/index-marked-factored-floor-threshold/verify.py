#!/usr/bin/env python3
"""Exact term-count obstruction for a specific factored floor algorithm."""
from fractions import Fraction as F
from hashlib import sha1
from math import isqrt, prod
from pathlib import Path
import json
import sys

P=prod((103,127,131,151))
R=(P+1)//2
G=72*P*P
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*R
A=K+U
CLOCKS=(64*27*P*529,64*27*P*529*47**3)


def labels(m):
    return tuple((pow(3,a,m)+pow(5,b,m))%m for a,b in
                 ((C,C),(A,U),(K,U+W)))


def ceilroot(x):
    f=isqrt(x.numerator//x.denominator)
    return f+int(f*f*x.denominator!=x.numerator)


def binomial_terms(n,z):
    b=F(1,2)
    for j in range(1,n+1):
        yield b*z**j
        b*=F(2*j-1,2*(j+1))


def replay():
    assert C-W*R==U and K==20186395021793935607400
    assert A==20186395021793936303550 and A<C
    assert all(e%2==0 for e in (C,U,W,K,A))
    # #774 retains n-H=128 mod 512. Its targets cannot have #773's 4 mod 216.
    H,H1,H2=labels(8)
    assert (H,H1,H2)==(2,2,2)
    assert (H+128)%8==2 and 216%8==0 and 4%8!=2
    print("literal support mismatch: all marked exponents even; target 2 mod 8 vs 4 mod 8")

    # Quantitative two-term square-root expansion inequalities from AUDIT.md.
    LAMBDA=1000100
    assert 3**80>G and U+W>1000 and 5**1000>G
    assert C//2>U+W+1 and C-1>2*U
    assert 2*(U+W)+LAMBDA < A//2
    assert 5**5>3**7 and 10*(C-A//2+LAMBDA)<7*C
    assert 27**16>3*25**16 and C>48*(C-A)+32*LAMBDA
    assert A//2>LAMBDA
    print("two-term native radical approximation has absolute error < 3^-1000000")

    J,b=divmod(A//2,U)
    assert (J,b)==(14498595864249038,348075)
    assert CLOCKS==(236531289143232,24557388032717775936)
    # Lower bound for the last large omitted term uses sqrt(G)<G and b_J>=1/(4J^2-1).
    assert b>1000 and 3**1000>104*max(CLOCKS)*G*(4*J*J-1)
    # With J retained, the entire further positive tail is below 2*3^(b-U)/sqrt(G).
    assert U-b==348075 and 3**(U-b-1)>2
    print("short-prefix tail > 104 periods; first below one unit at retained count",J)

    # Bounded exact factor-only fixture: a naive truncation changes a mod-103 floor digit.
    # A/2=42=3*12+6; B=7, residue ell=4.
    z=F(1,3**12)
    lead_squared=F(3**84,2)
    exact_squared=lead_squared*(1-z)
    prefix=1-sum(binomial_terms(2,z))
    approximation_squared=lead_squared*prefix*prefix
    assert approximation_squared>exact_squared
    first_omitted=list(binomial_terms(3,z))[-1]
    assert lead_squared*first_omitted**2==F(531441,512)>7**2
    c0,c1=(ceilroot(q) for q in (exact_squared,approximation_squared))
    u0,u1=(1-((4-q)//7) for q in (c0,c1))
    assert (c0,c1)==(77370836411927442888,77370836411927442920)
    assert (u0%103,u1%103)==(6,10)
    print("bounded shared-factor fixture: exact / truncated quotient mod 103",u0%103,u1%103)


if __name__=="__main__":
    if sys.argv[1:]:
        meta=json.loads(Path(__file__).with_name("ANCHORS.json").read_text())
        for pin,path in zip(meta["pins"],sys.argv[1:],strict=True):
            b=Path(path).read_bytes()
            assert sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==pin["blob"]
    replay()
