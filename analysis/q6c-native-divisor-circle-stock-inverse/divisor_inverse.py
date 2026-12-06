#!/usr/bin/env python3
"""One exact divisor of C -> integral circle -> unchanged full-axis verifier.

No factorization or divisor enumeration is performed. The origin must be
primitive and have odd norm. The input divisor need not be unitary, and the
constructed target need not be primitive. A circle point is not an axis.
"""
from math import gcd

if not __debug__:
    raise SystemExit('Run without -O.')


def multiply(z,w):
    a,b=z;c,d=w
    return a*c-b*d,a*d+b*c


def gaussian_gcd(z,w):
    while w != (0,0):
        a,b=z;c,d=w;n=c*c+d*d
        quotient=((2*(a*c+b*d)+n)//(2*n),
                  (2*(b*c-a*d)+n)//(2*n))
        real,imag=multiply(quotient,w)
        remainder=a-real,b-imag
        assert remainder[0]**2+remainder[1]**2<n
        z,w=w,remainder
    return z


def circle_from_divisor(seed,h):
    """Return one of the two possible signs; both have denominator h."""
    a,b=seed;C=a*a+b*b
    assert C>0 and C%2 and gcd(a,b)==1 and h>0 and C%h==0
    c,d=gaussian_gcd(seed,(h,0))
    assert c*c+d*d==h
    nr,ni=a*c+b*d,b*c-a*d
    assert nr%h==ni%h==0
    u,v=multiply((nr//h,ni//h),(c,-d))
    assert u*u+v*v==C and (u-a)%2==(v-b)%2==0
    assert C//gcd(C,a*u+b*v,a*v-b*u)==h
    assert C//gcd(C,a*u-b*v,a*v+b*u)==C//h
    return u,v


def complete_divisor(reverse,h):
    """Adapt to the frozen Reverse.complete method, preserving every gate.

    reverse is the validated Reverse instance from verify_q6c.py. Returns
    (full_original_axes, sign_gate_receipts). No passing axes are implied by
    the existence of a divisor or by the successful Gaussian gcd.
    """
    u,v=circle_from_divisor((reverse.u,reverse.v),h)
    C=reverse.u**2+reverse.v**2
    assert C==reverse.C
    axes=[];receipts=[]
    for sign in (1,-1):
        uu,vv=sign*u,sign*v
        dot=reverse.u*uu+reverse.v*vv
        cross=reverse.u*vv-reverse.v*uu
        if C+dot==0:
            assert cross==0
            receipts.append((sign,'antipode'))
            continue
        common=gcd(cross,C+dot)
        p,q=cross//common,(C+dot)//common
        assert q>0 and gcd(p,q)==1 and p*p+q*q==h
        found,gate=reverse.complete(p,q)
        axes.extend(found);receipts.append((sign,gate))
    return axes,receipts


if __name__=='__main__':
    z=circle_from_divisor((11,2),5)
    assert z in ((5,10),(-5,-10))
    assert circle_from_divisor((3,4),5) in ((5,0),(-5,0))
    print('Exact divisor inverse: repeated-prime and nonprimitive-target fixtures PASS.')
