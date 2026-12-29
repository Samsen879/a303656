"""Here: python3 -I -B -S code/twincap.py | cmp - code/receipts/twincap.txt"""
from fractions import Fraction as F
from math import prod,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import floorroot
from localninth import primes
K=1<<80
L=sum(2*F(1,3)**(2*k+1)/(2*k+1) for k in range(41))
assert F('.69314718055994530941723212145817')<L<L+F(1,3)**82<F('.69314718055994530941723212145818')
def up(q):return F(ceil(q*K),K)
def exp2(e):
    e=F(e);i=e//1
    t=(e-i)*F('.69314718055994530941723212145818')
    v=s=F(1)
    for k in range(1,28):v=v*t/k;s+=v
    return up(s+v/26)*F(2)**i
def low2(e):return 1/exp2(-e)
def powup(x,e):
    x=F(x);e=F(e)
    p=e.numerator;q=e.denominator
    y=x**p*K**q
    m=floorroot(y.numerator//y.denominator,q)
    assert m**q<=y<(m+1)**q
    return F(m+1,K)
def powlo(x,e):return 1/powup(x,-e)
def geo(t):return 1/(1-exp2(-t))
def geolo(t):return 1/(1-low2(-t))
def out(t,scale=10**15):
    return ceil(t*scale)
def calc():
    P=[p for p in primes() if p<=256]
    sm=prod(max(1,F(4,3)**8/p) for p in P if p<=31)
    big=sm*prod(F(256,p) for p in P if p>31)/256
    assert max(sm,big)<38**8
    # (1144) and D weighted ninth moment
    B=F(13,5);U=F(1,6);H=F(43,250)
    t=F(51,290);c=F(4,5);w=F(8,9);l=F(11,6);s=F(19,10)
    f=F(1,18);a=s+1-l
    V=177
    assert L*256>V
    cap=2*(1+F(1,1<<254))*(F('.351')*F('1.65')*F('5.2')/V+
                          F('2.221')*(3*t+F(7,V)))
    print('Kummer cap up x1e12',out(cap,10**12))
    assert cap<B and t>H>U and c*low2(256*t)>2**44 and c>exp2(256*(H-t))
    r=w/2-f-l*t
    rho=a*t-f-F(1,18)
    assert rho==r+F(1,100)>F(19,250)
    C=5*powup(250000000,F(1,9))
    C0=5*powlo(250000000,F(1,9))
    A=C*w*powup(B,-F(1,9))*powup(c,-a)*exp2(-256*rho)
    A0=C0*w*powlo(B,-F(1,9))*powlo(c,-a)*low2(-256*rho)
    D=C*powup(B,w)*powup(c,l)*exp2(-256*r)/2
    D0=C0*powlo(B,w)*powlo(c,l)*low2(-256*r)/2
    J=1/l-w/(s+1)+(1-w)/(8*a-l)
    assert r>0 and r+l*(t-U)==F(1,12)
    p=D*(J+F(1,1<<42))*geo(r)
    q=D*w/(s+1)*powup(1/c,s+1)*exp2(-256*(t-H)*(s+1))*geo(r+(t-H)*(s+1))
    y=D0/l*powlo(1/c,l)*low2(-256*(t-U)*l)*geolo(F(1,12))
    print('slope power, rate, integral, marginal bounds x1e15',rho,r,J,int(A0*10**15),out(A))
    print('constant plus plus minus, total x1e15',out(p),out(q),int(y*10**15),out(p+q-y))
    assert 8*a-l==F(67,10)
    print('24 x 2 times slope, all x1e15',out(48*A),out(48*A+p+q-y))
    assert p+q-y+48*A<F('.0043')
    assert F(1,64)+F('2.08')<F('2.1')
    beta=F(11,20);z=beta-F(1,3)-F(1,8)
    assert beta/2-(beta-F(1,3))==F(7,120)
    assert 2*powup(100,beta)*exp2(-255*F(7,120))<F('2.08')
    assert z==F(11,120)>rho
    assert 5*38*F('2.1')==399
    print('nonzero up, two thirds slope down x1e15',out(399*exp2(-255*z)),int(A0*2*10**15/3))
    assert 399*exp2(-255*z)<2*A0/3
    dyad=geo(r)
    allp=exp2(F(19,250)*257-15)*(1+F(1,1<<255))
    print('two scalar inputs up x1e9',out(dyad,10**9),out(allp,10**9))
    assert dyad<24 and allp<24
def model():
    delta=F(19,250)
    # Z_t bounds sum over positive odd numbers n^(-1-t)
    def Z(t):return 1+1/(2*t)
    C=F(1,10)*(Z(F(1,10))/4+F(10,9)*exp2(F(-256,10)))
    P=F(1,10)*(Z(F(9,10))*Z(F(9,20))**2/4+
           Z(F(13,20))*Z(F(1,5))**2*exp2(-64))
    assert C+P<F('.325')
    e=(C+P)*exp2(15-256*delta)*geo(delta)
    assert e<F('.29')
    # C cutoff H=2^-8 X^(283/500)
    a=F(283,500)
    assert low2(256*a-8)>2**136
    assert exp2(256*(a-1)-8)<F('.001')
    assert F(1,4)*(1-F(2,2**136))**(-2)<F('.251')
    assert F(5,18)+F(1,2**136)<F('.278')
    assert F('.1')*F('.251')*F('.278')<F('.007')
    def gain(x):return exp2(-256*x)*geo(x)
    t=F('.1')*F('.251')*(F('.251')*2**16*gain(2*a-1)+gain(F(1,2)))
    v1=F('.007')*exp2(30-F(72,5))*gain(1+2*delta-F(9,5)*a)
    v2=F('.1')*2**30*Z(F(1,20))*Z(F(3,20))**2*gain(1+2*delta-F(1,4))
    fail=t+(v1+v2)/F('.71')**2
    print('model x1e15 C P expectation cutoff varianceC varianceP fail')
    print(*(out(z) for z in (C,P,e,t,v1,v2,fail)))
    assert fail<F(1,10**6)
if __name__=='__main__':calc();model()
