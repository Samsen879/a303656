#!/usr/bin/env python3
"""From here: python3 -I -B -S code/contact_degree.py"""
from math import comb,gcd
from fractions import Fraction as F
from collections import Counter

def jordan(n,r):
    return sum(n-j for j in range(r,n,r))

def rankmono(d,q):
    return len({i+(d*j) for i in range(q+1) for j in range(q+1-i)})

def checks():
    c=Counter()
    for d in range(2,30):
        for k in (16*d,16*d+1,21*d,32*d+7):
            h=7*k//16
            s=k//(2*d)
            assert d*(h+1)-comb(d,2)>=F(13*d*k,32)
            assert s-k//(16*d)+1>=F(7*k,16*d)
            assert rankmono(d,h)==comb(h+2,2)-comb(h+2-d,2)
            # X=1+z^m, Y=1+z^d. C=(Y-1)^m-(X-1)^d.
            # Substitute in degree k. No polynomial of z-degree <=dk
            # disappears by truncation at n.
            for m in range(1,d):
                if gcd(d,m)!=1:continue
                n=d*k+1
                D=2*jordan(n,m)
                assert m<=d*d//4
                l=d*d//(4*m)+1
                assert l*m<=d*d//2
                assert d*d*k*k<=46*m*D
                # P=(Y-1)^(d-1) has z-order d(d-1).
                assert d*(d-1)>=m*l
                A=n-s*d*(d-1)
                assert A>=d*(h+1)-comb(d,2)
                assert A*l*s<=2*D
                c["one"]+=1
                if m>1:c["singular"]+=1
            # Curve Y=X^d, one point above each sign of X.
            # Over z=X-sign use two different lengths, sum n=dk+1.
            for r in (1,3,5):
                n=d*k+1
                t=n//(r+1)
                u=n-t
                D=[comb(j,2)*(1+int(d!=2)) for j in (t,u)]
                # Z^2=D0+D1+2sqrt(D0 D1)
                p=d*d*k*k-46*sum(D)
                assert p<=0 or p*p<=4*46**2*D[0]*D[1]
                assert t+u>k*d
                if d>=3:
                    # floor( d^2 sqrt(D_i)/(4Z) ) + 1 without floats
                    def ell(i):
                        a,b=D[i],D[1-i]
                        j=0
                        while 4*(j+1)<=d*d and (d*d-4*(j+1))**2*a>=16*(j+1)**2*b:
                            j+=1
                        return j+1
                    a,b=ell(0),ell(1)
                    assert a+b<=d*d//2
                    # Upper bound for image dimension after s repetitions.
                    w=max(0,t-s*a)+max(0,u-s*b)
                    assert d*(h+1)-comb(d,2)<=w
                    assert w*s<=2*(F(D[0],a)+F(D[1],b))
                    c['weighted']+=1
                    if a!=b:c['unequal']+=1
    assert F(128*32,7*13)<46
    assert 46*6*501**2<2000**2*215
    assert 4*40000<2000**2
    assert (10**55*4*10**6)**17*2000**48*2**32<10**(72*17)
    assert 72*17<30*41
    print(c)

if __name__=='__main__':
    checks()
