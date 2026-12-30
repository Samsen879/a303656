# python3 -I -B -S code/rigidity.py
"""RIGIDITY 2--5. Exact arithmetic apart from the explicitly floating tests."""
from math import comb, sin, pi, exp, log, ceil, gcd
from fractions import Fraction as F
from itertools import product
from cmath import exp as cexp
from collections import Counter


def spline(x):
    return sum((-1)**i*comb(6, i)*max(0, x+6-2*i)**5 for i in range(7))


def phi(x):
    return spline(x)/spline(F(0))


def exact():
    assert spline(0) == 2112
    # Origin, C4 spline, lower bound; check two signs on a rational mesh.
    for i in range(7001):
        x = F(i,1000)
        k = phi(x)
        assert k == phi(-x)
        assert int(x == 0) <= k <= int(x < 6) and k >= 1-x*x
    for j in (1,2,3):
        assert F(2,1+j)+F(2,5-j) <= 2
    assert 2+4*(1/(1-F(1,32))**2 + 1/(1-F(1,32))) < 16
    assert F(8*3*32*9*22,7) < 2**15
    assert 4*F(22,7)*F(2**17,2**26) < F(1,32)
    assert 2*3*64*4 <= 2**11
    assert 6*9*2**26 +4 < 2**34
    assert (F(1,32)-F(2**56,2**64))/128 > F(1,2**14)
    assert F(8,9)**6 > F(1,3)
    print('exact spline 7001, constants PASS')
    # Two blocks, signed frequencies with nontrivial cancellations.
    ps=(7,11,13)
    atom = [tuple(j if k==i else 0 for k in range(3))
            for i in range(3) for j in (-2,-1,1,2)]
    m = Counter({(0,0,0): 1})
    counts=[]
    for a in range(1,7):
        h = Counter()
        for u,c in m.items():
            for v in atom:
                h[tuple(x+y for x,y in zip(u,v))] += c
        m=h
        z=0
        for u,c in m.items():
            num=den=1
            for p,k in zip(ps,u):
                if k>0:
                    num*=p**k
                elif k<0:
                    den*=p**(-k)
            assert gcd(num,den)==1 and max(num,den)<=13**(2*a)
            if num==den:
                z+=c
            else:
                # |log(num/den)| >= |num-den| / max(num,den)
                assert abs(num-den)*13**(2*a) >= max(num,den)
        assert z==h[(0,0,0)] and sum(m.values())==12**a
        counts.append(z)
    print('exact frequency counts', *counts)
    # Gram inequality (2740) with close frequencies on both sides of zero.
    lam=[F(k,3) for k in (19,20,21,33,35,36,37,53)]
    mat=[[2*(phi(x-y)-phi(x+y)) for x in lam] for y in lam]
    for u in product((-1,0,1),repeat=len(lam)):
        m=Counter()
        for v,x in zip(u,lam):
            m[x//6]+=abs(v)
        ex=sum(v*t*w for v,row in zip(u,mat) if v
               for t,w in zip(row,u) if w)
        assert 0<=ex<=6*sum(v*v for v in m.values())
    print('exact Gram tests', 3**len(lam))


def floating():
    # Fixed-prime phase deficiency, incl. adversarial signs and p >> d^2.
    cases=0
    worst=1e99
    N=4096
    for p,d in product((7,13,31,1009,1000003),(6,20,42)):
        u=[2*d*float(phi(F(j,1000)))/(j*p**(j/2)) for j in range(1,7)]
        values=[[sin(j*2*pi*v/N)*b for j,b in enumerate(u,1)]
                for v in range(N)]
        beta=2**-15*min(1,d*d/p)
        for signs in product((-1,1),repeat=6):
            f=sum(cexp(1j*sum(x*y for x,y in zip(row,signs))) for row in values)/N
            ratio=(1-abs(f))/beta
            assert ratio>1
            worst=min(worst,ratio)
            cases+=1
    print('floating phase tests', cases, 'min loss/beta %.6f' % worst)
    # Endpoint checks work on log scales to avoid large exponentials.
    cases=0
    for p,d,fac in product((7,13,1009,10**7+19,2**41+15,2**256+1),
                             (6,20,42,10**6,2**512), (1,10,10000)):
        W=d*fac
        be=2**-15*min(1,d*d/p)
        H=12*log(2)+2*log(W)+log(p)-log(be)
        n=ceil(64*H)
        r=2048*d**2+ceil(4*log(64/be))
        J=ceil(8*H)
        lt=8*r*J*n
        lw=26*log(2)+log(W)+log(lt)-log(be)
        lb=34*log(2)+log(W)+log(r)+log(J)-log(be)
        assert log(7)+lw<lb+log(n)
        assert 2*(lw+log(2)) < lt
        assert log(p)<=n and log(p)<.1*exp(min(700,lw))
        assert 4*(r+1)*J*n + 2 < lt
        assert log(4*d)+(1-J/2)*log(6)-log(J/2-1)<log(be)/2-log(32)
        assert log(16*d)-n/2<log(be)/2-log(32)
        assert log(80)+2*log(d)-n < log(be)-log(1024)
        cases+=1
    print('floating size tests', cases)


if __name__ == '__main__':
    exact()
    floating()
