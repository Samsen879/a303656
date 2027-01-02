"""Here: python3 -I -B -S code/threecolors.py | cmp - code/receipts/threecolors.txt"""
from fractions import Fraction as F
from math import ceil,prod,comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from earlycaps import fk,root
from complement import loghi,loglo,ehi
def up(x,d=160):return F(ceil(x*(1<<d)),1<<d)
def powup(x,r):
    x=F(x);r=F(r)
    return root(x**r.numerator,r.denominator,160)[1]
def series(a,h,z,j):
    # sum_{l>=j} a l^h 2^(-z l), coefficients and exponents are rational.
    assert z>0 and h>=0
    t=powup(F(1,2),z)
    u=powup(F(j+1,j),h)*t
    assert 0<u<1
    # Relative squaring via repeated powering, no expression relying on floating point.
    b=t
    assert j&(j-1)==0
    for _ in range(j.bit_length()-1):
        b=F(ceil(b*b*(1<<1300)),1<<1300)
    return up(a*powup(j,h)*b/(1-u))
def cover():
    assert F('1.65')*loghi(256)<16
    assert 1/F(3)-F(8-3,256)>F(31,100)>F(5,18)
    assert F(1,3)-F(12-3,4096)>F('.33')
    assert F(1,8)-F(33+6*12,4096)>F('.09')
    assert F(1,3)-F(2,3)**6>F(2,9)
    for r in range(1,6):
        assert max(1,r-1)*F(1,2)*F(2,3)**(r-1)>=F(1,3)
    for v in range(2,129):
        a=[F(comb(v,l)*2**l,3**v) for l in range(v+1)]
        assert max(a)<=F(4,9)
    # Probability on the interval [1/32,.33), including the low-tail cases.
    a,b=F(1,32),F('.33')
    p1=F(1,3)-F(2,3)**4
    p2=min(r*F(1,3)*F(2,3)**(r-1) for r in range(1,4))*(1-F(1,15)/F('.09'))
    def q(t):return (t/3-a)*(b-t/3)-2*a*t/9
    p3=F(2,3)**3*min(q(t) for t in (F(1,5),F(5,6)))*4/(b-a)**2
    print('three interval probabilities lower x1e9',*(int(p*10**9)for p in (p1,p2,p3)))
    assert min(p1,p2,p3)>F(1,12)
    # v-threshold against X^(2/5) and the same choice of fee as in (1790).
    assert 142**2>20000 and F(16,142*3)>F(1,27)
    assert (27*256)**10<(1<<256) and (9*4096)**160<(1<<(11*4096))
    assert F(1,4096)<F(11,160)*loglo(2)
    assert 2*256<1<<42
    assert (1<<42)>256*32 and 32*16<1<<85
def payments():
    assert F('3.88')*8<=32
    d1=series(powup(32,F(1,2))*powup(16,F(-2,3)),F(2,3),F(1,12),256)
    a=6*powup(2,18+F(1,3))*powup(16,F(-5,3))
    assert a<20000
    d2=series(powup(4*20000,F(1,2)),F(4,3),F(5,36),256)
    # 4 j is the maximum projection factor including nu.
    assert 17-36*F(4,3)==-31
    d3=2*powup(2,F(-31,2))*F(6,11)*powup(255,F(-11,6))
    v=powup(F(8*(1<<17)*9*81,4),F(1,2))
    assert v<=13825
    d4=series(v,F(3,2),F(1,6),256)+series(v,F(3,2),F(7,48),4096)
    charges=(d1,d2,d3,d4)
    caps=[F(x) for x in ('.000254','.000105','.000000001','.000079')]
    assert all(a<b for a,b in zip(charges,caps))
    c=F('.09389')
    print('charges x1e15',*(ceil(x*10**15)for x in (*charges,sum(charges),c+sum(caps))))
    assert c+sum(caps)<F('.094337679105')
def mean():
    A=F('1.296')*(F(1,256)+F(5,12)*loghi(2))
    den=prod(1+F(1,3*(q-1))for q in fk.primes_upto(31)[1:])
    B=powup(ehi(F('.30'))*F(5,6)*loghi(2),F(1,3))*ehi(F(1,18))/den
    assert A<F('.38') and B<F('.64')
    a1=F(3,2)*F('.65')*F('.38')*F('.64')
    assert a1<F('.238')
    r=F(23,100)
    v=F('1.664')/2*F('.455')*powup(20000,r)*F('1.296')**3
    v*= (1+1/(2*(1-4*r)))*(1+1/(2*(F(1,2)-2*r)))**2
    assert v<11000
    print('Euler constants up x1e9',*(ceil(x*10**9)for x in (A,B,a1,v)))
    for t in [F(0),F(1,10)]:
        pad=F('10.01')
        assert 10*F(1<<256,(1<<256)-1)<pad
        x=pad*series(F('.238'),F(1,3),F(1,6)-t,256)
        y=pad*series(3*F('.238'),F(1,3),F(1,6)-t,4096)
        z=pad*series(11000,F(),r-t,256)
        print('bias',t,'parts x1e15',*(ceil(a*10**15)for a in (x,y,z,x+y+z)))
        if t:
            assert x+y+z<F('.00265')
            assert F('.09')+F('.00265')<F('.09389')
    c=F('0.0001')
    v=F('3.176615e-9')
    d=(F('.09389')-c)**2-F('.004552321')
    f=v/(v+d*d)
    h=F('7.5')*F('2.149e-11')/c
    b=F('7.5')*series(F(1),F(),F(1,10),256)
    print('model uppers x1e12',*(ceil(a*10**12) for a in (f,h,f+h,b,b+F('.000252329'))))
    assert d>0 and f+h<F('.000178') and b<F('.00000221')
    for j in (256,512,1024,2048,4096,8192,16384,2**20):
        r=F(j,16)/(F('1.65')*loghi(j))
        print('j',j,'b/X lower x1e6',int(r*10**6))
if __name__=='__main__':
    cover();payments();mean()
