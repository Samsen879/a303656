"""Here: python3 -I -B -S code/lightprice.py"""
from fractions import Fraction as F
from math import prod,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from scalar import two_neg,fk
def root(x,d):
    u=2**90
    h=u
    z=ceil(x*u**d)
    while h**d<z:h*=2
    l=0
    while h-l>1:
        m=(h+l)//2
        if m**d>=z:h=m
        else:l=m
    return F(h,u)
def start(r):return r*r*2**(r+7)
def main():
    primes=fk.primes_upto(31)
    assert prod(1+F(37,27*p) for p in primes[1:])<4
    assert prod(1-F(13,14*p) for p in primes)<F(18,100)
    assert 31*13**48<14**48 and 10*48<2048
    assert F(1,10)-F(1,32)>F(1,15)
    assert start(4)==32768 and start(4)<=2**16
    assert start(45)<=2**64<start(46)
    alarge=F(342*30*16,2**128)/(1-F(25,16*2**128))
    assert alarge*2**109<1
    for r in range(3,257):
        g=1-F(1,r);s=F(r-1,r-2)
        assert g-1/s==F(1,r*(r-1))
        assert g/10-F(1,25)>=(g-1/s)/10
        assert (g*s-1)/5==F(1,5*r*(r-2))
        assert (g*s-1)/5>(g-1/s)/10
        if r>=4:
            assert start(r)<=2**(4*r)
            assert (10**g.numerator<10**g.denominator
                    and 10<2**(r*(r-1)) and F(105,4)*13<342)
    print('r>=4 x2^128 up',ceil(alarge*2**128))
    print('J | small,E large,outside upper x2^80 | total x2^80 | e or upper x1e12')
    for j,e in ((2048,0),(2560,13),(3072,21),(4096,37),(5120,52),(6144,68)):
        norms=root(4096*(F(18,100)*(1+F(j,10)))**7,3)
        totals=[]
        for d,v in ((F(2,75),root(100,3)),(F(1,60),root(10,6)),(F(1,15),1)):
            ratio=F(j+11,j+10)**3*two_neg(d)
            assert ratio<1
            totals.append(F(105,4)*norms*v*two_neg(j*d)/(1-ratio))
        t=sum(totals)+alarge
        print(j,*(ceil(x*2**80) for x in (*totals,t)),e or ceil(t*10**12),flush=True)
        assert t*2**e<1
if __name__=='__main__':main()
