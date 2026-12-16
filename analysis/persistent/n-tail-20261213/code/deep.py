#!/usr/bin/env python3
"""Here: python3 -I -B code/deep.py"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,Cell,inflation
from log_gap import log_int

@cache
def factor(p,m,top):
    # Upward bracket for 1+inflation^2/(p^((m-6)/(3m))-1) with a relative root error < 2^-19.
    u=1<<20
    v=p**(m-6)*u**(3*m)
    l,h=u,p*u
    while l+1<h:
        c=(l+h)//2
        if c**(3*m)<=v:l=c
        else:h=c
    assert l**(3*m)<=v<h**(3*m) and l>=u+1
    return 1+(1 if top else inflation(p)**2)*F(u,l-u)

def cost(q,m):
    b=q.bit_length()
    w=prod(factor(p,m,p==q) for p in fk.primes_upto(q) if p>=3)
    k=w.numerator.bit_length()-w.denominator.bit_length()
    k+=w>2**k
    assert k>=1 and 2**(k-1)<w<=2**k
    return m*(k+10+2*b),m,k

def check():
    assert log_int(3,30)[1]<F(11,10) and log_int(5,30)[1]<F(17,10)
    assert 7*log_int(10,30)[0]>16
    assert F(41,20)**2*F(22,10)*F(34,10)<(F(36,100)*16)**2
    assert F(4,1<<4)+F(36,100)<1
    assert log_int(2*8192,30)[1]+1<40
    assert 2**26>300**3
    assert F(798137,10**6)+F(1,4096)+(F(52828429886,10**12)+F(1575,10000))**2/F(22,100)<F(999464,10**6)
    for q in (3,5,7,11,13,19,31,37,59,97,101,293,997):
        b=q.bit_length()
        n,m,k=min(cost(q,m) for m in range(7,6*b+1))
        t=cost(q,6*b)[0]
        print("top",q,"best N,m,k",n,m,k,"default",t)
    # Verify the actual top-restricted two marginal Euler products on small smooth orders.
    for q in (3,5,7,11,17,29):
        m=12
        data=Counter()
        for p in fk.inert_primes(7,4000):
            x=Cell(*fk.periods(p))
            if x.ell==q:data[x]+=1
        for side in ('h','g'):
            count=Counter()
            for x,n in data.items():count[getattr(x,side)]+=n
            P=prod(factor(u,m,u==q) for u in fk.primes_upto(q) if u>=3)
            S=F(0)
            for n,k in count.items():
                r=n
                while r%q==0:r//=q
                # n^(1/6) rounded below on a 2^-32 mesh
                l,h=1,n<<32
                while l+1<h:
                    t=(l+h)//2
                    if t**6<=n<<192:l=t
                    else:h=t
                assert l**6<=n<<192 and (l+1)**6>n<<192
                assert k<=2*n
                S+=inflation(r)**2*F(k<<32,n*l)
            assert S<=2*P
    print("Euler cutoffs and two-axis checks PASS")

if __name__=="__main__":check()
