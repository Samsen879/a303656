"""Here: python3 -I -B -S code/fieldmoment.py | cmp - code/receipts/fieldmoment.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil,prod
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from firstcap import up
from primeindex import logbounds,fk
from charged import floorroot
S=1<<100
Z=10**15
def U(x,y):
    y=F(y)
    n,d=y.numerator,y.denominator
    a=F(x)**n*S**d
    r=floorroot(a.numerator//a.denominator,d)
    assert r**d<=a<(r+1)**d
    return F(r+1,S)

def constants():
    a,b=logbounds(2)
    assert F('.693')<a<b<F('.694')
    assert (256*b)**2<2**21
    assert 256*b>24 and F(257,256)**2<2**F(1,1)
    assert F(257,256)**24<2
    assert F('.2')*(256*b)**2<2**85*F('.0001')
    assert F('.54')/a*F(5,8)**3<F('.2')
    assert F('.54')*U(2,F(1,6))/a<F('.9')
    assert F('1.36')*(1+42*b+F(1,2))<2**42*F('.001')
    assert F(10001,10000)*F(7,10)<F('.701')
    assert F('1.001')*U(F(5,8),F(8,7))+F('.701')*U(F(8,5),F(13,7))/4<F('1.005')
    assert F('1.001')*F(5,8)+F('.701')*F(8,5)**2/4<2
    assert F('1.001')*F('.9999')>1
    assert F('0.0946')+F('.0067')<F('.101304189611')
    assert F('0.0946')+F('.00665')<F('.101267939787')
    # Polynomial times the tail geometric series in floor(sqrt(j)).
    assert F(258,257)**9<2
    assert 3000*257**9*2**120<2**256*(2-F(258,257)**9)
    print('j=256 local bounds and 65536+ grouped tail <2^-120 PASS')

def row(k,A,g,j0,j1):
    tiny=prod(max(1,F(4,3)**k/p) for p in fk.primes_upto(31) if p>2)
    big=prod(max(1,F(2**k,p)) for p in fk.primes_upto(1<<k) if p>31)
    assert tiny<=A**k and tiny*big<=(2*A)**k
    s=F(1,k)
    h=[(1-5*s)/6,1-s-(1+g)*(2-s)/3,F(1,2)-s,F(4,3)-s-F(5,6)*(1+g)]
    assert min(h)>0
    assert F(5*A)*up(k-1,k)<(F('27.2') if k==7 else 10*A)
    assert F('10.5')*A*up(4,3)<(80 if k==7 else 27*A)
    B=F('27.2') if k==7 else 10*A
    D=80 if k==7 else 27*A
    coeff=[F('.54')*B*(F('.596') if k==7 else F('.681')),
           B*(F('1.005') if k==7 else 2),F('1.2')*D,D]
    # Decreasing factors are rounded up at the left endpoint of each range.
    # j^3 is included using its maximum successive ratio on that range.
    out=[0]*4
    for j in range(j0,j1,4 if k==7 else j1-j0):
        width=min(j1-j,4) if k==7 else j1-j
        v=F('.693')*j
        f=[1/v,U(v,-2*(2-s)/3),j**3,(U(j,F(1,2))+F(4,3))*U(v,F(-5,3))]
        for i,(t,x) in enumerate(zip(f,h)):
            a,b=x.numerator,x.denominator
            q=up(-a,b)
            if i==2:q*=F(j+1,j)**3
            assert q<1
            # For wide portions sum to infinity.
            r=(1-q**width)/(1-q) if k==7 else 1/(1-q)
            out[i]+=ceil(coeff[i]*t*up(-a*j,b)*r*Z)
    print('from',j0,'exponents',*h,'four upper x1e15',*out,'total',sum(out))
    return sum(out)

if __name__=='__main__':
    constants()
    total=sum(row(*r)for r in ((7,3,F(1,3),256,1024),(8,40,F('.36'),1024,4096),(9,4096,F(3,8),4096,65536)))
    print('upper x1e15 including tail',total+1)
    assert total+1<=665*10**10
    print('PASS')
