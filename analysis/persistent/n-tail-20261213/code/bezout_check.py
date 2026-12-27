#!/usr/bin/env python3
"""Here: python3 -I -B code/bezout_check.py code/receipts"""
import csv
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk


def octic(t):
    return t**8-t**7+t**5-t**4+t**3-t+1


def lead(x,n):
    """Return l,h,r with l*2^r<=x^n<=h*2^r, n positive."""
    if n==1:return x,x,0
    l,h,r=lead(x,n//2)
    m=x if n%2 else 1
    l,h,r=l*l*m,h*h*m,2*r
    j=max(h.bit_length()-160,0)
    return l>>j,((h-1)>>j)+1,r+j


def octic_bits(x,n):
    if n<=100:return octic(x**n).bit_length()
    # |octic(t)-t^8| < 2|t|^7 for |t|>=3
    l,h,r=lead(abs(x),8*n)
    a=l-(l>>96)-1
    b=h+(h>>96)+1
    assert a.bit_length()==b.bit_length()
    return a.bit_length()+r


def read(path):
    with open(path) as f:
        src=csv.reader(f)
        next(src)
        return [tuple(map(int,row)) for row in src]


def main(out):
    penta=read(Path(__file__).resolve().parent/'receipts'/'penta17.csv')
    P=1000000007
    for t,last in [(3,17),(5,12)]:
        rows=read(out/f'bezout{t}.csv')
        assert len(rows)==last
        direct=0
        nontrivial=[]
        for j,(c,k,D,G,A,B,U,V,u,v) in enumerate(rows,1):
            n=t**(k-1)
            assert (t,j,15*n)==(c,k,D)
            a,b=(octic(pow(x,n,P))%P for x in (-3,5))
            assert (a*u+b*v-G)%P==0
            assert A==octic_bits(-3,n) and B==octic_bits(5,n)
            assert G>=1 and 0<U<B and 0<V<A
            if t==3: assert (k,D,D,G,A,B)==penta[k-1]
            if B<130000:
                a,b=map(lambda x:octic(x**n),(-3,5))
                assert G==gcd(a,b)
                m=b//G
                w=pow(a//G,-1,m)
                if 2*w>m:w-=m
                z=(G-a*w)//b
                assert a*w+b*z==G
                assert (w%P,z%P,w.bit_length(),z.bit_length())==(u,v,U,V)
                direct+=1
            if G!=1:
                assert fk.factorize(G)=={G:1}
                assert fk.is_inert(G) and fk.periods(G)==(D,D)
                nontrivial.append((k,G))
        assert rows[-1][3]==1
        print(t,len(rows),'direct',direct,'non-units',nontrivial,'last D',D)


if __name__=='__main__':
    assert __debug__
    main(Path(sys.argv[1]))
