"""Here: python3 -I -B -S code/twowindows.py"""
from fractions import Fraction as F
from math import prod,ceil,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from allowance import rational_mask

def constants():
    L=262;j=1<<L
    k=L.bit_length()
    assert k==9
    for r,first in [(1,338),(2,262)]:
        def slope(a):return F(8,5)*(r*a-2*a.bit_length()-320)
        assert slope(first)>=0 and (r==2 or slope(first-1)<0)
        assert min(slope(a) for a in range(first,2049))==slope(first)
        assert 4*L+8192*(L+1)<F('.000001')*j
        print('columns',r,'L first, b_262, b_first, b_512',first,slope(262),slope(first),slope(512))
    assert 1+F(24,2)<16
    assert prod(1+F(24,t-1) for t in [3,5,7,11,13])<1<<13
    assert F(8)*F(16,15)/(1-F(1,8))<10 and 5**10<1<<24
    assert (4+F('.694'))/(F('.096')*F('.693'))<80
    assert F(3,2)**2>2 and F(71,100)**2>F(1,2) and F(4,5)**8>F(1,8)
    assert F(1)+F(142,29)<6
    assert 2*F(3,2)*80*6<1<<11
    assert F(3,2)*80**2*6*5<1<<19
    assert 128+5+6+2+1+37+19<=200 and 2*F(1,262)<F(1,128)
    A=F('8.01')
    for a,b in [(F('.200001'),F('.200001')),(F('.126'),F('.252'))]:
        assert a+b+(1-a)/A<F('.49999')
    assert L+6<j*F('.00001')
    assert F('.904')/10<F('.096')
    s,e=rational_mask(L)
    w=F(1,2**200*(L+1)**2)
    beta=(F(1,4)+w+e)/(1-s)
    assert (1<<16)*F(L+1,j)<w
    assert beta<F('.251053') and 3*beta-F(1,2)<F('.253159')
    assert beta+F(1,4)+w-F(1,2)<F('.001053')
    assert beta/2<F('.126') and F(1,8)-w/2-F('.002')/2>F('.12')
    assert (1<<14)*3**8 < 1<<27
    assert (1<<155)*(F(1,262*2**200)+F(6,j))<F(1,2**52)
    print('beta upper x1e15',ceil(beta*10**15),'costs PASS')

def geom():
    # Centre b_*^8=(X/2) T^3/s^2, Y=min(T,(2P^2/X)^(1/3)).
    # Check powers 48 so the eighth root and all other fractional
    # powers can be eliminated with integer arithmetic.
    cases=0
    for t in (3,9,81,777):
        for s in (1,3,25,75):
            for X in [2**n for n in [8,16,23,37,51,67]]:
                B=F(X*t**3,2*s*s)
                for h in (3,7,17,37,59):
                    for g in (3,5,11,19,43,61):
                        if h<g:continue
                        for power in [1,2]:
                            b=h*g if power==2 else h
                            r=F(h,g) if power==2 else F(1)
                            P=s*h*g**7 if power==2 else s*b**4
                            assert P*r**3<=s*b**4
                            Y3=min(t**3,F(2*P**2,X))
                            rt=F(b**8,B)
                            c=F(t**48,s**48*B**6)
                            actual=F(Y3**16,(b*s)**48)
                            assert actual<=c*min(rt**10,1/rt**6)
                            assert actual<=c/r**36
                            assert actual<=c*min(rt**3,1/rt**3)/r**18
                            cases+=1
    print('geometric comparisons',cases,'PASS')

def euler():
    # Finite direct sum over pairs of small powers compared to one prime factor.
    trials=0
    for p in (3,5,7,11,13,17,19,23,73,137,373):
        x=1
        while (x+1)**4<=p*10000**4:x+=1
        y=F(x,10000)
        a=1
        for i in range(8):
            for k in range(8):
                t=max(i,k)
                if t:a+=F(4*p,p-1)*y**(-2*t-3*(i+k))
        c=1+F(8*p,p-1)/(1-y**-3)/(y**5-1)
        assert a<=c
        for i in range(9):
            for k in range(9):
                assert lcm(p**i,p**k)==p**max(i,k)
                trials+=1
    print('small factors',trials,'PASS')

if __name__=='__main__':
    constants()
    geom()
    euler()
