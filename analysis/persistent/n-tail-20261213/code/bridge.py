#!/usr/bin/env python3
"""After native and exterior runs: python3 -I -B code/bridge.py .work/ex160.txt .work/native100.csv 100001 23300"""
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import bounds
from native_check import charge,read


def up(f):
    r=F(isqrt(int(f*10**24))+1,10**12)
    assert (r-F(1,10**12))**2<=f<r*r
    return r


def main(path,native,M,n):
    with open(path) as f:
        key,lo,hi,*others=next(f).split()
    assert key=="input" and int(lo)==10**7
    b,_,_=bounds(path=path)
    beta,eta=b[1],b[4]
    c=Counter(x for p,(x,e) in read(native,M).items() if p>int(hi) and p%4==3)
    _,rho=charge(c)
    z=F(n,10**6)
    y=up(rho)+up(z)
    total=beta+2*up(eta)*y+y*y
    print("Y M omitted allowance (per million)",hi,M,n)
    print("eta,rho,allowance upward roots x 10^12",*[int(up(x)*10**12) for x in [eta,rho,z]])
    print("joint rational upper",total,"<",(int(total*10**12)+1),"x 10^-12")
    print('actual second moments: upper x 10^-12',int((up(beta)+y)**2*10**12)+1)
    if M==200001 and n==20000 and int(hi)==400000000:
        t=up(beta)+up(rho)+up(F(245,10000))
        print('actual moments, allowance .0245, upper x10^-12',int(t*t*10**12)+1)
        assert t*t<F(11,250)
    assert total<F(11,250)


if __name__=="__main__":
    assert __debug__
    main(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
