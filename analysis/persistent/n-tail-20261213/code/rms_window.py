#!/usr/bin/env python3
"""Here: python3 -I -B -S code/rms_window.py"""
from math import isqrt
from fractions import Fraction
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk

G=10**26
def up(n,d):return -(-n//d)
def lift(x):
    if type(x)==I:return x
    a=Fraction(x)*G
    return I(a.numerator//a.denominator,up(a.numerator,a.denominator))
class I:
    def __init__(self,l,h):assert l<=h;self.l=l;self.h=h
    def __add__(self,y):
        y=lift(y);return I(self.l+y.l,self.h+y.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,y):return self+(-lift(y))
    def __rsub__(self,y):return lift(y)+(-self)
    def __mul__(self,y):
        y=lift(y);a=self.l*y.l,self.l*y.h,self.h*y.l,self.h*y.h
        return I(min(a)//G,up(max(a),G))
    __rmul__=__mul__
    def __truediv__(self,y):
        y=lift(y);assert y.l>0
        return self*I(G**2//y.h,up(G**2,y.l))
    def __rtruediv__(self,y):return lift(y)/self
    def root(self):return I(isqrt(self.l*G),isqrt(self.h*G)+1)
    def __lt__(self,y):return self.h<lift(y).l
    def __gt__(self,y):return self.l>lift(y).h
    def __repr__(self):return '[%.12g,%.12g]'%(self.l/G,self.h/G)

def near(x):
    t=(x-1)/(x+1);assert 0<=t.l and t.h*2<G
    # twice the atanh series, next terms majorised geometrically
    s=t;w=t
    v=t*t
    for j in range(1,52):
        w=w*v;s=s+w/(2*j+1)
    return 2*s+I(0,(w*v*4).h)
LN2=near(lift(2))
def log(x):
    x=lift(x);assert x.l>0
    if x.l<G:return -log(1/x)
    k=(x.l//G).bit_length()-1
    return k*LN2+near(I(x.l//2**k,up(x.h,2**k)))
def exp_j(x):
    x=lift(x);assert 0<=x.l and x<26
    s=t=lift(1);j=lift(0)
    for i in range(1,130):
        t=t*x/i;s=s+t;j=j+t/i
    rem=I(0,t.h)
    return s+rem,j+rem
def exp(x):return exp_j(x)[0]

def primecheck():
    assert 162754<exp(12)<162755
    # Product upper bound using a single integer rounded up after each operation
    U=G;H=0;P=fk.primes_upto(162755)[1:]
    for l in P:
        den=(3 if l<=31 else 1)*(l-1)**2
        U+=up(U*(4 if l<=31 else 2)*(3*l-1),den)
        H+=up(G,l)
    assert log(I(U,U))<'11.197' and I(H,H)<log(12)-lift('.23')
    X=log(4*10**9)
    J=log(I(U,U))-6*log(12)+lift('1.5')*log(X)+lift('1.56')+lift('.001')
    assert J<'2.6'
    assert log(3)<'1.1' and log(2)>'0.69' and log(2)<'0.694'
    assert log(2)+lift('.75')<'1.5'
    print('odd prime count, log J12, H12, J constant',len(P),log(I(U,U)),I(H,H),J)
def test(i):
    rho=lift('1.1')
    b=log(2400)+i*log(rho)
    n=exp(b);V=(n*b).root()
    c=lift(min(630,538+2*i))/1000
    eps=lift(min(3+8*i,60+3*i,158+i,300))/1000
    x=c*V;a=2*b/5;W=eps*V;t=a/x;f=log(rho*n/x)+lift('3.2')/x
    assert x>70 and t<lift('.05') and W<n/3
    e,j=exp_j(a)
    lo=log('2.5')+W-(n-W)*t/2+2*log(x)+lift('.35')+2*j+8*(e-1)/x+3*f/2
    hi=log('712.5')+2*W-x+lift('2.6')+7*log(x)/2+75*f*f/32+log(25)
    target=-14-3*lift(i)/5
    assert lo<target and hi<target,(i,b,lo,hi,target)
    return target-lo,target-hi

if __name__=='__main__':
    assert __debug__
    primecheck()
    dif=[test(i) for i in range(171)]
    print('worst gaps',*(min((a[j] for a in dif),key=lambda x:x.l) for j in range(2)))
    assert log(2400)+171*log('1.1')>24
    assert exp('9.6')*lift('1.6')/lift('9.6')>exp_j('9.6')[1]
    assert 8*24*24<lift('.01')*(24*exp(24)).root()
    assert 8*exp(0)/exp('2.4')/(24*lift(24).root())<'.007'
    assert (1/(1-1/exp('.6'))+1/((1-1/exp('.3'))*(1-1/exp('.3'))))/exp(14)<'.000015'
    print('tail OK')
