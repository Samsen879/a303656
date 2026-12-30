"""Here: python3 -I -B -S code/smoothheight.py | cmp - code/receipts/smoothheight.txt"""
from pathlib import Path
from math import prod
from functools import cache
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,logbounds,expbounds
from orderreserve import I
from heightfour import inverse,top,S

def boundaries():
    l=512
    assert logbounds(2)[0]>F('.69') and logbounds(2)[1]<F('.7')
    assert expbounds(1)[0]>F('2.7') and expbounds(1)[1]<F('2.72')
    assert F('2.51')**3<16<F('2.52')**3
    assert (expbounds(F('.9'))[1]-1)**2<F('2.51')
    assert (expbounds(F('.96'))[0]-1)**2>F('2.52')
    assert 1+F('2.51')/(expbounds(F(2))[1]-1)>expbounds(F('.25'))[1]
    assert 1+1/F('.45')<4
    # Each polynomial times decaying exponential below is decreasing from this endpoint.
    u=F(10,27)
    assert F('.45')*u**40*160**6+u**80*160**8/F('.69')<1
    assert 256*l*l*u**(l//5)<1
    assert 128*l**8*u**(l//4)<1
    assert 4*l**5*u**l<1
    assert F(64,l**6)<F('.001') and l+64*7<3*(l-4)
    # (3031) and (3032), including powers and 11 excluded primes.
    assert u**256*12*l*l+F(1,l**5)+(1+F(64,l**6))/(1-F(4,l))<2
    assert (1-F(64,l**6))*(1-u**256)-F(1,l**5)-11*l*l*u**l>F('.5')
    assert u**256*l**3+2*F('.96')+8+F(4,l**5)<11
    assert 3*u**204*l*l<F('.025')
    assert 12*F(l,l-4)*u**4<1
    assert l**3*(F(2500,l**6)+16*l*u**204+
                   10*l*u**(l-5)+24*l*u**254)<F('.1')
    assert F(768,l-4)<F('1.52')
    a=F(1,l-4)
    assert a>12*a*a+12*a**3 and 4*a+(1+2*a)**2/(2*(1-a-2*a*a))<1
    assert 2*a+(1+2*a)**2/(2*(1-a-2*a*a))<1
    assert 1+2+(1+2*a)**2/(2*(1-a-2*a*a))<4
    assert a**2+(1+2*a)*a+((1+2*a)*a)**2/(2*(1-a-2*a*a))<2*a
    assert F(l,l-4)**3*10<11 and F(l,l-4)**2*4<5
    assert 10*F(l,l-4)**3+5-24<=-8
    print('constants PASS')

@cache
def weight(l,up):
    val=I(l)**4
    lo,hi=0,3*S
    while hi-lo>1:
        m=(lo+hi)//2
        if m**3*val.denominator<=S**3*val.numerator:lo=m
        else:hi=m
    assert F(lo,S)**3<=val<F(hi,S)**3
    return hi if up else lo

def rank(a,Q,grid,up):
    # Sum over n<2^a. Downward rounding of log2 prime costs yields an upper sum.
    n=a*grid
    W=[0]*n
    W[0]=S
    for l in fk.primes_upto(Q)[1:]:
        j=(l**grid).bit_length()-up
        assert j>0
        c=weight(l,up)
        # sum of positive shifts of the old array
        T=[0]*n
        for i in range(j,n):
            T[i]=W[i-j]+T[i-j]
        for i in range(j,n):
            W[i]+=(T[i]*c+up*(S-1))//S
    return F(sum(W),S)

def finite():
    # independent direct enumeration for rational lower/upper enclosures
    checks=0
    for a in [6,10,14]:
        direct=[]
        for n in range(1,2**a,2):
            L=fk.factorize(n)
            direct.append((max(L,default=1),prod(weight(l,False)for l in L),prod(weight(l,True)for l in L),len(L)))
        for q in [1,3,7,17,31,53,181]:
            lower=sum((F(m,S**k) for r,m,_,k in direct if r<=q),F())
            upper=sum((F(m,S**k) for r,_,m,k in direct if r<=q),F())
            x=rank(a,q,32,False)
            y=rank(a,q,32,True)
            assert x<=lower<=upper<=y
            for d in (1,2,4,8):
                root=1<<((a+d-1)//d)
                z=F(root)
                for l in fk.primes_upto(q)[1:]:
                    r=inverse(l,1,d)
                    z*=1+F(weight(l,True)*r,S*(S-r))
                assert upper<=z
                checks+=1
    print('finite Euler checks',checks)

def example():
    n=2802785
    D=3**1278*n
    assert n==5*19*163*181 and D.bit_length()==2048
    endpoints=[]
    for m in (8,32):
        x,y=(rank(2048,181,m,u)for u in (False,True))
        lo=logbounds(x,18)[0]/logbounds(2,25)[1]
        hi=logbounds(y,18)[1]/logbounds(2,25)[0]
        a,b=int(lo*1000),int(hi*1000)+1
        assert 0<=a<b
        endpoints.append((a,b))
        print('grid',m,'log2 rank x1000',a,b,
              'log2 cutoff x1000',92000+3*a//4,92000+(3*b+3)//4)
    assert endpoints[0][0]<=endpoints[1][0]<endpoints[1][1]<=endpoints[0][1]
    assert endpoints[1][1]<1024000

if __name__=='__main__':
    boundaries()
    finite()
    example()
    print('PASS')
