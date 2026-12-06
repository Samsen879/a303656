#!/usr/bin/env python3
"""R9-06 independent directed scalar and dual, with no producer imports.

Stage one accepts a sealed vector of 62 newly constructed squared band
bounds.  The scalar, all 63 tails, min-slope convex-hull dual, logs and roots
are reconstructed here.  Stage two can pass --bands to substitute this
audit's separately rebuilt band vector.  Decimal is only a root proposal;
all root endpoints are verified by exact integer inequalities.
"""
from fractions import Fraction as Q
from decimal import Decimal, localcontext, ROUND_FLOOR
from functools import lru_cache
from pathlib import Path
from math import isqrt
import argparse, hashlib, json, time

HERE = Path(__file__).resolve().parent
PGRID = 10**50
RGRID = 10**60
HEAD = 224201493278458


def upper_integer(a):
    return -((-a.numerator)//a.denominator)


def interval_root(a, digits=60):
    """Exactly certify a rational bracket, not Decimal's rounding claims."""
    assert a >= 0
    scale=10**digits
    with localcontext() as ctx:
        ctx.prec=max(100, 2*digits+30)
        estimate=(Decimal(a.numerator)/Decimal(a.denominator)).sqrt()*Decimal(scale)
        m=int(estimate.to_integral_value(rounding=ROUND_FLOOR))
    while m*m*a.denominator > a.numerator*scale*scale:
        m-=1
    while (m+1)*(m+1)*a.denominator <= a.numerator*scale*scale:
        m+=1
    assert m*m*a.denominator <= a.numerator*scale*scale < (m+1)*(m+1)*a.denominator
    return Q(m,scale),Q(m+1,scale)


def root(a,digits=60):
    return interval_root(a,digits)[1]


@lru_cache(None)
def atanh_log_bracket(a):
    assert 1 <= a <= 2
    u=(a-1)/(a+1)
    u2=u*u
    power=u
    terms=[]
    k=0
    # Adaptive rigorous tail, using an independent stopping rule.
    while True:
        terms.append(2*power/(2*k+1))
        k+=1
        power*=u2
        remainder=2*power/((2*k+1)*(1-u2))
        if remainder < Q(1,10**75):
            break
    total=sum(terms,Q())
    return total,total+remainder


@lru_cache(None)
def logarithm(a):
    a=Q(a)
    assert a>0
    k=0
    # Repeated exact scaling is deliberately separate from the producer's
    # bit-length reduction and fixed-number series implementation.
    while a>=2:
        a/=2
        k+=1
    while a<1:
        a*=2
        k-=1
    l,u=atanh_log_bracket(a)
    l2,u2=atanh_log_bracket(Q(2))
    l+=k*(l2 if k>=0 else u2)
    u+=k*(u2 if k>=0 else l2)
    return Q((l*PGRID).__floor__(),PGRID),Q(upper_integer(u*PGRID),PGRID)


def ninth_root_bound(z):
    scale=10**36
    lo,hi=0,scale
    while lo+1<hi:
        m=(lo+hi)//2
        if m**9*z**7 < scale**9:
            lo=m
        else:
            hi=m
    assert lo**9*z**7 < scale**9 <= hi**9*z**7
    tail=Q(21,10)*Q(hi,scale)+Q(11,z)
    return Q(upper_integer(tail*10**24),10**24)


def scalar(z, exponent, w, C_override=None):
    l2,u2=atanh_log_bracket(Q(2))
    C=exponent*l2 if C_override is None else Q(C_override)
    assert C <= exponent*l2
    c=Q(99,100)*C
    L,U=logarithm(z)
    lc,uc=logarithm(c)
    h3=isqrt(isqrt(z))**2
    h5=isqrt(isqrt(9*z//100))**2
    K=Q(167,500)*h3*h3+Q(49,100)*h5*h5
    omega=K/((z-1)*L)
    cs=root(Q(301,500)*U/(1-2*omega),6)
    k0=Q(8,225)
    A=1/(1-Q(291803558458345998,10**24))
    beta=A*Q(271772074279126736580-759407019371064967,10**24)
    t=k0*w/cs
    delta=Q(1123,200)*Q(4*11**11,13**13)*(w-beta)**13/(A**12*w*w)
    test=(cs/k0)**2/A**3*(Q(7,20)*(A-1)+Q(31,100)*beta)+delta/(t*t)
    G=Q(891,500)*(2*uc+1/(4*lc))
    Sm=Q(89,50)*(L-1/(2*L))*(1-Q(3,isqrt(z)))
    EH=Q(50,9)*(Q(5,37)*G-Q(2,15)*Sm)/c+Q(125,444)*G/c**2
    BH=ninth_root_bound(z)
    high=(root(BH)+root(EH))**2+26*(1+2*uc)/c
    pi_inverse=Q(2500,24649)
    EL=Q(50*8*1917,9)*pi_inverse*G/(z*c)+Q(1915*2950,81)*pi_inverse*G/c**2
    TL=(360000*U+4500000)*pi_inverse/z**2
    low=(root(TL)+root(EL))**2+Q(208*1915,3)*(1+2*uc)/(z*c)
    SQ=Q(891,500)*(U+1/(2*L))/(1-omega)
    WI=root(Q(761,100)*U,12)/(1-omega)
    phi=Q(50,9)*(Q(3,2)*(SQ-L)+Q(8,5))/c+Q(325,108)*z/c**2+Q(775,72)*SQ/c**2
    old_phi_I=WI*(Q(50,9)/c+Q(80,27)/c**2)
    phi_I=(root(min(Q(3,4)*old_phi_I,Q(7,5)*WI/(Q(621,1000)*c)))+root(Q(3,2)*WI)/(Q(91,100)*c))**2
    V=Q(137,20)*(cs/(k0*A))**2
    omitted=Q()
    depths={}
    for p in (5,17):
        j=0
        while p**j<=z:
            j+=1
        depths[p]=j-1
        assert (p-1)*p**(j-1)>max(h3,h5)
        inv=Q(p,(p-1)*z)
        bt=inv**2*Q(15,37)*(Q(297,250)*logarithm(1/inv)[1]+Q(86,125))
        e=Q(3,8)
        if p==5:
            e+=j*j+Q(j,2)
        et=Q(50,9)*G/z*(1/c+e/c**2)
        omitted+=(root(bt)+root(et))**2+26*(1+2*uc)/(z*c)
    bridge=1+Q(1,10**18)
    gamma=Q(3788911,4647375)
    ledger=[delta,bridge*V*(gamma*high+(1-gamma)*omitted),
            2*bridge*low/t**2,bridge*512*C/(c*c*t*t),
            bridge*phi/t**2,Q(),10*bridge*Q(1,2**220)*(1/t**2+1/t)]
    bases=[]
    for j in range(40,101):
        x=isqrt(2**j)
        lower=interval_root(x*logarithm(x)[0])[0]
        bases.append(Q(31,100)*Q(217,100)*(cs/k0)**2/lower)
    tails=[test]+[min(test,v) for v in bases]+[Q()]
    assert all(tails[i]>=tails[i+1] for i in range(len(tails)-1))
    return locals()


def min_slope_dual(tails, band_bounds):
    """Lower convex hull via minimal forward secant; no adjacent pooling."""
    n=len(band_bounds)
    assert len(tails)==n+1 and tails[-1]==0
    masses=[tails[i]-tails[i+1] for i in range(n)]
    start=0
    blocks=[]
    while start<n:
        choices=[]
        dm=dd=Q()
        for end in range(start,n):
            dm+=masses[end]
            dd+=band_bounds[end]
            if dm:
                choices.append((dd/dm,-end,dm,dd))
        slope,neg_end,m,d=min(choices)
        end=-neg_end
        blocks.append((start,end,m,d,slope))
        start=end+1
    assert all(blocks[j][4]<=blocks[j+1][4] for j in range(len(blocks)-1))
    # Every internal prefix lies on or above the selected secant.  This
    # verifies the convex-hull primal contact conditions independently.
    for first,last,m,d,slope in blocks:
        mm=dd=Q()
        for k in range(first,last+1):
            mm+=masses[k];dd+=band_bounds[k]
            assert dd>=slope*mm
        assert dd==slope*mm
    price=sum((2*root(m*d) for _,_,m,d,_ in blocks),Q())
    return price,blocks
