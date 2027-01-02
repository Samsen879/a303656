"""Here: python3 -I -B -S code/ringwitness.py | cmp - code/receipts/ringwitness.txt"""
from fractions import Fraction as F
from math import gcd,isqrt,prod
def root(x,k=2):
    q=10**30
    assert x>=0
    n=x.numerator*q**k//x.denominator
    if k==2:a=isqrt(n)
    else:
        a=0;b=1<<(n.bit_length()//k+1)
        while b>a+1:
            c=(a+b)//2
            if c**k<=n:a=c
            else:b=c
    r=F(a+1,q)
    assert (r-F(1,q))**k<=x<r**k
    return r
def verify(z):
    fac=(3,5,7,11)
    d=prod(l**i for i,l in zip(z,fac));e=d//11
    p=2*d+1;t=6*d+1
    for n in (d,3*d):
        P=2*n+1
        assert P%4==3 and n*n>P
        for base in (9,25):
            assert pow(base,n,P)==1
            for l in fac:
                if n%l==0:assert gcd(pow(base,n//l,P)-1,P)==1
    assert gcd(d//11,3*d//11)==e and max(u for u in fac if d%u==0)==11
    # (2384), with the improved beta. H=G=3d^2/e.
    G=33*d
    theta=F(1,d)+F(1,3*d)+F(G,p*t)
    eps=F(1,d)+F(1,3*d)-F(1,G)
    def estimate(k,c):
        beta=root(c*theta,k)
        return (eps+root(eps*eps+4*(1-eps)*beta))/2
    first=estimate(55,225*250**6)
    second=estimate(28,F(2**42,9))
    # q|n, j>=41, k=1, P=C=1 in UNIONCAP, and no deletion in the first example.
    assert 10000<d and e>2**200 and e**2>100*d
    # Both terms of the older Jacobi estimate use upper bounds for the mean.
    # sqrt lower bounds E^+/n >=.49 here follow from its exact formula.
    def old(n):
        P=2*n+1
        # a=b=l=2 gives numerator P+1 with zero sqrt coefficient.
        # Direct alternative lower bound from the average over targets.
        avg=F(n-1,P-1)
        assert avg>F(499,1000)
        return 1+F(e*e,n)*avg
    bb=F(old(d)*old(3*d),e*e)
    Bhi=prod(1+F(e**2*(n+1),2*n*n) for n in (d,3*d))/e**2
    assert bb<=Bhi<F(26244,1000000)**2
    jac=F((e**2-1)**2*p*t,(e*d*3*d)**2)
    assert F(26,1000)**2<bb and F(104,1000)**2<jac
    assert F(515,1000)**2>F(265,1000)
    assert first>second
    if d.bit_length()==252:
        assert t<2**256 and F(27,1000)<second<F(75,1000)
    else:
        assert p>2**288 and second<F(9,1000)
    scale=10**12
    print("exponents",*z,"sizes",d.bit_length(),(3*d).bit_length(),"p",p,"t",t)
    print("x1e12 ring-55-up ring-28-up Jacobi-lower B-lower",*[(-(-x.numerator*scale//x.denominator)) for x in (first,second)],*[isqrt(x.numerator*scale**2//x.denominator) for x in (jac,bb)])
    print("certified")
for z in ((85,49,0,1),(116,86,13,1)):verify(z)
print("PASS")
