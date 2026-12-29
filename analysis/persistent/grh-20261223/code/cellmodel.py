"""Here: python3 -I -B -S code/cellmodel.py |cmp - code/receipts/cellmodel.txt"""
from pathlib import Path
from math import ceil
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cellbudget import fk,up
S=1<<96
N=1<<16

def powers():
    # Integer local factors: 1, b(p), 5 in the diagonal, b(p) in the square.
    products=[S]*4
    totals=[0]*4
    for p in fk.primes_upto(N-1)[1:]:
        num,den=(4,3) if p<=31 else (2,1)
        kn,kd=(4,3) if p<=31 else (1,1)
        b=3 if p<=31 else 2
        for i,l in enumerate((1,b,5,b)):
            z=products[i]
            if i==3:
                totals[i]+=up(z*kn*l*l,kd*(p-1)**2)
                products[i]+=up(z*num*(2*l*(p-1)+l*l*(p+1)),den*(p-1)**2)
            else:
                totals[i]+=up(z*kn*l,kd*(p*p-1))
                products[i]+=up(z*num*l,den*(p-1))
    # The first four dyadic growth factors are at most 1.6,1.6,2,1.6.
    # Subsequent ones are at most 1.6,1.6,1.8,1.6.
    out=[]
    for i,(P,T) in enumerate(zip(products,totals)):
        d=[F(11,10),F(11,10),F(51,10),F(6,5)][i]
        # use 53/50, exceeding 1+2/40+2/40^2
        ratio=F(53,50)
        x=N;z=(F(1),ratio,F(5),ratio)[i]
        if i<3:
            g=2*z*x/(x-1)
            assert (x*x)*z/(x*x-1)<=d
        else:
            g=2*x*(2*z/(x-1)+z*z*(x+1)/(x-1)**2)
            assert z*z*x*x/(x-1)**2<=d
        assert g<=[F(22,10),F(22,10),F(1001,100),F(66,10)][i]
        def growth(j):
            p=g*(1+F(162,100*(1<<(j//4))))/j
            a=b=F(1)
            for k in range(1,13):
                b*=p/k;a+=b
            return a+b*p/(13-p)
        if i==2:
            assert growth(16)<2 and growth(20)<F(9,5)
            factor=2*4+F(9,5)/(1-F(9,10))
        else:
            assert growth(16)<F(8,5)
            factor=8
        assert F(722,1000)+F(153,100*16)<1
        tail=F(P,S)*factor*d/(16*N)
        c=F(T,S)+tail
        assert c<[1,6,3000,10**8][i]
        out.append(c)
        print('column',i,'partial, product, tail, total x1e6',*[ceil(u*10**6) for u in (F(T,S),F(P,S),tail,c)])
    return out

def costs():
    # U=2^255.  Y^{-1}<2^-42; odd restrictions dropped.
    x=F(1,1<<41);y=F(42,1<<51);w=F(1,1<<85)
    c=F(1,10)*(x+y+9*w)
    v=F(1,10)*(x+6*y+24*3000*w)
    assert 7**5>100**2 and F(273,100)**2<8
    assert c<F(1,1<<44)
    total=v+c*c*10**8
    assert total<F(58,10**15)
    print('row, trace, total x1e18',*[ceil(a*10**18) for a in (c,v,total)])
    b=F(785,10000);e=F(1,10000)
    assert (b+e)**2<F(618,100000)
    fail=F(3176615,10**15)/(b*b-F(4552321,10**9))**2+F(58,10**15)/e**2
    print('failure x1e12',ceil(fail*10**12))
if __name__=='__main__':powers();costs()
