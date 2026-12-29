"""Here: python3 -I -B -S code/quarterweight.py | cmp - code/receipts/quarterweight.txt"""
from fractions import Fraction as F
from math import prod,gcd,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from threecolors import powup,series,loghi,loglo,ehi,fk

def coverage():
    # w^+=(2/3)I^(19/12) rounded up on each prime. Incomplete factors cost <=1 extra.
    assert 2**19<3**12
    for a,w in ((F(4,3),F('1.06')),(F(2),F(2))):
        v=powup(a,F(19,12))
        assert v<3 and F(2,3)*v<w and F(4,9)*v<w
        print('inflated local x1e9',ceil(v*10**9),ceil(F(2,3)*v*10**9))
    for i in range(1,6):
        assert max(1,i-1)*F(1,3)*F(2,3)**(i-1)>=F(2,9)
    assert F(1,3)-F(2,3)**6>F(2,9)

def rough():
    P=30030;q=F('.192');T=1<<64
    u=z=0
    for n in range(1,P+1):
        if gcd(n,P)==1:
            z+=1;u+=(T-1)//n+1
        assert F(u,T)<=1+q*F(69,100)*(n.bit_length()-1)
    assert F(z,P)<=q and F(u,T)+q*(1-loglo(P))<1
    print('wheel',P,z,ceil(F(u,T)*10**12))
    small=prod(1+F(6,100*(l-1)) for l in fk.primes_upto(31) if l>2)
    d=small*ehi(F(1,31))
    assert d<F('1.13')
    c=F(5,6)*loghi(2)
    cost=F('1.296')*F('1.13')*(F(1,256**2)+F('.692')*c/256+F('.048')*c*c)
    print('Euler and e, upper x1e12',ceil(d*10**12),ceil(cost*10**12))
    assert cost<F('.027')
    # Two counts with V=log X and j>=256.
    l=F('1.296')*(F(1,256)+loghi(2)/8)/(1<<42)
    a=F('1.296')*loghi(2)/60+l
    assert a<F('.0151') and F('1.296')*6+l*512<F('7.78')
    assert F(9,4)*F('.0151')*F('.027')<F('.00092')
    assert 6*F('7.78')*F('.027')<F('1.27')
    assert F('2.11')*(F(1,1<<42)+loghi(2)/60)<F('.0245')
    assert F('2.11')*(F(1,1<<42)+F(7,2))<F('7.4')
    print('early reciprocal sum coeff, late absolute x1e12',ceil(a*10**12),ceil((F('1.296')*6+l*512)*10**12))
def second():
    p=fk.primes_upto(127)
    cost=prod(max(1,(F(4,3) if l<=31 else F(2))**7/l) for l in p if l>2)
    assert cost<6**7
    a=6*(F('2.08')+F(1,64))*powup(4,F(1,42))
    b=12*powup(142,F(11,21))*powup(2,F(-256,14))
    assert a+b<14 and 142**2>20000
    rho=F(9,40);v=2*rho+F(1,42)
    assert rho+F(1,21)==F(229,840)
    c=F('.455')*7*powup(20000,rho)*F('1.296')**3
    c*= (1+1/(2*(1-2*v)))*(1+1/(2*(F(1,2)-v)))**2
    assert v<F(1,2) and c<275000
    print('I, two prices, F coeff upper x1e9',*(ceil(y*10**9) for y in (powup(cost,F(1,7)),a,b,c)))
def bill():
    t=F(12,19);v=1-t
    assert 1+F(7,12)*F(13,7)==F(25,12)
    assert F(7,24)-F(1,30)==F(31,120)
    assert v+2*t==F(31,19)
    assert (F(31,120)-F(1,8))*t==F(8,95)
    assert (F(5,2)-F(5,6))*t==F(20,19)
    assert (1<<512)>512**12 and loglo(2)/12>F(1,512)
    assert (1<<512)>(1<<232)*512**20 and loglo(2)/8>F(5,2*512)
    pad=F('10.01')
    x=pad*series(powup(F('.0245'),v)*powup(F('.00092'),t),F(31,19),F(8,95),256)
    y=pad*series(F('.238'),F(1,3),F(3,40),256)
    z=pad*series(275000,F(),F(229,840)-F(1,8),256)
    K=1<<29
    f=pad*powup(F('7.4'),v)*powup(F('1.27')/K,t)*19*powup(511,F(-1,19))
    g=pad*F('.952')/K*6*powup(511,F(-1,6))
    h=pad*275000/K*powup(512,F(-5,2))*series(1,F(),F(19,840),512)
    bill=x+y+z+f+g+h
    print('charges and total x1e15',*(ceil(s*10**15)for s in (x,y,z,f,g,h,bill)))
    assert bill<F('.0034') and F('.09')+bill<F('.09389')
    # Markov bound for the one combined inequality, assuming the calibrated model.
    risk=F('7.5')*series(1,F(),F(1,8),256)
    assert risk<F('.000000022')
    print('model failure bound, infinite part x1e15',ceil(risk*10**15))
if __name__=='__main__':
    coverage();rough();second();bill()
